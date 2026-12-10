from contextlib import ExitStack
import json
from floci_lab import begin, call, check, client, missing
name=begin(); ev=client('events'); sq=client('sqs')
with ExitStack() as done:
    url=call(sq.create_queue,QueueName=name)['QueueUrl'];done.callback(call,sq.delete_queue,QueueUrl=url)
    arn=call(sq.get_queue_attributes,QueueUrl=url,AttributeNames=['QueueArn'])['Attributes']['QueueArn']
    call(ev.create_event_bus,Name=name);done.callback(call,ev.delete_event_bus,Name=name)
    rule={'Name':name,'EventBusName':name}
    call(ev.put_rule,**rule,EventPattern=json.dumps({'source':['photo.lab'],'detail-type':['PhotoReady']}));done.callback(call,ev.delete_rule,**rule)
    args={'Rule':name,'EventBusName':name};r=call(ev.put_targets,**args,Targets=[{'Id':'queue','Arn':arn}]);check(r['FailedEntryCount']==0,'target failed');done.callback(call,ev.remove_targets,**args,Ids=['queue'])
    items=[dict(EventBusName=name,Source='photo.lab',DetailType=t,Detail=json.dumps({'id':name})) for t in ['DocumentReady','PhotoReady']]
    posted=call(ev.put_events,Entries=items);check(posted['FailedEntryCount']==0 and len(posted['Entries'])==2,'not accepted');print('accepted: 2')
    messages=call(sq.receive_message,QueueUrl=url,MaxNumberOfMessages=10,WaitTimeSeconds=2).get('Messages',[])
    msg,=messages; evt=json.loads(msg['Body']);check((evt['detail-type'],evt['detail']['id'])==('PhotoReady',name),'wrong event');print('delivered:',evt['detail-type'],evt['detail']['id'])
    call(sq.delete_message,QueueUrl=url,ReceiptHandle=msg['ReceiptHandle']);check(not call(sq.receive_message,QueueUrl=url,WaitTimeSeconds=2).get('Messages'),'unexpected second event')
    print('PASS: accepted 2; observed PhotoReady only')
missing(ev.describe_event_bus,{'ResourceNotFoundException'},Name=name);check(not call(sq.list_queues,QueueNamePrefix=name).get('QueueUrls'),'queue remains');print('CLEAN: event bus and queue absent')
