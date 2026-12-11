"""Inspect independent capacity, IOPS and throughput settings on two gp3 volumes."""
from contextlib import ExitStack
from floci_lab import begin, call, client, check

name = begin()
ec2 = client('ec2'); ids = []; actual = []
with ExitStack() as clean:
    for iops, mbps in ((3000,125),(6000,250)):
        volume = call(ec2.create_volume, AvailabilityZone='us-east-1a', VolumeType='gp3', Size=32, Iops=iops, Throughput=mbps, TagSpecifications=[{'ResourceType':'volume','Tags':[{'Key':'Name','Value':name}]}])['VolumeId']
        ids.append(volume); clean.callback(call, ec2.delete_volume, VolumeId=volume)
        saved, = call(ec2.describe_volumes, VolumeIds=[volume])['Volumes']
        actual.append((saved['VolumeType'],saved['Size'],saved['Iops'],saved['Throughput']))
    check(actual == [('gp3',32,3000,125),('gp3',32,6000,250)], 'size/performance config mismatch')
    print('RESULT: volume type, GiB, configured IOPS and MiB/s:', actual)
    print('PASS: higher configured performance without changing storage size')
check(not call(ec2.describe_volumes, Filters=[{'Name':'volume-id','Values':ids}])['Volumes'], 'volume remains')
print('CLEAN: both volumes absent')
