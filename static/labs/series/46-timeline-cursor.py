from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing
name=begin();db=client('dynamodb')
with ExitStack() as done:
    call(db.create_table,TableName=name,KeySchema=[{'AttributeName':'album','KeyType':'HASH'},{'AttributeName':'sort','KeyType':'RANGE'}],AttributeDefinitions=[{'AttributeName':n,'AttributeType':'S'} for n in ('album','sort')],BillingMode='PAY_PER_REQUEST')
    done.callback(call,db.delete_table,TableName=name)
    keys=['08:00#d','09:00#a','10:00#b','10:00#c','12:00#e']
    for album,sort in [('A',x) for x in keys]+[('B','13:00#private')]:
        call(db.put_item,TableName=name,Item={'album':{'S':album},'sort':{'S':sort}})
    seen=[];cursor={};sizes=[]
    for _ in range(5):
        opts={'ExclusiveStartKey':cursor} if cursor else {}
        result=call(db.query,TableName=name,KeyConditionExpression='album=:a',ExpressionAttributeValues={':a':{'S':'A'}},ScanIndexForward=False,Limit=2,ConsistentRead=True,**opts)
        check(all(i['album']['S']=='A' for i in result['Items']),'album mixed')
        seen.extend(i['sort']['S'] for i in result['Items']);sizes.append(len(result['Items']))
        cursor=result.get('LastEvaluatedKey');
        if not cursor:break
    check(not cursor and seen==sorted(keys,reverse=True) and sizes==[2,2,1],'bad pagination')
    last,first=seen[sizes[0]-1:sizes[0]+1]
    check((last,first)==('10:00#c','10:00#b'),'tie must straddle pages 1 and 2')
    earlier=call(db.query,TableName=name,KeyConditionExpression='album=:a AND #s < :time',ExpressionAttributeNames={'#s':'sort'},ExpressionAttributeValues={':a':{'S':'A'},':time':{'S':last.split('#')[0]}},ScanIndexForward=False,Limit=2,ConsistentRead=True)
    older=[i['sort']['S'] for i in earlier['Items']]
    check(older==['09:00#a','08:00#d'] and first not in older,'timestamp-only control did not skip the tied photo')
    print(f'RESULT: page sizes {sizes}; first page end={last}; next start={first}')
    print(f'RESULT: timestamp-only control returned {older}, skipping {first}')
    print('PASS: five album A keys in descending order, no duplicates or album B keys')
missing(db.describe_table, {'ResourceNotFoundException'}, TableName=name)
print('CLEAN: timeline table absent')
