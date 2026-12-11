"""Read back a database ingress rule scoped to the application security group."""
from contextlib import ExitStack
from floci_lab import begin, call, check, client

name = begin()
ec2 = client('ec2')
with ExitStack() as clean:
    vpc = call(ec2.create_vpc, CidrBlock='172.27.0.0/16')['Vpc']['VpcId']
    clean.callback(call, ec2.delete_vpc, VpcId=vpc)
    groups = []
    for suffix in ('app','db'):
        group = call(ec2.create_security_group, GroupName=name+'-'+suffix, Description='synthetic tier', VpcId=vpc)['GroupId']
        clean.callback(call, ec2.delete_security_group, GroupId=group)
        groups.append(group)
    app, db = groups
    def ingress():
        g, = call(ec2.describe_security_groups, GroupIds=[db])['SecurityGroups']
        return g['IpPermissions']
    check(ingress() == [], 'expected empty inbound rules')
    rule = {'IpProtocol':'tcp','FromPort':5432,'ToPort':5432,'UserIdGroupPairs':[{'GroupId':app}]}
    call(ec2.authorize_security_group_ingress, GroupId=db, IpPermissions=[rule])
    clean.callback(call, ec2.revoke_security_group_ingress, GroupId=db, IpPermissions=[rule])
    saved, = ingress()
    check((saved['IpProtocol'], saved['FromPort'], saved['ToPort']) == ('tcp',5432,5432) and
          [p['GroupId'] for p in saved['UserIdGroupPairs']] == [app] and
          not any(saved.get(k) for k in ('IpRanges','Ipv6Ranges','PrefixListIds')), 'unexpected inbound source')
    print('RESULT: DB inbound rules 0 -> 1; TCP 5432 source group',app,'; no CIDR sources')
    print('PASS: only the application group is named by the database inbound rule')
check(not call(ec2.describe_vpcs, Filters=[{'Name':'vpc-id','Values':[vpc]}])['Vpcs'], 'VPC remains')
print('CLEAN: disposable VPC absent after rule and group removal')
