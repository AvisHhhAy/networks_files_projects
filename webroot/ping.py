import scapy
from scapy.all import IP, ICMP, sr1,send



def main():
    ping_request = IP(dst="www.google.com")/ICMP()/"i will probobly die in this  ud bet project"
    reply_packet = sr1(ping_request)
    print(reply_packet)


if __name__ == '__main__':
    main()