"""Loopback-only policy demonstration using predefined cases."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from demo import run_demo
from urllib.parse import parse_qs, urlsplit
class Handler(BaseHTTPRequestHandler):
    def reply(self, status, result, content_type='application/json; charset=utf-8'):
        data = result if isinstance(result, bytes) else json.dumps(result).encode()
        self.send_response(status)
        self.send_header('Content-Type', content_type)
        self.send_header('Content-Length', str(len(data)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == '/':
            return self.reply(200, Path(__file__).with_name('index.html').read_bytes(), 'text/html; charset=utf-8')
        self.reply(404, {'error': 'Not found'})

    def do_POST(self):
        url = urlsplit(self.path)
        if url.path != '/api/case':
            return self.reply(404, {'error': 'Not found'})
        cases = parse_qs(url.query).get('name', [])
        try:
            if len(cases) != 1:
                raise ValueError('Choose one predefined case')
            return self.reply(200, run_demo(cases[0]))
        except ValueError as error:
            return self.reply(400, {'error': str(error)})

if __name__ == '__main__':
    print('SentinelAI local demo: http://127.0.0.1:8003', flush=True)
    ThreadingHTTPServer(('127.0.0.1', 8003), Handler).serve_forever()
