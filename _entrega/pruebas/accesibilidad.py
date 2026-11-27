# -*- coding: utf-8 -*-
"""Accesibilidad automática con axe-core (WCAG 2.1 A/AA) sobre todas las páginas, escritorio y móvil. Uso: python3 accesibilidad.py RAIZ"""
import sys, os, json, glob, threading, http.server, socketserver, functools
from playwright.sync_api import sync_playwright
ROOT = os.path.abspath(sys.argv[1]); PORT = 8793; HERE = os.path.dirname(os.path.abspath(__file__))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
socketserver.TCPServer.allow_reuse_address = True
srv = socketserver.TCPServer(('127.0.0.1', PORT), functools.partial(Q, directory=ROOT)); threading.Thread(target=srv.serve_forever, daemon=True).start()
paths = []
for f in sorted(glob.glob(ROOT + '/**/index.html', recursive=True)) + [ROOT + '/404.html']:
    rel = os.path.relpath(f, ROOT)
    if rel.startswith(('_', 'node_modules')): continue
    paths.append('/' if rel == 'index.html' else '/' + rel[:-10] if rel.endswith('index.html') else '/' + rel)
axe = open(os.path.join(HERE, 'axe.min.js'), encoding='utf-8').read()
out = {}; total = 0
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for w in (1280, 390):
        ctx = br.new_context(viewport={'width': w, 'height': 900}); pg = ctx.new_page()
        for p in paths:
            pg.goto(f'http://127.0.0.1:{PORT}{p}'); pg.add_script_tag(content=axe)
            r = pg.evaluate("axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','best-practice']}}).then(r=>r.violations.map(v=>({id:v.id,impact:v.impact,n:v.nodes.length,help:v.help,ej:v.nodes.slice(0,2).map(n=>n.target.join(' '))})))")
            out[f'{w}px {p}'] = r; total += len(r)
            for v in r: print(f'{w}px {p}: {v["id"]} ({v["impact"]}) x{v["n"]} {v["ej"]}')
        ctx.close()
    br.close()
json.dump(out, open(os.path.join(HERE, 'accesibilidad-resultado.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'{len(paths)} páginas x 2 anchos; {total} tipos de infracción en total')
