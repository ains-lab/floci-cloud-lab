"""Compare the scan ceiling recorded on two separate Athena workgroups."""
from contextlib import ExitStack
from floci_lab import begin, call, client, check, missing

name = begin()
athena = client('athena'); caps = []
with ExitStack() as clean:
    for group, config in [(name+'-base',{}), (name+'-cap',{'BytesScannedCutoffPerQuery':20971520})]:
        call(athena.create_work_group, Name=group, Configuration=config)
        clean.callback(call, athena.delete_work_group, WorkGroup=group)
        stored = call(athena.get_work_group, WorkGroup=group)['WorkGroup']
        check(stored['Name'] == group and stored['State'] == 'ENABLED', 'unexpected group')
        caps.append(stored['Configuration'].get('BytesScannedCutoffPerQuery'))
    check(caps == [None,20971520], 'per-query scan limit mismatch')
    print('RESULT: per-query byte ceilings, baseline vs limited workgroup:',caps)
    print('PASS: only the limited workgroup stores a 20 MiB per-query cutoff')
for group in (name+'-base', name+'-cap'):
    missing(athena.get_work_group, {'InvalidRequestException','ResourceNotFoundException'}, WorkGroup=group)
print('CLEAN: both workgroups absent')
