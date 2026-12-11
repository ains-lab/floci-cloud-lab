"""Run only inside the disposable, offline Floci 2.6.0 process-executor VM."""
import io
import json
import time
import zipfile
from contextlib import ExitStack
from pathlib import Path
from floci_lab import begin, call, check, client, clock, missing


def wait(label, probe, seconds=100):
    end=time.monotonic()+seconds
    while time.monotonic()<end:
        value=probe()
        if value: return value
        time.sleep(.25)
    raise TimeoutError(label)


def run():
    name=begin(); s3,sqs,iam,lam=map(client,('s3','sqs','iam','lambda')); ref='arn:aws:s3:::'+name
    def keys(prefix): return [r['Key'] for r in s3.list_objects_v2(Bucket=name,Prefix=prefix).get('Contents',[])]
    def counts(url):
        fields=['ApproximateNumberOfMessages','ApproximateNumberOfMessagesNotVisible']; values=sqs.get_queue_attributes(QueueUrl=url,AttributeNames=fields)['Attributes']; return tuple(int(values[k]) for k in fields)
    def get(key): return json.load(s3.get_object(Bucket=name,Key=key)['Body'])
    def empty():
        for key in keys(''): s3.delete_object(Bucket=name,Key=key)
    with ExitStack() as clean:
        call(s3.create_bucket,Bucket=name); clean.callback(call,s3.delete_bucket,Bucket=name); clean.callback(empty)
        def queue(label,attrs):
            url=call(sqs.create_queue,QueueName=label,Attributes=attrs)['QueueUrl']; clean.callback(call,sqs.delete_queue,QueueUrl=url)
            return url,sqs.get_queue_attributes(QueueUrl=url,AttributeNames=['QueueArn'])['Attributes']['QueueArn']
        dlq,deadarn=queue(name+'-dlq',{}); src,arn=queue(name,{'VisibilityTimeout':'40','RedrivePolicy':json.dumps({'deadLetterTargetArn':deadarn,'maxReceiveCount':'2'})})
        trust={'Version':'2012-10-17','Statement':[{'Effect':'Allow','Principal':{'Service':'lambda.amazonaws.com'},'Action':'sts:AssumeRole'}]}; role=call(iam.create_role,RoleName=name,AssumeRolePolicyDocument=json.dumps(trust))['Role']['Arn']; clean.callback(call,iam.delete_role,RoleName=name)
        statements=[{'Effect':'Allow','Action':'s3:GetObject','Resource':[ref+'/'+p for p in ('inbox/*','control/released','receipts/*')]},{'Effect':'Allow','Action':'s3:PutObject','Resource':[ref+'/receipts/*',ref+'/audit/*']},{'Effect':'Allow','Action':['sqs:ReceiveMessage','sqs:DeleteMessage','sqs:GetQueueAttributes'],'Resource':arn}]
        call(iam.put_role_policy,RoleName=name,PolicyName='worker',PolicyDocument=json.dumps({'Version':'2012-10-17','Statement':statements})); clean.callback(call,iam.delete_role_policy,RoleName=name,PolicyName='worker')
        call(sqs.set_queue_attributes,QueueUrl=src,Attributes={'Policy':json.dumps({'Version':'2012-10-17','Statement':[{'Effect':'Allow','Principal':{'Service':'s3.amazonaws.com'},'Action':'sqs:SendMessage','Resource':arn,'Condition':{'ArnEquals':{'aws:SourceArn':ref},'StringEquals':{'aws:SourceAccount':arn.split(':')[4]}}}]})})
        call(s3.put_bucket_notification_configuration,Bucket=name,NotificationConfiguration={'QueueConfigurations':[{'QueueArn':arn,'Events':['s3:ObjectCreated:Put'],'Filter':{'Key':{'FilterRules':[{'Name':'prefix','Value':'inbox/'}]}}}]})
        code=io.BytesIO(); member=zipfile.ZipInfo('bootstrap'); member.external_attr=0o100755<<16
        with zipfile.ZipFile(code,'w') as z: z.writestr(member,Path(__file__).with_name('75-worker.py').read_bytes())
        print(clock(),'create_function provided.al2023 (code omitted)'); lam.create_function(FunctionName=name,Runtime='provided.al2023',Handler='bootstrap',Role=role,Code={'ZipFile':code.getvalue()},Timeout=40,Environment={'Variables':{'ORDER_BUCKET':name}}); clean.callback(call,lam.delete_function,FunctionName=name)
        lam.get_waiter('function_active_v2').wait(FunctionName=name,WaiterConfig={'Delay':1,'MaxAttempts':30})
        batch=[('one','O-1'),('one-copy','O-1'),('two','O-2'),('hold','O-3')]; print(clock(),'put four JSON objects into inbox/ before enabling SQS mapping')
        for f,oid in batch: s3.put_object(Bucket=name,Key='inbox/'+f+'.json',Body=json.dumps({'id':oid,'qty':2}).encode())
        wait('backlog',lambda:counts(src)[0]>=4); backlog=counts(src); check(keys('receipts/')==[],'premature receipt'); print('RESULT: before mapping visible/in-flight =',backlog,'; receipts = 0')
        start=time.monotonic(); uid=call(lam.create_event_source_mapping,EventSourceArn=arn,FunctionName=name,BatchSize=1,Enabled=True)['UUID']; clean.callback(call,lam.delete_event_source_mapping,UUID=uid)
        wait('automatic receipts and duplicate audit',lambda:len(keys('audit/'))==3); normal=time.monotonic()-start
        wait('queue redrive to DLQ',lambda:counts(dlq)[0]==1 and counts(src)==(0,0)); drained=time.monotonic()-start
        checks=[get('audit/'+f+'.json') for f,_ in batch[:3]]; check(all(row['id']==oid and row['source']=='inbox/'+f+'.json' and row['message'] for row,(f,oid) in zip(checks,batch)),'trace mismatch'); check(sorted(r['status'] for r in checks[:2])==['created','duplicate'],'dedup failed')
        check(keys('receipts/')==['receipts/O-1.json','receipts/O-2.json'],'unreleased order committed'); print('RESULT: SQS mapping -> Lambda -> S3:',[(r['source'],r['id'],r['status']) for r in checks]); print(f'RESULT: three normal notifications processed in {normal:.2f}s; source drained incl. DLQ transfer in {drained:.2f}s; O-3 receipt absent')
        msg,=sqs.receive_message(QueueUrl=dlq,WaitTimeSeconds=2,VisibilityTimeout=8)['Messages']; payload=json.loads(msg['Body']); check(payload['Records'][0]['s3']['object']['key']=='inbox/hold.json','wrong dead letter'); sqs.change_message_visibility(QueueUrl=dlq,ReceiptHandle=msg['ReceiptHandle'],VisibilityTimeout=0)
        print(clock(),'release held order, replay DLQ to original source (not a new upload)'); s3.put_object(Bucket=name,Key='control/released',Body=b'ok'); call(sqs.start_message_move_task,SourceArn=deadarn,DestinationArn=arn)
        wait('replay complete',lambda:len(keys('audit/'))==4 and counts(src)==counts(dlq)==(0,0)); receipts=[get(k) for k in keys('receipts/')]; check(receipts==[{'id':'O-'+str(i),'qty':2} for i in range(1,4)],'final reconciliation'); check(get('audit/hold.json')['source']=='inbox/hold.json','replay key mismatch')
        print('RESULT: O-3 redriven; final order IDs O-1,O-2,O-3; qty sum =',sum(r['qty'] for r in receipts),'; source/DLQ visible/in-flight = 0/0'); print('PASS: four source objects, four audit objects, three unique receipts; no driver Invoke or source ReceiveMessage')
    missing(s3.head_bucket,{'404','NoSuchBucket'},Bucket=name); missing(lam.get_event_source_mapping,{'ResourceNotFoundException'},UUID=uid); missing(lam.get_function,{'ResourceNotFoundException'},FunctionName=name); missing(iam.get_role,{'NoSuchEntity'},RoleName=name); check(not sqs.list_queues(QueueNamePrefix=name).get('QueueUrls'),'queues remain'); print('CLEAN: bucket, queues, mapping, function and role absent')

if __name__=='__main__': run()
