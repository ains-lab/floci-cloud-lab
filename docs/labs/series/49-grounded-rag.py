from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing, clock
from ai_local import infer
import hashlib, re
name=begin(); s=client('s3'); vocabulary={'return','shipping','warranty'}
def terms(text):return set(re.findall('[a-z]+',text.lower())) & vocabulary
def digest(b):return hashlib.sha256(b).hexdigest()
with ExitStack() as done:
    call(s.create_bucket,Bucket=name)
    done.callback(call,s.delete_bucket,Bucket=name)
    def put(key,data):
        call(s.put_object,Bucket=name,Key=key,Body=data)
        done.callback(call,s.delete_object,Bucket=name,Key=key)
    def get(key):return call(s.get_object,Bucket=name,Key=key)['Body'].read()
    put('policies/shipping.txt',b'Shipping takes 5 days.')
    question='How many days is the return window?'
    calls=[]
    def answer(query):
        keys=call(s.list_objects_v2,Bucket=name,Prefix='policies/')['Contents']
        docs=[(row['Key'],get(row['Key'])) for row in keys]
        ranked=sorted(((len(terms(query)&terms(b.decode())),k,b) for k,b in docs),reverse=True)
        score,k,b=ranked[0]
        if score==0:return None
        calls.append(k)
        text=infer('Answer with only the number of days, using this policy.\nPolicy: '+b.decode()+'\nQuestion: '+query,grammar='root ::= [0-9]+',limit=6)
        return {'text':text,'key':k,'sha256':digest(b)}
    hashes=[]
    for days in (17,43):
        key='policies/return.txt'; put(key,f'The return window is {days} days.'.encode())
        result=answer(question);check(result['key']==key and result['text']==str(days) and result['sha256']==digest(get(key)),'answer or source mismatch')
        print('observed: answer =',result['text'],'source =',key,'sha256 =',result['sha256']);hashes.append(result['sha256'])
    check(hashes[0]!=hashes[1] and answer('What is the warranty period?') is None and len(calls)==2,'missing-evidence path called inference')
    print('RESULT: same question -> 17 then 43; source digest changed')
    print('PASS: warranty -> no evidence, no model call; both cited documents matched at read-back')
missing(s.head_bucket,{'404','NotFound','NoSuchBucket'},Bucket=name)
print('CLEAN: policy bucket absent')
