import json
from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing
name=begin();cf,q=client('cloudformation'),client('sqs');absent={'AWS.SimpleQueueService.NonExistentQueue','QueueDoesNotExist'}
def template(extra):
    resources={k:{'Type':'AWS::SQS::Queue','Properties':{'QueueName':name+'-'+k.lower()}} for k in (['Original','Extra'] if extra else ['Original'])};return json.dumps({'Resources':resources})
def wait(kind,**args):cf.get_waiter(kind).wait(**args,WaiterConfig={'Delay':1,'MaxAttempts':45})
def finish(stack):
    call(cf.delete_stack,StackName=stack);wait('stack_delete_complete',StackName=stack)
with ExitStack() as done:
    stack=call(cf.create_stack,StackName=name,TemplateBody=template(False))['StackId'];done.callback(finish,stack);wait('stack_create_complete',StackName=stack)
    original=call(q.get_queue_url,QueueName=name+'-original')['QueueUrl']
    marker=name+'-before-update'
    sent=call(q.send_message,QueueUrl=original,MessageBody=marker)['MessageId']
    cs=call(cf.create_change_set,StackName=stack,ChangeSetName=name+'-preview',ChangeSetType='UPDATE',TemplateBody=template(True))['Id']
    wait('change_set_create_complete',ChangeSetName=cs,StackName=stack);preview=call(cf.describe_change_set,ChangeSetName=cs,StackName=stack)
    changes={(x['ResourceChange']['Action'],x['ResourceChange']['LogicalResourceId']) for x in preview['Changes']};check(changes=={('Add','Extra')},'unexpected change preview')
    missing(q.get_queue_url,absent,QueueName=name+'-extra');print('RESULT: preview reported Add Extra; extra queue not yet present')
    call(cf.execute_change_set,ChangeSetName=cs,StackName=stack);wait('stack_update_complete',StackName=stack)
    check(call(q.get_queue_url,QueueName=name+'-original')['QueueUrl']==original and call(q.get_queue_url,QueueName=name+'-extra')['QueueUrl']!=original,'queues not applied')
    received,=call(q.receive_message,QueueUrl=original,WaitTimeSeconds=2)['Messages']
    check((received['MessageId'],received['Body']) == (sent,marker),'pre-update message missing or changed')
    call(q.delete_message,QueueUrl=original,ReceiptHandle=received['ReceiptHandle'])
    print(f'RESULT: before update sent {sent}; after update received {received["MessageId"]}')
    print('PASS: same MessageId and body in the original queue after the update; extra queue now reachable')
for suffix in ('original','extra'):missing(q.get_queue_url,absent,QueueName=name+'-'+suffix)
print('CLEAN: stack deletion completed and both queues absent')
