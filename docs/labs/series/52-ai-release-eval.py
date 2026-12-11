from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing, clock
from ai_local import infer
import json
name=begin();s=client('s3');gold={'lamp':'23','mug':'41','clock':'62'}
with ExitStack() as done:
    call(s.create_bucket,Bucket=name)
    done.callback(call,s.delete_bucket,Bucket=name)
    def put(key,data):
        call(s.put_object,Bucket=name,Key=key,Body=data)
        done.callback(call,s.delete_object,Bucket=name,Key=key)
    def get(key):return call(s.get_object,Bucket=name,Key=key)['Body'].read()
    put('gold.json',json.dumps(gold).encode());put('active',b'stable')
    for version,mug in [('stable','41'),('candidate','14')]:
        put(version+'.json',json.dumps({'lamp':'23','mug':mug,'clock':'62'}).encode())
    expected=json.loads(get('gold.json'));report={}
    for version in ('stable','candidate'):
        doc=json.loads(get(version+'.json'));rows=[]
        for product,truth in expected.items():
            pred=infer(f'Policy: {product} can be returned within {doc[product]} days. Question: How many days is the return period for {product}? Answer as a number only.', 'root ::= [0-9]+', 6)
            rows.append({'product':product,'expected':truth,'got':pred,'ok':pred==truth})
            print('observed:',version,product,'expected',truth,'got',pred)
        report[version]=rows
    def passes(version):return all(row['ok'] for row in report[version])
    if passes('candidate'):put('active',b'candidate')
    put('report.json',json.dumps(report).encode()); saved=json.loads(get('report.json'))
    check(saved==report and passes('stable') and [r['product'] for r in saved['candidate'] if not r['ok']]==['mug'] and get('active')==b'stable','gate or evidence inconsistent')
    print('RESULT: stable 3/3; candidate 2/3; all six model responses were numeric')
    print('PASS: candidate rejected on mug; stored report matches and active pointer is stable')
missing(s.head_bucket,{'404','NotFound','NoSuchBucket'},Bucket=name)
print('CLEAN: fixtures, report, pointer and bucket absent')
