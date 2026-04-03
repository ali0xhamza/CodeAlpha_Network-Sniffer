from scapy.all import sniff, IP, TCP, Raw

def packet_callback(packet):
    # Check for IP layer
    if packet.haslayer(IP):
        src = packet[IP].src
        dst = packet[IP].dst
        print(f"[IP] {src} -> {dst}")

    # Check for TCP layer
    if packet.haslayer(TCP):
        sport = packet[TCP].sport
        dport = packet[TCP].dport
        print(f"[TCP] Port {sport} -> {dport}")

    # Check for Raw data (possible HTTP)
    if packet.haslayer(Raw):
        payload = packet[Raw].load
        if b"HTTP" in payload or b"GET" in payload or b"POST" in payload:
            print("[HTTP DATA]")
            try:
                print(payload.decode(errors="ignore"))
            except:
                pass

    print("-" * 50)

# Start sniffing
sniff(filter="tcp", prn=packet_callback, store=False)