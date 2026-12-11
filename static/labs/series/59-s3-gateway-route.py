"""Inspect which route tables are associated with a same-region S3 gateway endpoint."""
from contextlib import ExitStack
from floci_lab import begin, call, check, client

name = begin()
ec2 = client('ec2')
with ExitStack() as clean:
    vpc = call(ec2.create_vpc, CidrBlock='172.26.0.0/16', TagSpecifications=[{'ResourceType':'vpc','Tags':[{'Key':'Name','Value':name}]}])['Vpc']['VpcId']
    clean.callback(call, ec2.delete_vpc, VpcId=vpc)
    tables = []
    for _ in range(2):
        table = call(ec2.create_route_table, VpcId=vpc)['RouteTable']['RouteTableId']
        clean.callback(call, ec2.delete_route_table, RouteTableId=table)
        tables.append(table)
    ep = call(ec2.create_vpc_endpoint, VpcId=vpc, ServiceName='com.amazonaws.us-east-1.s3', VpcEndpointType='Gateway', RouteTableIds=tables[:1])['VpcEndpoint']['VpcEndpointId']
    clean.callback(call, ec2.delete_vpc_endpoints, VpcEndpointIds=[ep])
    def associations():
        endpoint, = call(ec2.describe_vpc_endpoints, VpcEndpointIds=[ep])['VpcEndpoints']
        check((endpoint['VpcId'], endpoint['VpcEndpointType'], endpoint['ServiceName']) == (vpc, 'Gateway', 'com.amazonaws.us-east-1.s3'), 'unexpected endpoint')
        return set(endpoint['RouteTableIds'])
    before = associations()
    call(ec2.modify_vpc_endpoint, VpcEndpointId=ep, AddRouteTableIds=tables[1:])
    after = associations()
    check(before == {tables[0]} and after == set(tables), 'association scope mismatch')
    print('RESULT: associated route tables before:', sorted(before), 'after:', sorted(after))
    print('PASS: the second table was absent until explicitly associated with the same S3 gateway endpoint')
check(not call(ec2.describe_vpcs, Filters=[{'Name':'vpc-id','Values':[vpc]}])['Vpcs'], 'VPC remains')
print('CLEAN: disposable VPC absent after endpoint and route table deletion')
