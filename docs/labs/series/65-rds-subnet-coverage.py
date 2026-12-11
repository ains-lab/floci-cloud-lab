"""Check a DB subnet group's actual AZ coverage against a same-zone candidate pair."""
from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing

name = begin()
ec2, rds = client('ec2'), client('rds')
with ExitStack() as clean:
    vpc = call(ec2.create_vpc, CidrBlock='172.26.0.0/16')['Vpc']['VpcId']
    clean.callback(call, ec2.delete_vpc, VpcId=vpc)
    ids = []
    for i, az in enumerate(('us-east-1a', 'us-east-1a', 'us-east-1b')):
        subnet = call(ec2.create_subnet, VpcId=vpc, AvailabilityZone=az, CidrBlock=f'172.26.{i}.0/24')['Subnet']
        sid = subnet['SubnetId']
        clean.callback(call, ec2.delete_subnet, SubnetId=sid)
        ids.append(sid)
    inventory = call(ec2.describe_subnets, SubnetIds=ids)['Subnets']
    check({s['VpcId'] for s in inventory} == {vpc}, 'candidate subnets are not all in the lab VPC')
    zone = {s['SubnetId']: s['AvailabilityZone'] for s in inventory}
    first, neighbor, other = ids
    candidate = {zone[first], zone[neighbor]}
    check(first != neighbor and candidate == {'us-east-1a'}, 'control pair should cover only one AZ')
    call(rds.create_db_subnet_group, DBSubnetGroupName=name, DBSubnetGroupDescription='Synthetic placement only',
         SubnetIds=[first, other])
    clean.callback(call, rds.delete_db_subnet_group, DBSubnetGroupName=name)
    group, = call(rds.describe_db_subnet_groups, DBSubnetGroupName=name)['DBSubnetGroups']
    members = {s['SubnetIdentifier'] for s in group['Subnets']}
    check(group['DBSubnetGroupName'] == name and members == {first, other}, 'unexpected RDS subnet members')
    coverage = {zone[s] for s in members}
    check(coverage == {'us-east-1a', 'us-east-1b'}, 'saved subnet pair must span two AZs')
    print('RESULT: candidate pair AZs =', sorted(candidate), '; RDS member AZs via EC2 =', sorted(coverage))
    print('PASS: both pairs contain two subnets in one VPC; only the saved pair covers two AZs')
missing(rds.describe_db_subnet_groups, {'DBSubnetGroupNotFoundFault'}, DBSubnetGroupName=name)
check(not call(ec2.describe_subnets, Filters=[{'Name': 'vpc-id', 'Values': [vpc]}])['Subnets'], 'subnets remain')
check(not call(ec2.describe_vpcs, Filters=[{'Name': 'vpc-id', 'Values': [vpc]}])['Vpcs'], 'VPC remains')
print('CLEAN: DB subnet group, three subnets and VPC absent')
