import json,os
from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing
check(os.environ.get('FLOCI_SERVICES_IAM_ENFORCEMENT_ENABLED','').lower()=='true','use the isolated enforcement-enabled VM')
name=begin();s3=client('s3');iam=client('iam');key='photos/keep.txt';sample=b'synthetic-photo-reference'
with ExitStack() as done:
    call(s3.create_bucket,Bucket=name);done.callback(call,s3.delete_bucket,Bucket=name)
    call(s3.put_object,Bucket=name,Key=key,Body=sample);done.callback(call,s3.delete_object,Bucket=name,Key=key)
    call(iam.create_user,UserName=name);done.callback(call,iam.delete_user,UserName=name)
    policy={'Version':'2012-10-17','Statement':[{'Effect':'Allow','Action':'s3:GetObject','Resource':'arn:aws:s3:::'+name+'/'+key}]}
    call(iam.put_user_policy,UserName=name,PolicyName='read-one',PolicyDocument=json.dumps(policy));done.callback(call,iam.delete_user_policy,UserName=name,PolicyName='read-one')
    k=call(iam.create_access_key,UserName=name)['AccessKey'];done.callback(call,iam.delete_access_key,UserName=name,AccessKeyId=k['AccessKeyId']);reader=client('s3',k['AccessKeyId'],k['SecretAccessKey'])
    check(call(reader.get_object,Bucket=name,Key=key)['Body'].read()==sample,'read bytes differ');print('reader: original bytes match')
    missing(reader.delete_object,{'AccessDenied'},Bucket=name,Key=key)
    check(call(s3.get_object,Bucket=name,Key=key)['Body'].read()==sample,'object lost after denial');print('PASS: reader GET allowed, DELETE denied; administrator reread original bytes')
missing(iam.get_user,{'NoSuchEntity'},UserName=name);missing(s3.head_bucket,{'404','NoSuchBucket','NotFound'},Bucket=name);print('CLEAN: temporary key and policy removed; user and bucket absent')
