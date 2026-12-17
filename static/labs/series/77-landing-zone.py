"""TAG-01: repair one disposable photo bucket, not an AWS account."""
from floci_lab import begin, call, check, client, missing

bucket = begin()
s3 = client('s3')


def read_tags():
    rows = call(s3.get_bucket_tagging, Bucket=bucket)['TagSet']
    return {t['Key']: t['Value'] for t in rows}


def write_tags(tags):
    call(s3.put_bucket_tagging, Bucket=bucket, Tagging={
        'TagSet': [{'Key': k, 'Value': v} for k, v in tags.items()]})


call(s3.create_bucket, Bucket=bucket)
try:
    write_tags({'Environment': 'prod', 'CostCenter': 'photo-lab'})
    before = read_tags()
    check(before == {'Environment': 'prod', 'CostCenter': 'photo-lab'}, 'unexpected fixture')
    print('BEFORE: TAG-01 FAIL (Owner absent)')
    # PutBucketTagging replaces the entire set, so keep the other tags.
    write_tags({**before, 'Owner': 'photo-team'})
    after = read_tags()
    check(after == {**before, 'Owner': 'photo-team'}, 'tag repair lost or changed another tag')
    print('PASS: TAG-01 Owner=photo-team; Environment and CostCenter unchanged')
finally:
    call(s3.delete_bucket, Bucket=bucket)
    missing(s3.head_bucket, ('404', 'NoSuchBucket', 'NotFound'), Bucket=bucket)
    print('CLEAN: disposable bucket absent')
