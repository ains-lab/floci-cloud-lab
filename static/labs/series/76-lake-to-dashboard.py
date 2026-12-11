"""Lab 76: turn one synthetic sales batch into a verified, offline HTML report."""
import csv
import hashlib
import io
import json
import sqlite3
import time
import xml.etree.ElementTree as ET
from collections import Counter
from contextlib import ExitStack, closing
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

from botocore.exceptions import ClientError
from floci_lab import begin, check, client, clock, missing

RAW = '''order_id,region,qty,unit_krw
A101,서울,2,12000
A102,부산,1,18000
A103,서울,3,5000
A104,대전,1,9000
A105,부산,2,4500
A102,부산,1,18000
A106,대전,-1,7000
'''.encode()
COLUMNS = [('order_id', 'string'), ('region', 'string'), ('revenue_krw', 'bigint')]
SQL = ('SELECT region, COUNT(*) AS orders, SUM(revenue_krw) AS revenue_krw '
       'FROM sales GROUP BY region ORDER BY revenue_krw DESC, region')
REPORT = '76-sales-dashboard.html'


def read(s3, bucket, key):
    with closing(s3.get_object(Bucket=bucket, Key=key)['Body']) as body:
        return body.read()


def jsonl(rows):
    return ''.join(json.dumps(row, ensure_ascii=False) + '\n' for row in rows).encode()


def records(data):
    return [json.loads(line) for line in data.splitlines()]


def clean_rows(raw):
    reader = csv.DictReader(io.StringIO(raw.decode()))
    check(reader.fieldnames == ['order_id', 'region', 'qty', 'unit_krw'], 'raw header mismatch')
    accepted, excluded = {}, []
    for row in reader:
        order = row['order_id']
        try:
            qty, price = int(row['qty']), int(row['unit_krw'])
            if not order or not row['region'] or None in row:
                reason = 'invalid_fields'
            elif qty <= 0 or price <= 0:
                reason = 'nonpositive_sale'
            elif order in accepted:
                reason = 'duplicate' if accepted[order] == dict(row, qty=qty, unit_krw=price) else 'conflicting_id'
            else:
                accepted[order] = dict(row, qty=qty, unit_krw=price)
                continue
        except (ValueError, TypeError):
            reason = 'invalid_number'
        excluded.append({'line': reader.line_num, 'reason': reason, 'record': row})
    return list(accepted.values()), excluded


def raw_control(raw):
    # shortcut: fixed invoice IDs for this batch; use a settlement ledger for live sales.
    source = list(csv.DictReader(io.StringIO(raw.decode())))
    invoices = {r['order_id']: r for r in reversed(source)}
    counts, won = Counter(), Counter()
    for order in ('A101', 'A102', 'A103', 'A104', 'A105'):
        r = invoices[order]
        counts[r['region']] += 1
        won[r['region']] += int(r['qty']) * int(r['unit_krw'])
    return sorted(((k, counts[k], v) for k, v in won.items()), key=lambda x: (-x[2], x[0]))


def athena_rows(athena, group, db, output, expected):
    print(clock(), 'StartQueryExecution', db, SQL, flush=True)
    qid = athena.start_query_execution(QueryString=SQL, QueryExecutionContext={'Database': db},
                                       ResultConfiguration={'OutputLocation': output}, WorkGroup=group)['QueryExecutionId']
    print(clock(), 'Athena', qid, db, SQL)
    for _ in range(40):
        query = athena.get_query_execution(QueryExecutionId=qid)['QueryExecution']
        state = query['Status']['State']
        if state not in ('QUEUED', 'RUNNING'):
            break
        time.sleep(0.25)
    else:
        athena.stop_query_execution(QueryExecutionId=qid)
        raise RuntimeError('Athena timed out; cancellation requested')
    scanned = query.get('Statistics', {}).get('DataScannedInBytes')
    print(clock(), 'Athena state:', state, 'DataScannedInBytes:', scanned, query['Status'].get('StateChangeReason', ''))
    if state == 'FAILED' and not scanned:
        return None
    check(state == 'SUCCEEDED', 'Athena query did not finish successfully')
    page = athena.get_query_results(QueryExecutionId=qid)
    result = page['ResultSet']
    cells = [[c.get('VarCharValue') for c in row['Data']] for row in result.get('Rows', [])]
    print(clock(), 'Athena result rows (including header):', cells)
    if not scanned:
        return None
    check(not page.get('NextToken') and cells and cells[0] == ['region', 'orders', 'revenue_krw'], 'unexpected Athena result schema')
    rows = [(region, int(n), int(won)) for region, n, won in cells[1:]]
    check(rows == expected, 'nonzero Athena scan disagrees with raw invoices; refusing fallback')
    return rows


