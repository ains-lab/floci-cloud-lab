"""Issuer signs locally; uploader sends bytes without a second SDK client."""
import hashlib
from contextlib import ExitStack
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
import boto3
from botocore.config import Config
from floci_lab import ENDPOINT, begin, call, check, client, clock, missing

name = begin()
s3 = client('s3')
signer = boto3.client('s3', endpoint_url=ENDPOINT, region_name='us-east-1',
                      aws_access_key_id='test', aws_secret_access_key='test',
                      config=Config(signature_version='s3v4', s3={'addressing_style': 'path'}, proxies={}))
key = 'incoming/' + name + '.svg'
media = 'image/svg+xml'
payload = b'<svg xmlns="http://www.w3.org/2000/svg" width="2" height="2"><rect width="2" height="2"/></svg>'
with ExitStack() as done:
    call(s3.create_bucket, Bucket=name)
    done.callback(call, s3.delete_bucket, Bucket=name)
    done.callback(call, s3.delete_object, Bucket=name, Key=key)
    print(clock(), 'generate_presigned_url PutObject; ExpiresIn=60; URL omitted')
    url = signer.generate_presigned_url('put_object', Params={'Bucket': name, 'Key': key, 'ContentType': media},
                                        ExpiresIn=60, HttpMethod='PUT')
    check(urlsplit(url).netloc == urlsplit(ENDPOINT).netloc, 'not a local upload')
    missing(s3.head_object, {'404', 'NoSuchKey', 'NotFound'}, Bucket=name, Key=key)
    print('RESULT: URL issued; target object still absent')
    print(clock(), 'HTTP PUT to local S3; signed query omitted')
    with urlopen(Request(url, method='PUT', data=payload, headers={'Content-Type': media}), timeout=5) as response:
        status = response.status
    check(status == 200, 'upload not accepted')
    result = call(s3.get_object, Bucket=name, Key=key)
    actual = result['Body'].read()
    check(actual == payload and result['ContentType'] == media, 'download differs')
    print('RESULT: HTTP', status, 'bytes=', len(actual), 'sha256=', hashlib.sha256(actual).hexdigest())
    print('PASS: plain HTTP uploader stored the exact bytes at the issued key')
missing(s3.head_bucket, {'404', 'NoSuchBucket', 'NotFound'}, Bucket=name)
print('CLEAN: uploaded object removed and bucket absent')
