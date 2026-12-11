from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing
name=begin();db=client('dynamodb')
def key(v):return {'pk':{'S':v}}
def event(seq,op,photo):
    call(db.put_item,TableName=name,Item={**key('event#'+seq),'op':{'S':op},'photo':{'S':photo}},ConditionExpression='attribute_not_exists(pk)')
def view():return call(db.get_item,TableName=name,Key=key('view'),ConsistentRead=True).get('Item')
def rebuild():
    rows=call(db.scan,TableName=name,ConsistentRead=True);check(not rows.get('LastEvaluatedKey'),'fixture too large')
    active=set()
    for e in sorted((r for r in rows['Items'] if r['pk']['S'].startswith('event#')),key=lambda r:r['pk']['S']):
        if e['op']['S']=='add':active.add(e['photo']['S'])
        else:active.remove(e['photo']['S'])
    call(db.put_item,TableName=name,Item={**key('view'),'photos':{'L':[{'S':x} for x in sorted(active)]},'count':{'N':str(len(active))}})
with ExitStack() as done:
    call(db.create_table, TableName=name, KeySchema=[{'AttributeName':'pk','KeyType':'HASH'}], AttributeDefinitions=[{'AttributeName':'pk','AttributeType':'S'}], BillingMode='PAY_PER_REQUEST')
    done.callback(call, db.delete_table, TableName=name)
    event('01','add','cover');event('02','add','portrait');rebuild();before=view();check(before['count']['N']=='2','wrong initial summary')
    event('03','remove','cover');check(view()==before,'projection changed without a projector')
    rebuild();expected={**key('view'),'photos':{'L':[{'S':'portrait'}]},'count':{'N':'1'}};check(view()==expected,'wrong final view')
    call(db.delete_item,TableName=name,Key=key('view'));check(view() is None,'view not erased');rebuild();check(view()==expected,'rebuild mismatch')
    print('RESULT: read model stayed at 2 before projection; rebuilding produced portrait only')
    print('PASS: erased summary rebuilt from three immutable event rows with count=1')
missing(db.describe_table, {'ResourceNotFoundException'}, TableName=name)
print('CLEAN: events and view table absent')
