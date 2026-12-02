import socket

print("Banner Grabber Example") #Version Finder

target_url = "scanme.nmap.org" #Legal to scan
target_ip = socket.gethostbyname(target_url) 

ports = [20,21,22,24,25,80,443,8080]
for port in ports:
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(3)
            s.connect((target_ip, port))
            print(f"Port {port} is open")
            
            version = s.recv(1024).decode().strip()
            print(f"Version from Port {port} is {version}")


    except socket.timeout:
        print("Timeout")

    except socket.error:
        print("Connection error")
