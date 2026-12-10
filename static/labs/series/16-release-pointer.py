"""Publish and roll back a photo manifest without uploading a third object."""
from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing

name = begin()
s3, ssm = client('s3'), client('ssm')
key = 'gallery/manifest.json'
param = '/lab/gallery/' + name + '/published-version'
old = b'{"cover":"spring.png"}'
new = b'{"cover":"summer.png"}'

def write_version(data, cleanup):
    result = call(s3.put_object, Bucket=name, Key=key, Body=data, ContentType='application/json')
    version = result['VersionId']
    cleanup.callback(call, s3.delete_object, Bucket=name, Key=key, VersionId=version)
    return version

def read_object(**selector):
    result = call(s3.get_object, Bucket=name, Key=key, **selector)
    return result['VersionId'], result['Body'].read()

def selected():
    pointer = call(ssm.get_parameter, Name=param)['Parameter']
    version, data = read_object(VersionId=pointer['Value'])
    check(version == pointer['Value'], 'storage returned a different version')
    return pointer['Version'], version, data

with ExitStack() as done:
    call(s3.create_bucket, Bucket=name)
    done.callback(call, s3.delete_bucket, Bucket=name)
    call(s3.put_bucket_versioning, Bucket=name, VersioningConfiguration={'Status': 'Enabled'})
    v1 = write_version(old, done)
    call(ssm.put_parameter, Name=param, Type='String', Value=v1, Overwrite=False)
    done.callback(call, ssm.delete_parameter, Name=param)
    v2 = write_version(new, done)
    check(v1 != v2, 'two writes must have distinct version IDs')
    check(selected() == (1, v1, old) and read_object() == (v2, new), 'upload published too soon')
    print('RESULT: after upload: selected=spring.png; latest=summer.png')
    call(ssm.put_parameter, Name=param, Type='String', Value=v2, Overwrite=True)
    check(selected() == (2, v2, new), 'publish did not select summer')
    print('RESULT: after publish: selected=summer.png; parameter revision=2')
    call(ssm.put_parameter, Name=param, Type='String', Value=v1, Overwrite=True)
    check(selected() == (3, v1, old) and read_object() == (v2, new), 'rollback changed latest or failed')
    listing = call(s3.list_object_versions, Bucket=name, Prefix=key)
    versions = [(v['VersionId'], v['IsLatest']) for v in listing['Versions'] if v['Key'] == key]
    check(sorted(versions) == sorted([(v1, False), (v2, True)]) and not listing.get('DeleteMarkers'), 'wrong storage history')
    print('RESULT: after rollback: selected=spring.png; latest=summer.png; object versions=2; parameter revision=3')
    print('PASS: rollback changed the selected version without rewriting or deleting the latest object')
missing(ssm.get_parameter, {'ParameterNotFound'}, Name=param)
missing(s3.head_bucket, {'404', 'NoSuchBucket', 'NotFound'}, Bucket=name)
print('CLEAN: both object versions removed; parameter and bucket absent')
