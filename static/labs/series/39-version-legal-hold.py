from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing
name=begin();s=client('s3');key='photos/legal';data=b'synthetic hold evidence'
def hold(version,status):call(s.put_object_legal_hold,Bucket=name,Key=key,VersionId=version,LegalHold={'Status':status})
def tidy():
    for v in call(s.list_object_versions,Bucket=name).get('Versions',[]):
        hold(v['VersionId'],'OFF');call(s.delete_object,Bucket=name,Key=key,VersionId=v['VersionId'])
with ExitStack() as done:
    call(s.create_bucket,Bucket=name,ObjectLockEnabledForBucket=True);done.callback(call,s.delete_bucket,Bucket=name);done.callback(tidy)
    version=call(s.put_object,Bucket=name,Key=key,Body=data)['VersionId'];hold(version,'ON')
    check(call(s.get_object_legal_hold,Bucket=name,Key=key,VersionId=version)['LegalHold']['Status']=='ON','hold missing')
    missing(s.delete_object,{'AccessDenied'},Bucket=name,Key=key,VersionId=version)
    check(call(s.get_object,Bucket=name,Key=key,VersionId=version)['Body'].read()==data,'protected version changed')
    hold(version,'OFF');call(s.delete_object,Bucket=name,Key=key,VersionId=version)
    check(not call(s.list_object_versions,Bucket=name).get('Versions'),'version still present')
    print('RESULT: specific-version delete denied while ON; original readable')
    print('PASS: same version removed after explicit release of the legal hold')
missing(s.head_bucket, {'404','NoSuchBucket','NotFound'}, Bucket=name)
print('CLEAN: released version and disposable bucket absent')
