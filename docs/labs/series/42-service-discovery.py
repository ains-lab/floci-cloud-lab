import time
from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing
import os
# DiscoverInstances normally prefixes the hostname with data-. Keep this lab on loopback.
os.environ['AWS_DISABLE_HOST_PREFIX_INJECTION'] = 'true'
name=begin();cm=client('servicediscovery')
check(cm.meta.config.inject_host_prefix is False, 'use the SDK version in this lesson')
def op(response):
    for _ in range(30):
        result=call(cm.get_operation,OperationId=response['OperationId'])['Operation']
        if result['Status']=='SUCCESS':return result
        check(result['Status']!='FAIL','Cloud Map operation failed');time.sleep(.3)
    raise RuntimeError('Cloud Map operation timed out')
def lookup():
    rows=call(cm.discover_instances,NamespaceName=name,ServiceName='thumbnail',HealthStatus='ALL')['Instances']
    return {row['InstanceId']:row['Attributes']['pool'] for row in rows}
def drop(sid,inst):op(call(cm.deregister_instance,ServiceId=sid,InstanceId=inst))
with ExitStack() as done:
    ns=op(call(cm.create_http_namespace,Name=name))['Targets']['NAMESPACE'];done.callback(lambda:op(call(cm.delete_namespace,Id=ns)))
    sid=call(cm.create_service,Name='thumbnail',NamespaceId=ns)['Service']['Id'];done.callback(call,cm.delete_service,Id=sid)
    for inst,pool in [('worker-a','small'),('worker-b','large')]:
        op(call(cm.register_instance,ServiceId=sid,InstanceId=inst,Attributes={'pool':pool}));
        if inst=='worker-a':done.callback(drop,sid,inst)
    try:check(lookup()=={'worker-a':'small','worker-b':'large'},'initial discovery differs')
    finally:drop(sid,'worker-b')
    check(lookup()=={'worker-a':'small'},'retired worker still returned')
    print('RESULT: both worker attributes discovered; after deregistration only worker-a remains')
    print('PASS: unchanged service name resolved to the updated instance set')
missing(cm.get_service,{'ServiceNotFound'},Id=sid);missing(cm.get_namespace,{'NamespaceNotFound'},Id=ns)
print('CLEAN: registered instances removed, service and HTTP namespace absent')
