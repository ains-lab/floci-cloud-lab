"""Send two messages for one job. Only one DynamoDB PutItem may win."""
from contextlib import ExitStack
from botocore.exceptions import ClientError
from floci_lab import begin, call, check, client, missing

name = begin()
sqs, db = client('sqs'), client('dynamodb')
key = {'jobId': {'S': name + '-thumbnail'}}
with ExitStack() as done:
    url = call(sqs.create_queue, QueueName=name)['QueueUrl']
    done.callback(call, sqs.delete_queue, QueueUrl=url)
    call(db.create_table, TableName=name, BillingMode='PAY_PER_REQUEST',
         KeySchema=[{'AttributeName': 'jobId', 'KeyType': 'HASH'}],
         AttributeDefinitions=[{'AttributeName': 'jobId', 'AttributeType': 'S'}])
    done.callback(call, db.delete_table, TableName=name)
    job = key['jobId']['S']
    sent = {call(sqs.send_message, QueueUrl=url, MessageBody=job)['MessageId'] for _ in range(2)}
    check(len(sent) == 2, 'expected two different transport IDs')
    received, inserted, rejected = set(), [], []
    for _ in range(2):
        message, = call(sqs.receive_message, QueueUrl=url, MaxNumberOfMessages=1, WaitTimeSeconds=2)['Messages']
        mid = message['MessageId']
        check(message['Body'] == job and mid in sent and mid not in received, 'unexpected delivery')
        received.add(mid)
        try:
            call(db.put_item, TableName=name, Item={**key, 'firstMessage': {'S': mid}},
                 ConditionExpression='attribute_not_exists(jobId)')
            inserted.append(mid)
        except ClientError as exc:
            code = exc.response['Error']['Code']
            if code != 'ConditionalCheckFailedException':
                raise
            print('observed:', code)
            rejected.append(mid)
        call(sqs.delete_message, QueueUrl=url, ReceiptHandle=message['ReceiptHandle'])
    row = call(db.get_item, TableName=name, Key=key, ConsistentRead=True)['Item']
    check(received == sent and len(inserted) == len(rejected) == 1, 'duplicate was not rejected')
    check(row == {**key, 'firstMessage': {'S': inserted[0]}}, 'first write was overwritten')
    print('RESULT: different SQS IDs = 2; inserted = 1; rejected = 1')
    print('PASS: original message ID retained for the same job')
missing(db.describe_table, {'ResourceNotFoundException'}, TableName=name)
check(not call(sqs.list_queues, QueueNamePrefix=name).get('QueueUrls'), 'queue remains')
print('CLEAN: queue and table absent')
