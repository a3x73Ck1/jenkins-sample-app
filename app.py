import os
PORT = int(os.environ.get("PORT", 8000))
HTTPServer(("0.0.0.0", PORT), Handler).serve_forever()

from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        self.wfile.write(b"Hello Your Jenkins CI/CD! Build deployed OK\n")

    def log_message(self, *args):
        pass

if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
