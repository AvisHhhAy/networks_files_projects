import scapy
from scapy.all import IP, sniff, send, Ether

my_mac_addr = '0a:00:27:00:00:06'


def main():
    print(my_mac_addr)
    frames = sniff(count=5, lfilter=filter_mac)#, prn=print_mac)



def filter_mac(frame):
    if Ether in frame:#and frame[Ether].dst == my_mac_addr:
        print(str(frame[Ether].dst))
        return True
    print('fuck u bitch')
    return False


def print_mac(frame):
    print(str(frame[Ether].src))


if __name__ == '__main__':
    main()
