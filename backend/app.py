from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
import os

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
    # Порт берем из окружения или дефолт 8080
    port = int(os.getenv('APP_PORT', 8080))
    server = ThreadingHTTPServer(('0.0.0.0', port), SimpleHandler)
    print(f"Starting backend on port {port}...")
    server.serve_forever()