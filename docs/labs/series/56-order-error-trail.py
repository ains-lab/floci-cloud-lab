"""Trace a dead-lettered order to its failure reason and original bytes."""
import json
from contextlib import ExitStack
from hashlib import sha256
from floci_lab import begin, call, check, client, missing

name = begin()
sqs, db, s3 = client('sqs'), client('dynamodb'), client('s3')
with ExitStack() as clean:
    dlq = call(sqs.create_queue, QueueName=name+'-dead')['QueueUrl']
    clean.callback(call, sqs.delete_queue, QueueUrl=dlq)
    arn = call(sqs.get_queue_attributes, QueueUrl=dlq, AttributeNames=['QueueArn'])['Attributes']['QueueArn']
    policy = json.dumps({'deadLetterTargetArn': arn, 'maxReceiveCount': 1})
    src = call(sqs.create_queue, QueueName=name, Attributes={'RedrivePolicy': policy})['QueueUrl']
    clean.callback(call, sqs.delete_queue, QueueUrl=src)
    call(db.create_table, TableName=name, KeySchema=[{'AttributeName':'trace','KeyType':'HASH'}],
         AttributeDefinitions=[{'AttributeName':'trace','AttributeType':'S'}], BillingMode='PAY_PER_REQUEST')
    clean.callback(call, db.delete_table, TableName=name)
    call(s3.create_bucket, Bucket=name)
    clean.callback(call, s3.delete_bucket, Bucket=name)
    sent = {}
    for trace, qty in [('order-a', 2), ('order-b', 0)]:
        raw = json.dumps({'trace': trace, 'qty': qty})
        sent[trace] = raw.encode()
        call(sqs.send_message, QueueUrl=src, MessageBody=raw)
        msg, = call(sqs.receive_message, QueueUrl=src, WaitTimeSeconds=2)['Messages']
        order = json.loads(msg['Body'])
        check(order['trace'] == trace, 'unexpected delivery')
        if order['qty'] > 0:
            call(sqs.delete_message, QueueUrl=src, ReceiptHandle=msg['ReceiptHandle'])
            continue
        key = 'failed/'+order['trace']+'.json'
        body = msg['Body'].encode()
        call(s3.put_object, Bucket=name, Key=key, Body=body)
        clean.callback(call, s3.delete_object, Bucket=name, Key=key)
        call(db.put_item, TableName=name, Item={k:{'S':v} for k,v in {
            'trace':order['trace'], 'reason':'nonpositive_quantity', 'key':key, 'digest':sha256(body).hexdigest()}.items()})
        call(sqs.change_message_visibility, QueueUrl=src, ReceiptHandle=msg['ReceiptHandle'], VisibilityTimeout=0)
    for _ in range(6):
        call(sqs.receive_message, QueueUrl=src, WaitTimeSeconds=1, VisibilityTimeout=0)
        dead = call(sqs.receive_message, QueueUrl=dlq, WaitTimeSeconds=1).get('Messages', [])
        if dead:
            break
    check(len(dead) == 1, 'failed order not delivered to DLQ')
    trace = json.loads(dead[0]['Body'])['trace']
    def lookup(t):
        return call(db.get_item, TableName=name, Key={'trace':{'S':t}}, ConsistentRead=True).get('Item')
    check(trace == 'order-b' and lookup('order-a') is None, 'wrong failure attribution')
    record = lookup(trace)
    with call(s3.get_object, Bucket=name, Key=record['key']['S'])['Body'] as stream:
        archived = stream.read()
    check(archived == sent[trace] == dead[0]['Body'].encode() and sha256(archived).hexdigest() == record['digest']['S']
          and record['reason']['S'] == 'nonpositive_quantity', 'evidence mismatch')
    print('RESULT: order-a acknowledged, no error row; DLQ ->', trace, '->', record['reason']['S'], '->', record['key']['S'])
    print('PASS: archived bytes match both the submitted order and the DLQ body; SHA256', record['digest']['S'])
missing(db.describe_table, {'ResourceNotFoundException'}, TableName=name)
missing(s3.head_bucket, {'404','NoSuchBucket'}, Bucket=name)
check(not call(sqs.list_queues, QueueNamePrefix=name).get('QueueUrls'), 'queue remains')
print('CLEAN: both queues, table and bucket absent')
