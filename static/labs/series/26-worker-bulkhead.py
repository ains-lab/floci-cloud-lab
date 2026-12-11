from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing
name = begin(); q=client('sqs')
with ExitStack() as done:
    lanes={}
    for lane in ('preview','export'):
        lanes[lane]=call(q.create_queue,QueueName=name+'-'+lane)['QueueUrl']
        done.callback(call,q.delete_queue,QueueUrl=lanes[lane])
    work=['export-1','export-2','export-3','preview-1']
    for job in work:
        call(q.send_message,QueueUrl=lanes[job.split('-')[0]],MessageBody=job)
    def consume(lane):
        m,=call(q.receive_message,QueueUrl=lanes[lane],WaitTimeSeconds=2,MaxNumberOfMessages=1)['Messages']
        call(q.delete_message,QueueUrl=lanes[lane],ReceiptHandle=m['ReceiptHandle'])
        return m['Body']
    check(consume('preview')=='preview-1','preview blocked or misrouted')
    print('RESULT: preview-1 acknowledged before starting the export consumer')
    delayed=sorted(consume('export') for _ in range(3));check(delayed==work[:3],'exports lost')
    print('PASS: all three export jobs remained available on the other lane')
check(not call(q.list_queues, QueueNamePrefix=name).get('QueueUrls'), 'queue remains')
print('CLEAN: both queues absent')
