from floci_lab import clock
from botocore.exceptions import ClientError
from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing
name=begin();kms,s=client('kms'),client('s3');key='notes/cover';plain=b'synthetic album note';ctx={'album':'spring'}
with ExitStack() as done:
    kid=call(kms.create_key,Description=name,KeyUsage='ENCRYPT_DECRYPT',KeySpec='SYMMETRIC_DEFAULT')['KeyMetadata']['KeyId']
    done.callback(call,kms.schedule_key_deletion,KeyId=kid,PendingWindowInDays=7)
    call(s.create_bucket, Bucket=name)
    done.callback(call, s.delete_bucket, Bucket=name)
    print(clock(),'encrypt context=spring; plaintext omitted',flush=True)
    cipher=kms.encrypt(KeyId=kid,Plaintext=plain,EncryptionContext=ctx)['CiphertextBlob']
    print(clock(),'put_object; ciphertext omitted',flush=True);s.put_object(Bucket=name,Key=key,Body=cipher)
    done.callback(call,s.delete_object,Bucket=name,Key=key)
    stored=call(s.get_object,Bucket=name,Key=key)['Body'].read();check(stored==cipher and stored!=plain,'not stored ciphertext')
    print(clock(),'decrypt context=winter; ciphertext omitted',flush=True)
    try:kms.decrypt(KeyId=kid,CiphertextBlob=stored,EncryptionContext={'album':'winter'})
    except ClientError as exc:check(exc.response['Error']['Code']=='InvalidCiphertextException','unexpected denial');print('observed: InvalidCiphertextException')
    else:raise RuntimeError('wrong album decrypted')
    print(clock(),'decrypt context=spring; ciphertext omitted',flush=True)
    check(kms.decrypt(KeyId=kid,CiphertextBlob=stored,EncryptionContext=ctx)['Plaintext']==plain,'round trip failed')
    print('PASS: same S3 ciphertext rejected with winter context, recovered original with spring context')
missing(s.head_bucket, {'404','NoSuchBucket','NotFound'}, Bucket=name)
check(call(kms.describe_key,KeyId=kid)['KeyMetadata']['KeyState']=='PendingDeletion','key not pending deletion')
print('CLEAN: object and bucket absent; local KMS key scheduled for deletion, not erased')
