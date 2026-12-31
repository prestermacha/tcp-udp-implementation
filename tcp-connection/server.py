# import socket

# server=socket.socket(socket.AF_INET,socket.SOCK_STREAM)

# server.bind(("0.0.0.0",5000))
# server.listen(5)

# print("TCP Server running......")

# while True:
#     client,address=server.accept()
#     print("Connected: ",address)

#     data =client.recv(1024)

#     print("Received: ",data.decode())

#     client.sendall(b"Message received")
#     client.close()



import socket
import threading

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("0.0.0.0", 5001))
server.listen(5)

print("TCP Server running...")
print("Waiting for client connection...")

client, address = server.accept()

print("Connected:", address)


# Receive messages continuously
def receive_messages():
    while True:
        try:
            data = client.recv(1024)

            if not data:
                print("\nClient disconnected.")
                break

            print(f"\nClient: {data.decode()}")

        except ConnectionResetError:
            print("\nClient disconnected.")
            break


# Start receiving thread
thread = threading.Thread(target=receive_messages, daemon=True)
thread.start()


# Send messages continuously
while True:
    message = input("You (Server): ")

    if message.lower() == "exit":
        break

    client.sendall(message.encode())

client.close()
server.close()

print("Server closed.")
