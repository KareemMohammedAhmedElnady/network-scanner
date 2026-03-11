import socket
import threading
import datetime
import ipaddress   # للتعامل مع الـ IP ranges

# ================================================
# 🌐 Network Scanner
# Author: Kareem Mohamed Elnady
# Description: Scans a network range to discover
#              active hosts and their open ports.
# ================================================

COMMON_PORTS = [21, 22, 23, 25, 53, 80, 110, 143, 443, 3306, 3389, 8080]

COMMON_SERVICES = {
    21:   "FTP",
    22:   "SSH",
    23:   "Telnet",
    25:   "SMTP",
    53:   "DNS",
    80:   "HTTP",
    110:  "POP3",
    143:  "IMAP",
    443:  "HTTPS",
    3306: "MySQL",
    3389: "RDP",
    8080: "HTTP-Proxy",
}

active_hosts = []
lock = threading.Lock()


def resolve_hostname(ip):
    """بتحاول تعرف اسم الجهاز من الـ IP"""
    try:
        hostname = socket.gethostbyaddr(str(ip))[0]
        return hostname
    except socket.herror:
        return "Unknown"


def scan_port(ip, port, timeout=0.5):
    """بتتحقق إذا كان البورت مفتوح"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((str(ip), port))
        sock.close()
        return result == 0
    except socket.error:
        return False


def scan_host(ip):
    """
    بتتحقق إذا كان الجهاز شغال (active)
    وبتسكن أشهر البورتات بتاعته.
    """
    open_ports = []

    for port in COMMON_PORTS:
        if scan_port(ip, port):
            service = COMMON_SERVICES.get(port, "Unknown")
            open_ports.append((port, service))

    if open_ports:
        hostname = resolve_hostname(ip)
        with lock:
            active_hosts.append({
                "ip":       str(ip),
                "hostname": hostname,
                "ports":    open_ports
            })
            print(f"  [+] Host UP: {str(ip):<16} ({hostname})")
            for port, service in open_ports:
                print(f"       └─ Port {port:<6} → {service}")


def scan_network(network_range):
    """بتسكن كل الـ IPs في الـ network range"""
    global active_hosts
    active_hosts = []

    try:
        network = ipaddress.IPv4Network(network_range, strict=False)
    except ValueError:
        print("\n  ❌ Invalid network range. Example: 192.168.1.0/24")
        return

    hosts = list(network.hosts())  # كل الـ IPs الممكنة

    print("\n" + "=" * 60)
    print("             🌐 NETWORK SCANNER")
    print("=" * 60)
    print(f"  Network  : {network_range}")
    print(f"  Total IPs: {len(hosts)}")
    print(f"  Started  : {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    print("\n  Scanning for active hosts...\n")

    threads = []

    for ip in hosts:
        t = threading.Thread(target=scan_host, args=(ip,))
        threads.append(t)
        t.start()

        # تشغيل 50 thread في نفس الوقت
        if len(threads) >= 50:
            for t in threads:
                t.join()
            threads = []

    for t in threads:
        t.join()

    # ---- التقرير النهائي ----
    print("\n" + "=" * 60)
    print(f"  ✅ Scan Complete!")
    print(f"  Found {len(active_hosts)} active host(s) out of {len(hosts)} scanned.")

    if active_hosts:
        print("\n  📋 Active Hosts Summary:")
        print("  " + "-" * 45)
        for host in active_hosts:
            print(f"\n  🖥  {host['ip']} ({host['hostname']})")
            for port, service in host['ports']:
                print(f"      Port {port:<6} → {service}")

    # ---- حفظ التقرير ----
    save_report()

    print("\n" + "=" * 60 + "\n")


def save_report():
    """بتحفظ نتائج الـ scan في ملف نصي"""
    if not active_hosts:
        return

    filename = f"scan_report_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

    with open(filename, "w", encoding="utf-8") as f:
        f.write("NETWORK SCAN REPORT\n")
        f.write("=" * 50 + "\n")
        f.write(f"Date: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")

        for host in active_hosts:
            f.write(f"Host: {host['ip']} ({host['hostname']})\n")
            for port, service in host['ports']:
                f.write(f"  Port {port} → {service}\n")
            f.write("\n")

    print(f"\n  💾 Report saved: {filename}")


def main():
    print("\n  Welcome to Network Scanner!")
    print("  ⚠️  Only scan networks you own or have permission to test.\n")

    network = input("  Enter network range (e.g. 192.168.1.0/24): ").strip()

    if not network:
        network = "192.168.1.0/24"
        print(f"  Using default: {network}")

    scan_network(network)


if __name__ == "__main__":
    main()
