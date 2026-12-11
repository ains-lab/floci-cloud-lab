#!/usr/bin/env python3
"""Custom Lambda runtime for the isolated Floci order lab; SQS wraps an S3 notification."""
import json
import os
import re
from urllib.parse import unquote_plus
from urllib.request import Request, urlopen
import boto3
from botocore.exceptions import ClientError


def handle(event, client, bucket):
    for env in event['Records']:
        note = json.loads(env['body'])
        if note.get('Event') == 's3:TestEvent': continue
        for record in note['Records']:
            obj = record['s3']; key = unquote_plus(obj['object']['key'])
            if obj['bucket']['name'] != bucket or not re.fullmatch(r'inbox/[a-z0-9-]+\.json', key):
                raise ValueError('unexpected input location')
            order = json.load(client.get_object(Bucket=bucket, Key=key)['Body']); oid = order['id']
            if not re.fullmatch(r'O-[1-3]',oid) or type(order['qty']) is not int or order['qty'] != 2:
                raise ValueError('unexpected order')
            if oid=='O-3': client.head_object(Bucket=bucket,Key='control/released')
            receipt = json.dumps(order,sort_keys=True).encode(); target = 'receipts/'+oid+'.json'
            try:
                client.put_object(Bucket=bucket,Key=target,Body=receipt,IfNoneMatch='*'); status='created'
            except ClientError as e:
                if e.response['ResponseMetadata']['HTTPStatusCode']!=412: raise
                if client.get_object(Bucket=bucket,Key=target)['Body'].read()!=receipt: raise ValueError('conflicting order ID')
                status='duplicate'
            client.put_object(Bucket=bucket,Key=key.replace('inbox/','audit/'),Body=json.dumps({'id':oid,'status':status,'source':key,'message':env['messageId']}))
    return {}

if __name__=='__main__':
    api=os.environ['AWS_LAMBDA_RUNTIME_API']
    if not re.fullmatch(r'127\.0\.0\.1:[0-9]+',api): raise SystemExit('local runtime only')
    root='http://'+api+'/2018-06-01/runtime/invocation/'
    s3=boto3.client('s3',region_name='us-east-1',endpoint_url='http://127.0.0.1:4566'); bucket=os.environ['ORDER_BUCKET']
    while True:
        with urlopen(root+'next') as r: rid=r.headers['Lambda-Runtime-Aws-Request-Id']; event=json.load(r)
        try: output=handle(event,s3,bucket); route='response'
        except Exception as exc: output={'errorType':type(exc).__name__,'errorMessage':str(exc)}; route='error'
        with urlopen(Request(root+rid+'/'+route,data=json.dumps(output).encode(),headers={'Content-Type':'application/json'})) as r: r.read()
