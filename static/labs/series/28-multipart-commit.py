from floci_lab import clock
from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing
name=begin();s=client('s3');parts=[b'A'*(5*1024*1024),b'photo-end']
def upload(key,uid,num,data):
    print(clock(),'upload_part',key,'PartNumber=',num,'bytes=',len(data),flush=True)
    r=s.upload_part(Bucket=name,Key=key,UploadId=uid,PartNumber=num,Body=data)
    return {'PartNumber':num,'ETag':r['ETag']}
def tidy():
    for u in call(s.list_multipart_uploads,Bucket=name).get('Uploads',[]):
        call(s.abort_multipart_upload,Bucket=name,Key=u['Key'],UploadId=u['UploadId'])
    for obj in call(s.list_objects_v2,Bucket=name).get('Contents',[]):
        call(s.delete_object,Bucket=name,Key=obj['Key'])
with ExitStack() as done:
    call(s.create_bucket, Bucket=name)
    done.callback(call, s.delete_bucket, Bucket=name)
    done.callback(tidy)
    uid=call(s.create_multipart_upload,Bucket=name,Key='finished')['UploadId']
    last=upload('finished',uid,2,parts[1]);first=upload('finished',uid,1,parts[0])
    missing(s.head_object,{'404','NotFound','NoSuchKey'},Bucket=name,Key='finished')
    call(s.complete_multipart_upload,Bucket=name,Key='finished',UploadId=uid,MultipartUpload={'Parts':[first,last]})
    actual=call(s.get_object,Bucket=name,Key='finished')['Body'].read();check(actual==b''.join(parts),'assembled bytes differ')
    other=call(s.create_multipart_upload,Bucket=name,Key='cancelled')['UploadId']
    upload('cancelled',other,1,b'cancel-this');call(s.abort_multipart_upload,Bucket=name,Key='cancelled',UploadId=other)
    missing(s.head_object,{'404','NotFound','NoSuchKey'},Bucket=name,Key='cancelled')
    check(not call(s.list_multipart_uploads,Bucket=name).get('Uploads'),'unfinished parts remain')
    print('RESULT: reverse upload order; completed object equals part 1 + part 2, bytes=',len(actual))
    print('PASS: committed object readable; aborted key absent and no pending upload')
missing(s.head_bucket, {'404','NoSuchBucket','NotFound'}, Bucket=name)
print('CLEAN: multipart sessions, object and bucket absent')
