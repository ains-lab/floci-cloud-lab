from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing
name=begin();s=client('s3');key='photos/cover';data=b'original-cover'
def tidy():
    versions=call(s.list_object_versions,Bucket=name)
    for entry in versions.get('Versions',[])+versions.get('DeleteMarkers',[]):
        call(s.delete_object,Bucket=name,Key=entry['Key'],VersionId=entry['VersionId'])
with ExitStack() as done:
    call(s.create_bucket, Bucket=name)
    done.callback(call, s.delete_bucket, Bucket=name)
    done.callback(tidy)
    call(s.put_bucket_versioning,Bucket=name,VersioningConfiguration={'Status':'Enabled'})
    version=call(s.put_object,Bucket=name,Key=key,Body=data)['VersionId']
    resp=call(s.delete_object,Bucket=name,Key=key);marker=resp['VersionId'];check(resp.get('DeleteMarker') and marker!=version,'no distinct marker')
    missing(s.head_object,{'404','NoSuchKey','NotFound'},Bucket=name,Key=key)
    check(call(s.get_object,Bucket=name,Key=key,VersionId=version)['Body'].read()==data,'version lost')
    v=call(s.list_object_versions,Bucket=name);check(any(e['Key']==key and e['VersionId']==marker and e['IsLatest'] for e in v['DeleteMarkers']),'wrong marker')
    call(s.delete_object,Bucket=name,Key=key,VersionId=marker)
    restored=call(s.get_object,Bucket=name,Key=key);check(restored['VersionId']==version and restored['Body'].read()==data,'not restored')
    print('RESULT: default read absent while old version readable; removing latest marker exposed original')
    print('PASS: original VersionId and bytes restored without a second upload')
missing(s.head_bucket, {'404','NoSuchBucket','NotFound'}, Bucket=name)
print('CLEAN: version, marker and bucket absent')
