from ipaddress import ip_interface
pc=ip_interface('10.1.0.10/26')
for dest in ['10.1.0.21','10.1.1.37']:
    target=ip_interface(dest+'/26')
    print(dest,target.network,'direct' if target.network==pc.network else 'via 10.1.0.1')
print('R2:',ip_interface('10.1.1.37/27').network)
