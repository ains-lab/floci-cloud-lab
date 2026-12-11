"""Compare evaluated rows, not prices or wall time, for one access pattern."""
from floci_lab import begin, call, check, client, missing

name = begin()
db = client('dynamodb')
call(db.create_table, TableName=name, BillingMode='PAY_PER_REQUEST',
     KeySchema=[{'AttributeName':'tenant','KeyType':'HASH'},{'AttributeName':'seq','KeyType':'RANGE'}],
     AttributeDefinitions=[{'AttributeName':'tenant','AttributeType':'S'},{'AttributeName':'seq','AttributeType':'N'}])
try:
    for tenant in ('A','B','C','D'):
        for seq in ('1','2','3'):
            call(db.put_item, TableName=name, Item={'tenant':{'S':tenant},'seq':{'N':seq}})
    params = dict(TableName=name, ConsistentRead=True, ExpressionAttributeValues={':t':{'S':'C'}})
    scan = call(db.scan, **params, FilterExpression='tenant = :t')
    query = call(db.query, **params, KeyConditionExpression='tenant = :t')
    for response in (scan, query):
        check(not response.get('LastEvaluatedKey') and response['Count'] == 3 and
              {(r['tenant']['S'],r['seq']['N']) for r in response['Items']} == {('C',n) for n in ('1','2','3')}, 'returned keys differ')
    print('observed: evaluated rows scan/query:', scan['ScannedCount'], query['ScannedCount'])
    check((scan['ScannedCount'],query['ScannedCount']) == (12,3), 'evaluated rows not distinguished')
    print('RESULT: same three C rows; evaluated', scan['ScannedCount'], 'with Scan vs', query['ScannedCount'], 'with Query')
    print('PASS: applying the partition key before reading reduced the evaluated set')
finally:
    call(db.delete_table, TableName=name)
missing(db.describe_table, {'ResourceNotFoundException'}, TableName=name)
print('CLEAN: table absent')
