"""Stage a two-zone Auto Scaling group without requesting any instances."""
from contextlib import ExitStack
from floci_lab import begin, call, check, client

name = begin()
ec2, asg = client('ec2'), client('autoscaling')
zones = {'us-east-1a', 'us-east-1b'}
subnets = call(ec2.describe_subnets, Filters=[{'Name': 'default-for-az', 'Values': ['true']}])['Subnets']
selected = [s for s in subnets if s['AvailabilityZone'] in zones]
check(len(selected) == 2 and {s['AvailabilityZone'] for s in selected} == zones
      and len({s['VpcId'] for s in selected}) == 1, 'need two default subnets in distinct AZs of one VPC')
ids = {s['SubnetId'] for s in selected}
with ExitStack() as clean:
    template = call(ec2.create_launch_template, LaunchTemplateName=name,
                    LaunchTemplateData={'ImageId': 'ami-0abcdef1234567891', 'InstanceType': 't3.micro'})['LaunchTemplate']
    tid = template['LaunchTemplateId']
    clean.callback(call, ec2.delete_launch_template, LaunchTemplateId=tid)
    call(asg.create_auto_scaling_group, AutoScalingGroupName=name, LaunchTemplate={'LaunchTemplateId': tid, 'Version': '1'},
         VPCZoneIdentifier=','.join(sorted(ids)), MinSize=0, DesiredCapacity=0, MaxSize=0)
    clean.callback(call, asg.delete_auto_scaling_group, AutoScalingGroupName=name)
    for cap in (0, 4):
        if cap:
            call(asg.update_auto_scaling_group, AutoScalingGroupName=name, MaxSize=cap)
        group, = call(asg.describe_auto_scaling_groups, AutoScalingGroupNames=[name])['AutoScalingGroups']
        size = (group['MinSize'], group['DesiredCapacity'], group['MaxSize'])
        check(size == (0, 0, cap) and not group['Instances'], 'unexpected capacity or members')
        check(set(group['VPCZoneIdentifier'].split(',')) == ids and set(group['AvailabilityZones']) == zones,
              'placement changed')
        lt = group['LaunchTemplate']
        check((lt['LaunchTemplateId'], lt['Version']) == (tid, '1'), 'wrong template or version')
        print('RESULT: min/desired/max =', size, '; members =', len(group['Instances']), '; AZs =', sorted(zones))
    print('PASS: raising only the ceiling preserved zero desired capacity, two zones and template version 1')
check(not call(asg.describe_auto_scaling_groups, AutoScalingGroupNames=[name])['AutoScalingGroups'], 'ASG remains')
templates = call(ec2.describe_launch_templates, Filters=[{'Name': 'launch-template-name', 'Values': [name]}])['LaunchTemplates']
check(tid not in {t['LaunchTemplateId'] for t in templates}, 'template remains')
print('CLEAN: group and launch template absent; default subnets left in place')
