import sys
import ipaddress
from scapy.all import ARP, Ether, srp


def resolve_mac(ip):
    arp_request = ARP(pdst=str(ip))
    broadcast = Ether(dst="ff:ff:ff:ff:ff:ff")

    packet = broadcast / arp_request

    answered, unanswered = srp(packet, timeout=1, verbose=False)

    if answered:
        return answered[0][1].hwsrc

    return None


def main():

    if len(sys.argv) != 2:
        print("Usage: python3 arp_scan.py <network>")
        sys.exit(1)

    network_input = sys.argv[1]

    try:
        network = ipaddress.ip_network(network_input, strict=False)
    except ValueError:
        print("Invalid network address")
        sys.exit(1)

    active_hosts = []

    print("\nIP Address\t\tMAC Address")
    print("------------------------------------------------")

    for ip in network.hosts():

        mac = resolve_mac(ip)

        if mac:
            print(f"{ip}\t\t{mac}")
            active_hosts.append((str(ip), mac))

    print("------------------------------------------------")
    print(f"Total active hosts: {len(active_hosts)}")


if __name__ == "__main__":
    main()