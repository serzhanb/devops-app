import os
import psycopg2
from http.server import BaseHTTPRequestHandler, HTTPServer

port = 8000

def check_db():
    try:
        conn = psycopg2.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            connect_timeout=2
        )
        conn.close()
        return "DB OK"
    except Exception as e:
        return f"DB ERROR"

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        message = f"<h1>Hello DevOps 🚀</h1><p>{check_db()}</p>"

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        self.wfile.write(message.encode())

server = HTTPServer(("0.0.0.0", port), Handler)
print(f"Server running on port {port}")
server.serve_forever()
