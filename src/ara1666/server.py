"""Local-only HTTP server for ARA 1666."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import PORT, analyze, demo_result
from .web import PAGE


def health():
    return {"ok": True, "agente": "ara1666", "porta": PORT}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def _send(self, code, ctype, body):
        data = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/":
            self._send(200, "text/html; charset=utf-8", PAGE)
        elif self.path == "/api/health":
            self._send(200, "application/json", json.dumps(health()))
        elif self.path == "/api/demo":
            self._send(200, "application/json", json.dumps(demo_result(), indent=2))
        else:
            self._send(404, "application/json", json.dumps({"error": "not found"}))

    def do_POST(self):
        if self.path != "/api/analyze":
            self._send(404, "application/json", json.dumps({"error": "not found"}))
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            data = json.loads(self.rfile.read(length) or b"{}")
            self._send(200, "application/json", json.dumps(analyze(data), indent=2))
        except Exception as exc:  # invalid input is a client error
            self._send(400, "application/json", json.dumps({"error": str(exc)}))


def make_server(port=PORT):
    return ThreadingHTTPServer(("127.0.0.1", port), Handler)


def serve():
    print(f"ARA 1666 Botany Field Guide Builder at http://127.0.0.1:{PORT}")
    make_server().serve_forever()
