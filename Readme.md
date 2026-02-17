# 🔐 Advanced TCP Port Scanner

A multithreaded TCP port scanner built using Python as part of the Syntecxhub Cybersecurity Internship.

This tool scans a target system for open ports, identifies running services, and saves results automatically to a file for analysis.

---

## 🚀 Features

- Multithreaded scanning (fast performance)
- Custom port range selection
- Accepts IP address or domain name
- Service detection for open ports
- Automatic result logging to a text file
- Clean and professional console output
- Scan time measurement

---

## 🛠 Technologies Used

- Python
- Socket Programming
- Threading
- Queue
- Time module

---

## 📌 How It Works

1. The user enters:
   - Target IP or domain
   - Start port
   - End port

2. The scanner:
   - Connects to each port using TCP
   - Detects open ports
   - Identifies associated services
   - Stores results in `scan_results.txt`

---

## ▶️ How to Run

```bash
python port_scanner.py