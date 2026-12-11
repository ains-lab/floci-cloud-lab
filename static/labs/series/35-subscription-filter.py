"""동일한 SNS 발행을 무필터 구독과 속성 필터 구독에서 비교한다."""
import json
from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing

name = begin()
sqs, sns = client('sqs'), client('sns')
with ExitStack() as done:
    queues = {}
    for label in ('audit', 'review'):
        url = call(sqs.create_queue, QueueName=name + '-' + label)['QueueUrl']
        done.callback(call, sqs.delete_queue, QueueUrl=url)
        queues[label] = url
    topic = call(sns.create_topic, Name=name)['TopicArn']
    done.callback(call, sns.delete_topic, TopicArn=topic)  # 주제를 지우면 구독도 함께 삭제된다.
    for label, url in queues.items():
        arn = call(sqs.get_queue_attributes, QueueUrl=url, AttributeNames=['QueueArn'])['Attributes']['QueueArn']
        policy = {'Version':'2012-10-17','Statement':[{'Effect':'Allow','Principal':{'Service':'sns.amazonaws.com'},
                  'Action':'sqs:SendMessage','Resource':arn,'Condition':{'ArnEquals':{'aws:SourceArn':topic}}}]}
        call(sqs.set_queue_attributes, QueueUrl=url, Attributes={'Policy':json.dumps(policy)})
        attrs = {} if label == 'audit' else {'FilterPolicyScope': 'MessageAttributes',
                                             'FilterPolicy': json.dumps({'stage': ['ready']})}
        call(sns.subscribe, TopicArn=topic, Protocol='sqs', Endpoint=arn, Attributes=attrs)

    body = json.dumps({'photoId': name, 'stage': 'draft'})
    stages = {}
    for stage in ('draft', 'ready'):
        posted = call(sns.publish, TopicArn=topic, Message=body,
                      MessageAttributes={'stage': {'DataType': 'String', 'StringValue': stage}})
        stages[posted['MessageId']] = stage
        print(f'observed: published MessageId={posted["MessageId"]} stage={stage}')
    check(len(stages) == 2, '두 발행을 구분할 수 없습니다')
    for label, expected in [('audit', ['draft', 'ready']), ('review', ['ready'])]:
        url = queues[label]
        seen = []
        for _ in expected:
            batch = call(sqs.receive_message, QueueUrl=url, WaitTimeSeconds=2).get('Messages', [])
            check(len(batch) == 1, label + ': 메시지가 부족합니다')
            msg = batch[0]
            envelope = json.loads(msg['Body'])
            check(envelope['TopicArn'] == topic and envelope['Message'] == body, '주제 또는 본문 불일치')
            seen.append(stages[envelope['MessageId']])
            print(f'observed: {label} received SNS MessageId={envelope["MessageId"]}')
            call(sqs.delete_message, QueueUrl=url, ReceiptHandle=msg['ReceiptHandle'])
        check(sorted(seen) == expected, label + ': 수신 ID가 예상한 발행과 다릅니다')
        check(not call(sqs.receive_message, QueueUrl=url, WaitTimeSeconds=1).get('Messages'), label + ': 초과 전달')
        print(f'RESULT: {label} 큐의 MessageId와 일치한 발행={sorted(seen)}; 본문의 stage=draft')
missing(sns.get_topic_attributes, {'NotFound', 'NotFoundException'}, TopicArn=topic)
check(not call(sqs.list_queues, QueueNamePrefix=name).get('QueueUrls'), '큐가 남았습니다')
print('PASS: 같은 본문이라도 review 구독은 ready 속성이 붙은 발행만 받았습니다')
print('CLEAN: 주제와 두 큐 없음')
