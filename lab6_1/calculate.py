from ipaddress import ip_network
from itertools import islice
base=ip_network('10.1.0.0/16')
rows=[]
def add(label,net):
    rows.append(';'.join(map(str,[label,net,net.netmask,net[1],net[-2],net.broadcast_address,net.num_addresses-2])))
for label,h in zip(["1а","1б","2а","2б"],[5, 100, 25, 300]):
    prefix=16+(h-1).bit_length()
    for net in islice(base.subnets(new_prefix=prefix),h): add(label,net)

for row in rows: print(row)
