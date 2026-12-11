"""Verify replication prerequisites and scope; never claim replica bytes from config alone."""
from contextlib import ExitStack
import json
from floci_lab import begin, call, check, client, missing

name = begin()
s3, iam = client('s3'), client('iam')
src, dst = name+'-source',name+'-copy'
with ExitStack() as clean:
    for bucket in (src,dst):
        call(s3.create_bucket, Bucket=bucket)
        clean.callback(call, s3.delete_bucket, Bucket=bucket)
        check(not call(s3.get_bucket_versioning, Bucket=bucket).get('Status'), 'expected fresh bucket')
        call(s3.put_bucket_versioning, Bucket=bucket, VersioningConfiguration={'Status':'Enabled'})
        check(call(s3.get_bucket_versioning, Bucket=bucket)['Status'] == 'Enabled', 'versioning absent')
    role = call(iam.create_role, RoleName=name, AssumeRolePolicyDocument=json.dumps({'Version':'2012-10-17','Statement':[{'Effect':'Allow','Principal':{'Service':'s3.amazonaws.com'},'Action':'sts:AssumeRole'}]}))['Role']['Arn']
    clean.callback(call, iam.delete_role, RoleName=name)
    policy = {'Version':'2012-10-17','Statement':[
        {'Effect':'Allow','Action':['s3:GetReplicationConfiguration','s3:ListBucket'],'Resource':'arn:aws:s3:::'+src},
        {'Effect':'Allow','Action':['s3:GetObjectVersionForReplication','s3:GetObjectVersionAcl','s3:GetObjectVersionTagging'],'Resource':'arn:aws:s3:::'+src+'/reports/*'},
        {'Effect':'Allow','Action':['s3:ReplicateObject','s3:ReplicateTags'],'Resource':'arn:aws:s3:::'+dst+'/reports/*'}]}
    call(iam.put_role_policy, RoleName=name, PolicyName='replicate-reports', PolicyDocument=json.dumps(policy))
    clean.callback(call, iam.delete_role_policy, RoleName=name, PolicyName='replicate-reports')
    rule = {'ID':'reports','Priority':1,'Filter':{'Prefix':'reports/'},'Destination':{'Bucket':'arn:aws:s3:::'+dst},
            'Status':'Enabled','DeleteMarkerReplication':{'Status':'Disabled'}}
    missing(s3.get_bucket_replication, {'ReplicationConfigurationNotFoundError','NoSuchReplicationConfiguration'}, Bucket=src)
    call(s3.put_bucket_replication, Bucket=src, ReplicationConfiguration={'Role':role,'Rules':[rule]})
    clean.callback(call, s3.delete_bucket_replication, Bucket=src)
    stored = call(s3.get_bucket_replication, Bucket=src)['ReplicationConfiguration']; r, = stored['Rules']
    check(stored['Role'] == role and r['Status'] == 'Enabled' and r['Filter']['Prefix'] == 'reports/' and
          r['Destination']['Bucket'] == rule['Destination']['Bucket'] and r['DeleteMarkerReplication']['Status'] == 'Disabled', 'replication scope mismatch')
    print('RESULT: both buckets versioned; saved replication rule reports/ ->',dst,'; delete-marker replication disabled')
    print('PASS: the source configuration names the intended role, prefix and same-region destination')
for bucket in (src,dst):
    missing(s3.head_bucket, {'404','NoSuchBucket'}, Bucket=bucket)
missing(iam.get_role, {'NoSuchEntity'}, RoleName=name)
print('CLEAN: both buckets and replication role absent')
