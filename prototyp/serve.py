#!/usr/bin/env python3
"""Mini-Webserver für den Prototyp.

Bindet auf 0.0.0.0, damit die Seite auch von anderen Geräten im selben
WLAN erreichbar ist (Handy-Test). Nur für die Entwicklung gedacht.
"""
import os
import socket
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler

os.chdir(os.path.dirname(os.path.abspath(__file__)))

PORT = 8905


def lan_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('192.0.2.1', 1))   # TEST-NET-1, es fließen keine Daten
        return s.getsockname()[0]
    except OSError:
        return '127.0.0.1'
    finally:
        s.close()


class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()


print(f'Prototyp läuft auf:', flush=True)
print(f'  http://127.0.0.1:{PORT}       (dieser Mac)', flush=True)
print(f'  http://{lan_ip()}:{PORT}   (Handy im selben WLAN)', flush=True)
ThreadingHTTPServer(('0.0.0.0', PORT), Handler).serve_forever()
