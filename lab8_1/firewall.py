import socket
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

SERVER = "192.168.77.10"
PORT = 443

def log(*args):
    print(datetime.now().strftime("%H:%M:%S"), *args, flush=True)

def show_sockets():
    print("$ netstat -ntlp  /  netstat -ntp", flush=True)
    for flags in ("-ntlp", "-ntp"):
        for line in subprocess.check_output(["netstat", flags], text=True).splitlines():
            if ":443 " in line and "TIME_WAIT" not in line:
                print(" ".join(line.split()), flush=True)

def server():
    with socket.socket() as listener:
        listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        listener.bind((SERVER, PORT))
        listener.listen(4)
        listener.settimeout(240)
        log("TCP server", listener.getsockname())
        show_sockets()
        conn, (ip, port) = listener.accept()
        with conn:
            log("Accepted", ip, port)
            show_sockets()
            conn.sendall(b"ok")
            conn.settimeout(4)
            conn.recv(1)
        rule = ["INPUT", "-s", ip, "-d", SERVER, "-p", "tcp", "--dport", "443", "-j", "DROP"]
        log("iptables -I", *rule)
        subprocess.run(["iptables", "-I", *rule], check=True)
        try:
            time.sleep(8)
            show_sockets()
            report = subprocess.check_output(["iptables", "-nvxL", "INPUT"], text=True)
            print("Packets / bytes / action / source / destination", flush=True)
            for line in report.splitlines():
                if ip in line and "dpt:443" in line:
                    print(" ".join(line.split()), flush=True)
        finally:
            subprocess.run(["iptables", "-D", *rule], check=True)
            log("Test rule removed")
        listener.settimeout(45)
        conn, peer = listener.accept()
        with conn:
            log("Accepted after rule removal", peer)
            conn.sendall(b"ok")
            conn.settimeout(4)
            conn.recv(1)

def test(stage, retry=False):
    for attempt in range(90 if retry else 1):
        try:
            with socket.create_connection((SERVER, PORT), timeout=3) as sock:
                log(stage, sock.getsockname(), "->", sock.getpeername())
                show_sockets()
                assert sock.recv(2) == b"ok"
                sock.sendall(b"1")
                log(stage, "TCP connection successful")
                return True
        except OSError as err:
            if retry:
                time.sleep(1)
                continue
            log(stage, SERVER, PORT, type(err).__name__, err)
            return False
    raise TimeoutError("Server startup")

if __name__ == "__main__":
    if sys.argv[1] == "server":
        server()
    elif sys.argv[1] == "client":
        test("Before", True)
        time.sleep(2)
        blocked = not test("During DROP")
        time.sleep(6)
        restored = test("After")
        assert blocked and restored
    log("End of test")
