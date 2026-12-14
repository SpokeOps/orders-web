"""orders-web: a tiny demo web app. Standard library only.

GET /  200, an HTML page with the version line (and the revision that answered).
"""
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))


def _read(name, default):
    try:
        with open(os.path.join(HERE, name), encoding="utf-8") as f:
            return f.read().strip() or default
    except OSError:
        return default


VERSION = _read("VERSION", "v0")
REVISION = os.environ.get("CONTAINER_APP_REVISION", "local")
PORT = int(os.environ.get("PORT", "80"))

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>orders-web</title></head>
<body style="font-family: system-ui, sans-serif; margin: 3rem;">
<h1>Orders</h1>
<p id="version">orders-web {version}</p>
<p style="color:#666">revision {revision}</p>
</body></html>
"""


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):  # noqa: N802 - http.server's name
        body = PAGE.format(version=VERSION, revision=REVISION).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Orders-Version", VERSION)
        self.end_headers()
        self.wfile.write(body)

    def do_HEAD(self):  # noqa: N802
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()

    def log_message(self, fmt, *args):
        print(f"orders-web {VERSION} revision={REVISION} " + (fmt % args), flush=True)


if __name__ == "__main__":
    print(f"orders-web {VERSION} start revision={REVISION} port={PORT}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
