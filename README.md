# 🕵️‍♂️ Python Network Sniffer

A **Python-based network sniffer** that captures and analyzes TCP/IP packets, including HTTP traffic, using Scapy.  
This project is developed as an **internship/educational task**, demonstrating core Python networking concepts, packet handling, and real-time monitoring.

---

## 🚀 Features

- Capture IP and TCP packets in real-time
- Display source and destination addresses and ports
- Detect HTTP requests and print HTTP payloads
- Works on Linux, macOS, and Windows (requires administrator/root privileges)
- Lightweight and easy to run in a terminal

---

## 🛠️ Technologies Used

- **Programming Language:** Python 3.x  
- **Library:** [Scapy](https://scapy.net/)  
- **Concepts Demonstrated:**
  - Network packet capture
  - TCP/IP and HTTP packet analysis
  - Real-time data processing

---

## 📂 Project Structure

python-network-sniffer/
│
├── sniffer.py          # Main Python sniffer program
├── README.md           # Project documentation

---

## ▶️ How to Run the Project

## Prerequisites

- Python 3.6+ installed on your system
- Administrator/root privileges for packet capture
- Install Scapy:
   ```bash
   pip install scapy

 ---

## Steps

1. Clone the repository:

   ```bash
   git clone https://github.com/ali0xhamza/CodeAlpha_Network-Sniffer.git

2. Navigate to the project directory:

   ```bash
   cd CodeAlpha_Network-Sniffer

3. Run the program On Linux/macOS:

   ```bash
   sudo python sniffer.py 

4. Run the program On Window:

   ```bash
   python sniffer.py 

---

## 📖 How It Works

1. Sniffing: Uses Scapy’s sniff() function to capture packets in real-time.
2. Packet Processing: Each packet is processed by a callback function that:
 - Checks for the IP layer and prints source/destination addresses
 - Checks for the TCP layer and prints source/destination ports
 - Checks for Raw data (HTTP) and prints payloads containing HTTP requests
3. Real-Time Display: Packet information is printed live in the terminal for monitoring network traffic.

---

## ⚠️ Notes & Legal Disclaimer

- Only run this tool on networks you own or have explicit permission to monitor.
- Unauthorized packet sniffing is illegal and unethical.
- This project is for educational and internship purposes only.
- Administrator/root privileges are required to capture packets.

---

## 🎯 Project Purpose

This project was developed as an internship task to:
- Practice Python programming in real-world networking scenarios
- Learn packet sniffing, TCP/IP, and HTTP analysis
- Build a console-based tool for network monitoring