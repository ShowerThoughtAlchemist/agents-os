"""serve.py: the board's local web server.

Serves the agents-os folder to this computer only (127.0.0.1), so the board
page can read lanes.json, the backlog and each lane's status.json. It does
what `python -m http.server` does, with one more check: a request that names
any host other than 127.0.0.1 or localhost is refused. That stops a web page
elsewhere from reading these files by pointing its own name at this computer
(DNS rebinding). Read-only: GET and HEAD. Python 3.9 or later, standard
library only, one file.

Usage: python -I serve.py [port]      (default 8765)
The folder served is the repo root, two folders above this file
(scripts/board/). The AGENTS_OS_ROOT env var overrides it.
"""

import functools
import http.server
import os
import sys

ROOT = os.environ.get("AGENTS_OS_ROOT") or os.path.dirname(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HOSTS = {"127.0.0.1", "localhost"}


def host_ok(header):
    """True if a Host header names this computer: 127.0.0.1 or localhost, any port."""
    host = (header or "").strip().lower()
    name, sep, port = host.partition(":")
    return name in HOSTS and (not sep or port.isdigit())


class Handler(http.server.SimpleHTTPRequestHandler):
    def refuse(self):
        if host_ok(self.headers.get("Host")):
            return False
        self.send_error(403, "This server answers only as 127.0.0.1 or localhost")
        return True

    def do_GET(self):
        if not self.refuse():
            super().do_GET()

    def do_HEAD(self):
        if not self.refuse():
            super().do_HEAD()

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")  # the board reads live files
        super().end_headers()


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    handler = functools.partial(Handler, directory=ROOT)
    with http.server.ThreadingHTTPServer(("127.0.0.1", port), handler) as httpd:
        print("agents-os board: http://127.0.0.1:%d/board/ (folder %s)" % (port, ROOT), flush=True)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
