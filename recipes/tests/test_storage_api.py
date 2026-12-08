"""Storage helpers: a stalled call times out instead of holding the import
lock forever, and an error carries Storage's own reason, not just a URL."""
from __future__ import annotations

import json
import socket
import threading
import time
from http.server import BaseHTTPRequestHandler, HTTPServer

import pytest

import backend  # noqa: E402 — conftest stubs SDKs before this import


@pytest.fixture
def fake_storage(monkeypatch):
    """Storage that answers every request with the status and body set on it."""
    answer = {"status": 400, "body": b"", "type": "application/json"}

    class Handler(BaseHTTPRequestHandler):
        def _reply(self):
            self.send_response(answer["status"])
            self.send_header("Content-Type", answer["type"])
            self.send_header("Content-Length", str(len(answer["body"])))
            self.end_headers()
            self.wfile.write(answer["body"])

        do_GET = do_POST = do_PUT = do_DELETE = _reply

        def log_message(self, *_args):
            pass

    srv = HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    monkeypatch.setattr(backend, "STORAGE_URL", f"http://127.0.0.1:{srv.server_port}")
    yield answer
    srv.shutdown()
    srv.server_close()


def test_error_carries_storage_detail(fake_storage):
    fake_storage["body"] = json.dumps(
        {"detail": "mode must be missing, missing_and_opened or all"}).encode()
    with pytest.raises(RuntimeError) as exc:
        backend._api_post("recipes/5/to-shopping", {"mode": "everything"})
    assert "mode must be" in str(exc.value)
    assert "http://" not in str(exc.value)


def test_error_carries_storage_error_field(fake_storage):
    fake_storage["status"] = 409
    fake_storage["body"] = json.dumps({"error": "recipe is locked"}).encode()
    with pytest.raises(RuntimeError, match="recipe is locked"):
        backend._api_delete("recipes/5")


def test_error_without_json_falls_back_to_status_line(fake_storage):
    fake_storage["status"] = 502
    fake_storage["type"] = "text/html"
    fake_storage["body"] = b"<html>Bad Gateway</html>"
    with pytest.raises(RuntimeError, match="502 Bad Gateway"):
        backend._api_get("recipes")


def test_success_still_returns_json(fake_storage):
    fake_storage["status"] = 200
    fake_storage["body"] = b'[{"id": 1}]'
    assert backend._api_get("recipes") == [{"id": 1}]


def test_stalled_storage_times_out_and_frees_the_lock(monkeypatch):
    silent = socket.socket()  # accepts connections, never answers
    silent.bind(("127.0.0.1", 0))
    silent.listen(5)
    monkeypatch.setattr(backend, "STORAGE_URL", f"http://127.0.0.1:{silent.getsockname()[1]}")
    monkeypatch.setattr(backend, "STORAGE_TIMEOUT", 0.5, raising=False)
    outcome: dict = {}

    def reimport():  # holds the lock the way do_POST does
        with backend._op_lock:
            try:
                backend._api_get("recipes/1")
            except Exception as exc:  # noqa: BLE001
                outcome["exc"] = exc

    try:
        start = time.monotonic()
        t = threading.Thread(target=reimport, daemon=True)
        t.start()
        t.join(5)
        assert not t.is_alive(), "_api_get still blocked on a silent Storage"
        assert time.monotonic() - start < 5
        assert "exc" in outcome
        assert backend._op_lock.acquire(blocking=False), "_op_lock still held"
        backend._op_lock.release()
    finally:
        silent.close()
