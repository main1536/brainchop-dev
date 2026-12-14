#!/usr/bin/env python3
"""Local static server for the built BrainChop dist/ folder.

BrainChop needs cross-origin isolation (COOP/COEP) for the threaded-CPU WASM
backend (SharedArrayBuffer). Vite's preview server sets these headers in dev,
but a plain static server does not - so this script adds them.

Usage:
    python serve.py [port] [--open]
"""
import http.server
import os
import socketserver
import sys
import threading
import webbrowser

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dist")

ISOLATION_HEADERS = (
    ("Cross-Origin-Opener-Policy", "same-origin"),
    ("Cross-Origin-Embedder-Policy", "require-corp"),
    ("Cross-Origin-Resource-Policy", "same-origin"),
)


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def log_message(self, fmt, *args):
        pass

    def end_headers(self):
        for k, v in ISOLATION_HEADERS:
            self.send_header(k, v)
        # Local mirror: never cache, so rebuilds show up immediately.
        self.send_header("Cache-Control", "no-store, max-age=0")
        super().end_headers()

    def guess_type(self, path):
        ext = os.path.splitext(path)[1].lower()
        if ext == ".js":
            return "text/javascript"
        if ext == ".mjs":
            return "text/javascript"
        if ext == ".css":
            return "text/css"
        if ext == ".wasm":
            return "application/wasm"
        if ext in (".nii", ".gz", ".bin"):
            return "application/octet-stream"
        if ext == ".webmanifest":
            return "application/manifest+json"
        return super().guess_type(path)


class Server(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = False


def port_in_use(port):
    import socket

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.25)
        return s.connect_ex(("127.0.0.1", port)) == 0


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    want_open = "--open" in sys.argv
    start = int(args[0]) if args else 5601
    httpd = None
    for port in range(start, start + 20):
        if port_in_use(port):
            print("port %d busy, trying %d ..." % (port, port + 1))
            continue
        try:
            httpd = Server(("127.0.0.1", port), Handler)
            break
        except OSError:
            print("port %d busy, trying %d ..." % (port, port + 1))
    if httpd is None:
        print("no free port found")
        return
    url = "http://127.0.0.1:%d/" % httpd.server_address[1]
    print("BrainChop local build")
    print("  -> " + url)
    print("Ctrl+C to stop")
    if want_open:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nstopped")
    finally:
        httpd.server_close()


if __name__ == "__main__":
    main()
