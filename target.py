"""
target.py - a small server for load testing practice (SIS 4).

Based on the course target.py, with MY CHANGES (see "MY CHANGES" below).

Run it:   python target.py
It listens on http://127.0.0.1:8000
Only run load tests against this server on your own machine.
"""
import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

# --- MY CHANGES ------------------------------------------------------------
# 1. WORKERS: 5 -> 8  (more workers, so the server can handle more at once)
# 2. The detail endpoint /items/<id> is deliberately slower than the list
#    endpoint /items (150 ms instead of 50 ms), like a heavier database query.
WORKERS = 8
WORK_SECONDS_LIST = 0.05     # GET /items        - how long one request takes
WORK_SECONDS_DETAIL = 0.15   # GET /items/<id>   - deliberately slower
# ---------------------------------------------------------------------------

gate = threading.Semaphore(WORKERS)


def work_time(path: str) -> float:
    """How long processing takes for this path."""
    if path.startswith("/items/"):
        return WORK_SECONDS_DETAIL
    return WORK_SECONDS_LIST


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def do_GET(self):
        with gate:                      # only WORKERS get through here at a time
            time.sleep(work_time(self.path))
            body = json.dumps({"ok": True, "path": self.path}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    def log_message(self, *args):
        pass                            # quiet, so you can watch Locust instead


if __name__ == "__main__":
    print("listening on http://127.0.0.1:8000")
    print(f"workers: {WORKERS}")
    print(f"GET /items       takes {WORK_SECONDS_LIST} s")
    print(f"GET /items/<id>  takes {WORK_SECONDS_DETAIL} s")
    ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
