import json
from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing
name=begin(); q,db=client('sqs'),client('dynamodb')
def row(jid):return call(db.get_item,TableName=name,Key={'pk':{'S':jid}},ConsistentRead=True)['Item']
def record(jid,state,**fields):call(db.put_item,TableName=name,Item={'pk':{'S':jid},'state':{'S':state},**fields})
with ExitStack() as done:
    call(db.create_table, TableName=name, KeySchema=[{'AttributeName':'pk','KeyType':'HASH'}], AttributeDefinitions=[{'AttributeName':'pk','AttributeType':'S'}], BillingMode='PAY_PER_REQUEST')
    done.callback(call, db.delete_table, TableName=name)
    url = call(q.create_queue, QueueName=name)['QueueUrl']
    done.callback(call, q.delete_queue, QueueUrl=url)
    def submit(photo):
        jid=name+'-job';record(jid,'queued');call(q.send_message,QueueUrl=url,MessageBody=json.dumps({'id':jid,'photo':photo}));return jid
    data='synthetic-photo';jid=submit(data);initial=row(jid)
    check(initial['state']['S']=='queued' and 'size' not in initial,'accepted job exposed result')
    msg,=call(q.receive_message,QueueUrl=url,WaitTimeSeconds=2)['Messages'];job=json.loads(msg['Body']);check(job['id']==jid,'wrong job')
    record(job['id'],'running');check(row(jid)['state']['S']=='running','running state missing')
    record(job['id'],'done',size={'N':str(len(job['photo'].encode()))});call(q.delete_message,QueueUrl=url,ReceiptHandle=msg['ReceiptHandle'])
    final=row(jid);check(final['state']['S']=='done' and int(final['size']['N'])==len(data.encode()),'bad result')
    print('RESULT: accepted job had no result; observed queued, running, done')
    print('PASS: final result for the same job ID matches the submitted payload size')
missing(db.describe_table, {'ResourceNotFoundException'}, TableName=name)
check(not call(q.list_queues, QueueNamePrefix=name).get('QueueUrls'), 'queue remains')
print('CLEAN: jobs table and worker queue absent')
