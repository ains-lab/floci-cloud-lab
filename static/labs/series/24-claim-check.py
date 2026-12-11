import hashlib
import json
from floci_lab import clock
from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing
name = begin()
s, q = client('s3'), client('sqs')
body = b'photo-sample:' * 65536
key = 'jobs/cover.bin'
digest = hashlib.sha256(body).hexdigest()
with ExitStack() as done:
    call(s.create_bucket, Bucket=name)
    done.callback(call, s.delete_bucket, Bucket=name)
    url = call(q.create_queue, QueueName=name)['QueueUrl']
    done.callback(call, q.delete_queue, QueueUrl=url)
    print(clock(), 'put_object bytes=',len(body),flush=True)
    s.put_object(Bucket=name,Key=key,Body=body)
    done.callback(call,s.delete_object,Bucket=name,Key=key)
    receipt = json.dumps({'bucket':name,'key':key,'sha256':digest})
    call(q.send_message,QueueUrl=url,MessageBody=receipt)
    m, = call(q.receive_message,QueueUrl=url,WaitTimeSeconds=2)['Messages']
    ticket = json.loads(m['Body'])
    check(set(ticket)=={'bucket','key','sha256'} and len(m['Body'].encode())<256, 'unexpected queue payload')
    fetched = call(s.get_object,Bucket=ticket['bucket'],Key=ticket['key'])['Body'].read()
    check(fetched==body and hashlib.sha256(fetched).hexdigest()==ticket['sha256'], 'broken reference')
    call(q.delete_message,QueueUrl=url,ReceiptHandle=m['ReceiptHandle'])
    check(call(s.head_object,Bucket=name,Key=key)['ContentLength']==len(body), 'queue delete removed payload')
    print(f'RESULT: queue body={len(receipt.encode())} bytes; S3 payload={len(fetched)} bytes')
    print('PASS: pointer resolved to original bytes; payload still exists after queue acknowledgement')
missing(s.head_bucket, {'404','NoSuchBucket','NotFound'}, Bucket=name)
check(not call(q.list_queues, QueueNamePrefix=name).get('QueueUrls'), 'queue remains')
print('CLEAN: object bucket and queue absent')
