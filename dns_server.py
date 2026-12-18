import socketserver
from dnslib import DNSRecord, DNSHeader, RR, A, QTYPE, RCODE

# Custom domain-to-IP mappings
RECORDS = {
    "myapp.local.": "127.0.0.1",
    "test.local.": "192.168.1.50",
}


class DNSHandler(socketserver.BaseRequestHandler):
    def handle(self):
        data, sock = self.request
        request = DNSRecord.parse(data)

        qname = str(request.q.qname)
        qtype = QTYPE[request.q.qtype]
        print(f"Query: {qname} ({qtype}) from {self.client_address[0]}")

        # Create the base response matching the request ID
        reply = DNSRecord(
            DNSHeader(id=request.header.id, qr=1, aa=1, ra=1),
            q=request.q
        )

        # Check if we have a record for the requested domain
        if qname in RECORDS and qtype == "A":
            ip_address = RECORDS[qname]
            reply.add_answer(RR(qname, QTYPE.A, rdata=A(ip_address), ttl=60))
        else:
            # Return NXDOMAIN if the domain isn't in our local dictionary
            reply.header.rcode = RCODE.NXDOMAIN

        sock.sendto(reply.pack(), self.client_address)


if __name__ == "__main__":
    # Standard DNS uses port 53 (requires sudo/admin), using 5053 for local testing
    HOST, PORT = "127.0.0.1", 5053
    with socketserver.ThreadingUDPServer((HOST, PORT), DNSHandler) as server:
        print(f"DNS Server listening on {HOST}:{PORT}...")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nShutting down DNS server.")
