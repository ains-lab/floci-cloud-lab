"""Restore a snapshot next to the live table, then compare business records."""
import time
from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing

live = begin()
restored = live + '-restore'
db = client('dynamodb')

def row(pid, state):
    return {'photoId': {'S': pid}, 'state': {'S': state}}

def load(table, pid):
    return call(db.get_item, TableName=table, Key={'photoId': {'S': pid}}, ConsistentRead=True).get('Item')

def active(table):
    for _ in range(30):
        if call(db.describe_table, TableName=table)['Table']['TableStatus'] == 'ACTIVE':
            return
        time.sleep(1)
    raise RuntimeError('table not active')

with ExitStack() as done:
    call(db.create_table, TableName=live, KeySchema=[{'AttributeName': 'photoId', 'KeyType': 'HASH'}],
         AttributeDefinitions=[{'AttributeName': 'photoId', 'AttributeType': 'S'}], BillingMode='PAY_PER_REQUEST')
    done.callback(call, db.delete_table, TableName=live)
    active(live)
    approved, late = row('cover', 'approved'), row('later', 'new')
    call(db.put_item, TableName=live, Item=approved)
    backup = call(db.create_backup, TableName=live, BackupName=live)['BackupDetails']['BackupArn']
    done.callback(call, db.delete_backup, BackupArn=backup)
    for _ in range(30):
        desc = call(db.describe_backup, BackupArn=backup)['BackupDescription']
        if desc['BackupDetails']['BackupStatus'] == 'AVAILABLE':
            break
        time.sleep(1)
    else:
        raise RuntimeError('backup not available')
    call(db.delete_item, TableName=live, Key={'photoId': {'S': 'cover'}})
    call(db.put_item, TableName=live, Item=late)
    call(db.restore_table_from_backup, TargetTableName=restored, BackupArn=backup)
    done.callback(call, db.delete_table, TableName=restored)
    active(restored)
    check(load(restored, 'cover') == approved and load(restored, 'later') is None, 'restored contents differ')
    check(load(live, 'cover') is None and load(live, 'later') == late, 'restore changed live data')
    print('RESULT: restored: cover=approved; later=absent')
    print('RESULT: live: cover=absent; later=new')
    print('PASS: restored table matches snapshot; live table retains subsequent changes')
for table in (live, restored):
    missing(db.describe_table, {'ResourceNotFoundException'}, TableName=table)
missing(db.describe_backup, {'BackupNotFoundException', 'ResourceNotFoundException'}, BackupArn=backup)
print('CLEAN: backup and both tables absent')
