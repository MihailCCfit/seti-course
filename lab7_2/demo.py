"""Local DHCP payload demonstration. No adapter changes or external traffic."""
import socket, subprocess, time, struct
from pathlib import Path
bin=Path(r'C:\Program Files\Wireshark')
out=Path(__file__).with_name('DHCP-repeat.pcapng')
if out.exists(): raise SystemExit('Rename DHCP-repeat.pcapng before repeating')
def message(kind):
    reply=kind in (2,5)
    ip=socket.inet_aton
    client=ip('192.0.2.40')
    server=ip('192.0.2.1')
    data=bytearray(236)
    struct.pack_into('!BBBBI',data,0,2 if reply else 1,1,6,0,0x12345678)
    data[28:34]=bytes.fromhex('020000000001')
    if reply:data[16:20]=client
    data+=bytes.fromhex('638253633501')+bytes([kind])
    if kind==3:data+=bytes([50,4])+client
    if kind!=1:data+=bytes([54,4])+server
    if reply:data+=bytes([51,4])+struct.pack('!I',3600)
    return bytes(data)+b'\xff'
with socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as c, socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as s:
    for sock,port in [(c,5068),(s,5067)]:
        sock.bind(('127.0.0.1',port))
        sock.settimeout(2)
    with subprocess.Popen([bin/'dumpcap.exe','-i',r'\Device\NPF_Loopback','-p','-f','udp and host 127.0.0.1 and port 5067 and port 5068','-a','duration:5','-w',out]) as cap:
        time.sleep(2)
        if cap.poll() is not None: raise RuntimeError('Capture failed')
        for kind in [1,2,3,5]:
            tx,rx=(s,c) if kind in (2,5) else (c,s)
            data=message(kind)
            tx.sendto(data,rx.getsockname())
            received,addr=rx.recvfrom(512)
            assert received==data
            time.sleep(.1)
subprocess.run([bin/'tshark.exe','-n','-r',out,'-d','udp.port==5067,dhcp'],check=True)
