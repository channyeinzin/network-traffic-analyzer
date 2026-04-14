# Network Traffic Analyzer

**Author:** Chan Nyein Zin

## Project Title
Network Traffic Analyzer Using Python, Wireshark, TShark, and Splunk

## Project Description
The Network Traffic Analyzer is designed to capture, analyze, and visualize network traffic in real time. Leveraging Python 3.12+ and network security technologies, this platform utilizes PyShark for packet analysis, TShark for packet capturing, and Splunk for data visualization and alerting. The system employs traffic analysis and anomaly detection techniques to help security professionals and enthusiasts monitor network activity, detect suspicious behavior, and respond to potential threats — enhancing overall network security visibility.

The project also includes a simulated DoS attack scenario using Slowloris to generate realistic malicious traffic, which is then captured, analyzed, and visualized on a live Splunk dashboard.

## Features
- Capture live network traffic using Wireshark/TShark
- Parse and analyze .pcap files using Python and PyShark
- Detect suspicious IPs based on packet volume thresholds
- Simulate DoS attacks using Slowloris for realistic traffic generation
- Send analyzed data to Splunk via HTTP Event Collector (HEC)
- Visualize results on a real-time Splunk dashboard
- Monitor system performance during attacks using Netdata

## Requirements

**Software:**
- Python 3.12+: Main programming language for backend analysis
- Wireshark/TShark: Used for capturing network packets and saving as .pcap files
- Splunk Enterprise 9.2.1+: Used for data ingestion, visualization, and alerting
- Netdata: Used for real-time system and network performance monitoring
- nginx: Web server used as the target for DoS simulation

## Technical Specification

**Data Handling:** Python with PyShark for reading and analyzing .pcap capture files

**Anomaly Detection:** Custom threshold-based detection for identifying suspicious IPs (>10 packets flagged as suspicious)

**Libraries and Frameworks:**
- `pyshark`: Reads and parses .pcap capture files for packet-level analysis
- `collections.Counter`: Efficiently counts and ranks IP addresses by packet volume
- `requests`: Sends analyzed data to Splunk via HTTP Event Collector (HEC)
- `tshark`: Backend packet dissector used by PyShark for deep packet inspection
- `slowloris`: Simulates a DoS attack by opening hundreds of partial HTTP connections

## System Architecture

```
┌─────────────────────────────────────────────────────┐
│                  Network Traffic Analyzer            │
│                                                     │
│  [Wireshark/tcpdump]  →  [capture.pcap]             │
│         ↓                                           │
│  [analyzer.py (Python)]                             │
│    - Parse packets with PyShark                     │
│    - Count IPs with Counter                         │
│    - Flag suspicious IPs (>10 packets)              │
│         ↓                                           │
│  [Splunk HEC Token]                                 │
│         ↓                                           │
│  [Splunk Dashboard]                                 │
│    - Top 10 Most Active IPs (Bar Chart)             │
│    - Total Packets Analyzed (Single Value)          │
│    - Suspicious IPs Table                           │
└─────────────────────────────────────────────────────┘
```

## Potential Challenges and Roadblocks
- **Packet Permissions:** Capturing live packets on Linux requires proper user group configuration (`wireshark` group)
- **TShark Integration:** PyShark depends on TShark being installed and accessible in system PATH
- **Splunk HEC Configuration:** Setting up HTTP Event Collector tokens and SSL requires careful configuration
- **Data Volume:** Large pcap files may slow down analysis, requiring optimization
- **Port Conflicts:** HEC port 8088 may conflict with other services running on the system

## Additional Resources
- [PyShark Documentation](https://github.com/KimiNewt/pyshark)
- [Wireshark Documentation](https://www.wireshark.org/docs/)
- [Splunk HEC Documentation](https://docs.splunk.com/Documentation/Splunk/latest/Data/UsetheHTTPEventCollector)
- [TShark Documentation](https://www.wireshark.org/docs/man-pages/tshark.html)
- [Slowloris GitHub](https://github.com/gkbrk/slowloris)
- [Netdata Documentation](https://learn.netdata.cloud/)

## Conclusion and Future Work
This project delivers a lightweight and effective network traffic analyzer for detecting suspicious activity in real time. Future enhancements may include:
- Live packet capture mode (without saving to .pcap first)
- Machine learning-based anomaly detection
- Automated Splunk alerts via email/Slack when suspicious IPs are detected
- Docker containerization for easy deployment
- Integration with threat intelligence feeds (e.g., VirusTotal API)

## Installation

### Step 1 - Update system:
```bash
sudo apt update && sudo apt upgrade -y
```

### Step 2 - Install Wireshark & TShark:
```bash
sudo apt install wireshark tshark -y
```
Select **YES** when asked about non-superusers capturing packets.

### Step 3 - Add user to wireshark group:
```bash
sudo usermod -aG wireshark $USER
newgrp wireshark
```

### Step 4 - Install Python dependencies:
```bash
pip3 install pyshark requests slowloris --break-system-packages
```

### Step 5 - Install nginx:
```bash
sudo apt install nginx -y
sudo systemctl start nginx
sudo systemctl enable nginx
```

### Step 6 - Install Netdata:
```bash
sudo apt install netdata -y
sudo systemctl start netdata
sudo systemctl enable netdata
```

### Step 7 - Install and start Splunk:
```bash
sudo /opt/splunk/bin/splunk start --accept-license
```

## How to Run

### Step 1 - Clone the repository:
```bash
git clone https://github.com/channyeinzin/network-traffic-analyzer.git
```

### Step 2 - Navigate to the project directory:
```bash
cd network-traffic-analyzer
```

### Step 3 - Capture network traffic:
```bash
# Option A - Normal traffic
sudo tcpdump -i any -c 100 -w capture.pcap

# Option B - DoS attack traffic (more interesting!)
# Terminal 1: Start capture
sudo tcpdump -i lo -w capture.pcap
# Terminal 2: Run DoS attack
slowloris-run 127.0.0.1 -s 500
```

### Step 4 - Configure Splunk HEC:
1. Open Splunk at `http://localhost:8000`
2. Go to **Settings → Data Inputs → HTTP Event Collector**
3. Enable HEC and create a new token named `network-analyzer`
4. Copy the token and update `analyzer.py`:
```python
SPLUNK_TOKEN = "your-token-here"
```

### Step 5 - Run the analyzer:
```bash
python3 analyzer.py
```

## How to Use
- Run the script and it will automatically read the `capture.pcap` file
- It displays the **Top 10 Most Active IPs** ranked by packet count
- Any IP sending more than **10 packets** is flagged as **Suspicious**
- All results are sent to Splunk automatically via HEC
- View the live dashboard at `http://localhost:8000`

## Dashboard
![Splunk Dashboard](splunk-dashboard.png)

The Splunk dashboard includes three panels:
- **Top 10 Most Active IPs** — Bar chart showing highest traffic sources
- **Total Packets Analyzed** — Single value showing total packet count
- **Suspicious IPs** — Table showing flagged IPs with packet counts and status

## Demo Output
```
Reading capture file...

Top 10 Most Active IPs:
----------------------------------------
IP: 127.0.0.1            Packets: 69
IP: 10.104.54.210        Packets: 16
IP: 172.253.139.102      Packets: 4
IP: 20.44.10.123         Packets: 4
IP: 1.1.1.1              Packets: 3

Suspicious IPs (more than 10 packets):
----------------------------------------
IP: 127.0.0.1 sent 69 packets - SUSPICIOUS!
IP: 10.104.54.210 sent 16 packets - SUSPICIOUS!

Analysis Complete!
```
