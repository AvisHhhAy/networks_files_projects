import argparse

from scapy.all import IP, ICMP, sr1
import socket
import time


def main(target):
    # Resolve the hostname to an IP address if a domain name is provided
    try:
        target_ip = socket.gethostbyname(target)
    except socket.gaierror:
        print(f"Error: Unable to resolve hostname {target}")
        return

    print(f"Tracing route to {target} [{target_ip}]:\n")

    i = 1
    max_hops = 30

    # Send the first packet
    ping_req = IP(dst=target_ip, ttl=i) / ICMP()
    start = time.time()
    reply_packet = sr1(ping_req, timeout=2, verbose=0)
    end = time.time()

    if reply_packet is None:
        print(f"{i}: * (Request timed out)")
        return

    reply_adrr = reply_packet[IP].src
    print(f"The default gateway: {reply_adrr} , {int((end-start)*1000)} ms")
    i += 1

    while i <= max_hops:
        ping_req = IP(dst=target_ip, ttl=i) / ICMP()
        start = time.time()
        reply_packet = sr1(ping_req, timeout=2, verbose=0)
        end = time.time()

        if reply_packet is None:
            print(f"{i}: * (Request timed out)")
        else:
            reply_adrr = reply_packet[IP].src
            print(f"{i}: {reply_adrr} , {int((end-start)*1000)} ms")

            if reply_adrr == target_ip:
                print("Traceroute completed.")
                break

        i += 1
    else:
        print("Traceroute reached maximum hops without completing...")


if __name__ == '__main__':
    # Set up argument parsing
    parser = argparse.ArgumentParser(description="Traceroute to a given hostname or IP address")
    parser.add_argument("target", help="The hostname or IP address to traceroute")

    # Parse the arguments
    args = parser.parse_args()

    # Run the main function with the provided target
    main(args.target)
