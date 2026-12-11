"""Compare an ALB listener's default forward action with a path-specific rule."""
from contextlib import ExitStack
from floci_lab import begin, call, check, client

name = begin()
ec2, elb = client('ec2'), client('elbv2')
subnets = call(ec2.describe_subnets, Filters=[{'Name': 'default-for-az', 'Values': ['true']}])['Subnets']
a, b = (next(s for s in subnets if s['AvailabilityZone'] == az) for az in ('us-east-1a', 'us-east-1b'))
check(a['VpcId'] == b['VpcId'], 'expected two default subnets in the same VPC')
with ExitStack() as clean:
    groups = []
    for suffix in ('web', 'proof'):
        group, = call(elb.create_target_group, Name=name+'-'+suffix, VpcId=a['VpcId'],
                      TargetType='ip', Protocol='HTTP', Port=8080)['TargetGroups']
        arn = group['TargetGroupArn']
        clean.callback(call, elb.delete_target_group, TargetGroupArn=arn)
        groups.append(arn)
    web, proof = groups
    lb, = call(elb.create_load_balancer, Name=name, Type='application', Scheme='internal',
               Subnets=[a['SubnetId'], b['SubnetId']])['LoadBalancers']
    lb_arn = lb['LoadBalancerArn']
    clean.callback(call, elb.delete_load_balancer, LoadBalancerArn=lb_arn)
    listener, = call(elb.create_listener, LoadBalancerArn=lb_arn, Protocol='HTTP', Port=18063,
                     DefaultActions=[{'Type': 'forward', 'TargetGroupArn': web}])['Listeners']
    listener_arn = listener['ListenerArn']
    clean.callback(call, elb.delete_listener, ListenerArn=listener_arn)
    default, = call(elb.describe_rules, ListenerArn=listener_arn)['Rules']
    check(default['IsDefault'] and default['Actions'][0]['TargetGroupArn'] == web, 'wrong baseline')
    with ExitStack() as rules:
        custom, = call(elb.create_rule, ListenerArn=listener_arn, Priority=10,
                       Conditions=[{'Field': 'path-pattern', 'Values': ['/proof/*']}],
                       Actions=[{'Type': 'forward', 'TargetGroupArn': proof}])['Rules']
        rules.callback(call, elb.delete_rule, RuleArn=custom['RuleArn'])
        saved = {r['Priority']: r for r in call(elb.describe_rules, ListenerArn=listener_arn)['Rules']}
        check(set(saved) == {'10', 'default'}, 'unexpected rule priorities')
        route, fallback = saved['10'], saved['default']
        cond, = route['Conditions']
        paths = cond.get('PathPatternConfig', {}).get('Values') or cond.get('Values')
        check(not route['IsDefault'] and cond['Field'] == 'path-pattern' and paths == ['/proof/*'], 'wrong match')
        for rule, target in ((route, proof), (fallback, web)):
            action, = rule['Actions']
            check((action['Type'], action['TargetGroupArn']) == ('forward', target), 'wrong forward action')
        check(fallback['RuleArn'] == default['RuleArn'] and fallback['IsDefault'], 'default rule changed')
        print('RESULT: priority 10 /proof/* ->', proof, '; default ->', web)
        print('PASS: the new path rule and the unchanged default name different target groups')
    remaining, = call(elb.describe_rules, ListenerArn=listener_arn)['Rules']
    check(remaining['RuleArn'] == default['RuleArn'], 'custom rule still present')
check(lb_arn not in {x['LoadBalancerArn'] for x in call(elb.describe_load_balancers)['LoadBalancers']}, 'ALB remains')
check(set(groups).isdisjoint(x['TargetGroupArn'] for x in call(elb.describe_target_groups)['TargetGroups']), 'group remains')
print('CLEAN: custom rule absent before listener removal; ALB and both target groups absent')
