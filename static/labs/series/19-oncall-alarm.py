"""An ERROR log becomes a metric sample, an alarm transition and an SNS delivery."""
import json
import time
from contextlib import ExitStack
from datetime import timedelta
from email.utils import parsedate_to_datetime
from urllib.request import urlopen
from floci_lab import ENDPOINT, begin, call, check, client, clock, missing

name = begin()
logs, cw, sns, sqs = (client(s) for s in ('logs', 'cloudwatch', 'sns', 'sqs'))
group, stream = '/lab/gallery/' + name, 'worker'
namespace, metric = 'Lab/Gallery/' + name, 'ThumbnailErrors'
with ExitStack() as done:
    url = call(sqs.create_queue, QueueName=name)['QueueUrl']
    done.callback(call, sqs.delete_queue, QueueUrl=url)
    arn = call(sqs.get_queue_attributes, QueueUrl=url, AttributeNames=['QueueArn'])['Attributes']['QueueArn']
    topic = call(sns.create_topic, Name=name)['TopicArn']
    done.callback(call, sns.delete_topic, TopicArn=topic)
    policy = {'Version': '2012-10-17', 'Statement': [{'Effect': 'Allow', 'Principal': {'Service': 'sns.amazonaws.com'},
              'Action': 'sqs:SendMessage', 'Resource': arn, 'Condition': {'ArnEquals': {'aws:SourceArn': topic}}}]}
    call(sqs.set_queue_attributes, QueueUrl=url, Attributes={'Policy': json.dumps(policy)})
    sub = call(sns.subscribe, TopicArn=topic, Protocol='sqs', Endpoint=arn)['SubscriptionArn']
    done.callback(call, sns.unsubscribe, SubscriptionArn=sub)
    call(logs.create_log_group, logGroupName=group)
    done.callback(call, logs.delete_log_group, logGroupName=group)
    call(logs.create_log_stream, logGroupName=group, logStreamName=stream)
    call(logs.put_metric_filter, logGroupName=group, filterName='count-errors', filterPattern='{ $.level = "ERROR" }',
         metricTransformations=[{'metricNamespace': namespace, 'metricName': metric, 'metricValue': '1'}])
    done.callback(call, logs.delete_metric_filter, logGroupName=group, filterName='count-errors')
    call(cw.put_metric_alarm, AlarmName=name, Namespace=namespace, MetricName=metric, Statistic='Sum', Period=60,
         EvaluationPeriods=1, Threshold=1, ComparisonOperator='GreaterThanOrEqualToThreshold',
         TreatMissingData='notBreaching', AlarmActions=[topic])
    done.callback(call, cw.delete_alarms, AlarmNames=[name])
    # Choose timestamps in a completed minute on the evaluator clock.
    print(clock(), 'GET /_floci/health for evaluator HTTP Date')
    with urlopen(ENDPOINT + '/_floci/health', timeout=5) as resp:
        now = parsedate_to_datetime(resp.headers['Date'])
    event_time = now.replace(second=0, microsecond=0) - timedelta(seconds=15)
    levels = ['INFO', 'ERROR']
    events = [{'timestamp': int(event_time.timestamp()*1000), 'message': json.dumps({'level': level, 'job': name})} for level in levels]
    call(logs.put_log_events, logGroupName=group, logStreamName=stream, logEvents=events)
    deadline = time.monotonic() + 85
    notice = None
    while time.monotonic() < deadline and notice is None:
        for msg in call(sqs.receive_message, QueueUrl=url, WaitTimeSeconds=5).get('Messages', []):
            envelope = json.loads(msg['Body'])
            alarm = json.loads(envelope['Message'])
            check(envelope['TopicArn'] == topic and alarm['AlarmName'] == name and alarm['NewStateValue'] == 'ALARM', 'wrong alarm delivery')
            notice = alarm
            call(sqs.delete_message, QueueUrl=url, ReceiptHandle=msg['ReceiptHandle'])
    check(notice is not None, 'no alarm notification within observation window')
    samples = call(cw.get_metric_statistics, Namespace=namespace, MetricName=metric, StartTime=now-timedelta(minutes=2),
                   EndTime=now+timedelta(minutes=2), Period=60, Statistics=['Sum', 'SampleCount'])['Datapoints']
    check(sum(p['Sum'] for p in samples) == 1 and sum(p['SampleCount'] for p in samples) == 1, 'expected only ERROR to count')
    print('RESULT: input INFO + ERROR; metric Sum=1, SampleCount=1')
    print('RESULT: SNS notification in SQS: matching topic and alarm; NewStateValue=ALARM')
    print('PASS: application only wrote logs; matching metric and downstream alert observed')
check(not call(cw.describe_alarms, AlarmNames=[name])['MetricAlarms'], 'alarm remains')
check(not call(logs.describe_log_groups, logGroupNamePrefix=group)['logGroups'], 'log group remains')
missing(sns.get_topic_attributes, {'NotFound', 'NotFoundException'}, TopicArn=topic)
check(not call(sqs.list_queues, QueueNamePrefix=name).get('QueueUrls'), 'queue remains')
print('CLEAN: alarm, group, topic and queue absent; metric sample subject to retention')
