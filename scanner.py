import socket
import time
target = input("Target IP:")
start = int(input("Start Port:"))
end = int(input("End Port:"))
log = open("scan.log", "a")
for port in range(start, end + 1):
    s = socket.socket()
    s.settimeout(1)
    result = s.connect_ex((target, port))
    if result == 0:
        print(time.ctime(), target, port, "is OPEN", file=log)
        print(port, "IS OPEN")
    else:
        print(time.ctime(), target, port, "is NOT OPEN", file=log)
    s.close()
log.close()
