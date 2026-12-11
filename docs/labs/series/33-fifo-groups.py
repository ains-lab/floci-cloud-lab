"""두 앨범에서 순서와 중복 제거의 경계를 구분한다."""
from contextlib import ExitStack
from floci_lab import begin, call, check, client

name = begin()
sqs = client('sqs')
with ExitStack() as done:
    url = call(sqs.create_queue, QueueName=name + '.fifo', Attributes={
        'FifoQueue': 'true', 'DeduplicationScope': 'messageGroup',
        'FifoThroughputLimit': 'perMessageGroupId'})['QueueUrl']
    done.callback(call, sqs.delete_queue, QueueUrl=url)
    sends = [('A', '1'), ('B', '1'), ('A', '1'), ('B', '2'), ('A', '2')]
    for album, edit in sends:
        call(sqs.send_message, QueueUrl=url, MessageGroupId=album,
             MessageDeduplicationId=edit, MessageBody=f'{album}/edit-{edit}')

    seen = {'A': [], 'B': []}
    for _ in range(4):
        messages = call(sqs.receive_message, QueueUrl=url, WaitTimeSeconds=2,
                        MessageSystemAttributeNames=['MessageGroupId']).get('Messages', [])
        check(len(messages) == 1, '예상한 편집 기록이 도착하지 않았습니다')
        msg = messages[0]
        seen[msg['Attributes']['MessageGroupId']].append(msg['Body'])
        call(sqs.delete_message, QueueUrl=url, ReceiptHandle=msg['ReceiptHandle'])
    check(seen == {'A': ['A/edit-1', 'A/edit-2'], 'B': ['B/edit-1', 'B/edit-2']},
          '앨범 안의 순서 또는 그룹별 중복 제거 결과가 다릅니다')
    check(not call(sqs.receive_message, QueueUrl=url, WaitTimeSeconds=1).get('Messages'),
          '다섯 번째 메시지가 남았습니다')
    print(f'RESULT: 전송 {len(sends)}건; 앨범별 수신 {seen}')
check(not call(sqs.list_queues, QueueNamePrefix=name).get('QueueUrls'), '큐가 남았습니다')
print('PASS: A의 재전송만 빠지고 B의 같은 번호는 남았습니다')
print('CLEAN: FIFO 큐 없음')
