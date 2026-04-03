#!/usr/bin/env python3
"""
NutriCalc - Servidor Local do Site
Clique duas vezes (ou rode: python iniciar_site.py)
O site abrirá automaticamente no seu navegador.
"""
import os, sys, threading, webbrowser
from http.server import HTTPServer, SimpleHTTPRequestHandler

PORT = 8765
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    def end_headers(self):
        # Headers para download correto do .exe
        if self.path.endswith('.exe'):
            self.send_header('Content-Disposition', 'attachment; filename="NutriCalc.exe"')
            self.send_header('Content-Type', 'application/octet-stream')
        self.send_header('Access-Control-Allow-Origin', '*')
        super().end_headers()

    def log_message(self, format, *args):
        pass  # Silencia o log no terminal

def abrir_browser():
    import time; time.sleep(1.2)
    webbrowser.open(f'http://localhost:{PORT}/index.html')

print("=" * 50)
print("  NutriCalc - LogomaniaJF")
print(f"  Site rodando em: http://localhost:{PORT}")
print("  Feche esta janela para encerrar.")
print("=" * 50)

threading.Thread(target=abrir_browser, daemon=True).start()

try:
    httpd = HTTPServer(('localhost', PORT), Handler)
    httpd.serve_forever()
except KeyboardInterrupt:
    print("\nServidor encerrado.")
    sys.exit(0)
