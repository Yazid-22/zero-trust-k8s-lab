import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = int(os.environ.get("PORT", "8080"))
ENV_NAME = os.environ.get("APP_ENV", "local")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            payload = {"status": "ok", "env": ENV_NAME}
            code = 200
        elif self.path == "/":
            payload = {
                "service": "zero-trust-demo-api",
                "env": ENV_NAME,
                "endpoints": ["/", "/health"],
            }
            code = 200
        else:
            payload = {"error": "not found"}
            code = 404

        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        # Keep container stdout clean and readable
        print(f"[api] {self.address_string()} - {format % args}", flush=True)


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", PORT), Handler)
    print(f"Starting server on 0.0.0.0:{PORT} (env={ENV_NAME})", flush=True)
    server.serve_forever()