def sqlite_rows(s3, bucket, prefix, columns):
    types = {'string': 'TEXT', 'bigint': 'INTEGER'}
    fields = ', '.join(name + ' ' + types[t] + ' NOT NULL' for name, t in columns)
    with closing(sqlite3.connect(':memory:')) as db:
        db.execute('CREATE TABLE sales (' + fields + ', PRIMARY KEY(order_id))')
        for page in s3.get_paginator('list_objects_v2').paginate(Bucket=bucket, Prefix=prefix):
            for obj in page.get('Contents', []):
                data = read(s3, bucket, obj['Key'])
                rows = records(data)
                db.executemany('INSERT INTO sales VALUES (?,?,?)',
                               ([r[name] for name, _ in columns] for r in rows))
                print(clock(), 'SQLite read', 's3://' + bucket + '/' + obj['Key'], len(data), 'bytes;', len(rows), 'rows')
        return db.execute(SQL).fetchall()


def dashboard(rows, digest, engine, raw_n, reasons):
    maximum = max(won for _, _, won in rows)
    body = ''.join(f'<tr><th scope="row">{escape(region)}</th><td class="plot"><i style="width:{100*won/maximum:.2f}%"></i></td>'
                   f'<td>{n}</td><td>{won:,}</td></tr>' for region, n, won in rows)
    n, total = sum(r[1] for r in rows), sum(r[2] for r in rows)
    return f'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>지역별 매출 | Floci 실습 76</title><style>
