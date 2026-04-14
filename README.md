# Network Traffic Analyzer
**Author:** Chan Nyein Zin

A real-time network traffic analyzer that captures packets, detects suspicious IPs, and visualizes results on a Splunk dashboard. Includes a DoS attack simulation using Slowloris.

---

## Tech Stack
| Tool | Purpose |
|------|---------|
| Python + PyShark | Parse and analyze .pcap files |
| Wireshark / TShark | Capture network packets |
| Splunk | Visualize data on dashboard |
| Slowloris | Simulate DoS attack |
| nginx | Target web server for DoS simulation |

---

## Features
- Capture live network traffic using TShark/tcpdump
- Detect suspicious IPs (>10 packets flagged automatically)
- Simulate DoS attacks with Slowloris
- Send results to Splunk via HTTP Event Collector (HEC)
- Real-time Splunk dashboard with charts and alerts

---

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                                                             │
│   [Slowloris DoS]                                           │
│        ↓                                                    │
│   [nginx :80] ──→ [Wireshark/tcpdump] ──→ [capture.pcap]    │
│                                                ↓            │
│                                        [analyzer.py]        │
│                                     (PyShark + Counter)     │
│                                                ↓            │
│                                    Flag IPs > 10 packets    │
│                                                ↓            │
│                                     [Splunk HEC :8088]      │
│                                                ↓            │
│                                    [Splunk Dashboard]       │
│                               ┌────────────────────────┐    │
│                               │ Top 10 Active IPs      │    │
│                               │ Total Packets Count    │    │
│                               │ Suspicious IPs Table   │    │
│                               └────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
```

---

## Wireshark Capture
![Wireshark Capture](picture/wireshark-capture.png)

Wireshark captures live packets during the DoS attack simulation, showing the flood of TCP connections from the Slowloris attack on port 80.

---

## Splunk Dashboard
![Splunk Dashboard](/picture/splunk-dashboard.png)

The Splunk dashboard includes three panels:
- **Top 10 Most Active IPs** — Bar chart showing highest traffic sources
- **Total Packets Analyzed** — Single value showing total packet count
- **Suspicious IPs** — Table showing flagged IPs with status

---

## Installation
```bash
# Install dependencies
sudo apt install wireshark tshark nginx -y
pip3 install pyshark requests slowloris --break-system-packages

# Add user to wireshark group
sudo usermod -aG wireshark $USER
newgrp wireshark
```

---

## How to Run

**Step 1 - Capture traffic:**
```bash
# Option A - Normal traffic
sudo tcpdump -i any -c 100 -w capture.pcap

# Option B - DoS attack traffic
sudo tcpdump -i lo -w capture.pcap        # Terminal 1
slowloris-run 127.0.0.1 -s 500            # Terminal 2
```

**Step 2 - Configure Splunk HEC:**
1. Open `http://localhost:8000`
2. Go to **Settings → Data Inputs → HTTP Event Collector**
3. Create token named `network-analyzer` and paste into `analyzer.py`:
```python
SPLUNK_TOKEN = "your-token-here"
```

**Step 3 - Run analyzer:**
```bash
python3 analyzer.py
```

---

## Demo Output
```
Reading capture file...

Top 10 Most Active IPs:
----------------------------------------
IP: 127.0.0.1            Packets: 69
IP: 10.104.54.210        Packets: 16

Suspicious IPs (more than 10 packets):
----------------------------------------
IP: 127.0.0.1 sent 69 packets - SUSPICIOUS!
IP: 10.104.54.210 sent 16 packets - SUSPICIOUS!

Analysis Complete!
```

---

## Future Work
- Live packet capture mode
- Machine learning anomaly detection
- Automated Splunk alerts via email/Slack
- Docker containerization
- Threat intelligence feed integration