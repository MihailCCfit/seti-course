from ipaddress import ip_network
from itertools import islice
base=ip_network('10.1.0.0/16')
rows=[]
def add(label,net):
    rows.append(';'.join(map(str,[label,net,net.netmask,net[1],net[-2],net.broadcast_address,net.num_addresses-2])))

for task,counts in enumerate([[113,7],[1037,256,65]],1):
    for method in ['FLSM','VLSM']:
        addr=base.network_address
        for h in sorted(counts,reverse=True):
            need=max(counts) if method=='FLSM' else h
            net=ip_network((addr,32-(need+1).bit_length()))
            add(f'{task};{method};{h}',net)
            addr=net.broadcast_address+1

for row in rows: print(row)
