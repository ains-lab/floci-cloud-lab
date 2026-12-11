from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing
name = begin()
db=client('dynamodb'); key={'pk':{'S':'cover'}}
def load():return call(db.get_item,TableName=name,Key=key,ConsistentRead=True)['Item']
def edit(rev,field,value):
    return dict(TableName=name,Key=key,UpdateExpression='SET #field=:v, rev=:next',ConditionExpression='rev=:old',ExpressionAttributeNames={'#field':field},ExpressionAttributeValues={':v':{'S':value},':old':{'N':str(rev)},':next':{'N':str(int(rev)+1)}})
with ExitStack() as done:
    call(db.create_table, TableName=name, KeySchema=[{'AttributeName':'pk','KeyType':'HASH'}], AttributeDefinitions=[{'AttributeName':'pk','AttributeType':'S'}], BillingMode='PAY_PER_REQUEST')
    done.callback(call, db.delete_table, TableName=name)
    call(db.put_item, TableName=name,Item={**key,'rev':{'N':'1'},'title':{'S':'draft'},'color':{'S':'gray'}})
    a,b=load(),load()
    call(db.update_item,**edit(a['rev']['N'],'title','sunrise'))
    missing(db.update_item,{'ConditionalCheckFailedException'},**edit(b['rev']['N'],'color','gold'))
    state=load(); check(state['rev']['N']=='2' and state['title']['S']=='sunrise' and state['color']['S']=='gray','stale write applied')
    print('RESULT: stale edit rejected; revision 2 still has sunrise and gray')
    call(db.update_item,**edit(state['rev']['N'],'color','gold'))
    final=load();check(final=={**key,'rev':{'N':'3'},'title':{'S':'sunrise'},'color':{'S':'gold'}},'merge lost an edit')
    print('PASS: re-read and merge preserved both independent edits at revision 3')
missing(db.describe_table, {'ResourceNotFoundException'}, TableName=name)
print('CLEAN: table absent')
