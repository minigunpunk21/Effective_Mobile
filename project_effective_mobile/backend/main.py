from http.server import BaseHTTPRequestHandler, HTTPServer
from dotenv import load_dotenv
import os

load_dotenv()

HOST = os.environ["HOST"]
PORT = int(os.environ["PORT"])
RESPONSE_TEXT="Привет из Effective Mobile"
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            body = RESPONSE_TEXT.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_error(404, "Not Found")

    def log_message(self, format, *args):
        pass


if __name__ == "__main__":
    HTTPServer((HOST, PORT), Handler).serve_forever()
