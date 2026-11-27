# -*- coding: utf-8 -*-
"""Capturas de pantalla completas (escritorio 1280 y móvil 390). Uso: python3 capturas.py RAIZ"""
import sys, os, threading, http.server, socketserver, functools
from playwright.sync_api import sync_playwright
ROOT = os.path.abspath(sys.argv[1]); PORT = 8795; HERE = os.path.dirname(os.path.abspath(__file__))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
socketserver.TCPServer.allow_reuse_address = True
srv = socketserver.TCPServer(('127.0.0.1', PORT), functools.partial(Q, directory=ROOT)); threading.Thread(target=srv.serve_forever, daemon=True).start()
PAGES = {'inicio': '/', 'solicitudes-de-presupuesto': '/solicitudes-de-presupuesto/', 'paginas-web': '/paginas-web/', 'como-trabajamos': '/como-trabajamos/',
         'preguntas-frecuentes': '/preguntas-frecuentes/', 'contacto': '/contacto/', 'servicios': '/servicios/', 'servicio-landing': '/servicios/landing/',
         'servicio-mantenimiento': '/servicios/mantenimiento/', 'sectores': '/sectores/', 'sector-reformas': '/sectores/reformas/', 'nicho-fontaneros': '/nichos/fontaneros/',
         'que-hacemos': '/que-hacemos/', 'aviso-legal': '/aviso-legal/', 'privacidad': '/privacidad/', 'cookies': '/cookies/', '404': '/404.html'}
out = os.path.join(os.path.dirname(HERE), 'capturas'); os.makedirs(out, exist_ok=True)
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for tag, w in (('escritorio', 1280), ('movil', 390)):
        ctx = br.new_context(viewport={'width': w, 'height': 900}, device_scale_factor=1); pg = ctx.new_page()
        for name, path in PAGES.items():
            pg.goto(f'http://127.0.0.1:{PORT}{path}'); pg.wait_for_timeout(200)
            H = pg.evaluate('document.documentElement.scrollHeight')
            for y in range(0, H, 500): pg.evaluate(f'window.scrollTo(0,{y})'); pg.wait_for_timeout(40)
            pg.evaluate('window.scrollTo(0,0)'); pg.wait_for_timeout(200)
            pg.screenshot(path=f'{out}/{tag}-{name}.jpg', full_page=True, type='jpeg', quality=72)
        ctx.close()
    br.close()
print('capturas:', len(os.listdir(out)))
