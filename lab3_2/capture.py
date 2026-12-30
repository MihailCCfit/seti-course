import socket, subprocess, time, pathlib, sys
from pathlib import Path
bin=Path(r'C:\Program Files\Wireshark')
out=Path(__file__).with_name('DNS-repeat.pcapng')
if out.exists(): sys.exit("Move existing DNS-repeat.pcapng before repeating")
server=sys.argv[1] if len(sys.argv)>1 else '100.64.0.1'
with socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as s:
 s.settimeout(4)
 s.connect((server,53))
 ip,port=s.getsockname()
 idx=subprocess.check_output(['powershell','-NoProfile','-Command',f'(Get-NetAdapter -InterfaceIndex (Get-NetIPAddress -IPAddress {ip}).InterfaceIndex).InterfaceGuid'],text=True).strip()
 dev='\\Device\\NPF_'+idx
 print(dev,ip,port)
 filt=f'udp and host {server} and port 53 and port {port} and udp[8:2]=0x4433'
 with subprocess.Popen([bin/'dumpcap.exe','-i',dev,'-p','-f',filt,'-a','duration:6','-w',out]) as cap:
  time.sleep(2)
  s.send(bytes.fromhex('443301000001000000000000')+b'\x08eltex-co\x02ru\0\0\1\0\1')
  print(s.recv(4096).hex())
subprocess.run([bin/'tshark.exe','-n','-r',out],check=True)
