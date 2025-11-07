#!/usr/bin/env python3
# Simple HTTP Server for HeriTrail Development
# Run with: python serve.py

import http.server
import socketserver
import os
import sys
from pathlib import Path

PORT = 3000
HOST = 'localhost'

class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.path = '/index.html'
        return http.server.SimpleHTTPRequestHandler.do_GET(self)

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        return super().end_headers()

try:
    os.chdir(Path(__file__).parent)
    
    with socketserver.TCPServer((HOST, PORT), Handler) as httpd:
        print(f"""
╔════════════════════════════════════════════╗
║         HeriTrail Development Server       ║
╠════════════════════════════════════════════╣
║  Server running at:                        ║
║  http://{HOST}:{PORT}                          ║
║                                            ║
║  Steps to run:                             ║
║  1. Fill config.js with your credentials  ║
║  2. Open browser to http://localhost:3000 ║
║                                            ║
║  To stop: Press Ctrl+C                    ║
╚════════════════════════════════════════════╝
        """)
        httpd.serve_forever()
except KeyboardInterrupt:
    print("\nServer stopped.")
    sys.exit(0)
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)
