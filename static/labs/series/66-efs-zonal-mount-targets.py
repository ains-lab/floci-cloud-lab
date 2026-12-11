"""Count AZ-local mount targets for one EFS file system without mounting it."""
from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing

name = begin()
ec2, efs = client('ec2'), client('efs')
subnets = call(ec2.describe_subnets, Filters=[{'Name': 'default-for-az', 'Values': ['true']}])['Subnets']
a, b = (next(s for s in subnets if s['AvailabilityZone'] == az) for az in ('us-east-1a', 'us-east-1b'))
check(a['VpcId'] == b['VpcId'], 'need one VPC for both mount targets')
zone = {s['SubnetId']: s['AvailabilityZone'] for s in (a, b)}
with ExitStack() as clean:
    fs = call(efs.create_file_system, CreationToken=name, Encrypted=True, Tags=[{'Key': 'Name', 'Value': name}])['FileSystemId']
    clean.callback(call, efs.delete_file_system, FileSystemId=fs)
    with ExitStack() as targets:
        expected = {}
        for subnet in (a, b):
            sid = subnet['SubnetId']
            mt = call(efs.create_mount_target, FileSystemId=fs, SubnetId=sid)['MountTargetId']
            targets.callback(call, efs.delete_mount_target, MountTargetId=mt)
            expected[mt] = sid
            rows = call(efs.describe_mount_targets, FileSystemId=fs)['MountTargets']
            observed = {r['MountTargetId']: r['SubnetId'] for r in rows}
            check(observed == expected and all(r['FileSystemId'] == fs for r in rows), 'unexpected target membership')
            covered = sorted(zone[s] for s in observed.values())
            print('RESULT:', fs, '; mount targets =', len(rows), '; subnet AZs =', covered)
        check(covered == ['us-east-1a', 'us-east-1b'], 'second target did not add a distinct AZ')
        print('PASS: the second mount target adds a second AZ without changing the file system ID')
    check(not call(efs.describe_mount_targets, FileSystemId=fs)['MountTargets'], 'mount targets remain')
missing(efs.describe_file_systems, {'FileSystemNotFound'}, FileSystemId=fs)
print('CLEAN: mount target list empty before file system deletion; file system absent')
