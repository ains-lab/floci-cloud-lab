"""A Choice sends only photos needing human review to SQS."""
import json
import time
from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing

name = begin()
sfn, sqs, iam = client('stepfunctions'), client('sqs'), client('iam')
with ExitStack() as done:
    url = call(sqs.create_queue, QueueName=name)['QueueUrl']
    done.callback(call, sqs.delete_queue, QueueUrl=url)
    queue_arn = call(sqs.get_queue_attributes, QueueUrl=url, AttributeNames=['QueueArn'])['Attributes']['QueueArn']
    trust = {'Version': '2012-10-17', 'Statement': [{'Effect': 'Allow', 'Principal': {'Service': 'states.amazonaws.com'}, 'Action': 'sts:AssumeRole'}]}
    role = call(iam.create_role, RoleName=name, AssumeRolePolicyDocument=json.dumps(trust))['Role']['Arn']
    done.callback(call, iam.delete_role, RoleName=name)
    policy = {'Version': '2012-10-17', 'Statement': [{'Effect': 'Allow', 'Action': 'sqs:SendMessage', 'Resource': queue_arn}]}
    call(iam.put_role_policy, RoleName=name, PolicyName='review-queue', PolicyDocument=json.dumps(policy))
    done.callback(call, iam.delete_role_policy, RoleName=name, PolicyName='review-queue')
    states = {'StartAt': 'Decide', 'States': {
        'Decide': {'Type': 'Choice', 'Choices': [{'Variable': '$.review', 'BooleanEquals': True, 'Next': 'Enqueue'}], 'Default': 'Skip'},
        'Enqueue': {'Type': 'Task', 'Resource': 'arn:aws:states:::sqs:sendMessage',
                    'Parameters': {'QueueUrl': url, 'MessageBody.$': '$.photoId'}, 'End': True},
        'Skip': {'Type': 'Succeed'}}}
    machine = call(sfn.create_state_machine, name=name, definition=json.dumps(states), roleArn=role)['stateMachineArn']
    done.callback(call, sfn.delete_state_machine, stateMachineArn=machine)
    for flag, branch in [(False, 'Skip'), (True, 'Enqueue')]:
        photo = name + '-' + branch
        execution = call(sfn.start_execution, stateMachineArn=machine, input=json.dumps({'photoId': photo, 'review': flag}))['executionArn']
        for _ in range(40):
            status = call(sfn.describe_execution, executionArn=execution)['status']
            if status != 'RUNNING':
                break
            time.sleep(0.25)
        check(status == 'SUCCEEDED', 'execution status: ' + status)
        history = call(sfn.get_execution_history, executionArn=execution)['events']
        visited = [e['stateEnteredEventDetails']['name'] for e in history if 'stateEnteredEventDetails' in e]
        check(visited == ['Decide', branch], 'unexpected execution history: ' + str(visited))
        messages = call(sqs.receive_message, QueueUrl=url, WaitTimeSeconds=1).get('Messages', [])
        if flag:
            message, = messages
            check(message['Body'] == photo, 'wrong photo delivered')
            call(sqs.delete_message, QueueUrl=url, ReceiptHandle=message['ReceiptHandle'])
        else:
            check(not messages, 'skip branch delivered work')
        print(f'RESULT: review={flag}; states={visited}; received={len(messages)}; status={status}')
    print('PASS: both executions succeeded; only the review branch delivered its photo')
missing(sfn.describe_state_machine, {'StateMachineDoesNotExist'}, stateMachineArn=machine)
missing(iam.get_role, {'NoSuchEntity'}, RoleName=name)
check(not call(sqs.list_queues, QueueNamePrefix=name).get('QueueUrls'), 'queue remains')
print('CLEAN: state machine, role and queue absent')
