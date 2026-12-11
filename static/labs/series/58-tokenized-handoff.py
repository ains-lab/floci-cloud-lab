"""Send only an opaque token and an allowlisted task across a simulated boundary."""
import json
from contextlib import ExitStack
from uuid import uuid4
from floci_lab import begin, call, check, client, clock, missing

name = begin()
sqs, db = client('sqs'), client('dynamodb')
with ExitStack() as clean:
    call(db.create_table, TableName=name, KeySchema=[{'AttributeName':'ref','KeyType':'HASH'}],
         AttributeDefinitions=[{'AttributeName':'ref','AttributeType':'S'}], BillingMode='PAY_PER_REQUEST')
    clean.callback(call, db.delete_table, TableName=name)
    q = call(sqs.create_queue, QueueName=name)['QueueUrl']
    clean.callback(call, sqs.delete_queue, QueueUrl=q)

    def dispatch(request):
        # shortcut: closed structured input only, use a separate reviewed policy before accepting free text.
        if set(request) != {'subject','task'} or request['task'] not in ('refund', 'exchange'):
            raise ValueError('unsupported input')
        if not isinstance(request['subject'], str) or not 0 < len(request['subject']) <= 128:
            raise ValueError('invalid subject')
        ref = uuid4().hex
        print(clock(), 'put_item (mapping values omitted)', flush=True)
        db.put_item(TableName=name, Item={'ref':{'S':ref}, 'subject':{'S':request['subject']}},
                    ConditionExpression='attribute_not_exists(#r)', ExpressionAttributeNames={'#r':'ref'})
        return call(sqs.send_message, QueueUrl=q, MessageBody=json.dumps({'ref':ref,'task':request['task']}))['MessageId']

    example = {'subject':'SYNTHETIC-CUSTOMER-42', 'task':'refund'}
    for invalid in (dict(example, note='synthetic free text'), dict(example, task=example['subject'])):
        try:
            dispatch(invalid)
        except ValueError:
            continue
        raise RuntimeError('unexpected input was accepted')
    check(not call(sqs.receive_message, QueueUrl=q, WaitTimeSeconds=1).get('Messages'), 'rejected request leaked')
    mid = dispatch(example)
    msg, = call(sqs.receive_message, QueueUrl=q, WaitTimeSeconds=2)['Messages']
    out = json.loads(msg['Body'])
    check(msg['MessageId'] == mid and set(out) == {'ref','task'} and out['task'] == 'refund'
          and example['subject'] not in msg['Body'], 'outbound content mismatch')
    mapped = call(db.get_item, TableName=name, Key={'ref':{'S':out['ref']}}, ConsistentRead=True)['Item']
    check(mapped['subject']['S'] == example['subject'], 'local re-identification failed')
    print('RESULT: 2 rejected inputs; recipient read only ref and task=refund; original subject absent')
    print('PASS: token from the received body resolves to the submitted synthetic subject in the local table')
    call(sqs.delete_message, QueueUrl=q, ReceiptHandle=msg['ReceiptHandle'])
missing(db.describe_table, {'ResourceNotFoundException'}, TableName=name)
check(not call(sqs.list_queues, QueueNamePrefix=name).get('QueueUrls'), 'queue remains')
print('CLEAN: synthetic mapping table and receiver queue absent')
