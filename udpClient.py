import socket

port = 8820
ip = "127.0.0.1"
messege = "avish"

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client.sendto(messege.encode(), (ip, port))
(response, remote_addr) = client.recvfrom(1024)
print("the server said" + response.decode())
client.close()
