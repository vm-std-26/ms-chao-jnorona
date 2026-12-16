import os
from http.server import BaseHTTPRequestHandler, HTTPServer

DEFAULT_PORT = 8000
LIVE_PATH = "/live"
CHAO_PATH = "/chao"


class ChaoHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == LIVE_PATH:
            self.respond(200, "ok")
        elif self.path == CHAO_PATH:
            self.respond(200, "chao")
        else:
            self.respond(404, "not found")

    def respond(self, statusCode, body):
        payload = body.encode("utf-8")
        self.send_response(statusCode)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, format, *args):
        if LIVE_PATH not in args[0]:
            super().log_message(format, *args)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", DEFAULT_PORT))
    print(f"ms-chao listening on port {port}", flush=True)
    HTTPServer(("0.0.0.0", port), ChaoHandler).serve_forever()
