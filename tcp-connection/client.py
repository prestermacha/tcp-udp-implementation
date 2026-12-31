# import socket

# client =socket.socket(socket.AF_INET,socket.SOCK_STREAM)

# client.connect(("127.0.0.1",5000))
# client.sendall(b"Hellow TCP Server")

# response=client.recv(1024)

# print(response.decode())

# client.close()



import socket
import threading

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("127.0.0.1", 5001))

print("Connected to TCP Server!")


# Receive messages continuously
def receive_messages():
    while True:
        try:
            data = client.recv(1024)

            if not data:
                print("\nServer disconnected.")
                break

            print(f"\nServer: {data.decode()}")

        except ConnectionResetError:
            print("\nServer disconnected.")
            break


# Start receiving thread
thread = threading.Thread(target=receive_messages, daemon=True)
thread.start()


# Send messages continuously
while True:
    message = input("You (Client): ")

    if message.lower() == "exit":
        break

    client.sendall(message.encode())

client.close()

print("Client closed.")
