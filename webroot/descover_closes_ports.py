from scapy.all import IP, TCP, sr1, send

ip = input("enter a ip to track:")
port = 24601
# for port in range(1024):
syn_req = IP(dst=ip) / TCP(dport=port, seq=1212, flags='S')
response = sr1(syn_req)
print(str(response))
