"""한 이벤트를 원본 타깃과 작업용 스키마 타깃으로 보낸다."""
import json
from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing

name = begin()
ev, sqs = client('events'), client('sqs')
with ExitStack() as done:
    queues, targets = {}, []
    for label in ('audit', 'resize'):
        url = call(sqs.create_queue, QueueName=name + '-' + label)['QueueUrl']
        done.callback(call, sqs.delete_queue, QueueUrl=url)
        queues[label] = url
        arn = call(sqs.get_queue_attributes, QueueUrl=url, AttributeNames=['QueueArn'])['Attributes']['QueueArn']
        target = {'Id': label, 'Arn': arn}
        if label == 'resize':
            target['InputTransformer'] = {
                'InputPathsMap': {'id': '$.detail.photoId', 'width': '$.detail.previewWidth'},
                'InputTemplate': '{"schema":"resize.v1","asset":<id>,"width":<width>}'}
        targets.append(target)
    call(ev.create_event_bus, Name=name)
    done.callback(call, ev.delete_event_bus, Name=name)
    rule = dict(EventBusName=name, Name=name)
    rule_arn = call(ev.put_rule, **rule, EventPattern=json.dumps({'source': ['photo.lab'], 'detail-type': ['PhotoReady']}))['RuleArn']
    done.callback(call, ev.delete_rule, **rule)
    for target in targets:
        policy = {'Version':'2012-10-17','Statement':[{'Effect':'Allow','Principal':{'Service':'events.amazonaws.com'},
                  'Action':'sqs:SendMessage','Resource':target['Arn'],'Condition':{'ArnEquals':{'aws:SourceArn':rule_arn}}}]}
        call(sqs.set_queue_attributes, QueueUrl=queues[target['Id']], Attributes={'Policy':json.dumps(policy)})
    binding = dict(EventBusName=name, Rule=name)
    def remove_targets():
        result = call(ev.remove_targets, **binding, Ids=list(queues))
        check(result['FailedEntryCount'] == 0, '타깃 해제 실패')
        check(not call(ev.list_targets_by_rule, **binding).get('Targets'), '타깃이 남았습니다')
    done.callback(remove_targets)
    check(call(ev.put_targets, **binding, Targets=targets)['FailedEntryCount'] == 0, '타깃 등록 실패')

    detail = {'photoId': name, 'previewWidth': 320, 'album': 'demo'}
    posted = call(ev.put_events, Entries=[{'EventBusName': name, 'Source': 'photo.lab',
                  'DetailType': 'PhotoReady', 'Detail': json.dumps(detail)}])
    check(posted['FailedEntryCount'] == 0, '이벤트 접수 실패')
    bodies = {}
    for label, url in queues.items():
        batch = call(sqs.receive_message, QueueUrl=url, WaitTimeSeconds=2).get('Messages', [])
        check(len(batch) == 1, label + ': 미도착')
        msg = batch[0]
        bodies[label] = json.loads(msg['Body'])
        call(sqs.delete_message, QueueUrl=url, ReceiptHandle=msg['ReceiptHandle'])
        check(not call(sqs.receive_message, QueueUrl=url, WaitTimeSeconds=1).get('Messages'), label + ': 초과 전달')
    raw = bodies['audit']
    check((raw['id'], raw['source'], raw['detail-type'], raw['detail']) ==
          (posted['Entries'][0]['EventId'], 'photo.lab', 'PhotoReady', detail), '원본 이벤트 불일치')
    check(bodies['resize'] == {'schema': 'resize.v1', 'asset': raw['detail']['photoId'],
                                'width': raw['detail']['previewWidth']}, '작업 스키마 불일치')
    print(f'RESULT: audit.detail={raw["detail"]}; resize={bodies["resize"]}')
missing(ev.describe_event_bus, {'ResourceNotFoundException'}, Name=name)
check(not call(sqs.list_queues, QueueNamePrefix=name).get('QueueUrls'), '큐가 남았습니다')
print('PASS: 같은 사진의 원본과 세 필드짜리 작업 메시지를 서로 다른 큐에서 확인했습니다')
print('CLEAN: 타깃 해제, 전용 버스와 두 큐 없음')
