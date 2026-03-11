# 🌐 Network Scanner

A Python-based network scanner that discovers active hosts on a network range, identifies their open ports, and exports a detailed report — built for educational purposes in network security.

---

## 📌 Features

- ✅ Scans full network ranges (e.g. 192.168.1.0/24)
- ✅ Detects active hosts automatically
- ✅ Identifies open ports and running services
- ✅ Resolves hostnames from IP addresses
- ✅ Multi-threaded for fast scanning
- ✅ Exports scan results to a `.txt` report

---

## 🚀 Demo

```
  Enter network range (e.g. 192.168.1.0/24): 192.168.1.0/24

============================================================
             🌐 NETWORK SCANNER
============================================================
  Network  : 192.168.1.0/24
  Total IPs: 254
  Started  : 2024-01-15 15:00:00
============================================================

  Scanning for active hosts...

  [+] Host UP: 192.168.1.1     (router.local)
       └─ Port 80     → HTTP
       └─ Port 443    → HTTPS
  [+] Host UP: 192.168.1.10    (desktop-pc)
       └─ Port 22     → SSH
       └─ Port 3389   → RDP

============================================================
  ✅ Scan Complete!
  Found 2 active host(s) out of 254 scanned.
  💾 Report saved: scan_report_20240115_150045.txt
============================================================
```

---

## 🛠️ Technologies Used

| Tool | Purpose |
|------|---------|
| Python 3 | Core language |
| `socket` | Network connections & hostname resolution |
| `threading` | Parallel host scanning |
| `ipaddress` | Network range parsing |
| `datetime` | Timestamps & report naming |

---

## ⚙️ How to Run

**1. Clone the repository:**
```bash
git clone https://github.com/KareemMohammedAhmedElnady/network-scanner.git
cd network-scanner
```

**2. Run the scanner:**
```bash
python network_scanner.py
```

> No external libraries needed — uses Python standard library only.

---

## 📁 Project Structure

```
network-scanner/
│
├── network_scanner.py        # Main scanner script
├── scan_report_YYYYMMDD.txt  # Auto-generated scan reports
└── README.md                 # Project documentation
```

---

## ⚠️ Legal Disclaimer

This tool is intended for **educational purposes only**.  
Only scan networks you **own** or have **explicit permission** to test.  
Unauthorized network scanning may be illegal in your jurisdiction.

---

## 👨‍💻 Author

**Kareem Mohamed Elnady**  
Communications & Computer Engineering Student  
🔗 [LinkedIn](https://www.linkedin.com/in/kareem-elnady-23bb9a252)  
📧 kareemelnady512@gmail.com

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
