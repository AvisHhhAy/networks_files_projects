import socket
import datetime
import random

ip = "0.0.0.0"
port = 8820


server = socket.socket();
server.bind((ip,port))
server.listen()
print("server is up and running")
flag = True


while flag:

    (client_socket,client_addr) = server.accept()
    print("new client connected")

    length = client_socket.recv(2).decode()
    command = client_socket.recv(int(length)).decode()
    while command != "EXIT":

        if command == "avish":
            response ="hello " + command

        elif command == "WHORU":
            response = "FuckuBitch"

        elif command == "RAND":
            ranNum = random.randint(0,1000)
            response = str(ranNum)
        else:
            print("this niggas bluffing words make sure he ain't gonna continue or i beat the shit out of him")
            response = "unfamilier command , try again"

        resLength = len(response)
        if resLength < 10:
            inLengthStr = "0" + str(resLength)
        else:
            inLengthStr = str(resLength)

        response = inLengthStr + response
        client_socket.send(response.encode())
        length = client_socket.recv(2).decode()
        command = client_socket.recv(int(length)).decode()
    client_socket.send("06Bye_!_".encode())
    client_socket.close()


server.close()