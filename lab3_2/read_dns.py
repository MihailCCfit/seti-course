from scapy.all import rdpcap, DNS, UDP, IP
from pathlib import Path
a,b=rdpcap(str(Path(__file__).with_name('DNS-repeat.pcapng')))
for p in (a,b):
    u=p[UDP]
    print(f'{p[IP].src}:{u.sport} -> {p[IP].dst}:{u.dport}')
    print(f'  ID={p[DNS].id:#06x}  QR={p[DNS].qr}  DNS={len(p[DNS])} bytes')
assert a[DNS].id==b[DNS].id
print(a[DNS].qd[0].qname.decode(),b[DNS].an[0].rdata)
print(f'RTT = {float(b.time-a.time)*1000:.2f} ms')
