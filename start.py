"""Local fallback for SplitStub 2. Python 3.9+, standard library."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import hashlib, webbrowser

def make_server():
    path = Path(__file__).resolve().with_name('index.html')
    if path.is_symlink():
        raise ValueError('Expected a regular file')
    page = path.read_bytes()
    if hashlib.sha256(page).hexdigest() != '306500b6ac89bd68d1496c2f3f414ebf40b4381073f1ae5c338fc003c8ed6847':
        raise ValueError('Use the original SplitStub index.html from the kit')
    class Demo(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass
        def do_GET(self):
            if self.path != '/' or self.headers.get('Host') != '127.0.0.1:'+str(self.server.server_port):
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header('Content-Type','text/html; charset=utf-8')
            self.send_header('Cache-Control','no-store')
            self.send_header('Content-Length',str(len(page)))
            self.send_header('Content-Security-Policy',"default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'")
            self.end_headers()
            self.wfile.write(page)
    return ThreadingHTTPServer(('127.0.0.1',0), Demo)

if __name__ == '__main__':
    with make_server() as server:
        url='http://127.0.0.1:%d/'%server.server_port
        print('Open',url,'on this computer. Press Ctrl+C to stop.',flush=True)
        webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
