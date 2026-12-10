from floci_lab import begin, call, check, client, missing

name = begin()
db = client('dynamodb')
key = {'photoId': {'S': name}}
call(db.create_table, TableName=name, BillingMode='PAY_PER_REQUEST',
     KeySchema=[{'AttributeName':'photoId','KeyType':'HASH'}],
     AttributeDefinitions=[{'AttributeName':'photoId','AttributeType':'S'}])
try:
    db.get_waiter('table_exists').wait(TableName=name, WaiterConfig={'Delay':1,'MaxAttempts':20})
    call(db.put_item, TableName=name, Item={**key,'state':{'S':'queued'}})
    def state(expected):
        item = call(db.get_item, TableName=name, Key=key, ConsistentRead=True)['Item']
        check(item == {**key,'state':{'S':expected}}, 'unexpected item')
        print('read:',item['photoId']['S'],item['state']['S'])
    state('queued')
    call(db.update_item, TableName=name, Key=key, UpdateExpression='SET #s = :next',
         ExpressionAttributeNames={'#s':'state'}, ExpressionAttributeValues={':next':{'S':'ready'}})
    state('ready')
    print('PASS: same photo ID; queued -> ready')
    call(db.delete_item, TableName=name, Key=key)
    check('Item' not in call(db.get_item, TableName=name, Key=key, ConsistentRead=True), 'item remains')
finally:
    call(db.delete_table, TableName=name)
    db.get_waiter('table_not_exists').wait(TableName=name, WaiterConfig={'Delay':1,'MaxAttempts':20})
missing(db.describe_table, {'ResourceNotFoundException'}, TableName=name)
print('CLEAN: item and table absent')
