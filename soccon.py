import socket
s=socket.socket()
s.settimeout(5)
status=s.connect_ex(("127.0.0.1",80))
if status==0:
    print("Port 80 is open")
else:
    print("Port is closed")
    print(f"Error code:{status}")
if status==10061:
    print("Reason:Connection refused")
elif status==1006:
    print("Reason:Connection timedout")
elif status==10035:
    print("Reason:Operation woould back")
else:
    print("Reason:Unknown")
    
