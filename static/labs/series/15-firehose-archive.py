"""Distinguish Firehose accepting records from S3 storing their bytes."""
import gzip
import json
import time
from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing

name = begin()
s3, firehose, iam = client('s3'), client('firehose'), client('iam')
prefix = 'audit/'
rows = [{'photoId': name, 'step': step} for step in ('uploaded', 'reviewed', 'published')]
lines = [(json.dumps(row) + '\n').encode() for row in rows]

def keys(prefix=''):
    result = call(s3.list_objects_v2, Bucket=name, Prefix=prefix)
    check(not result.get('IsTruncated'), 'unexpected number of objects in lab bucket')
    return [obj['Key'] for obj in result.get('Contents', [])]

def empty_bucket():
    for key in keys():
        call(s3.delete_object, Bucket=name, Key=key)

with ExitStack() as done:
    call(s3.create_bucket, Bucket=name)
    done.callback(call, s3.delete_bucket, Bucket=name)
    done.callback(empty_bucket)
    trust = {'Version': '2012-10-17', 'Statement': [{'Effect': 'Allow', 'Principal': {'Service': 'firehose.amazonaws.com'}, 'Action': 'sts:AssumeRole'}]}
    role = call(iam.create_role, RoleName=name, AssumeRolePolicyDocument=json.dumps(trust))['Role']['Arn']
    done.callback(call, iam.delete_role, RoleName=name)
    policy = {'Version': '2012-10-17', 'Statement': [{'Effect': 'Allow', 'Action': 's3:PutObject', 'Resource': f'arn:aws:s3:::{name}/{prefix}*'}]}
    call(iam.put_role_policy, RoleName=name, PolicyName='write-audit', PolicyDocument=json.dumps(policy))
    done.callback(call, iam.delete_role_policy, RoleName=name, PolicyName='write-audit')
    call(firehose.create_delivery_stream, DeliveryStreamName=name, DeliveryStreamType='DirectPut',
         ExtendedS3DestinationConfiguration={'RoleARN': role, 'BucketARN': 'arn:aws:s3:::' + name,
             'Prefix': prefix, 'BufferingHints': {'IntervalInSeconds': 5, 'SizeInMBs': 1}, 'CompressionFormat': 'GZIP'})
    done.callback(call, firehose.delete_delivery_stream, DeliveryStreamName=name)
    check(not keys(prefix), 'fresh bucket is not empty')
    response = call(firehose.put_record_batch, DeliveryStreamName=name, Records=[{'Data': line} for line in lines])
    ids = [item.get('RecordId') for item in response['RequestResponses']]
    check(response['FailedPutCount'] == 0 and len(ids) == 3 and all(ids) and len(set(ids)) == 3, 'batch not accepted')
    print('RESULT: accepted=3; FailedPutCount=0')
    deadline = time.monotonic() + 25
    objects = keys(prefix)
    print('RESULT: objects at first check after acceptance =', len(objects))
    while not objects and time.monotonic() < deadline:
        time.sleep(1)
        objects = keys(prefix)
    check(len(objects) == 1, 'expected one archive in this run')
    obj = call(s3.get_object, Bucket=name, Key=objects[0])
    body = obj['Body'].read()
    decoded = gzip.decompress(body)
    check(decoded == b''.join(lines), 'archive bytes or record order differ')
    print('RESULT: gzip objects=1; decoded rows=3; steps=uploaded,reviewed,published')
    print('PASS: downloaded archive matches all three original JSON lines byte for byte')
missing(firehose.describe_delivery_stream, {'ResourceNotFoundException'}, DeliveryStreamName=name)
missing(s3.head_bucket, {'404', 'NoSuchBucket', 'NotFound'}, Bucket=name)
missing(iam.get_role, {'NoSuchEntity'}, RoleName=name)
print('CLEAN: delivery stream, archive bucket and role absent')
