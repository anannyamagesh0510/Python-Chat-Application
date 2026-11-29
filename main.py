"""
main.py - Entry point of the Python Chat Application.

Usage:
    python main.py            -> launches BOTH the server and the client windows
    python main.py server     -> launches only the server window
    python main.py client     -> launches only the client window

(You can also run `python server.py` and `python client.py` directly in two
separate terminals - server first.)
"""

import subprocess
import sys
import time
import os

BASE = os.path.dirname(os.path.abspath(__file__))


def main():
    role = sys.argv[1].lower() if len(sys.argv) > 1 else "both"

    if role == "server":
        import server
        server.run()
    elif role == "client":
        import client
        client.run()
    elif role == "both":
        srv = subprocess.Popen([sys.executable, os.path.join(BASE, "server.py")])
        time.sleep(1)                    # give the server time to start listening
        cli = subprocess.Popen([sys.executable, os.path.join(BASE, "client.py")])
        try:
            srv.wait()
            cli.wait()
        except KeyboardInterrupt:
            srv.terminate()
            cli.terminate()
    else:
        print("Usage: python main.py [server|client]")


if __name__ == "__main__":
    main()
