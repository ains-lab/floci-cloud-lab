from contextlib import ExitStack
from datetime import datetime,timezone,timedelta
from decimal import Decimal
from floci_lab import begin, call, check, client, clock, missing
name=begin();s3=client('s3');ce=client('ce');today=datetime.now(timezone.utc).date();key='photos/sample.bin'
with ExitStack() as done:
    call(s3.create_bucket,Bucket=name);done.callback(call,s3.delete_bucket,Bucket=name)
    tags=[{'Key':'Owner','Value':'photo-lab'}];call(s3.put_bucket_tagging,Bucket=name,Tagging={'TagSet':tags})
    observed=call(s3.get_bucket_tagging,Bucket=name)['TagSet'];check(observed==tags,'unexpected tags');print('tags:',observed)
    data=bytes(1024*1024);print(clock(),'put_object',name,key,'bytes=',len(data),flush=True);s3.put_object(Bucket=name,Key=key,Body=data);done.callback(call,s3.delete_object,Bucket=name,Key=key)
    r=call(ce.get_cost_and_usage,TimePeriod={'Start':str(today),'End':str(today+timedelta(days=1))},Granularity='DAILY',Metrics=['UnblendedCost'],GroupBy=[{'Type':'DIMENSION','Key':'SERVICE'}])
    day,=r['ResultsByTime'];groups=[g for g in day['Groups'] if g['Keys'][0] in ('AmazonS3','Amazon Simple Storage Service')];g,=groups;m=g['Metrics']['UnblendedCost'];check(m['Unit']=='USD' and Decimal(m['Amount'])>=0,'invalid cost');print('synthetic SERVICE:',g['Keys'][0],m['Amount'],m['Unit'])
    print('PASS: Owner tag round trip; S3 service cost has amount and USD unit')
missing(s3.head_bucket,{'404','NoSuchBucket','NotFound'},Bucket=name);print('CLEAN: sample object and bucket removed')
