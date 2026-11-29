
# Python Chat Application 💬

A simple real-time client-server chat application developed using Python, TCP socket programming, threading, and Tkinter.

## About the Project

This project demonstrates how two applications can communicate through a TCP connection. It provides separate Server and Client chat windows with a graphical user interface.

## Features

- Real-time two-way messaging
- TCP client-server communication
- Graphical interface using Tkinter
- Background threading for network operations
- Message display with automatic scrolling
- Send messages using the Enter key or Send button

## Technologies Used

- Python
- Socket Programming
- TCP/IP
- Tkinter
- Threading
- Queue

## Project Structure

```text
Python-Chat-Application/
│
├── main.py
├── server.py
├── client.py
├── layout.py
└── README.md
```

## Requirements

- Python 3
- Tkinter (usually included with standard Python installations)

No additional Python packages are required.

## How to Run

Clone the repository:

```bash
git clone https://github.com/anannyamagesh0510/Python-Chat-Application.git
```

Navigate into the project folder:

```bash
cd Python-Chat-Application
```

Start both applications:

```bash
python main.py
```

Alternatively, open two terminals.

Terminal 1:

```bash
python server.py
```

Terminal 2:

```bash
python client.py
```

Start the server before the client.

## How It Works

1. The server creates a TCP socket and waits for a connection.
2. The client connects to the server.
3. Both sides can send and receive messages.
4. Threading keeps the graphical interface responsive.
5. A queue safely transfers incoming messages to the GUI.

## Current Limitations

- Currently configured for communication on the same computer using localhost.
- Supports one connected client at a time.
- Does not include message encryption or persistent chat history.

## Author

**Anannya Magesh**

B.Tech Computer Engineering Student

[GitHub](https://github.com/anannyamagesh0510)
