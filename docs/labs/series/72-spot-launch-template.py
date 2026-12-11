"""Change only the batch purchase option; do not start an instance."""
from floci_lab import begin, call, check, client

name = begin()
ec2 = client('ec2')
template = call(ec2.create_launch_template, LaunchTemplateName=name, LaunchTemplateData={'InstanceType':'m5.large'})['LaunchTemplate']
lid = template['LaunchTemplateId']
try:
    call(ec2.create_launch_template_version, LaunchTemplateId=lid, SourceVersion='1', LaunchTemplateData={'InstanceMarketOptions':{'MarketType':'spot'}})
    versions = call(ec2.describe_launch_template_versions, LaunchTemplateId=lid, Versions=['1','2'])['LaunchTemplateVersions']
    data = {v['VersionNumber']: v['LaunchTemplateData'] for v in versions}
    check(set(data) == {1,2} and data[1]['InstanceType'] == data[2]['InstanceType'] == 'm5.large' and not data[1].get('InstanceMarketOptions')
          and data[2]['InstanceMarketOptions']['MarketType'] == 'spot', 'purchase configuration mismatch')
    default, = call(ec2.describe_launch_templates, LaunchTemplateIds=[lid])['LaunchTemplates']
    check(default['DefaultVersionNumber'] == 1 and default['LatestVersionNumber'] == 2, 'unexpected default version')
    print('RESULT: same instance type; v1 default market, v2 Spot; default version remains',default['DefaultVersionNumber'])
    print('PASS: batch may explicitly choose Spot v2 without modifying the original template version')
finally:
    call(ec2.delete_launch_template, LaunchTemplateId=lid)
check(not call(ec2.describe_launch_templates, Filters=[{'Name':'launch-template-name','Values':[name]}])['LaunchTemplates'], 'template remains')
print('CLEAN: launch template absent; no instances were requested')
