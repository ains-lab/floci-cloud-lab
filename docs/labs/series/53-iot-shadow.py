"""Compare desired state with the device's reported sampling interval."""
import json
from contextlib import ExitStack
from floci_lab import begin, call, check, client, missing


def main():
    thing = begin()
    registry, data = client('iot'), client('iot-data')
    key = {'thingName': thing}

    def update(side, seconds):
        patch = {'state': {side: {'sampleSeconds': seconds}}}
        with call(data.update_thing_shadow, **key, payload=json.dumps(patch).encode())['payload'] as body:
            return json.load(body)['version']

    def read():
        with call(data.get_thing_shadow, **key)['payload'] as body:
            doc = json.load(body)
        print('observed: version', doc['version'], 'state', json.dumps(doc['state'], sort_keys=True))
        return doc['version'], doc['state']

    with ExitStack() as cleanup:
        call(registry.create_thing, **key)
        cleanup.callback(call, registry.delete_thing, **key)
        initial = update('reported', 60)
        cleanup.callback(call, data.delete_thing_shadow, **key)
        target = update('desired', 15)
        v, pending = read()
        check(v == target and initial < v and pending['reported'] == {'sampleSeconds': 60}
              and pending['desired'] == pending['delta'] == {'sampleSeconds': 15}, 'unexpected pending state')
        # No device call occurred between the cloud request and the read above.
        acknowledged = update('reported', pending['delta']['sampleSeconds'])
        v, settled = read()
        check(v == acknowledged and target < v and settled['desired'] == settled['reported'] == {'sampleSeconds': 15}
              and not settled.get('delta'), 'shadow has not converged')
        print('RESULT: cloud requested 15 s while device still reported 60 s; after report both are 15 s')
        print('PASS: delta present before the simulated device report and absent or empty after it')
    missing(data.get_thing_shadow, {'ResourceNotFoundException'}, **key)
    missing(registry.describe_thing, {'ResourceNotFoundException'}, **key)
    print('CLEAN: shadow and thing absent')


if __name__ == '__main__':
    main()
