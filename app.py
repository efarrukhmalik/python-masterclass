"""Launch the local Python Masterclass workbench with Python 3.10 or newer."""

import argparse
from dataclasses import asdict
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import re
import subprocess
import sys
import webbrowser

if sys.version_info < (3, 10):
    raise SystemExit("Python Masterclass requires Python 3.10 or newer.")

from apps.catalog import LABS, ROOT
from apps import views


HOST = "127.0.0.1"
MAX_REQUEST = 24_000
STATIC = {"/style.css": "text/css", "/lab.js": "text/javascript"}


def worker(number):
    from apps.lessons import run

    try:
        inputs = json.load(sys.stdin)
        response = asdict(run(number, inputs))
    except ValueError as error:
        response = {"error": str(error)}
    print(json.dumps(response, ensure_ascii=True))


class Workbench(BaseHTTPRequestHandler):
    def setup(self):
        super().setup()
        self.connection.settimeout(15)

    def log_message(self, format, *args):
        pass

    def reply(self, status, body, content_type):
        data = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", f"{content_type}; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy",
                         "default-src 'self'; object-src 'none'; frame-ancestors 'none'; base-uri 'none'")
        self.end_headers()
        self.wfile.write(data)

    @property
    def local_host(self):
        return f"{HOST}:{self.server.server_port}"

    def do_GET(self):
        if self.headers.get("Host") != self.local_host:
            self.reply(403, "Open the local URL printed by app.py.", "text/plain")
            return
        if self.path == "/":
            self.reply(200, views.home(), "text/html")
            return
        if self.path in STATIC:
            asset = ROOT / "apps" / "static" / self.path[1:]
            self.reply(200, asset.read_text(encoding="utf-8"), STATIC[self.path])
            return
        match = re.fullmatch(r"/chapter/(\d{1,2})/?", self.path)
        if match and int(match[1]) in LABS:
            self.reply(200, views.chapter(int(match[1])), "text/html")
            return
        self.reply(404, "Open the chapter index at /.", "text/plain")

    def do_POST(self):
        match = re.fullmatch(r"/api/run/(\d{1,2})", self.path)
        if self.headers.get("Host") != self.local_host or self.headers.get("Origin") not in (None, f"http://{self.local_host}"):
            self.error(403, "Run examples from the local workbench.")
            return
        if not match or int(match[1]) not in LABS:
            self.error(404, "Choose a chapter from the index.")
            return
        if self.headers.get_content_type() != "application/json":
            self.error(415, "Expected JSON practice inputs.")
            return
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= MAX_REQUEST:
                self.error(413, "The practice inputs are too large or missing.")
                return
            payload = json.loads(self.rfile.read(size))
        except (ValueError, UnicodeError):
            self.error(400, "The practice inputs could not be read.")
            return
        try:
            run = subprocess.run(
                [sys.executable, "-X", "utf8", "-B", str(ROOT / "app.py"), "--worker", match[1]],
                input=json.dumps(payload), capture_output=True, encoding="utf-8", timeout=40,
            )
            if run.returncode:
                print(run.stderr, file=sys.stderr)
                self.error(500, "The example could not finish. Check the launch terminal for details.")
                return
            output = json.loads(run.stdout)
        except subprocess.TimeoutExpired:
            self.error(504, "The example took too long. Try a smaller input.")
            return
        except (OSError, ValueError):
            self.error(500, "The example did not return a readable result.")
            return
        self.reply(422 if "error" in output else 200, run.stdout, "application/json")

    def error(self, status, message):
        self.reply(status, json.dumps({"error": message}), "application/json")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chapter", type=int, choices=LABS, metavar="1–21", help="Open a specific hour")
    parser.add_argument("--port", type=int, default=0, help="Use a fixed local port (default: choose a free port)")
    parser.add_argument("--no-browser", action="store_true", help="Print the URL without opening a browser")
    parser.add_argument("--worker", type=int, choices=LABS, help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.worker is not None:
        worker(args.worker)
        return
    if not 0 <= args.port <= 65535:
        parser.error("--port must be between 0 and 65535")
    try:
        server = ThreadingHTTPServer((HOST, args.port), Workbench)
    except OSError as error:
        parser.exit(1, f"Could not start the local workbench: {error}\n")
    with server:
        path = f"/chapter/{args.chapter:02d}" if args.chapter else "/"
        url = f"http://{HOST}:{server.server_port}{path}"
        print(f"Python Masterclass is open at {url}\nPress Ctrl+C to stop.", flush=True)
        if not args.no_browser:
            webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
