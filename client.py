import socket

ip = "127.0.0.1"
port = 8820


client = socket.socket()
client.connect((ip,port))
flag = True

while flag:
    Input = input("enter command:")
    inLength = len(Input)
    if inLength<10:
       inLengthStr = "0" + str(inLength)
    else:
        inLengthStr = str(inLength)

    Input = inLengthStr + Input
    client.send(Input.encode())
    responseLength = client.recv(2).decode()
    response = client.recv(int(responseLength)).decode()
    if response == "Bye_!_":
        flag = False

    print(response)
client.close()

