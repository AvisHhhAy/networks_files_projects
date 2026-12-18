from scapy.all import IP, TCP, sr1, send

syn_segment = TCP(dport=80 , seq=123, flags='S')
syn_packet = IP(dst='www.google.com') / syn_segment
print("sending Syn packet..")
syn_ack_packet = sr1(syn_packet)
print("google response:" + str(syn_ack_packet))
response_ack = syn_ack_packet[TCP].seq + 1

print("google sent:")
print(str(syn_ack_packet))

print("----------------------------------------------------------------------")
ack_segment = IP(dst='www.google.com') / TCP(dport=80, ack=response_ack, seq=124, flags='A')
ack_packet = IP(dst='www.google.com') / ack_segment
print("the ack packet for google:")
print(str(ack_packet))
send(ack_packet)
print("packet sent")
