"""Exercise weighted DNS configuration, not DNS answers or live request ratios."""
import time
from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing

name = begin()
dns = client('route53')
domain = name + '.example.'
host = 'gallery.' + domain
addresses = {'stable': '192.0.2.10', 'canary': '192.0.2.20'}

def desired(stable, canary):
    return [{'Name': host, 'Type': 'A', 'SetIdentifier': tag, 'Weight': weight,
             'TTL': 60, 'ResourceRecords': [{'Value': addresses[tag]}]}
            for tag, weight in [('stable', stable), ('canary', canary)]]

def change(zone, action, records):
    batch = [{'Action': action, 'ResourceRecordSet': r} for r in records]
    cid = call(dns.change_resource_record_sets, HostedZoneId=zone,
               ChangeBatch={'Changes': batch})['ChangeInfo']['Id']
    for _ in range(30):
        if call(dns.get_change, Id=cid)['ChangeInfo']['Status'] == 'INSYNC':
            return
        time.sleep(1)
    raise RuntimeError('change not in sync')

def read(zone):
    records = call(dns.list_resource_record_sets, HostedZoneId=zone)['ResourceRecordSets']
    return sorted([r for r in records if r['Name'] == host and r['Type'] == 'A'],
                  key=lambda r: r['SetIdentifier'])

def remove_records(zone):
    records = read(zone)
    if records:
        change(zone, 'DELETE', records)
    check(read(zone) == [], 'lab A records remain')

with ExitStack() as done:
    zone = call(dns.create_hosted_zone, Name=domain, CallerReference=name)['HostedZone']['Id']
    done.callback(call, dns.delete_hosted_zone, Id=zone)
    done.callback(remove_records, zone)
    original = desired(100, 0)
    change(zone, 'CREATE', original)
    before = read(zone)
    check(before == sorted(original, key=lambda r: r['SetIdentifier']), 'baseline differs')
    print('RESULT: initial weights: stable=100, canary=0')
    trial = desired(95, 5)
    change(zone, 'UPSERT', trial)
    check(read(zone) == sorted(trial, key=lambda r: r['SetIdentifier']), 'canary configuration differs')
    print('RESULT: trial weights: stable=95, canary=5; same endpoints and TTL')
    change(zone, 'UPSERT', before)
    check(read(zone) == before, 'rollback differs from recorded baseline')
    print('PASS: rollback restored both original A record sets, including targets, TTL and weights')
missing(dns.get_hosted_zone, {'NoSuchHostedZone'}, Id=zone)
print('CLEAN: lab A records and hosted zone absent')