*{{box-sizing:border-box}}body{{margin:0;color:#17344a;background:#f1f6f8;font:1rem/1.6 'Apple SD Gothic Neo','Malgun Gothic',sans-serif}}
main{{max-width:50rem;margin:5vh auto;background:white;padding:clamp(1rem,4vw,3rem)}}h1{{line-height:1.2}}table{{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}}
caption{{text-align:left;font-weight:bold;padding:1rem 0 .5rem}}td,th{{text-align:right;padding:.7rem .3rem;border-bottom:1px solid #c4d3d9}}
th:first-child{{text-align:left}}.plot{{width:42%;padding-right:4%}}.plot i{{display:block;height:1rem;background:#00777b;border-radius:0 .25rem .25rem 0}}
tfoot{{font-weight:bold;background:#e7f2f3}}footer{{margin-top:2rem;font-size:.9rem}}code{{overflow-wrap:anywhere}}@media(max-width:30rem){{.plot{{width:25%}}}}
</style></head><body><main><h1>지역별 매출</h1><p>합성 주문 원본 {raw_n}행 중 중복 {reasons['duplicate']}행과 수량 오류 {reasons['nonpositive_sale']}행을 빼고 집계했습니다.</p>
<table><caption>매출이 높은 지역부터 (단위: 원)</caption><thead><tr><th scope="col">지역</th><th scope="col">매출 비교</th><th scope="col">주문(건)</th><th scope="col">매출(원)</th></tr></thead>
<tbody>{body}</tbody><tfoot><tr><th scope="row" colspan="2">합계</th><td>{n}</td><td>{total:,}</td></tr></tfoot></table>
<footer>Floci 실습 76 · 집계 엔진: {escape(engine)}<br/>원본 배치 SHA-256: <code>{digest}</code></footer></main></body></html>
'''.encode()


def verify_html(data, expected, digest):
    root = ET.fromstring(data)
    check(root.findtext('.//code') == digest, 'HTML batch mismatch')
    rows = [(r[0].text, int(r[2].text), int(r[3].text.replace(',', ''))) for r in root.findall('.//tbody/tr')]
    footer = [int(c.text.replace(',', '')) for c in root.findall('.//tfoot/tr/td')]
    check(rows == expected and footer == [sum(r[1] for r in rows), sum(r[2] for r in rows)], 'visible HTML differs from SQL')
    return footer


def drop_bucket(s3, bucket):
    for page in s3.get_paginator('list_objects_v2').paginate(Bucket=bucket):
        for obj in page.get('Contents', []):
            s3.delete_object(Bucket=bucket, Key=obj['Key'])
    s3.delete_bucket(Bucket=bucket)
    missing(s3.head_bucket, {'404', 'NoSuchBucket'}, Bucket=bucket)


def main():
    bucket = begin() + '-lake76'
    db = bucket.replace('-', '_')
    s3, glue, athena = (client(s) for s in ('s3', 'glue', 'athena'))
    digest = hashlib.sha256(RAW).hexdigest()
    raw_key = 'raw/' + digest + '.csv'
    location, output = (f's3://{bucket}/{p}/' for p in ('curated', 'athena'))
    with ExitStack() as clean:
        missing(s3.head_bucket, {'404', 'NoSuchBucket'}, Bucket=bucket)
        s3.create_bucket(Bucket=bucket)
        clean.callback(drop_bucket, s3, bucket)
        print(clock(), 'Upload raw CSV, reject a conditional overwrite, then read it back')
        s3.put_object(Bucket=bucket, Key=raw_key, Body=RAW, IfNoneMatch='*')
        missing(s3.put_object, {'PreconditionFailed', '412'}, Bucket=bucket, Key=raw_key, Body=b'replacement', IfNoneMatch='*')
        raw = read(s3, bucket, raw_key)
        check(hashlib.sha256(raw).hexdigest() == digest, 'ingest altered raw bytes')
        expected = raw_control(raw)
        print(clock(), 'Transform accepted invoices and write the exclusion ledger')
        good, excluded = clean_rows(raw)
        for key, data in [('processed/orders.jsonl', good), ('rejects/audit.jsonl', excluded)]:
            s3.put_object(Bucket=bucket, Key=key, Body=jsonl(data))
        orders = records(read(s3, bucket, 'processed/orders.jsonl'))
        audit = records(read(s3, bucket, 'rejects/audit.jsonl'))
        raw_n = len(raw.splitlines()) - 1
        check([(r['line'], r['record']['order_id'], r['reason']) for r in audit] ==
              [(7, 'A102', 'duplicate'), (8, 'A106', 'nonpositive_sale')], 'unexpected exclusion ledger')
        reasons = Counter(r['reason'] for r in audit)
        check(raw_n == len(orders) + len(audit) and len(orders) == 5, 'unreconciled input rows')
        print(clock(), 'ETL:', raw_n, 'raw;', len(orders), 'processed;', [(r['record']['order_id'], r['reason']) for r in audit])
        facts = [dict(order_id=r['order_id'], region=r['region'], revenue_krw=r['qty']*r['unit_krw']) for r in orders]
        s3.put_object(Bucket=bucket, Key='curated/sales.jsonl', Body=jsonl(facts))

        print(clock(), 'Register curated/ in Glue before reading the table location')
        glue.create_database(DatabaseInput={'Name': db})
        clean.callback(glue.delete_database, Name=db)
        glue.create_table(DatabaseName=db, TableInput={'Name': 'sales', 'TableType': 'EXTERNAL_TABLE',
            'Parameters': {'classification': 'json', 'EXTERNAL': 'TRUE'}, 'PartitionKeys': [], 'StorageDescriptor': {
            'Location': location, 'Columns': [{'Name': n, 'Type': t} for n, t in COLUMNS],
            'InputFormat': 'org.apache.hadoop.mapred.TextInputFormat',
            'OutputFormat': 'org.apache.hadoop.hive.ql.io.HiveIgnoreKeyTextOutputFormat',
            'SerdeInfo': {'SerializationLibrary': 'org.openx.data.jsonserde.JsonSerDe'}}})
        clean.callback(glue.delete_table, DatabaseName=db, Name='sales')
        desc = glue.get_table(DatabaseName=db, Name='sales')['Table']['StorageDescriptor']
        columns = [(c['Name'], c['Type']) for c in desc['Columns']]
        uri = urlsplit(desc['Location'])
        check(desc['Location'] == location and columns == COLUMNS, 'unexpected catalog location/schema')
        print(clock(), 'Glue', db + '.sales', columns, desc['Location'])

        athena.create_work_group(Name=bucket, Configuration={'EnforceWorkGroupConfiguration': True, 'ResultConfiguration': {'OutputLocation': output}})
        clean.callback(athena.delete_work_group, WorkGroup=bucket, RecursiveDeleteOption=True)
        try:
            rows = athena_rows(athena, bucket, db, output, expected)
        except ClientError as exc:
            if exc.response['Error']['Code'] not in ('NotImplemented', 'NotImplementedException', 'UnsupportedOperationException'):
                raise
            print(clock(), 'Athena:', exc.response['Error'])
            rows = None
        engine = 'Athena'
        if rows is None:
            engine = 'SQLite'
            print(clock(), 'Athena scan not demonstrated; executing SQL in SQLite')
            rows = sqlite_rows(s3, uri.netloc, uri.path.lstrip('/'), columns)
        check(rows == expected, 'SQL groups differ from raw invoice control')
        print(clock(), 'Render chart; read S3 HTML back and verify the visible table cells')
        html = dashboard(rows, digest, engine, raw_n, reasons)
        key = 'dashboard/' + REPORT
        s3.put_object(Bucket=bucket, Key=key, Body=html, ContentType='text/html; charset=utf-8')
        saved = read(s3, bucket, key)
        check(saved == html, 'dashboard object mismatch')
        footer = verify_html(saved, rows, digest)
        final_digest = hashlib.sha256(read(s3, bucket, raw_key)).hexdigest()
        check(final_digest == digest, 'raw changed during ETL')
        print('RESULT:', clock(), 'raw sha256 (ingest = after ETL):', final_digest)
        print('RESULT:', clock(), 'raw invoice control =', expected, ';', engine, '=', rows, '; HTML orders/KRW =', footer)
    missing(glue.get_database, {'EntityNotFoundException'}, Name=db)
    missing(glue.get_table, {'EntityNotFoundException'}, DatabaseName=db, Name='sales')
    missing(athena.get_work_group, {'InvalidRequestException', 'ResourceNotFoundException'}, WorkGroup=bucket)

    path = Path(REPORT).absolute()
    try:
        with path.open('xb') as f:
            f.write(saved)
    except FileExistsError:
        check(path.is_file() and path.read_bytes() == saved, 'different local report exists; run in an empty directory')
    check(path.read_bytes() == saved, 'saved file differs from S3 dashboard')
    print('RESULT:', clock(), 'HTML', path.name)
    print('PASS:', clock(), 'raw invoice ledger, SQL groups and visible HTML rows/total match for the same batch')
    print('CLEAN:', clock(), 'bucket (including dashboard and query output), catalog table/database and workgroup absent')


if __name__ == '__main__':
    main()
