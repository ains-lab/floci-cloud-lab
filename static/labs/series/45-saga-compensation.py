from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing
name=begin();db=client('dynamodb')
def key(v):return {'pk':{'S':v}}
def item(v):return call(db.get_item,TableName=name,Key=key(v),ConsistentRead=True)['Item']
def trans(order,delta,prior,after):
    stock={'TableName':name,'Key':key('stock'),'UpdateExpression':'ADD qty :n','ExpressionAttributeValues':{':n':{'N':str(delta)}}}
    if delta<0:
        stock.update(ConditionExpression='qty >= :one');stock['ExpressionAttributeValues'][':one']={'N':'1'}
    change={'TableName':name,'Key':key(order),'UpdateExpression':'SET #s=:after','ConditionExpression':'#s=:prior', 'ExpressionAttributeNames':{'#s':'state'},'ExpressionAttributeValues':{':prior':{'S':prior},':after':{'S':after}}}
    return [{'Update':stock},{'Update':change}]
with ExitStack() as done:
    call(db.create_table, TableName=name, KeySchema=[{'AttributeName':'pk','KeyType':'HASH'}], AttributeDefinitions=[{'AttributeName':'pk','AttributeType':'S'}], BillingMode='PAY_PER_REQUEST')
    done.callback(call, db.delete_table, TableName=name)
    call(db.put_item,TableName=name,Item={**key('stock'),'qty':{'N':'3'}})
    for order in ('approved','rejected'):
        call(db.put_item,TableName=name,Item={**key(order),'state':{'S':'new'}})
        call(db.transact_write_items,TransactItems=trans(order,-1,'new','reserved'))
    check(item('stock')['qty']['N']=='1','both reservations not applied')
    call(db.update_item,TableName=name,Key=key('approved'),UpdateExpression='SET #s=:v',ExpressionAttributeNames={'#s':'state'},ExpressionAttributeValues={':v':{'S':'shipped'}})
    undo=trans('rejected',1,'reserved','compensated');call(db.transact_write_items,TransactItems=undo)
    missing(db.transact_write_items,{'TransactionCanceledException'},TransactItems=undo)
    check(item('stock')['qty']['N']=='2' and item('approved')['state']['S']=='shipped' and item('rejected')['state']['S']=='compensated','bad compensation')
    print('RESULT: stock 3 -> 1 after reservations -> 2 after one release; duplicate release rejected')
    print('PASS: shipped order retained its unit; only rejected reservation restored')
missing(db.describe_table, {'ResourceNotFoundException'}, TableName=name)
print('CLEAN: inventory and orders table absent')
