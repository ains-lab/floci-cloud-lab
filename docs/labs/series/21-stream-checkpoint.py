"""Restart a one-shard photo consumer without passing its old iterator."""
import subprocess
import sys
import time
from contextlib import ExitStack
from floci_lab import begin, call, check, client, clock, missing


def take(k, name, shard, position, limit, sequence=None):
    args = {'StreamName': name, 'ShardId': shard, 'ShardIteratorType': position}
    if sequence is not None:
        args['StartingSequenceNumber'] = sequence
    it = call(k.get_shard_iterator, **args)['ShardIterator']
    found = []
    for _ in range(12):
        # Opaque iterators belong to a reader session; do not publish them.
        print(clock(), 'get_records ShardIterator=<omitted> Limit=', limit-len(found), flush=True)
        page = k.get_records(ShardIterator=it, Limit=limit-len(found))
        found.extend(page['Records'])
        if len(found) == limit:
            return found
        it = page['NextShardIterator']
        time.sleep(1)
    raise RuntimeError('expected records did not arrive')


def resume(name, shard):
    k, db = client('kinesis'), client('dynamodb')
    key = {'shard': {'S': shard}}
    saved = call(db.get_item, TableName=name, Key=key, ConsistentRead=True)['Item']['seq']['S']
    replay = take(k, name, shard, 'AT_SEQUENCE_NUMBER', 1, saved)[0]
    check((replay['SequenceNumber'], replay['Data']) == (saved, b'B'), 'inclusive control must replay B')
    last = take(k, name, shard, 'AFTER_SEQUENCE_NUMBER', 1, saved)[0]
    check(last['Data'] == b'C' and last['SequenceNumber'] != saved, 'restart must begin at C')
    call(db.put_item, TableName=name, Item={**key, 'seq': {'S': last['SequenceNumber']}})
    print('RESULT: fresh reader: AT saved sequence = B; AFTER saved sequence = C')


def lab():
    name = begin()
    k, db = client('kinesis'), client('dynamodb')
    with ExitStack() as done:
        call(k.create_stream, StreamName=name, ShardCount=1)
        done.callback(call, k.delete_stream, StreamName=name)
        for _ in range(30):
            desc = call(k.describe_stream, StreamName=name)['StreamDescription']
            if desc['StreamStatus'] == 'ACTIVE':
                break
            time.sleep(1)
        else:
            raise RuntimeError('stream not active')
        shard = desc['Shards'][0]['ShardId']
        call(db.create_table, TableName=name, KeySchema=[{'AttributeName': 'shard', 'KeyType': 'HASH'}],
             AttributeDefinitions=[{'AttributeName': 'shard', 'AttributeType': 'S'}], BillingMode='PAY_PER_REQUEST')
        done.callback(call, db.delete_table, TableName=name)
        db.get_waiter('table_exists').wait(TableName=name, WaiterConfig={'Delay': 1, 'MaxAttempts': 30})
        seq = []
        for data in (b'A', b'B', b'C'):
            seq.append(call(k.put_record, StreamName=name, PartitionKey='gallery', Data=data)['SequenceNumber'])
        first = take(k, name, shard, 'TRIM_HORIZON', 2)
        check([(v['SequenceNumber'], v['Data']) for v in first] == list(zip(seq[:2], (b'A', b'B'))), 'wrong first records')
        key = {'shard': {'S': shard}}
        call(db.put_item, TableName=name, Item={**key, 'seq': {'S': first[-1]['SequenceNumber']}})
        print('RESULT: first reader checked A and B; checkpoint saved at B', flush=True)
        subprocess.run([sys.executable, __file__, 'resume', name, shard], check=True, timeout=45)
        final = call(db.get_item, TableName=name, Key=key, ConsistentRead=True)['Item']['seq']['S']
        check(final == seq[2], 'checkpoint did not advance to C')
        print('PASS: separate reader resumed after B and stored the producer sequence of C')
    missing(k.describe_stream, {'ResourceNotFoundException'}, StreamName=name)
    missing(db.describe_table, {'ResourceNotFoundException'}, TableName=name)
    print('CLEAN: stream and checkpoint table absent')


if __name__ == '__main__':
    if len(sys.argv) == 1:
        lab()
    elif len(sys.argv) == 4 and sys.argv[1] == 'resume':
        resume(sys.argv[2], sys.argv[3])
    else:
        raise SystemExit('usage: run without arguments')
