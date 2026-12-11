"""순수 분기 두 개가 성공한 뒤에만 사진 요약을 한 번 발행한다."""
import json
import time
from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing

name = begin()
sfn, iam, sns, sqs = (client(s) for s in ('stepfunctions', 'iam', 'sns', 'sqs'))
with ExitStack() as done:
    url = call(sqs.create_queue, QueueName=name)['QueueUrl']
    done.callback(call, sqs.delete_queue, QueueUrl=url)
    arn = call(sqs.get_queue_attributes, QueueUrl=url, AttributeNames=['QueueArn'])['Attributes']['QueueArn']
    topic = call(sns.create_topic, Name=name)['TopicArn']
    done.callback(call, sns.delete_topic, TopicArn=topic)
    delivery = {'Version':'2012-10-17','Statement':[{'Effect':'Allow','Principal':{'Service':'sns.amazonaws.com'},
                'Action':'sqs:SendMessage','Resource':arn,'Condition':{'ArnEquals':{'aws:SourceArn':topic}}}]}
    call(sqs.set_queue_attributes, QueueUrl=url, Attributes={'Policy':json.dumps(delivery)})
    call(sns.subscribe, TopicArn=topic, Protocol='sqs', Endpoint=arn)
    trust = {'Version': '2012-10-17', 'Statement': [{'Effect': 'Allow', 'Action': 'sts:AssumeRole',
             'Principal': {'Service': 'states.amazonaws.com'}}]}
    role = call(iam.create_role, RoleName=name, AssumeRolePolicyDocument=json.dumps(trust))['Role']['Arn']
    done.callback(call, iam.delete_role, RoleName=name)
    policy = {'Version': '2012-10-17', 'Statement': [{'Effect': 'Allow', 'Action': 'sns:Publish', 'Resource': topic}]}
    call(iam.put_role_policy, RoleName=name, PolicyName='notify', PolicyDocument=json.dumps(policy))
    done.callback(call, iam.delete_role_policy, RoleName=name, PolicyName='notify')

    index = {'StartAt': 'Index', 'States': {'Index': {'Type': 'Pass', 'End': True,
             'Parameters': {'photoId.$': '$.photoId', 'album.$': '$.album'}}}}
    preview = {'StartAt': 'Size', 'States': {
        'Size': {'Type': 'Choice', 'Choices': [{'Variable': '$.width', 'NumericGreaterThan': 0,
                                                'Next': 'Preview'}], 'Default': 'BadWidth'},
        'BadWidth': {'Type': 'Fail', 'Error': 'InvalidWidth'},
        'Preview': {'Type': 'Pass', 'Parameters': {'width.$': '$.width'}, 'End': True}}}
    definition = {'StartAt': 'Fork', 'TimeoutSeconds': 12, 'States': {
        'Fork': {'Type': 'Parallel', 'Branches': [index, preview], 'Next': 'Publish'},
        'Publish': {'Type': 'Task', 'Resource': 'arn:aws:states:::sns:publish', 'End': True,
                    'Parameters': {'TopicArn': topic, 'Message': {'parts.$': '$'}}}}}
    machine = call(sfn.create_state_machine, name=name, definition=json.dumps(definition), roleArn=role)['stateMachineArn']
    done.callback(call, sfn.delete_state_machine, stateMachineArn=machine)

    for width, expected in [(0, 'FAILED'), (320, 'SUCCEEDED')]:
        photo = {'photoId': name, 'album': 'demo', 'width': width}
        run = call(sfn.start_execution, stateMachineArn=machine, name=f'width-{width}',
                   input=json.dumps(photo))['executionArn']
        for _ in range(60):
            result = call(sfn.describe_execution, executionArn=run)
            if result['status'] != 'RUNNING':
                break
            time.sleep(0.25)
        check(result['status'] == expected, '예상과 다른 실행 상태: ' + result['status'])
        history = call(sfn.get_execution_history, executionArn=run, maxResults=100, includeExecutionData=False)
        check(not history.get('nextToken'), '실행 이력이 한 페이지를 넘었습니다')
        events = history['events']
        entered = [e.get('stateEnteredEventDetails', {}).get('name') for e in events]
        types = [e['type'] for e in events]
        batch = call(sqs.receive_message, QueueUrl=url, WaitTimeSeconds=2).get('Messages', [])
        if width == 0:
            check('BadWidth' in entered and 'ParallelStateFailed' in types and 'Publish' not in entered
                  and not batch, '실패한 분기가 발행을 막지 못했습니다')
        else:
            check(entered.count('Publish') == 1 and types.index('ParallelStateSucceeded') < entered.index('Publish'),
                  '합류 전 발행 또는 중복 발행')
            check(len(batch) == 1, '집계 알림이 도착하지 않았습니다')
            msg = batch[0]
            envelope = json.loads(msg['Body'])
            parts = json.loads(envelope['Message'])
            check(envelope['TopicArn'] == topic and envelope['MessageId'] == json.loads(result['output'])['MessageId'],
                  '실행 결과와 구독 알림이 다릅니다')
            check(parts == {'parts': [{'photoId': name, 'album': 'demo'}, {'width': width}]}, '분기 결과 불일치')
            call(sqs.delete_message, QueueUrl=url, ReceiptHandle=msg['ReceiptHandle'])
            check(not call(sqs.receive_message, QueueUrl=url, WaitTimeSeconds=1).get('Messages'), '추가 알림 도착')
            print('RESULT: 수신한 집계 =', parts)
        print(f'RESULT: 너비={width}; 실행={result["status"]}; 구독 큐 수신={len(batch)}')
missing(sfn.describe_state_machine, {'StateMachineDoesNotExist'}, stateMachineArn=machine)
missing(iam.get_role, {'NoSuchEntity'}, RoleName=name)
missing(sns.get_topic_attributes, {'NotFound', 'NotFoundException'}, TopicArn=topic)
check(not call(sqs.list_queues, QueueNamePrefix=name).get('QueueUrls'), '큐가 남았습니다')
print('PASS: 실패한 실행은 발행하지 않았고 성공한 실행만 두 결과를 함께 보냈습니다')
print('CLEAN: 상태 머신, 실행 역할, 주제와 큐 없음')
