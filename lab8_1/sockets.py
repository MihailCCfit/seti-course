import socket,subprocess,os
s=socket.socket();s.bind(('127.0.0.1',0));s.listen()
addr=s.getsockname()
def report():
 print('> netstat -ano | findstr :'+str(addr[1]),flush=True)
 for line in subprocess.check_output(['netstat','-ano']).decode(errors='ignore').splitlines():
  if ':'+str(addr[1])+' ' in line:print(line)
print('Python PID:',os.getpid())
report()
c=socket.create_connection(addr);peer,_=s.accept();report()
peer.close();c.close();s.close()
print('connect_ex after close:',socket.socket().connect_ex(addr))
