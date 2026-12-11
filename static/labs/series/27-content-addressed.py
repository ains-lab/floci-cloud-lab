import hashlib
from botocore.exceptions import ClientError
from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing
name=begin(); s=client('s3'); inputs=[('cover',b'photo-a'),('copy',b'photo-a'),('changed',b'photo-b')]
with ExitStack() as done:
    call(s.create_bucket, Bucket=name)
    done.callback(call, s.delete_bucket, Bucket=name)
    stored={}; outcomes=[]
    for label,data in inputs:
        key='sha256/'+hashlib.sha256(data).hexdigest()
        try:
            call(s.put_object,Bucket=name,Key=key,Body=data,IfNoneMatch='*')
        except ClientError as exc:
            check(exc.response['Error']['Code'] in {'PreconditionFailed','412'}, 'unexpected rejection');outcomes.append('exists')
        else:
            done.callback(call,s.delete_object,Bucket=name,Key=key);stored[key]=data;outcomes.append('created')
    check(outcomes==['created','exists','created'], 'unexpected create decisions')
    keys={r['Key'] for r in call(s.list_objects_v2,Bucket=name)['Contents']}
    check(keys==set(stored) and len(keys)==2,'wrong object count')
    for key in keys:
        actual=call(s.get_object,Bucket=name,Key=key)['Body'].read()
        check(actual==stored[key] and key=='sha256/'+hashlib.sha256(actual).hexdigest(),'content mismatch')
    print('RESULT: original=created, copy=exists, changed=created; 2 keys for 3 inputs')
    print('PASS: both stored byte sequences match their content-addressed keys')
missing(s.head_bucket, {'404','NoSuchBucket','NotFound'}, Bucket=name)
print('CLEAN: bucket and both objects absent')
