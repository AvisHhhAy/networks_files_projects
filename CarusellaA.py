import socket

sendToIp = "127.0.0.1"
serveIp = "0.0.0.0"
port = "8822"

while port != "EXIT":
    server = socket.socket()
    server.bind((serveIp, int(port)))
    server.listen()
    (otherSide_client, otherSide_addr) = server.accept()
    print("B connected succesfully to port: " + port)
    port = otherSide_client.recv(4).decode()
    print("side A got into port :" + port)
    otherSide_client.close()
    server.close()
    if port == "EXIT":
        break
    client = socket.socket()
    client.connect((sendToIp, int(port)))
    port = input("enter next port:")
    client.send(port.encode())
    client.close()
print("finished by sending/getting EXIT...")
