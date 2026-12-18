import socket

port = 8820
ip = "0.0.0.0"
messege = "hello"

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((ip,port))
print("waiting for dataa...")
(client_Soc, client_addr) = server.recvfrom(1024)
print("avish sent")
response = messege + " " + client_Soc.decode()
server.sendto(response.encode(), client_addr)

server.close()
