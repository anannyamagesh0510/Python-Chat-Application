Python Chat Application (Socket Programming) - Anannya Magesh

Files
  server.py  - TCP server: listens, accepts a client, sends/receives messages
  client.py  - TCP client: connects to the server, sends/receives messages
  layout.py  - Tkinter chat window used by both sides
  main.py    - launcher

How to run (Python 3, no extra packages needed)
  Option 1 (one command):   python main.py
  Option 2 (two terminals): python server.py     then     python client.py

Type a message and press Send (or Enter). It appears in your window and in the
other window. Messages work in both directions.
