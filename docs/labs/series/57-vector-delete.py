"""Follow one S3 deletion notification through to the vector search results."""
import json
from contextlib import ExitStack
from urllib.parse import unquote_plus
from floci_lab import begin, call, check, client, missing

name = begin()
s3, vec, sqs = client('s3'), client('s3vectors'), client('sqs')
index = {'vectorBucketName':name, 'indexName':'articles'}

def search():
    response = call(vec.query_vectors, **index, queryVector={'float32':[1., 0.]}, topK=3)
    hits = sorted(v['key'] for v in response['vectors'])
    print('observed: vector keys', hits)
    return hits

with ExitStack() as clean:
    q = call(sqs.create_queue, QueueName=name)['QueueUrl']
    clean.callback(call, sqs.delete_queue, QueueUrl=q)
    arn = call(sqs.get_queue_attributes, QueueUrl=q, AttributeNames=['QueueArn'])['Attributes']['QueueArn']
    call(s3.create_bucket, Bucket=name)
    clean.callback(call, s3.delete_bucket, Bucket=name)
    call(vec.create_vector_bucket, vectorBucketName=name)
    clean.callback(call, vec.delete_vector_bucket, vectorBucketName=name)
    call(vec.create_index, **index, dataType='float32', dimension=2, distanceMetric='cosine')
    clean.callback(call, vec.delete_index, **index)
    call(s3.put_bucket_notification_configuration, Bucket=name, NotificationConfiguration={'QueueConfigurations':[{
        'QueueArn':arn, 'Events':['s3:ObjectRemoved:Delete'], 'Filter':{'Key':{'FilterRules':[{'Name':'prefix','Value':'docs/'}]}}}]})
    for key, body, coords in [('docs/a',b'first\nsecond',[[1.,0.],[0.9,0.1]]), ('docs/b',b'keep',[[0.,1.]])]:
        call(s3.put_object, Bucket=name, Key=key, Body=body)
        clean.callback(call, s3.delete_object, Bucket=name, Key=key)
        chunk_keys = [f'{key}#{i}' for i in range(len(body.splitlines()))]
        check(len(chunk_keys) == len(coords), 'one vector required per line')
        call(vec.put_vectors, **index, vectors=[{'key':k,'data':{'float32':v}} for k,v in zip(chunk_keys,coords)])
        manifest = 'manifest/'+key
        call(s3.put_object, Bucket=name, Key=manifest, Body=json.dumps(chunk_keys).encode())
        clean.callback(call, s3.delete_object, Bucket=name, Key=manifest)
    call(s3.delete_object, Bucket=name, Key='docs/a')
    missing(s3.head_object, {'404','NoSuchKey'}, Bucket=name, Key='docs/a')
    check(search() == ['docs/a#0','docs/a#1','docs/b#0'], 'expected two stale chunks and the control')
    for _ in range(5):
        batch = call(sqs.receive_message, QueueUrl=q, MaxNumberOfMessages=10, WaitTimeSeconds=2).get('Messages', [])
        selected = None
        for msg in batch:
            payload = json.loads(msg['Body'])
            if payload.get('Event') == 's3:TestEvent':
                call(sqs.delete_message, QueueUrl=q, ReceiptHandle=msg['ReceiptHandle'])
                continue
            rec, = payload['Records']
            key = unquote_plus(rec['s3']['object']['key'])
            check((rec['eventSource'],rec['eventName'],rec['s3']['bucket']['name'],key) ==
                  ('aws:s3','ObjectRemoved:Delete',name,'docs/a'), 'unexpected deletion event')
            selected = msg
            break
        if selected:
            break
    check(selected is not None, 'no matching notification')
    with call(s3.get_object, Bucket=name, Key='manifest/'+key)['Body'] as stream:
        keys = json.load(stream)
    check(keys == ['docs/a#0','docs/a#1'], 'wrong document manifest')
    call(vec.delete_vectors, **index, keys=keys)
    check(search() == ['docs/b#0'], 'stale or missing search result')
    with call(s3.get_object, Bucket=name, Key='docs/b')['Body'] as stream:
        check(stream.read() == b'keep', 'control object changed')
    call(sqs.delete_message, QueueUrl=q, ReceiptHandle=selected['ReceiptHandle'])
    print('RESULT: source a absent; before consumer: a#0,a#1,b#0; after consumer: b#0')
    print('PASS: delete event removed both chunks; unrelated source and vector survived')
missing(vec.get_vector_bucket, {'NotFoundException'}, vectorBucketName=name)
missing(s3.head_bucket, {'404','NoSuchBucket'}, Bucket=name)
check(not call(sqs.list_queues, QueueNamePrefix=name).get('QueueUrls'), 'queue remains')
print('CLEAN: queue, source bucket and vector bucket absent')
