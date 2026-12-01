from scapy.all import sniff, IP, TCP, UDP, ICMP, Raw

def process_packet(packet):
    print("\n========== PACKET CAPTURED ==========")

    if IP in packet:
        print("Source IP      :", packet[IP].src)
        print("Destination IP :", packet[IP].dst)

        if TCP in packet:
            print("Protocol       : TCP")
            print("Source Port    :", packet[TCP].sport)
            print("Destination Port:", packet[TCP].dport)

        elif UDP in packet:
            print("Protocol       : UDP")
            print("Source Port    :", packet[UDP].sport)
            print("Destination Port:", packet[UDP].dport)

        elif ICMP in packet:
            print("Protocol       : ICMP")

        else:
            print("Protocol       : Other")

        if Raw in packet:
            print("Payload        :", bytes(packet[Raw].load)[:50])

    else:
        print("Non-IP packet captured")

    print("====================================")

print("Basic Network Sniffer Started...")
print("Press CTRL+C to stop capturing.")

try:
    sniff(prn=process_packet, store=False)
except KeyboardInterrupt:
    print("\nNetwork Sniffer Stopped.")
