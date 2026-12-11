from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing
name=begin();s,db=client('s3'),client('dynamodb')
def pk(k):return {'pk':{'S':k}}
def diff():
    objects=call(s.list_objects_v2,Bucket=name,Prefix='photos/'); index=call(db.scan,TableName=name,ConsistentRead=True)
    check(not objects.get('IsTruncated') and 'LastEvaluatedKey' not in index,'fixture larger than one page')
    live={v['Key'] for v in objects.get('Contents',[])};rows={v['pk']['S'] for v in index['Items']}
    return live-rows,rows-live

def fix():
    add,remove=diff()
    for k in sorted(add): call(db.put_item,TableName=name,Item=pk(k))
    for k in sorted(remove): call(db.delete_item,TableName=name,Key=pk(k))
    return add,remove
with ExitStack() as done:
    call(db.create_table, TableName=name, KeySchema=[{'AttributeName':'pk','KeyType':'HASH'}], AttributeDefinitions=[{'AttributeName':'pk','AttributeType':'S'}], BillingMode='PAY_PER_REQUEST')
    done.callback(call, db.delete_table, TableName=name)
    call(s.create_bucket, Bucket=name)
    done.callback(call, s.delete_bucket, Bucket=name)
    for k in ('photos/keep','photos/new'):
        call(s.put_object,Bucket=name,Key=k,Body=k.encode());done.callback(call,s.delete_object,Bucket=name,Key=k)
    for k in ('photos/keep','photos/deleted'):call(db.put_item,TableName=name,Item=pk(k))
    check(fix()==({'photos/new'},{'photos/deleted'}),'wrong change set')
    check(fix()==(set(),set()),'second reconciliation changed data')
    rows=call(db.scan,TableName=name,ConsistentRead=True)['Items'];check({x['pk']['S'] for x in rows}=={'photos/keep','photos/new'},'wrong final index')
    print('RESULT: first pass added photos/new, removed photos/deleted; second pass performed zero writes')
    print('PASS: final index contains only the two authoritative photo keys')
missing(s.head_bucket, {'404','NoSuchBucket','NotFound'}, Bucket=name)
missing(db.describe_table, {'ResourceNotFoundException'}, TableName=name)
print('CLEAN: objects, bucket and index table absent')
