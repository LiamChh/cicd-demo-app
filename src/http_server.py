import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

from src.calculator import add


def handle_request(path):
    url = urlparse(path)

    if url.path == "/health":
        return 200, {"status": "ok"}

    if url.path == "/add":
        params = parse_qs(url.query)
        try:
            a = int(params["a"][0])
            b = int(params["b"][0])
            return 200, {"result": add(a, b)}
        except (ValueError, KeyError):
            return 400, {"error": "Invalid parameters"}

    return 404, {"error": "Not found"}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, data = handle_request(self.path)
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
