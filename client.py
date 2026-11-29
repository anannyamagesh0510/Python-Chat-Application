"""
client.py - Client side of the chat application (Socket Programming).

The client creates a TCP socket, connects to the server and then exchanges
messages in both directions. Start server.py first, then run:  python client.py
"""

import socket
import threading

HOST = "127.0.0.1"   # must match the server
PORT = 5000
ENCODING = "utf-8"


class ChatClient:
    def __init__(self, host=HOST, port=PORT):
        self.host = host
        self.port = port
        self.sock = None
        self.on_message = lambda text: None
        self.on_status = lambda text: None

    def start(self):
        """Connect in a background thread (keeps the GUI responsive)."""
        threading.Thread(target=self._connect, daemon=True).start()

    def _connect(self):
        try:
            self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.sock.connect((self.host, self.port))
        except OSError as err:
            self.sock = None
            self.on_status(f"Could not connect: {err}. Is server.py running?")
            return
        self.on_status(f"Connected to server {self.host}:{self.port}")
        self._receive_loop()

    def _receive_loop(self):
        buffer = ""
        while True:
            try:
                data = self.sock.recv(1024)
            except OSError:
                break
            if not data:
                break
            buffer += data.decode(ENCODING)
            while "\n" in buffer:                 # one message per line
                line, buffer = buffer.split("\n", 1)
                if line:
                    self.on_message(line)
        self.on_status("Disconnected from server.")
        self.sock = None

    def send(self, text):
        """Send a message to the server. Returns True on success."""
        if self.sock is None:
            self.on_status("Not connected to the server.")
            return False
        try:
            self.sock.sendall((text + "\n").encode(ENCODING))
            return True
        except OSError:
            self.on_status("Could not send - connection lost.")
            return False

    def close(self):
        try:
            if self.sock:
                self.sock.close()
        except OSError:
            pass


def run():
    from layout import ChatWindow

    client = ChatClient()
    window = ChatWindow("Client", my_label="Client", peer_label="Server",
                        on_send=client.send)
    client.on_message = window.post_received
    client.on_status = window.post_status
    client.start()
    window.run()
    client.close()


if __name__ == "__main__":
    run()
