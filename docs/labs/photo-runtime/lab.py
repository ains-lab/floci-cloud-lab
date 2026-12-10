"""Run both lessons, in order, inside a disposable Floci 2.6.0 process-executor VM."""
import io
import json
import os

import uuid
import zipfile
from contextlib import ExitStack
from datetime import datetime, timezone, timedelta
from pathlib import Path
from urllib.request import urlopen

import boto3
from botocore.config import Config
from botocore.exceptions import ClientError
from PIL import Image

ENDPOINT = 'http://127.0.0.1:4566'
KST = timezone(timedelta(hours=9), 'KST')


def call(method, **kw):
    # Describe binary inputs and hide opaque receipt handles, not the measured results.
    args = ', '.join(f'{k}={v!r}' if k not in ('ReceiptHandle', 'Body', 'Payload', 'Code')
                     else f'{k}=<{k}>' for k, v in kw.items())
    print(datetime.now(KST).strftime('[%F %T %Z]'), f'{method.__name__}({args})', flush=True)
    return method(**kw)


def check(condition, message):
    if not condition:
        raise RuntimeError(message)


def run():
    check(not os.getenv('PYTHONOPTIMIZE'), 'run without optimization')
    os.environ.update(AWS_EC2_METADATA_DISABLED='true', NO_PROXY='127.0.0.1,localhost', no_proxy='127.0.0.1,localhost')
    health = json.load(urlopen(ENDPOINT + '/_floci/health', timeout=5))
    check((health['status'], health['version']) == ('UP', '2.6.0'), 'wrong Floci endpoint')
    session = boto3.Session(aws_access_key_id='test', aws_secret_access_key='test', region_name='us-east-1')
    s3, sqs, iam, lam = (session.client(s, endpoint_url=ENDPOINT, config=Config(retries={'max_attempts': 0}, read_timeout=90))
                         for s in ('s3', 'sqs', 'iam', 'lambda'))
    name = 'floci-photo-' + uuid.uuid4().hex[:12]
    dlname = name + '-dlq'
    ref = 'arn:aws:s3:::' + name
    print('LAB_ID', name, flush=True)
    check(not any(b['Name'] == name for b in s3.list_buckets()['Buckets']), 'bucket collision')
    check(not sqs.list_queues(QueueNamePrefix=name).get('QueueUrls'), 'queue collision')
    original = Image.new('RGB', (128, 80))
    original.putdata([((x * 2) % 256, (y * 3) % 256, (x + y) % 256) for y in range(80) for x in range(128)])
    png = io.BytesIO(); original.save(png, format='PNG')
    expected = original.resize((32, 20), Image.Resampling.NEAREST)
    with ExitStack() as clean:
        call(s3.create_bucket, Bucket=name); clean.callback(call, s3.delete_bucket, Bucket=name)
        def queue(qname, **attrs):
            url = call(sqs.create_queue, QueueName=qname, Attributes=attrs)['QueueUrl']
            clean.callback(call, sqs.delete_queue, QueueUrl=url)
            arn = call(sqs.get_queue_attributes, QueueUrl=url, AttributeNames=['QueueArn'])['Attributes']['QueueArn']
            return url, arn
        dead, deadarn = queue(dlname)
        src, arn = queue(name, VisibilityTimeout='2', RedrivePolicy=json.dumps({'deadLetterTargetArn': deadarn, 'maxReceiveCount': '1'}))
        call(s3.put_bucket_notification_configuration, Bucket=name, NotificationConfiguration={'QueueConfigurations':[{
            'QueueArn':arn, 'Events':['s3:ObjectCreated:Put'], 'Filter':{'Key':{'FilterRules':[{'Name':'prefix','Value':'photos/'}]}}}]})
        trust = {'Version':'2012-10-17','Statement':[{'Effect':'Allow','Principal':{'Service':'lambda.amazonaws.com'},'Action':'sts:AssumeRole'}]}
        role = call(iam.create_role, RoleName=name, AssumeRolePolicyDocument=json.dumps(trust))['Role']['Arn']
        clean.callback(call, iam.delete_role, RoleName=name)
        def policy(deny=False):
            stmts = [{'Effect':'Allow','Action':'s3:GetObject','Resource':ref+'/photos/*'},
                     {'Effect':'Allow','Action':'s3:PutObject','Resource':ref+'/thumbs/*'}]
            if deny:
                stmts.append({'Effect':'Deny','Action':'s3:GetObject','Resource':ref+'/photos/retry.png'})
            call(iam.put_role_policy, RoleName=name, PolicyName='photos', PolicyDocument=json.dumps({'Version':'2012-10-17','Statement':stmts}))
        policy(); clean.callback(call, iam.delete_role_policy, RoleName=name, PolicyName='photos')
        code = io.BytesIO()
        with zipfile.ZipFile(code, 'w') as bundle:
            bundle.write(Path(__file__).with_name('bootstrap'), 'bootstrap')
        call(lam.create_function, FunctionName=name, Runtime='provided.al2023', Role=role, Handler='bootstrap', Timeout=45, Code={'ZipFile':code.getvalue()})
        clean.callback(call, lam.delete_function, FunctionName=name)
        lam.get_waiter('function_active_v2').wait(FunctionName=name, WaiterConfig={'Delay':1,'MaxAttempts':30})
        def update(label):
            key = 'photos/' + label + '.png'
            call(s3.put_object, Bucket=name, Key=key, Body=png.getvalue(), ContentType='image/png')
            for k in [key, 'thumbs/'+label+'.png']:
                clean.callback(call, s3.delete_object, Bucket=name, Key=k)
            return key
        def receive(url, key):
            for _ in range(12):
                for msg in call(sqs.receive_message, QueueUrl=url, MaxNumberOfMessages=1, WaitTimeSeconds=1, VisibilityTimeout=30).get('Messages', []):
                    body = json.loads(msg['Body'])
                    if body.get('Event') == 's3:TestEvent':
                        call(sqs.delete_message, QueueUrl=url, ReceiptHandle=msg['ReceiptHandle']); continue
                    rec, = body['Records']
                    check((rec['eventName'],rec['s3']['bucket']['name'],rec['s3']['object']['key'])==('ObjectCreated:Put', name, key),'unrelated notification')
                    print('QUEUE EVENT', key, 'queue='+url.rsplit('/',1)[-1], flush=True)
                    return msg, body
            raise RuntimeError('no matching notification: '+key)
        def invoke(event):
            result = call(lam.invoke, FunctionName=name, Payload=json.dumps(event).encode())
            body = json.load(result['Payload'])
            print('LAMBDA', result['StatusCode'], result.get('FunctionError','OK'), body.get('errorType') or body.get('thumbnail'), flush=True)
            return result.get('FunctionError'), body
        def verify(key):
            path = key.replace('photos/','thumbs/',1)
            obj = call(s3.get_object, Bucket=name, Key=path)
            with Image.open(io.BytesIO(obj['Body'].read())) as got:
                check(got.format == 'PNG' and got.size == expected.size and got.convert('RGB').tobytes()==expected.tobytes(), 'thumbnail pixels differ')
                print('PNG', key, '128x80 ->', path, '32x20; pixels match', flush=True)
        print('=== LAB 2 ===', flush=True)
        key = update('first'); msg, event = receive(src, key)
        err, body = invoke(event); check(not err and body['source']==key, 'function failed')
        verify(key); call(sqs.delete_message, QueueUrl=src, ReceiptHandle=msg['ReceiptHandle'])
        print('=== LAB 3 ===', flush=True)
        policy(deny=True); key = update('retry'); msg, event = receive(src, key)
        err, body = invoke(event)
        check(err and body.get('errorType')=='AccessDenied' and 'GetObject' in body.get('errorMessage',''), 'expected real S3 GetObject AccessDenied')
        original_copy = call(s3.get_object, Bucket=name, Key=key)['Body'].read()
        check(original_copy == png.getvalue(), 'administrator must still be able to read the same object')
        print('SAME KEY: function denied; lab administrator read original bytes', flush=True)
        try:
            call(s3.head_object, Bucket=name, Key='thumbs/retry.png')
        except ClientError as exc:
            check(exc.response['ResponseMetadata']['HTTPStatusCode']==404, 'expected missing thumbnail'); print('OUTPUT BEFORE REDRIVE: 404', flush=True)
        else:
            raise RuntimeError('denied invocation produced an object')
        call(sqs.change_message_visibility, QueueUrl=src, ReceiptHandle=msg['ReceiptHandle'], VisibilityTimeout=0)
        # Polling the source advances the redrive threshold; only SQS transfers the failed message.
        for _ in range(8):
            attempt = call(sqs.receive_message, QueueUrl=src, VisibilityTimeout=0, WaitTimeSeconds=1)
            if not attempt.get('Messages'): break
        dlmsg, dlev = receive(dead, key); check(dlev == event, 'DLQ body changed')
        call(sqs.change_message_visibility, QueueUrl=dead, ReceiptHandle=dlmsg['ReceiptHandle'], VisibilityTimeout=0)
        policy(); call(sqs.start_message_move_task, SourceArn=deadarn, DestinationArn=arn)
        msg, replay = receive(src, key); check(replay==event, 'replayed body differs')
        err, body = invoke(replay); check(not err and body['source']==key, 'retry failed')
        verify(key); call(sqs.delete_message, QueueUrl=src, ReceiptHandle=msg['ReceiptHandle'])
        for url in (src, dead):
            attrs=call(sqs.get_queue_attributes, QueueUrl=url, AttributeNames=['ApproximateNumberOfMessages','ApproximateNumberOfMessagesNotVisible'])['Attributes']
            check(attrs.get('ApproximateNumberOfMessages') == attrs.get('ApproximateNumberOfMessagesNotVisible') == '0', 'queue counts missing or not zero')
        print('REDRIVE: same S3 event; source and DLQ empty', flush=True)
    check(not any(b['Name']==name for b in s3.list_buckets()['Buckets']) and not sqs.list_queues(QueueNamePrefix=name).get('QueueUrls'), 'storage remains')
    for fn, args, missing in [(iam.get_role, {'RoleName':name}, 'NoSuchEntity'),(lam.get_function, {'FunctionName':name}, 'ResourceNotFoundException')]:
        try: call(fn, **args)
        except ClientError as exc: check(exc.response['Error']['Code']==missing, 'unexpected cleanup error')
        else: raise RuntimeError('resource remains: '+name)
    print('CLEAN: bucket, both queues, function and role absent', flush=True)


if __name__ == '__main__':
    run()
