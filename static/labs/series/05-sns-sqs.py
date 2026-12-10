from contextlib import ExitStack
import json
from floci_lab import begin, call, check, client

name=begin(); sq=client('sqs'); sns=client('sns')
with ExitStack() as done:
    topic=call(sns.create_topic,Name=name)['TopicArn']; done.callback(call,sns.delete_topic,TopicArn=topic)
    queues=[]
    for label in ('index','audit'):
        url=call(sq.create_queue,QueueName=name+'-'+label)['QueueUrl']; done.callback(call,sq.delete_queue,QueueUrl=url)
        arn=call(sq.get_queue_attributes,QueueUrl=url,AttributeNames=['QueueArn'])['Attributes']['QueueArn']
        sub=call(sns.subscribe,TopicArn=topic,Protocol='sqs',Endpoint=arn)['SubscriptionArn'];done.callback(call,sns.unsubscribe,SubscriptionArn=sub)
        queues.append(url)
    def receive(url):
        return call(sq.receive_message,QueueUrl=url,WaitTimeSeconds=1).get('Messages',[])
    call(sq.send_message,QueueUrl=queues[0],MessageBody=name)
    msg,=receive(queues[0]);check(msg['Body']==name,'wrong direct message');call(sq.delete_message,QueueUrl=queues[0],ReceiptHandle=msg['ReceiptHandle'])
    check(not receive(queues[1]),'unexpected direct delivery');print('direct: index=1 audit=0')
    mid=call(sns.publish,TopicArn=topic,Message=name)['MessageId']
    for url in queues:
        msg,=receive(url); body=json.loads(msg['Body'])
        check((body['TopicArn'],body['MessageId'],body['Message'])==(topic,mid,name),'wrong SNS envelope')
        print('subscription:',url.rsplit('/',1)[-1],body['MessageId'],body['Message']);call(sq.delete_message,QueueUrl=url,ReceiptHandle=msg['ReceiptHandle'])
    print('PASS: one publish; same photo and SNS message ID in both queues')
check(not call(sq.list_queues,QueueNamePrefix=name).get('QueueUrls'),'queues remain')
check(all(t['TopicArn']!=topic for page in sns.get_paginator('list_topics').paginate() for t in page.get('Topics',[])), 'topic remains')
print('CLEAN: topic and both queues absent')
