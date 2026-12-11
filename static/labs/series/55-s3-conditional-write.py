"""Compare an unconditional overwrite with a write using the last observed ETag."""
from contextlib import ExitStack
from botocore.exceptions import ClientError
from floci_lab import begin, call, check, client, missing


def main():
    bucket = begin()
    writer_a, writer_b, reader = client('s3'), client('s3'), client('s3')
    with ExitStack() as cleanup:
        call(writer_a.create_bucket, Bucket=bucket)
        cleanup.callback(call, writer_a.delete_bucket, Bucket=bucket)

        def read(s3, key):
            obj = call(s3.get_object, Bucket=bucket, Key=key)
            with obj['Body'] as body:
                return body.read(), obj['ETag']

        for guarded, key in ((False, 'control.txt'), (True, 'guarded.txt')):
            dest = {'Bucket': bucket, 'Key': key}
            cleanup.callback(call, writer_a.delete_object, **dest)
            call(writer_a.put_object, **dest, Body=b'base')
            base_a, tag_a = read(writer_a, key)
            base_b, tag_b = read(writer_b, key)
            check(base_a == base_b == b'base' and tag_a == tag_b, 'starting snapshots differ')
            first = call(writer_a.put_object, **dest, Body=b'base+A', **({'IfMatch': tag_a} if guarded else {}))
            check(first['ETag'] != tag_a, 'changed bytes did not change ETag')
            if not guarded:
                call(writer_b.put_object, **dest, Body=base_b + b'+B')
                value, _ = read(reader, key)
                check(value == b'base+B', 'control did not lose edit A')
                print('RESULT: unguarded stale write accepted; stored', value.decode())
                continue
            try:
                call(writer_b.put_object, **dest, Body=base_b + b'+B', IfMatch=tag_b)
            except ClientError as exc:
                status = exc.response['ResponseMetadata']['HTTPStatusCode']
                check(status == 412, f'expected precondition failure, got {status}')
                print('observed: stale write returned HTTP', status)
            else:
                observed, _ = read(reader, key)
                raise RuntimeError(f'stale IfMatch was accepted: stored {observed!r}; do not claim protection')
            current, fresh_tag = read(writer_b, key)
            check(current == b'base+A' and fresh_tag == first['ETag'], 'first edit did not survive')
            call(writer_b.put_object, **dest, Body=current + b'+B', IfMatch=fresh_tag)
            final, _ = read(reader, key)
            check(final == b'base+A+B', 'retry did not preserve both edits')
            print('RESULT: guarded stale write rejected; read/merge/retry stored', final.decode())
        print('PASS: final bytes checked for the control and the guarded object')
    missing(reader.head_bucket, {'404', 'NoSuchBucket'}, Bucket=bucket)
    print('CLEAN: both objects and the disposable bucket removed')


if __name__ == '__main__':
    main()
