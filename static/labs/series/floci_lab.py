"""Helpers for the local Floci photo lessons (no real AWS endpoint or credentials)."""
import json
import os
import uuid
from datetime import datetime, timezone, timedelta
from urllib.request import urlopen
import boto3
from botocore.config import Config
from botocore.exceptions import ClientError

ENDPOINT = 'http://127.0.0.1:4566'
KST = timezone(timedelta(hours=9), 'KST')
os.environ.update(AWS_EC2_METADATA_DISABLED='true', NO_PROXY='127.0.0.1,localhost', no_proxy='127.0.0.1,localhost')

def check(ok, complaint):
    if not ok:
        raise RuntimeError(complaint)

def clock():
    return datetime.now(KST).strftime('[%Y-%m-%d %H:%M:%S %Z]')

def begin():
    print(clock(), 'GET /_floci/health', flush=True)
    with urlopen(ENDPOINT + '/_floci/health', timeout=5) as f:
        health = json.load(f)
    check((health.get('status'), health.get('version')) == ('UP', '2.6.0'), 'wrong endpoint/version')
    name = 'photo-' + uuid.uuid4().hex[:12]
    print('Floci 2.6.0 UP; lab =', name, flush=True)
    return name

def client(service, access='test', secret='test'):
    return boto3.client(service, endpoint_url=ENDPOINT, region_name='us-east-1', aws_access_key_id=access,
                        aws_secret_access_key=secret,config=Config(retries={'max_attempts':0},read_timeout=15,proxies={}))

def call(method, **args):
    safe = {k: ('<handle>' if k in ('ReceiptHandle', 'AccessKeyId') else v) for k,v in args.items()}
    print(clock(), method.__name__, json.dumps(safe, ensure_ascii=False, default=str), flush=True)
    return method(**args)

def missing(method, codes, **kwargs):
    try:
        call(method, **kwargs)
    except ClientError as exc:
        code = exc.response['Error']['Code']
        check(code in codes, 'unexpected error: '+code)
        print('observed:', code)
        return
    raise RuntimeError('expected an error: '+method.__name__)
