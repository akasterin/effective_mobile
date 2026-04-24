import os
import sys
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler

class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/plain; charset=utf-8')
            self.end_headers()
            self.wfile.write("Hello from Effective Mobile!".encode())
        else:
            self.send_response(404)
            self.end_headers()

if __name__ == '__main__':
    port_env = os.getenv('APP_PORT')
    
    if port_env is None:
        print("ERROR: Environment variable 'APP_PORT' is not set.", file=sys.stderr)
        sys.exit(1)

    try:
        port = int(port_env)
        server = ThreadingHTTPServer(('0.0.0.0', port), SimpleHandler)
        print(f"STRICT MODE: Backend started on port {port}")
        server.serve_forever()
    except ValueError:
        print(f"ERROR: 'APP_PORT' ('{port_env}') is not a valid integer.", file=sys.stderr)
        sys.exit(1)