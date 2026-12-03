import socket 
import ipaddress
import errno
import time

open_ports = 0
closed_ports = 0
timed_out_ports = 0
unknown_error_ports = 0

while True:
   try:
     target = input("Enter the target IP address: ") 
     ipaddress.IPv4Address(target)
     break

   except ValueError:
        print("Invalid IP address. Please enter a valid IP address.")

while True: 
 try:
    start_port = int(input("Enter the Start port number to scan: "))
    end_port = int(input("Enter the End port number to scan: "))
    

    if start_port < 1 or end_port > 65535:
        print("Invalid port range. Please enter ports between 1 and 65535.")

        continue
    elif start_port > end_port:
        print("Invalid port range. Please enter a valid port range.")

        continue
    
    break 

 except ValueError:
    print("Invalid input. Please enter valid port numbers.")     

total_ports = end_port - start_port + 1

start_time = time.perf_counter()
print(f"Target IP address: {target}")
for port in range(start_port, end_port + 1):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(3)
    result = sock.connect_ex((target, port))
    
    if result == 0:
       open_ports += 1
       try:
         service = socket.getservbyport(port,"tcp")
         
        
       except OSError:
            service = "Unknown"
       print(f"Port {port} is open - Service: {service}") 
          
    elif result in (errno.ECONNREFUSED, 10061):
       print(f"Port {port} is closed")
       closed_ports += 1
    elif result in (errno.ETIMEDOUT, 10060):
       print(f"Port {port} timed out")
       timed_out_ports += 1
    else:
       print(f"Port {port} - Unknown error occurred: {result}")   
       unknown_error_ports += 1

    sock.close() 

end_time = time.perf_counter()
total_time = end_time - start_time

print(f"Total ports scanned: {total_ports}")
print(f"Scanning completed in {total_time:.2f} seconds.")
print(f"Open ports: {open_ports}")
print(f"Closed ports: {closed_ports}")
print(f"Timed out ports: {timed_out_ports}")
print(f"Unknown error ports: {unknown_error_ports}")



