# Basic Network Sniffer

## Project Overview
Basic Network Sniffer is a Python-based network monitoring tool developed using the Scapy library. It captures live network packets and displays important packet information for educational and network analysis purposes.

## Features
- Captures live network traffic.
- Displays source IP address.
- Displays destination IP address.
- Identifies network protocols such as TCP, UDP, and ICMP.
- Displays source and destination port numbers when available.
- Displays packet payload previews when available.

## Technologies Used
- Python 3
- Scapy
- Kali Linux
- WSL 2

## Installation

Install Scapy:

```bash
sudo apt update
sudo apt install python3-scapy -y
```

## How to Run

Navigate to the project directory:

```bash
cd ~/CodeAlpha_BasicNetworkSniffer
```

Run the sniffer:

```bash
sudo python3 sniffer.py
```

Press `CTRL + C` to stop packet capturing.

## Sample Output

```text
========== PACKET CAPTURED ==========
Source IP      : 142.250.182.78
Destination IP : 172.20.111.248
Protocol       : ICMP
====================================
```

## Learning Outcomes
- Understanding network packet structures.
- Learning IP addressing and protocols.
- Understanding live network traffic monitoring.
- Practical experience with Python and Scapy.

## Disclaimer
This project is intended for educational purposes. Capture network traffic only on networks and devices you own or have permission to monitor.

## Developed For
CodeAlpha Cyber Security Internship
