import json,time
from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing
name=begin(); ssm=client('ssm'); logs=client('logs');path='/lab/photos/'+name+'/max-width';group='/lab/photos/'+name
with ExitStack() as done:
    call(ssm.put_parameter,Name=path,Type='String',Value='320',Overwrite=False);done.callback(call,ssm.delete_parameter,Name=path)
    width=call(ssm.get_parameter,Name=path)['Parameter']['Value'];check(width=='320','wrong width');print('parameter width:',width)
    call(logs.create_log_group,logGroupName=group);done.callback(call,logs.delete_log_group,logGroupName=group)
    call(logs.create_log_stream,logGroupName=group,logStreamName='worker');now=int(time.time()*1000)
    target={'requestId':name,'width':int(width)}
    call(logs.put_log_events,logGroupName=group,logStreamName='worker',logEvents=[{'timestamp':now-1,'message':json.dumps({'requestId':'other','width':64})},{'timestamp':now,'message':json.dumps(target)}])
    def records(**filters):
        return [json.loads(e['message']) for e in call(logs.filter_log_events,logGroupName=group,**filters)['events']]
    check(len(records())==2,'expected two stored events');hits=records(filterPattern='"'+name+'"');print('filtered:',hits)
    check(hits==[target],'wrong filtered result');print('PASS: two events stored; one matching request with width 320')
missing(ssm.get_parameter,{'ParameterNotFound'},Name=path)
check(not call(logs.describe_log_groups,logGroupNamePrefix=group)['logGroups'],'group remains');print('CLEAN: parameter and log group absent')
