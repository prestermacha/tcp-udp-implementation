# import socket 
# client=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
# client.connect(("127.0.0.1",5002))
# client.sendall(b"Hello TCP server")

# response= client.recv(1024)

# print(response.decode())
# client.close()





import socket
import threading

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server_address = ("127.0.0.1", 5002)


print("UDP Client started!")

# Receive messages
def receive_messages():

    while True:

        try:

            data, address = client.recvfrom(1024)

            print(f"\nServer: {data.decode()}")

        except OSError:
            break


# Start receiving thread
thread = threading.Thread(target=receive_messages, daemon=True)
thread.start()


# Send messages
while True:

    message = input("You (Client): ")

    if message.lower() == "exit":
        break

    client.sendto(message.encode(), server_address)


client.close()

print("UDP Client closed.")
