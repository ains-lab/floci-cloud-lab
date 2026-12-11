"""소비자 A가 놓친 사진을 소비자 B가 새 수신 핸들로 마무리한다."""
from contextlib import ExitStack
from floci_lab import begin, call, check, client

name = begin()
a, b = client('sqs'), client('sqs')
with ExitStack() as done:
    url = call(a.create_queue, QueueName=name)['QueueUrl']
    done.callback(call, a.delete_queue, QueueUrl=url)
    photo, control = name + '/resize', name + '/index'
    mid = call(a.send_message, QueueUrl=url, MessageBody=photo)['MessageId']
    args = dict(QueueUrl=url, MessageSystemAttributeNames=['ApproximateReceiveCount'])
    first, = call(a.receive_message, **args, VisibilityTimeout=30, WaitTimeSeconds=2).get('Messages', [])
    check((first['MessageId'], first['Body'], first['Attributes']['ApproximateReceiveCount']) ==
          (mid, photo, '1'), 'A의 첫 수신 불일치')
    call(a.send_message, QueueUrl=url, MessageBody=control)
    other, = call(b.receive_message, **args, WaitTimeSeconds=2).get('Messages', [])
    check(other['Body'] == control, 'B가 임대 중인 사진을 받았습니다')
    call(b.delete_message, QueueUrl=url, ReceiptHandle=other['ReceiptHandle'])
    check(not call(b.receive_message, **args, WaitTimeSeconds=1).get('Messages'), '임대 중 재전달')

    call(a.change_message_visibility, QueueUrl=url, ReceiptHandle=first['ReceiptHandle'], VisibilityTimeout=1)
    for _ in range(5):
        batch = call(b.receive_message, **args, WaitTimeSeconds=1).get('Messages', [])
        if batch:
            break
    check(len(batch) == 1, '임대가 끝난 뒤 사진이 다시 보이지 않습니다')
    recovered = batch[0]
    count = int(recovered['Attributes']['ApproximateReceiveCount'])
    check((recovered['MessageId'], recovered['Body'], count) == (mid, photo, 2), '재전달 내용 불일치')
    check(recovered['ReceiptHandle'] != first['ReceiptHandle'], '수신 핸들이 갱신되지 않았습니다')
    call(b.delete_message, QueueUrl=url, ReceiptHandle=recovered['ReceiptHandle'])
    attrs = ['ApproximateNumberOfMessages', 'ApproximateNumberOfMessagesNotVisible']
    remaining = call(b.get_queue_attributes, QueueUrl=url, AttributeNames=attrs)['Attributes']
    check(all(remaining[key] == '0' for key in attrs), '삭제 뒤 대기 또는 처리 중인 메시지가 있습니다')
    print(f'RESULT: 임대 중 B={control}; 만료 후 B={recovered["Body"]}; 수신 횟수={count}')
check(not call(a.list_queues, QueueNamePrefix=name).get('QueueUrls'), '큐가 남았습니다')
print('PASS: B가 다른 작업을 처리한 뒤 원래 사진을 새 핸들로 삭제했습니다')
print('CLEAN: 작업 큐 없음')
