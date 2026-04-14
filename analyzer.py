import pyshark
import requests
from collections import Counter

# Splunk settings
SPLUNK_URL = "https://localhost:8088/services/collector/event"
SPLUNK_TOKEN = "YOUR_SPLUNK_HEC_TOKEN_HERE"

def send_to_splunk(data):
    headers = {"Authorization": f"Splunk {SPLUNK_TOKEN}"}
    payload = {"event": data}
    try:
        requests.post(SPLUNK_URL, headers=headers, json=payload, verify=False)
        print(f"Sent to Splunk: {data}")
    except Exception as e:
        print(f"Error: {e}")

print("Reading capture file...")
cap = pyshark.FileCapture('capture.pcap')
ip_counter = Counter()

for packet in cap:
    try:
        ip_counter[packet.ip.src] += 1
    except:
        pass

print("\nTop 10 Most Active IPs:")
print("-" * 40)
for ip, count in ip_counter.most_common(10):
    print(f"IP: {ip:<20} Packets: {count}")
    send_to_splunk({
        "ip": ip,
        "packet_count": count,
        "status": "normal"
    })

print("\nSuspicious IPs:")
print("-" * 40)
for ip, count in ip_counter.items():
    if count > 10:
        print(f"IP: {ip} sent {count} packets - SUSPICIOUS!")
        send_to_splunk({
            "ip": ip,
            "packet_count": count,
            "status": "suspicious"
        })

print("\nAnalysis Complete!")