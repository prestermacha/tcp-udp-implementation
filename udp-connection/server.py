# import socket 

# server=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)

# server.bind(("0.0.0.0",5002))
# print ("UDP Server running......")

# while True:
#     data,address=server.recvfrom(1024)
#     print("Received",data.decode())

#     server.sendto(
#         b"UDP Message received",address
#     )



import socket
import threading

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server.bind(("0.0.0.0", 5002))

print("UDP Server running...")
print("Waiting for messages...")

client_address = None


# Receive messages
def receive_messages():

    global client_address

    while True:

        data, address = server.recvfrom(1024)

        client_address = address

        print(f"\nClient: {data.decode()}")


# Start receiving thread
thread = threading.Thread(target=receive_messages, daemon=True)
thread.start()


# Send messages
while True:

    message = input("You (Server): ")

    if message.lower() == "exit":
        break

    if client_address is None:
        print("No client has contacted the server yet.")
        continue

    server.sendto(message.encode(), client_address)


server.close()

print("UDP Server closed.")
