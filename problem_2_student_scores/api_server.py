"""A small local HTTP API that returns the student score data."""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "students.json"


class StudentHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path not in ("/students", "/students/"):
            self.send_error(404, "Endpoint not found")
            return
        try:
            data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
            body = json.dumps(data).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        except (OSError, json.JSONDecodeError):
            self.send_error(500, "Could not read student data")

    def log_message(self, format_string, *args):
        # Keep the terminal output short and readable.
        print("API:", format_string % args)


def run_server(host="127.0.0.1", port=8765):
    server = ThreadingHTTPServer((host, port), StudentHandler)
    print(f"Student API running at http://{host}:{port}/students")
    return server


if __name__ == "__main__":
    run_server().serve_forever()
