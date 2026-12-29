# VEX-port-scanner
A simple TCP port scanner in Python with logging

## What it does?
- Asks for target IP and range of ports
- Tries to connect to each port
- Shows open ports on the screen
- saves every result to scan.log with date ,time and IP
  
## How to run
- python scanner.py
    
## Example
- Target IP: 127.0.0.1
- Start port: 443
- End Port: 445
- 445 IS OPEN
  Port 445 is open on Windows because of file sharing (SMB)
  
## Legal
- Only scan computers you own or have clear permission to scan 
