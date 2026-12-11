import json
from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing
name=begin();s=client('s3');pieces={'cover':b'cover-bytes','portrait':b'portrait','poster':b'poster-preview'}
with ExitStack() as done:
    call(s.create_bucket, Bucket=name)
    done.callback(call, s.delete_bucket, Bucket=name)
    blob=b'';index={}
    for label,part in pieces.items():index[label]=[len(blob),len(part)];blob+=part
    for key,data in [('bundle.bin',blob),('offsets.json',json.dumps(index).encode())]:
        call(s.put_object,Bucket=name,Key=key,Body=data);done.callback(call,s.delete_object,Bucket=name,Key=key)
    manifest=json.loads(call(s.get_object,Bucket=name,Key='offsets.json')['Body'].read());start,size=manifest['portrait'];end=start+size-1
    whole=call(s.head_object,Bucket=name,Key='bundle.bin')['ContentLength'];resp=call(s.get_object,Bucket=name,Key='bundle.bin',Range=f'bytes={start}-{end}')
    check(resp['ResponseMetadata']['HTTPStatusCode']==206 and resp['ContentRange']==f'bytes {start}-{end}/{whole}','not a partial response')
    data=resp['Body'].read();check(data==pieces['portrait'] and len(data)==size<whole,'wrong slice')
    print(f'RESULT: HTTP 206, Content-Range={resp["ContentRange"]}; returned={len(data)} bytes')
    print('PASS: selected slice equals portrait, excludes cover and poster')
missing(s.head_bucket, {'404','NoSuchBucket','NotFound'}, Bucket=name)
print('CLEAN: bundle, index and bucket absent')
