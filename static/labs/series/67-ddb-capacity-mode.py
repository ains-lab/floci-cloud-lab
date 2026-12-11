"""Read the billing mode before and after changing a live synthetic table."""
from floci_lab import begin, call, client, check, missing

name = begin()
db = client('dynamodb')
key = {'pk':{'S':'proof'}}
call(db.create_table, TableName=name, BillingMode='PROVISIONED', ProvisionedThroughput={'ReadCapacityUnits':5,'WriteCapacityUnits':5},
     KeySchema=[{'AttributeName':'pk','KeyType':'HASH'}], AttributeDefinitions=[{'AttributeName':'pk','AttributeType':'S'}])
try:
    item = dict(key, value={'S':'preserved'})
    call(db.put_item, TableName=name, Item=item)
    before = call(db.describe_table, TableName=name)['Table']
    check(before['ProvisionedThroughput']['ReadCapacityUnits'] == before['ProvisionedThroughput']['WriteCapacityUnits'] == 5, 'initial capacity mismatch')
    call(db.update_table, TableName=name, BillingMode='PAY_PER_REQUEST')
    after = call(db.describe_table, TableName=name)['Table']
    mode = after['BillingModeSummary']['BillingMode']
    check(mode == 'PAY_PER_REQUEST' and call(db.get_item, TableName=name, Key=key, ConsistentRead=True)['Item'] == item, 'mode or item mismatch')
    print('RESULT: initial RCU/WCU=5/5; updated mode=',mode,'; original item still readable')
    print('PASS: changed capacity management without replacing the item')
finally:
    call(db.delete_table, TableName=name)
missing(db.describe_table, {'ResourceNotFoundException'}, TableName=name)
print('CLEAN: table absent')
