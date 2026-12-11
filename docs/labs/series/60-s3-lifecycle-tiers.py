"""Separate a configured future transition from today's readable storage class."""
from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing

name = begin()
s3 = client('s3')
with ExitStack() as clean:
    call(s3.create_bucket, Bucket=name)
    clean.callback(call, s3.delete_bucket, Bucket=name)
    for key in ('archive/report', 'live/report'):
        print('observed: putting 262144 synthetic bytes at', key, flush=True)
        s3.put_object(Bucket=name, Key=key, Body=b'x'*262144, StorageClass='STANDARD')
        clean.callback(call, s3.delete_object, Bucket=name, Key=key)
    missing(s3.get_bucket_lifecycle_configuration, {'NoSuchLifecycleConfiguration'}, Bucket=name)
    rule = {'ID':'tier-archive-only','Status':'Enabled','Filter':{'Prefix':'archive/'},
            'Transitions':[{'Days':30,'StorageClass':'STANDARD_IA'}, {'Days':365,'StorageClass':'GLACIER'}]}
    call(s3.put_bucket_lifecycle_configuration, Bucket=name, LifecycleConfiguration={'Rules':[rule]})
    saved, = call(s3.get_bucket_lifecycle_configuration, Bucket=name)['Rules']
    check(all(saved[k] == rule[k] for k in ('ID','Status','Filter','Transitions')), 'stored schedule or scope differs')
    keys = [row['Key'] for row in call(s3.list_objects_v2, Bucket=name, Prefix=saved['Filter']['Prefix'])['Contents']]
    check(keys == ['archive/report'], 'prefix selection changed')
    classes = [call(s3.head_object, Bucket=name, Key=k).get('StorageClass','STANDARD') for k in ('archive/report','live/report')]
    check(classes == ['STANDARD','STANDARD'], 'setting a rule should not move new objects now')
    print('RESULT: prefix selects',keys,'; stored transitions',saved['Transitions'],'; current classes',classes)
    print('PASS: rule saved for archive/ only; neither new object transitioned at configuration time')
missing(s3.head_bucket, {'404','NoSuchBucket'}, Bucket=name)
print('CLEAN: objects removed and bucket absent')
