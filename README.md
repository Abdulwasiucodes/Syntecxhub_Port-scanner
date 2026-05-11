# TCP Port Scanner 🔍

## Project Title
**Multithreaded TCP Port Scanner using Python**

---

## Author
**Abdulraufu Wasiu Olamilekan.**

---

## Project Overview

This project is a simple but powerful **TCP Port Scanner** built using Python.  
It is designed to scan a target host and identify **open, closed, or filtered ports** using socket programming and multithreading.

The project demonstrates key cybersecurity and networking concepts such as:
- TCP/IP communication
- Port scanning techniques
- Concurrency (multithreading)
- Exception handling
- Basic network reconnaissance

---

## Features

- Scan a single target host
- Scan a custom range of ports
- Detect open and closed ports
- Multithreaded scanning for faster performance
- Resolve domain names to IP addresses
- Save scan results to a file (`results.txt`)
- Handles network and socket errors gracefully

---

## Technologies Used

- Python 3.x
- Socket Programming (`socket`)
- Multithreading (`threading`)
- Queue System (`queue`)
- Date & Time (`datetime`)
- Command-line arguments (`argparse`)

---

## Installation

### 1. Install Python
Download and install Python from:
https://www.python.org/downloads/

Make sure to check:
✔ Add Python to PATH

---

### 2. Clone or Download Project

```bash
git clone https://github.com/Abdulwasiucodes/Syntecxhub_Port-scanner.git
cd Syntecxhub_Port-scanner
```

---

## How to Run

### Basic Scan
```bash
py scanner.py scanme.nmap.org
```

---

### Scan Custom Port Range
```bash
py scanner.py scanme.nmap.org -sp 20 -ep 100
```

---

### Increase Speed with Threads
```bash
py scanner.py scanme.nmap.org -sp 1 -ep 1000 -t 200
```

---

## Output Example

```text
==================================================
Starting scan on: 45.33.32.156
Scanning ports: 20 - 100
Start Time: 2026-05-11 07:43:21
==================================================

Port 22: OPEN
Port 80: OPEN
Port 25: CLOSED
Port 53: CLOSED

==================================================
Scan completed at: 2026-05-11 07:43:23
==================================================
Results saved to results.txt
```

---

## File Structure

```
Syntecxhub_Port-scanner/
│
├── scanner.py        # Main port scanner script
├── results.txt       # Output results file (auto-generated)
└── README.md         # Project documentation
```

---

## Security Notice ⚠️

This tool is created strictly for **educational purposes and authorized testing only**.

❌ Do NOT scan systems you do not own or have permission to test.  
Unauthorized scanning may be illegal and unethical.

---

## Learning Outcomes

By building this project, I learned:
- How TCP connections work at a low level
- How port scanning tools like Nmap function internally
- How to use threads for faster network scanning
- How to handle real-world network errors in Python

---

## Future Improvements

- Add UDP scanning support
- Add service/banner detection
- Export results as CSV or JSON
- Build GUI version (Tkinter or Web UI)
- Add stealth scanning modes

---

## Conclusion

This project demonstrates a foundational cybersecurity skill: **network reconnaissance through port scanning**.  
It is a stepping stone toward advanced ethical hacking and penetration testing tools.

---