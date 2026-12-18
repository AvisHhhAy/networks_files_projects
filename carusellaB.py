import socket

sendToIp = "127.0.0.1"
serveIp = "0.0.0.0"
port = "8822"

while port != "EXIT":
    client = socket.socket()
    client.connect((sendToIp, int(port)))
    port = input("enter next port:")
    client.send(port.encode())
    client.close()
    if port == "EXIT":
        break
    server = socket.socket()
    server.bind((serveIp, int(port)))
    server.listen()
    (otherSide_client, otherSide_addr) = server.accept()
    print("A connected succesfully to port: " + port)
    port = otherSide_client.recv(4).decode()
    print("side b got into port :" + port)
    otherSide_client.close()
    server.close()
print("finished by sending/getting EXIT...")
