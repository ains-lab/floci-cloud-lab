import json
from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing
name=begin(); q=client('sqs')
def send(url, body): call(q.send_message, QueueUrl=url, MessageBody=json.dumps(body))
def take(url):
    m,=call(q.receive_message,QueueUrl=url,WaitTimeSeconds=2)['Messages']
    return json.loads(m['Body']),m['ReceiptHandle']
def ack(url,handle):call(q.delete_message,QueueUrl=url,ReceiptHandle=handle)
with ExitStack() as done:
    urls=[]
    for suffix in ('requests','replies'):
        url=call(q.create_queue,QueueName=name+'-'+suffix)['QueueUrl'];urls.append(url)
        done.callback(call,q.delete_queue,QueueUrl=url)
    req,reply=urls; expected={'r1':'cover','r2':'portrait'}
    for cid,photo in expected.items():send(req,{'correlationId':cid,'photo':photo})
    received={}
    for _ in expected:
        job,handle=take(req); received[job['correlationId']]=(job,handle)
    results={};order=[]
    for cid in reversed(list(expected)):
        job,handle=received[cid]
        send(reply,{'correlationId':job['correlationId'],'thumbnail':job['photo']+'.png'});ack(req,handle)
        body,handle=take(reply);order.append(body['correlationId']);results[body['correlationId']]=body['thumbnail'];ack(reply,handle)
    check(order==['r2','r1'] and results=={k:v+'.png' for k,v in expected.items()},'replies mismatched')
    print('RESULT: request order=r1,r2; reply order=r2,r1')
    print('PASS: r1 maps to cover.png and r2 maps to portrait.png despite reversed completion')
check(not call(q.list_queues, QueueNamePrefix=name).get('QueueUrls'), 'queue remains')
print('CLEAN: request queue and reply queue absent')
