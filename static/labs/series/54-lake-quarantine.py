"""Keep original order rows and quarantine individual quantity failures."""
import json
from contextlib import ExitStack
from hashlib import sha256
from floci_lab import begin, call, check, client, missing


def main():
    bucket, s3 = begin(), client('s3')
    raw_key, good_key, bad_key = ('raw/orders.jsonl', 'validated/orders.jsonl', 'quarantine/orders.jsonl')
    original = b'{"id":"a","qty":2}\n{"id":"b","qty":-7}\n{"id":"c","qty":3}\n'

    def read(key):
        with call(s3.get_object, Bucket=bucket, Key=key)['Body'] as body:
            return body.read()

    def rows(data):
        return [json.loads(line) for line in data.splitlines()]

    def encode(items):
        return b''.join(json.dumps(item).encode() + b'\n' for item in items)

    with ExitStack() as cleanup:
        call(s3.create_bucket, Bucket=bucket)
        cleanup.callback(call, s3.delete_bucket, Bucket=bucket)
        for key in (raw_key, good_key, bad_key):
            cleanup.callback(call, s3.delete_object, Bucket=bucket, Key=key)
        call(s3.put_object, Bucket=bucket, Key=raw_key, Body=original)
        incoming = rows(read(raw_key))
        good, bad = [], []
        for line, row in enumerate(incoming, start=1):
            if type(row.get('qty')) is int and row['qty'] > 0:
                good.append(row)
            else:
                bad.append({'row': row, 'reason': 'qty_not_positive_integer', 'source': raw_key, 'line': line})
        for key, output in ((good_key, good), (bad_key, bad)):
            call(s3.put_object, Bucket=bucket, Key=key, Body=encode(output))
        raw, accepted, rejected = read(raw_key), rows(read(good_key)), rows(read(bad_key))
        check(raw == original, 'raw bytes changed')
        check(accepted == [{'id': 'a', 'qty': 2}, {'id': 'c', 'qty': 3}], 'unexpected accepted rows')
        check(len(rejected) == 1 and rejected[0] == {'row': {'id': 'b', 'qty': -7}, 'reason': 'qty_not_positive_integer', 'source': raw_key, 'line': 2}, 'wrong quarantine record')
        entry = rejected[0]
        check(rows(raw)[entry['line'] - 1] == entry['row'], 'quarantine points to the wrong raw row')
        before, after = (sum(row['qty'] for row in data) for data in (rows(raw), accepted))
        check((before, after) == (-2, 5), 'unexpected aggregate')
        print('observed: raw SHA256', sha256(raw).hexdigest(), 'rejected', json.dumps(entry, sort_keys=True))
        print(f'RESULT: raw sum={before}; validated sum={after}; accepted=a,c; quarantine=b, raw line 2')
        print('PASS: original bytes intact; rejected row and reason read back separately from accepted rows')
    missing(s3.head_bucket, {'404', 'NoSuchBucket'}, Bucket=bucket)
    print('CLEAN: disposable bucket and its three objects removed')


if __name__ == '__main__':
    main()
