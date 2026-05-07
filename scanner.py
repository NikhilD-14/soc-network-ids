from scapy.all import ARP, Ether, srp
import socket
from datetime import datetime

def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    ip = s.getsockname()[0]
    s.close()
    return ip

local_ip = get_local_ip()
ip_parts = local_ip.split(".")
target_ip = f"{ip_parts[0]}.{ip_parts[1]}.{ip_parts[2]}.1/24"

arp = ARP(pdst=target_ip)
ether = Ether(dst="ff:ff:ff:ff:ff:ff")
packet = ether / arp

result = srp(packet, timeout=3, verbose=0)[0]

# Open log file (append mode)
with open("alerts.log", "a") as log:

    log.write("\n========================\n")
    log.write(f"Scan Time: {datetime.now()}\n")
    log.write(f"Network: {target_ip}\n\n")

    print("\nActive Devices:\n")

    for sent, received in result:
        ip = received.psrc
        mac = received.hwsrc

        print(f"IP: {ip} \t MAC: {mac}")

        log.write(f"IP: {ip}  MAC: {mac}\n")

    log.write("Scan Completed\n")