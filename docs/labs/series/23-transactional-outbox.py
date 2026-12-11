from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing
name = begin()
db, q = client('dynamodb'), client('sqs')
def key(v): return {'pk': {'S':v}}
def read(v): return call(db.get_item, TableName=name, Key=key(v), ConsistentRead=True).get('Item')
def save(pid):
    photo = {**key(pid), 'state': {'S':'approved'}}
    event = {**key('event:'+pid), 'photo': {'S':pid}, 'state':{'S':'pending'}}
    return [{'Put':{'TableName':name,'Item':item,'ConditionExpression':'attribute_not_exists(pk)'}} for item in (event,photo)]
with ExitStack() as done:
    call(db.create_table, TableName=name, KeySchema=[{'AttributeName':'pk','KeyType':'HASH'}], AttributeDefinitions=[{'AttributeName':'pk','AttributeType':'S'}], BillingMode='PAY_PER_REQUEST')
    done.callback(call, db.delete_table, TableName=name)
    url = call(q.create_queue, QueueName=name)['QueueUrl']
    done.callback(call, q.delete_queue, QueueUrl=url)
    call(db.put_item, TableName=name, Item=key('existing'))
    missing(db.transact_write_items, {'TransactionCanceledException'}, TransactItems=save('existing'))
    check(read('event:existing') is None and read('existing') == key('existing'), 'partial transaction')
    call(db.transact_write_items, TransactItems=save('cover'))
    event = read('event:cover')
    check(read('cover')['state']['S']=='approved' and event['state']['S']=='pending', 'outbox missing')
    check(not call(q.receive_message, QueueUrl=url, WaitTimeSeconds=1).get('Messages'), 'premature publication')
    print('RESULT: rejected transaction left no event; approved photo has pending event but no queue message')
    call(q.send_message, QueueUrl=url, MessageBody=event['photo']['S'])
    call(db.update_item, TableName=name, Key=key('event:cover'), UpdateExpression='SET #s=:sent', ExpressionAttributeNames={'#s':'state'},ExpressionAttributeValues={':sent':{'S':'sent'}})
    msg, = call(q.receive_message, QueueUrl=url, WaitTimeSeconds=2)['Messages']
    check(msg['Body']==read('cover')['pk']['S'] and read('event:cover')['state']['S']=='sent','wrong event')
    call(q.delete_message,QueueUrl=url,ReceiptHandle=msg['ReceiptHandle'])
    print('PASS: relay delivered matching photo ID from committed outbox row')
missing(db.describe_table, {'ResourceNotFoundException'}, TableName=name)
check(not call(q.list_queues, QueueNamePrefix=name).get('QueueUrls'), 'queue remains')
print('CLEAN: table and queue absent')
