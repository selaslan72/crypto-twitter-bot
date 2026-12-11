"""Minimal Data API prototype. Uses synthetic sample data only."""
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os
from urllib.parse import urlparse

SAMPLE = {
    "id": "demo-001",
    "category": "product_availability",
    "product": "EXAMPLE-ITEM",
    "price": 99.0,
    "currency": "USD",
    "in_stock": True,
    "source": "synthetic-demo",
    "verified": False,
}

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/health":
            self.respond(200, {"status": "ok", "mode": "demo"})
        elif path == "/v1/sample":
            self.respond(200, {"data": SAMPLE, "payment_required": False})
        else:
            self.respond(404, {"error": "not_found"})

    def respond(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))
    HTTPServer(("127.0.0.1", port), Handler).serve_forever()
