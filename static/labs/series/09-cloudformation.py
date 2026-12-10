import json
from floci_lab import begin, call, check, client, missing
name=begin();cf=client('cloudformation');sq=client('sqs')
check(not call(sq.list_queues,QueueNamePrefix=name).get('QueueUrls'),'queue already exists')
template={'AWSTemplateFormatVersion':'2010-09-09','Resources':{'PhotoQueue':{'Type':'AWS::SQS::Queue','Properties':{'QueueName':name,'VisibilityTimeout':27}}}}
stack=call(cf.create_stack,StackName=name,TemplateBody=json.dumps(template))['StackId']
try:
    cf.get_waiter('stack_create_complete').wait(StackName=stack,WaiterConfig={'Delay':1,'MaxAttempts':40})
    st=call(cf.describe_stacks,StackName=stack)['Stacks'][0]['StackStatus']; check(st=='CREATE_COMPLETE','create failed')
    url=call(sq.get_queue_url,QueueName=name)['QueueUrl'];v=call(sq.get_queue_attributes,QueueUrl=url,AttributeNames=['VisibilityTimeout'])['Attributes']['VisibilityTimeout']
    print('observed:',st,url.rsplit('/',1)[-1],v);check(v=='27','wrong queue property');print('PASS: stack-created queue exists in SQS; visibility timeout=27')
finally:
    call(cf.delete_stack,StackName=stack);cf.get_waiter('stack_delete_complete').wait(StackName=stack,WaiterConfig={'Delay':1,'MaxAttempts':40})
missing(sq.get_queue_url,{'AWS.SimpleQueueService.NonExistentQueue','QueueDoesNotExist'},QueueName=name)
check(not call(sq.list_queues,QueueNamePrefix=name).get('QueueUrls'),'queue survived deletion');print('CLEAN: stack deleted; SQS queue absent without DeleteQueue')
