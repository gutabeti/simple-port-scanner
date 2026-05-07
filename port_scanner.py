import socket

print("=== SIMPLE PORT SCANNER ===")

target = input("Enter target IP or website: ")

try:
    target_ip = socket.gethostbyname(target)

    print(f"\nScanning target: {target}")
    print(f"Resolved IP: {target_ip}\n")

    ports = [20, 21, 22, 23, 25, 53, 80, 110, 135, 139, 143, 443]

    for port in ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        s.settimeout(1)

        result = s.connect_ex((target_ip, port))

        if result == 0:
            print(f"[OPEN] Port {port}")

        s.close()

    print("\nScan complete.")

except socket.gaierror:
    print("Hostname could not be resolved.")