import json
from floci_lab import begin, call, check, client
name=begin();ec=client('ec2');rds=client('rds');br=client('bedrock-runtime')
r=call(ec.describe_instances,Filters=[{'Name':'tag:Name','Values':[name]}]);check(not r['Reservations'],'unexpected reservation');print('EC2 matching reservations:',len(r['Reservations']))
r=call(rds.describe_db_instances,Filters=[{'Name':'db-instance-id','Values':[name]}]);check(not r['DBInstances'],'unexpected database');print('RDS matching instances:',len(r['DBInstances']))
def reply(prompt):
    body=json.dumps({'anthropic_version':'bedrock-2023-05-31','max_tokens':32,'messages':[{'role':'user','content':prompt}]})
    r=call(br.invoke_model,modelId='anthropic.claude-3-haiku-20240307-v1:0',contentType='application/json',accept='application/json',body=body)
    check(r['ResponseMetadata']['HTTPStatusCode']==200,'invoke failed');msg=json.load(r['body']);return msg['content'][0]['text']
a=reply('Name one color.');b=reply('Name one animal.');print('reply A:',a);print('reply B:',b);check(bool(a) and a==b,'not the fixed-response path')
print('PASS: EC2/RDS queries returned empty; two distinct inputs returned the same text')
print('CLEAN: read-only calls; no instance, database or model deployed')
