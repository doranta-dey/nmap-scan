import subprocess    
import re   
import sys   
ip_address = sys.argv[1]

command = ["nmap", "-p-", ip_address, "-sV", "-O"]
result1 = subprocess.run(command, capture_output=True,text=True)

print(result1.stdout)
