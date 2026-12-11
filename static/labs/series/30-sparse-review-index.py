import time
from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing
name=begin();db=client('dynamodb')
def key(v):return {'pk':{'S':v}}
def wait_index(expected):
    for _ in range(20):
        rows=call(db.query, TableName=name, IndexName='Review',KeyConditionExpression='reviewLane=:lane',ExpressionAttributeValues={':lane':{'S':'review'}})['Items']
        if {r['pk']['S'] for r in rows}==expected:return
        time.sleep(.5)
    raise RuntimeError('index did not converge')
with ExitStack() as done:
    call(db.create_table,TableName=name,KeySchema=[{'AttributeName':'pk','KeyType':'HASH'}],AttributeDefinitions=[{'AttributeName':a,'AttributeType':'S'} for a in ('pk','reviewLane')],BillingMode='PAY_PER_REQUEST',GlobalSecondaryIndexes=[{'IndexName':'Review','KeySchema':[{'AttributeName':'reviewLane','KeyType':'HASH'}],'Projection':{'ProjectionType':'KEYS_ONLY'}}])
    done.callback(call,db.delete_table,TableName=name)
    for photo in ('cover','portrait','already-public'):
        attrs={} if photo=='already-public' else {'reviewLane':{'S':'review'}}
        call(db.put_item,TableName=name,Item={**key(photo),**attrs})
    wait_index({'cover','portrait'});call(db.update_item,TableName=name,Key=key('cover'),UpdateExpression='REMOVE reviewLane')
    wait_index({'portrait'});check(call(db.get_item,TableName=name,Key=key('cover'),ConsistentRead=True)['Item']==key('cover'),'base row lost')
    print('RESULT: review index {cover,portrait} -> {portrait}; already-public absent in both')
    print('PASS: completed photo left review index but remained in base table')
missing(db.describe_table, {'ResourceNotFoundException'}, TableName=name)
print('CLEAN: table and its review index absent')
