import time
from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing
name=begin();cw=client('cloudwatch');left,right=name+'-errors',name+'-latency';parent=name+'-impact'
def state(alarm,value):call(cw.set_alarm_state,AlarmName=alarm,StateValue=value,StateReason='controlled composite rule test')
def expect(wanted):
    for _ in range(20):
        rows=call(cw.describe_alarms,AlarmNames=[parent],AlarmTypes=['CompositeAlarm'])['CompositeAlarms']
        if rows and rows[0]['StateValue']==wanted:return
        time.sleep(.3)
    raise RuntimeError('composite not '+wanted)
with ExitStack() as done:
    for alarm in (left,right):
        call(cw.put_metric_alarm,AlarmName=alarm,Namespace='Lab/'+name,MetricName=alarm,Period=60,EvaluationPeriods=1,Statistic='Sum',Threshold=1,ComparisonOperator='GreaterThanOrEqualToThreshold',TreatMissingData='ignore',ActionsEnabled=False)
        done.callback(call,cw.delete_alarms,AlarmNames=[alarm]);state(alarm,'OK')
    call(cw.put_composite_alarm,AlarmName=parent,AlarmRule=f'ALARM("{left}") AND ALARM("{right}")',ActionsEnabled=False)
    done.callback(call,cw.delete_alarms,AlarmNames=[parent]);expect('OK')
    state(left,'ALARM');expect('OK');state(right,'ALARM');expect('ALARM');state(left,'OK');expect('OK')
    print('RESULT: errors only=OK; errors and latency=ALARM; latency only=OK')
    print('PASS: composite followed both child states without setting parent directly')
remaining=call(cw.describe_alarms,AlarmNames=[parent,left,right],AlarmTypes=['CompositeAlarm','MetricAlarm'])
check(not remaining.get('CompositeAlarms') and not remaining.get('MetricAlarms'),'alarm remains')
print('CLEAN: composite and both child alarms absent')
