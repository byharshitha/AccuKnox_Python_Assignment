"""Start the local API, run the student-score client, and stop the API."""

import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def wait_for_server(process, timeout=8):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError("API server stopped before becoming ready.")
        try:
            with urllib.request.urlopen("http://127.0.0.1:8765/students", timeout=0.5):
                return
        except (urllib.error.URLError, TimeoutError):
            time.sleep(0.15)
    raise TimeoutError("Timed out waiting for the student API server.")


def main():
    server = subprocess.Popen([sys.executable, str(BASE_DIR / "api_server.py")], cwd=BASE_DIR)
    try:
        wait_for_server(server)
        result = subprocess.run([sys.executable, str(BASE_DIR / "student_scores.py")], cwd=BASE_DIR)
        if result.returncode:
            raise SystemExit(result.returncode)
    finally:
        server.terminate()
        try:
            server.wait(timeout=3)
        except subprocess.TimeoutExpired:
            server.kill()
            server.wait()


if __name__ == "__main__":
    main()
