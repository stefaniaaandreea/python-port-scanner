import socket
from concurrent.futures import ThreadPoolExecutor

open_ports = []

COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    8080: "HTTP-Alt",
}


def grab_banner(ip, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)
        s.connect((ip, port))

        if port in [80, 8080]:
            s.send(b"HEAD / HTTP/1.1\r\nHost: localhost\r\n\r\n")

        banner = s.recv(1024)
        s.close()
        return banner.decode(errors="ignore").strip()
    except:
        return None


def scan_port(target, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        result = s.connect_ex((target, port))
        s.close()

        if result == 0:
            service = COMMON_PORTS.get(port, "Unknown")
            print(f"Port {port}: OPEN | Service: {service}")

            banner = grab_banner(target, port)
            if banner:
                print(f"  Banner: {banner}")

            open_ports.append(port)
    except:
        pass


target = input("Enter target IP: ")

print(f"\nScanning {target}...\n")

with ThreadPoolExecutor(max_workers=100) as executor:
    for port in range(20, 1025):
        executor.submit(scan_port, target, port)

print("\nScan complete.")
print(f"Open ports found: {open_ports}")