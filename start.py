"""CS 1342 Final Revision Guide - offline launcher.

Run:  python start.py      (Windows: py start.py)
Then the guide opens in your browser. Keep this window open while you study.
Press Ctrl+C here to stop.

The online copy runs code inside the browser. This launcher lets the guide work
with no internet: it serves the pages and runs code with your own Python.
Profiles and progress are saved in your browser, not in this folder.
Uses only the Python standard library.
"""

import json
import os
import socket
import subprocess
import sys
import tempfile
import threading
import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
APP_DIR = os.path.join(HERE, "site")

RUN_TIMEOUT = 5  # seconds a student's program may run
MAX_OUTPUT = 20000  # characters of output sent back
MAX_BODY = 200_000  # bytes accepted in one request

PORT = 0


def run_python(code, stdin):
    """Run a student's program in a fresh Python process with a time limit."""
    with tempfile.TemporaryDirectory(prefix="cs1342_") as work:
        script = os.path.join(work, "main.py")
        with open(script, "w", encoding="utf-8") as f:
            f.write(code)
        env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1")
        try:
            proc = subprocess.run(
                [sys.executable, "-I", script],
                input=stdin,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=RUN_TIMEOUT,
                cwd=work,
                env=env,
            )
        except subprocess.TimeoutExpired as exc:
            out = exc.stdout or ""
            if isinstance(out, bytes):
                out = out.decode("utf-8", "replace")
            return {"stdout": out[:MAX_OUTPUT], "stderr": "", "timeout": True, "ok": False}
        stderr = proc.stderr.replace(script, "main.py")
        return {
            "stdout": proc.stdout[:MAX_OUTPUT],
            "stderr": stderr[-4000:],
            "timeout": False,
            "ok": proc.returncode == 0,
        }


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=APP_DIR, **kwargs)

    def log_message(self, fmt, *args):  # keep the console quiet
        pass

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    # ---- safety: only answer requests meant for this local app ----
    def host_ok(self):
        host = (self.headers.get("Host") or "").lower()
        return host in (f"127.0.0.1:{PORT}", f"localhost:{PORT}")

    def origin_ok(self):
        origin = self.headers.get("Origin")
        if origin is None:
            return True
        return origin.lower() in (f"http://127.0.0.1:{PORT}", f"http://localhost:{PORT}")

    def do_GET(self):
        if not self.host_ok():
            return self.send_error(403)
        return super().do_GET()

    def do_POST(self):
        if not (self.host_ok() and self.origin_ok()):
            return self.send_error(403)
        # A custom header forces browsers to block cross-site requests to this server.
        if self.headers.get("X-CS1342") != "1":
            return self.send_error(403)
        if self.path.split("?")[0] != "/api/run":
            return self.send_json(404, {"error": "Not found."})
        try:
            length = int(self.headers.get("Content-Length") or 0)
            if length > MAX_BODY:
                raise ValueError("Request too large")
            body = json.loads(self.rfile.read(length).decode("utf-8") or "{}")
        except (ValueError, json.JSONDecodeError):
            return self.send_json(400, {"error": "Bad request."})
        code = body.get("code", "")
        stdin = body.get("stdin", "")
        if not isinstance(code, str) or not isinstance(stdin, str):
            return self.send_json(400, {"error": "Bad code."})
        return self.send_json(200, run_python(code, stdin))

    def send_json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def free_port(preferred=8642):
    for port in range(preferred, preferred + 50):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind(("127.0.0.1", port))
                return port
            except OSError:
                continue
    raise SystemExit("No free port found.")


def main():
    global PORT
    PORT = int(os.environ.get("CS1342_PORT") or free_port())
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    url = f"http://127.0.0.1:{PORT}/"
    print("=" * 56)
    print(" CS 1342 Final Revision Guide is running")
    print(f" Open: {url}")
    print(" Keep this window open. Press Ctrl+C to stop.")
    print("=" * 56)
    if not os.environ.get("CS1342_NO_BROWSER"):
        threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped. Your progress is saved in your browser.")


if __name__ == "__main__":
    main()
