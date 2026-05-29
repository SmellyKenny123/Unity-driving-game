from http.server import HTTPServer, SimpleHTTPRequestHandler
import mimetypes
import os

class BrotliHTTPRequestHandler(SimpleHTTPRequestHandler):
    def send_head(self):
        if self.path.endswith('.br'):
            path = self.translate_path(self.path)
            if os.path.isdir(path):
                return super().send_head()
            if not os.path.exists(path):
                return super().send_head()

            content_type, _ = mimetypes.guess_type(self.path[:-3])
            if content_type is None:
                content_type = 'application/octet-stream'

            f = open(path, 'rb')
            self.send_response(200)
            self.send_header('Content-type', content_type)
            self.send_header('Content-Encoding', 'br')
            fs = os.fstat(f.fileno())
            self.send_header('Content-Length', str(fs.st_size))
            self.send_header('Last-Modified', self.date_time_string(fs.st_mtime))
            self.end_headers()
            return f
        return super().send_head()


def run(server_class=HTTPServer, handler_class=BrotliHTTPRequestHandler, port=8000):
    server_address = ('', port)
    try:
        httpd = server_class(server_address, handler_class)
    except OSError as e:
        print(f'Error: could not bind to port {port}: {e}')
        return
    print(f'Serving Unity WebGL build at http://127.0.0.1:{port}/')
    print('Press Ctrl+C to stop.')
    httpd.serve_forever()


if __name__ == '__main__':
    import sys
    port = 8000
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
        except ValueError:
            print('Usage: python3 server.py [port]')
            sys.exit(1)
    run(port=port)
