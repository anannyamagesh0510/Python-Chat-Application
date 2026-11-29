"""
server.py - Server side of the chat application (Socket Programming).

The server creates a TCP socket, binds it to HOST:PORT, listens for a
client, accepts the connection and then exchanges messages in both
directions. Run it FIRST:   python server.py
"""

import socket
import threading

HOST = "127.0.0.1"   # localhost
PORT = 5000
ENCODING = "utf-8"


class ChatServer:
    def __init__(self, host=HOST, port=PORT):
        self.host = host
        self.port = port
        self.server_socket = None
        self.conn = None
        self.on_message = lambda text: None
        self.on_status = lambda text: None

    def start(self):
        """Start listening in a background thread (keeps the GUI responsive)."""
        threading.Thread(target=self._serve, daemon=True).start()

    def _serve(self):
        try:
            self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.server_socket.bind((self.host, self.port))
            self.server_socket.listen(1)
            self.on_status(f"Listening on {self.host}:{self.port} ...")

            self.conn, addr = self.server_socket.accept()
            self.on_status(f"Connected to client {addr[0]}:{addr[1]}")
            self._receive_loop()
        except OSError as err:
            self.on_status(f"Server error: {err}")

    def _receive_loop(self):
        buffer = ""
        while True:
            try:
                data = self.conn.recv(1024)
            except OSError:
                break
            if not data:
                break
            buffer += data.decode(ENCODING)
            while "\n" in buffer:                 # one message per line
                line, buffer = buffer.split("\n", 1)
                if line:
                    self.on_message(line)
        self.on_status("Client disconnected.")
        self.conn = None

    def send(self, text):
        """Send a message to the client. Returns True on success."""
        if self.conn is None:
            self.on_status("No client connected yet.")
            return False
        try:
            self.conn.sendall((text + "\n").encode(ENCODING))
            return True
        except OSError:
            self.on_status("Could not send - connection lost.")
            return False

    def close(self):
        for s in (self.conn, self.server_socket):
            try:
                if s:
                    s.close()
            except OSError:
                pass


def run():
    from layout import ChatWindow

    server = ChatServer()
    window = ChatWindow("Server", my_label="Server", peer_label="Client",
                        on_send=server.send)
    server.on_message = window.post_received
    server.on_status = window.post_status
    server.start()
    window.run()
    server.close()


if __name__ == "__main__":
    run()
