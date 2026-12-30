from pathlib import Path
from subprocess import run

tshark = Path(r'C:\Program Files\Wireshark\tshark.exe')
capture = Path(__file__).with_name('DHCP-repeat.pcapng')
run([tshark, '-n', '-r', capture, '-d', 'udp.port==5067,dhcp', '-Y', 'dhcp', '-V'], check=True)
