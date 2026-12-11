from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing, clock
from ai_local import infer
import json
name=begin(); s=client('s3')
def encode(rows):return ''.join(json.dumps(x)+'\n' for x in rows).encode()
def decode(body):return [json.loads(x) for x in body.splitlines()]
with ExitStack() as done:
    call(s.create_bucket,Bucket=name)
    done.callback(call,s.delete_bucket,Bucket=name)
    def put(key,data):
        call(s.put_object,Bucket=name,Key=key,Body=data)
        done.callback(call,s.delete_object,Bucket=name,Key=key)
    def get(key):return call(s.get_object,Bucket=name,Key=key)['Body'].read()
    put('input.jsonl',encode([{'id':'r-7','text':'I love this product. It works perfectly!'}, {'id':'r-2','text':'I hate it. Terrible quality.'},{'id':'r-9','text':''}]))
    missing(s.head_object,{'404','NoSuchKey','NotFound'},Bucket=name,Key='results.jsonl')
    inputs=decode(get('input.jsonl')); successes=[]; errors=[]; model_calls=[]
    for row in reversed(inputs):
        if not row['text'].strip():
            errors.append({'id':row['id'],'error':'empty_text'});continue
        model_calls.append(row['id']);label=infer('Classify customer sentiment: positive or negative. Review: '+row['text'], 'root ::= "positive" | "negative"',6)
        successes.append({'id':row['id'],'label':label})
    put('results.jsonl',encode(successes)); put('errors.jsonl',encode(errors))
    ok=decode(get('results.jsonl')); bad=decode(get('errors.jsonl')); expected={'r-7':'positive','r-2':'negative'}
    check({x['id']:x['label'] for x in ok}==expected and bad==[{'id':'r-9','error':'empty_text'}],'wrong result or error')
    check(sorted(x['id'] for x in ok+bad)==sorted(x['id'] for x in inputs) and model_calls==['r-2','r-7'],'coverage or inference calls differ')
    positional=dict(zip([r['id'] for r in inputs if r['text']], [r['label'] for r in ok]));check(all(positional[k]!=v for k,v in expected.items()),'positional control did not fail')
    print('RESULT: output order r-2=negative, r-7=positive; r-9=empty_text; model calls=2')
    print('PASS: positional join mislabels both reviews; ID join restores both results')
missing(s.head_bucket,{'404','NotFound','NoSuchBucket'},Bucket=name)
print('CLEAN: batch inputs, outputs and bucket removed')
