import socket
import threading
from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

target = input(Fore.CYAN + "Enter Target IP or Hostname: ")

print(Fore.BLUE + f"\nFast Scanning (Ports 1 - 10000): {target}")
print(Fore.BLUE + "-" * 60)

common_ports = {
    21: "FTP",
    22: "SSH",
    23: "TELNET",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    135: "RPC",
    139: "NetBIOS",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3306: "MySQL",
    3389: "RDP"
}

def scan_port(port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex((target, port))

        if result == 0:
            service = common_ports.get(port, "Unknown Service")

            # Banner grabbing
            try:
                sock.send(b"Hello\r\n")
                banner = sock.recv(1024).decode().strip()
            except:
                banner = "No banner"

            print(Fore.GREEN + f"[OPEN] Port {port} --> {service} | Banner: {banner}")

        sock.close()
    except:
        pass


# THREADING FOR FAST SCANNING (MAIN CHANGE HERE)
threads = []

for port in range(1, 10001):   # SCAN PORTS FROM 1 TO 10000
    t = threading.Thread(target=scan_port, args=(port,))
    threads.append(t)
    t.start()

# Wait for all threads
for t in threads:
    t.join()

print(Fore.MAGENTA + "\nScan Complete! (1 - 10000)")
