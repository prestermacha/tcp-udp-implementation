# Python TCP & UDP Socket Programming

A practical Python networking project demonstrating client-server communication using **TCP (Transmission Control Protocol)** and **UDP (User Datagram Protocol)**.

The project implements interactive communication where both the server and client can send and receive messages through terminal user input.

## Project Overview

This project demonstrates fundamental computer networking concepts using Python's built-in `socket` and `threading` modules.

It contains two communication implementations:

- **TCP Communication:** Connection-oriented communication using reliable, ordered data transmission.
- **UDP Communication:** Connectionless communication using independent datagrams.

Both implementations support interactive, two-way messaging between the client and server.

## Technologies Used

- Python 3
- Socket Programming
- TCP/IP Networking
- UDP Networking
- Multithreading
- Terminal Input/Output

## Project Structure

```text
python-networking/
│
├── tcp-connection/
│   ├── server.py
│   └── client.py
│
├── udp-connection/
│   ├── server.py
│   └── client.py
│
└── README.md
```

## Features

### 1. TCP Communication

TCP provides reliable, connection-oriented communication.

Features:

- TCP server and client implementation.
- Server listens for incoming client connections.
- Client establishes a connection with the server.
- Both server and client can send messages.
- Both sides continuously receive messages.
- Multithreading allows sending and receiving simultaneously.
- Supports interactive terminal input.
- Uses `exit` to terminate communication.

**TCP Port:** `5001`

### 2. UDP Communication

UDP provides connectionless communication using datagrams.

Features:

- UDP server and client implementation.
- Server receives datagrams from clients.
- Both server and client can send messages.
- Both sides continuously receive messages.
- Multithreading allows simultaneous sending and receiving.
- Supports interactive terminal input.
- Uses `exit` to terminate communication.

**UDP Port:** `5002`

## Requirements

- Python 3.8 or later.
- Two terminal windows.
- No external Python packages required.

The project uses Python's built-in modules:

```python
import socket
import threading
```

## Installation

Clone the repository:

```bash
git clone <YOUR_REPOSITORY_URL>
```

Navigate into the project directory:

```bash
cd python-networking
```

No additional dependencies are required.

## Running the TCP Application

### Step 1: Start the TCP server

Open the first terminal:

```bash
python3 tcp/server.py
```

Expected output:

```text
TCP Server running...
Waiting for client connection...
```

### Step 2: Start the TCP client

Open a second terminal:

```bash
python3 tcp/client.py
```

Expected output:

```text
Connected to TCP Server!
```

### Step 3: Exchange messages

Both sides can now type messages and receive responses.

To terminate communication, type:

```text
exit
```

## Running the UDP Application

### Step 1: Start the UDP server

Open the first terminal:

```bash
python3 udp/server.py
```

### Step 2: Start the UDP client

Open a second terminal:

```bash
python3 udp/client.py
```

### Step 3: Exchange messages

Both sides can send and receive messages interactively.

To terminate communication, type:

```text
exit
```

## TCP vs UDP Comparison

| Feature | TCP | UDP |
|---|---|---|
| Communication | Connection-oriented | Connectionless |
| Socket type | SOCK_STREAM | SOCK_DGRAM |
| Reliability | Reliable delivery | No delivery guarantee |
| Ordering | Preserves byte order | No ordering guarantee |
| Connection setup | Required | Not required |
| Data transmission | Byte stream | Datagrams |
| Server functions | bind, listen, accept | bind, recvfrom |
| Sending | sendall | sendto |
| Receiving | recv | recvfrom |
| Common use cases | Web, files, databases | Gaming, real-time media |

## Networking Concepts Learned

Through this project, the following concepts were implemented:

1. Socket programming and network communication.
2. Client-server architecture.
3. IP addresses and port numbers.
4. TCP connection establishment.
5. UDP datagram transmission.
6. Sending and receiving network data.
7. Python multithreading.
8. Concurrent message handling.
9. Full-duplex TCP communication.
10. Interactive client-server communication.

## Future Improvements

Potential extensions include:

- Support multiple TCP clients simultaneously.
- Support multiple UDP clients.
- Implement usernames and client identification.
- Add message timestamps.
- Implement private messaging.
- Add message history.
- Implement error handling and reconnection.
- Create a graphical chat interface.
- Add authentication and encrypted communication.

## Learning Objectives

The primary objective of this project is to understand how network applications communicate using TCP and UDP protocols and how multithreading enables simultaneous message sending and receiving.

## Author

**Python Networking Project**

Built as a practical networking and socket programming learning project.

---

*This project is intended for educational purposes and demonstrates fundamental client-server networking concepts.*
