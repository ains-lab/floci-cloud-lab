"""Only exercise staging labels with disposable non-credential data."""
import json
from contextlib import ExitStack
from floci_lab import begin, call, check, client, clock, missing

sm = client('secretsmanager')
name = '/lab/gallery/' + begin()

def value(revision):
    return json.dumps({'component': 'thumbnail', 'revision': revision})

def stage(label=None):
    args = {'VersionStage': label} if label else {}
    r = call(sm.get_secret_value, SecretId=name, **args)
    return r['VersionId'], json.loads(r['SecretString'])

with ExitStack() as done:
    # Never pass SecretString through the argument-printing common logger.
    print(clock(), 'create_secret Name=', name, '; value omitted')
    old = sm.create_secret(Name=name, SecretString=value(1))['VersionId']
    done.callback(call, sm.delete_secret, SecretId=name, ForceDeleteWithoutRecovery=True)
    print(clock(), 'put_secret_value VersionStages=[AWSPENDING]; value omitted')
    candidate = sm.put_secret_value(SecretId=name, SecretString=value(2), VersionStages=['AWSPENDING'])['VersionId']
    check(old != candidate and stage() == (old, json.loads(value(1))), 'candidate exposed before promotion')
    vid, document = stage('AWSPENDING')
    check(vid == candidate and document == {'component': 'thumbnail', 'revision': 2}, 'candidate invalid')
    print('RESULT: candidate validated; default read still returns revision 1')
    call(sm.update_secret_version_stage, SecretId=name, VersionStage='AWSCURRENT',
         MoveToVersionId=candidate, RemoveFromVersionId=old)
    check(stage() == (candidate, json.loads(value(2))), 'default did not switch')
    check(stage('AWSPREVIOUS') == (old, json.loads(value(1))), 'previous version unavailable')
    print('RESULT: default read = revision 2; previous read = revision 1')
    print('PASS: staging the candidate did not publish it; moving the current label did')
missing(sm.describe_secret, {'ResourceNotFoundException'}, SecretId=name)
print('CLEAN: disposable secret absent')
