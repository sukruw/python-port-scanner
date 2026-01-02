import socket

target = input("Hedef IP veya domain: ")
start_port = 1
end_port = 1024

print(f"\n{target} için port taraması başlıyor...\n")

for port in range(start_port, end_port + 1):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)

    result = s.connect_ex((target, port))
    if result == 0:
        print(f"[+] Port {port} AÇIK")

    s.close()

print("\nTarama bitti.")
