#!/usr/bin/env python3
"""
Zero-Sight Enterprise — Local Python Web Server
Serves index.html on http://127.0.0.1:8765 with zero external dependencies.
Usage:
    python zero_sight_web.py
    python zero_sight_web.py --port 8765 --no-browser
"""

from __future__ import annotations

import argparse
import threading
import webbrowser
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
INDEX_FILE = BASE_DIR / "index.html"


class ZeroSightHandler(BaseHTTPRequestHandler):
    def log_message(self, format: str, *args) -> None:
        return

    def do_GET(self) -> None:
        if self.path in ("/", "/index.html") or self.path.startswith("/?"):
            body = INDEX_FILE.read_bytes()
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        self.send_response(HTTPStatus.NOT_FOUND)
        self.end_headers()


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Zero-Sight Enterprise locally.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--no-browser", action="store_true")
    args = parser.parse_args()

    server = ThreadingHTTPServer((args.host, args.port), ZeroSightHandler)
    url = f"http://{args.host}:{args.port}"
    print(f"[Zero-Sight] Running at {url} (Press Ctrl+C to stop)")

    if not args.no_browser:
        threading.Timer(0.5, lambda: webbrowser.open(url)).start()

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[Zero-Sight] Stopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
