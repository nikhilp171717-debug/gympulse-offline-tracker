import functools
import http.server
import os
import socketserver
import sys

PORT = 8080
WWW_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "www")


class GymPulseHandler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {
        **http.server.SimpleHTTPRequestHandler.extensions_map,
        ".webmanifest": "application/manifest+json; charset=utf-8",
        ".js": "application/javascript; charset=utf-8",
        ".html": "text/html; charset=utf-8",
        ".png": "image/png",
        ".json": "application/json; charset=utf-8",
        ".svg": "image/svg+xml",
    }

    def end_headers(self):
        # Ensure Service Worker updates reliably during local app launches
        if self.path.endswith("sw.js"):
            self.send_header("Cache-Control", "no-cache")
        super().end_headers()

    def log_message(self, format, *args):
        pass


if __name__ == "__main__":
    if not os.path.isdir(WWW_DIR):
        print(f"Missing www folder: {WWW_DIR}")
        sys.exit(1)

    handler = functools.partial(GymPulseHandler, directory=WWW_DIR)
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("127.0.0.1", PORT), handler) as httpd:
        print(f"GymPulse Offline App running at http://localhost:{PORT}/")
        print("Keep this window open while using the desktop app (or install it from Chrome/Edge).")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass
