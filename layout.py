"""
layout.py - GUI layout shared by the client and the server.

Builds a simple Tkinter chat window: a read-only message area, an entry box
and a Send button. Network code never touches Tkinter widgets directly;
incoming messages are placed in a thread-safe queue and drawn by the GUI
thread, which keeps the window responsive.
"""

import queue
import tkinter as tk


class ChatWindow:
    def __init__(self, title, my_label, peer_label, on_send):
        """
        title      - window title ("Client" / "Server")
        my_label   - prefix for messages I send    (e.g. "Client")
        peer_label - prefix for messages I receive (e.g. "Server")
        on_send    - function(text) called when the user sends a message
        """
        self.my_label = my_label
        self.peer_label = peer_label
        self.on_send = on_send
        self._incoming = queue.Queue()

        self.root = tk.Tk()
        self.root.title(title)
        self.root.geometry("380x420")

        # Message display area (read-only) with a scrollbar
        frame = tk.Frame(self.root)
        frame.pack(fill=tk.BOTH, expand=True, padx=6, pady=6)

        scrollbar = tk.Scrollbar(frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.chat_box = tk.Text(frame, state=tk.DISABLED, wrap=tk.WORD,
                                yscrollcommand=scrollbar.set)
        self.chat_box.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.chat_box.yview)

        # Status line
        self.status = tk.Label(self.root, text="Starting...", anchor="w",
                               fg="gray30")
        self.status.pack(fill=tk.X, padx=6)

        # Entry + Send button
        bottom = tk.Frame(self.root)
        bottom.pack(fill=tk.X, padx=6, pady=6)

        self.entry = tk.Entry(bottom)
        self.entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.entry.bind("<Return>", lambda event: self._send())
        self.entry.focus_set()

        tk.Button(bottom, text="Send", width=8,
                  command=self._send).pack(side=tk.RIGHT, padx=(6, 0))

        self.root.after(100, self._poll_incoming)

    # ---- thread-safe helpers (callable from network threads) ----
    def post_received(self, text):
        self._incoming.put(("msg", text))

    def post_status(self, text):
        self._incoming.put(("status", text))

    # ---- GUI-thread internals ----
    def _poll_incoming(self):
        try:
            while True:
                kind, text = self._incoming.get_nowait()
                if kind == "msg":
                    self._append(f"{self.peer_label}: {text}")
                else:
                    self.status.config(text=text)
        except queue.Empty:
            pass
        self.root.after(100, self._poll_incoming)

    def _send(self):
        text = self.entry.get().strip()
        if not text:
            return
        if self.on_send(text):          # only display if it was really sent
            self._append(f"{self.my_label}: {text}")
            self.entry.delete(0, tk.END)

    def _append(self, line):
        self.chat_box.config(state=tk.NORMAL)
        self.chat_box.insert(tk.END, line + "\n")
        self.chat_box.config(state=tk.DISABLED)
        self.chat_box.see(tk.END)

    def run(self):
        self.root.mainloop()
