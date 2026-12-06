"""Best One Line of Python R1: one line, one working web server.

Paste the entry line into any Python prompt and the current folder is
being served on http://localhost:8000 before the line has finished
being read: threaded, stdlib-only, no flags, no setup, no second line.
"""

import os

LINE = "__import__('http.server').server.ThreadingHTTPServer(('',8000),__import__('http.server').server.SimpleHTTPRequestHandler).serve_forever()"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
