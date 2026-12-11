"""Find an invisible incomplete upload and stop it without changing a published object."""
from contextlib import ExitStack
from floci_lab import begin, call, client, check, missing

name = begin()
s3 = client('s3')
with ExitStack() as clean:
    call(s3.create_bucket, Bucket=name)
    clean.callback(call, s3.delete_bucket, Bucket=name)
    call(s3.put_object, Bucket=name, Key='archive/done', Body=b'keep')
    clean.callback(call, s3.delete_object, Bucket=name, Key='archive/done')
    key = 'archive/unfinished'
    uid = call(s3.create_multipart_upload, Bucket=name, Key=key)['UploadId']
    with ExitStack() as pending:
        pending.callback(call, s3.abort_multipart_upload, Bucket=name, Key=key, UploadId=uid)
        call(s3.upload_part, Bucket=name, Key=key, UploadId=uid, PartNumber=1, Body=b'not-yet-published')
        part, = call(s3.list_parts, Bucket=name, Key=key, UploadId=uid)['Parts']
        uploads = call(s3.list_multipart_uploads, Bucket=name)['Uploads']
        visible = call(s3.list_objects_v2, Bucket=name)['Contents']
        check(part['Size'] == len(b'not-yet-published') and [(x['Key'],x['UploadId']) for x in uploads] == [(key,uid)] and [x['Key'] for x in visible] == ['archive/done'], 'pending or object inventory mismatch')
    check(not call(s3.list_multipart_uploads, Bucket=name).get('Uploads'), 'upload still pending')
    with call(s3.get_object, Bucket=name, Key='archive/done')['Body'] as body:
        check(body.read() == b'keep','published bytes changed')
    print('RESULT: object listing showed done only; unfinished part size',part['Size'],'bytes; pending uploads 1 -> 0')
    print('PASS: abort removed the upload; previously published bytes remained unchanged')
missing(s3.head_bucket, {'404','NoSuchBucket'}, Bucket=name)
print('CLEAN: object removed and bucket absent')
