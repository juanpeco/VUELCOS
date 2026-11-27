# -*- coding: utf-8 -*-
"""Auditoría automática de la web generada. Uso: python3 auditoria.py RAIZ [PUERTO]
Sirve RAIZ en local, abre cada página con Chromium y comprueba maquetación, enlaces, SEO y textos prohibidos.
No envía nada a terceros: cualquier petición externa se bloquea."""
import sys, os, re, json, threading, http.server, socketserver, functools, urllib.parse, glob
from html.parser import HTMLParser
from playwright.sync_api import sync_playwright
ROOT = os.path.abspath(sys.argv[1]); PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 8791
DOMAIN = 'https://vuelcos.juan-peco.workers.dev'
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
Handler = functools.partial(Q, directory=ROOT)
socketserver.TCPServer.allow_reuse_address = True
srv = socketserver.TCPServer(('127.0.0.1', PORT), Handler); threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f'http://127.0.0.1:{PORT}'

pages = []
for f in sorted(glob.glob(ROOT + '/**/index.html', recursive=True)) + [ROOT + '/404.html']:
    rel = os.path.relpath(f, ROOT)
    if rel.startswith(('_', 'node_modules')): continue
    path = '/' if rel == 'index.html' else '/' + rel[:-len('index.html')] if rel.endswith('index.html') else '/' + rel
    pages.append((path, f))
sm = set(re.findall(r'<loc>([^<]+)</loc>', open(ROOT + '/sitemap.xml', encoding='utf-8').read()))
WIDTHS = [1280, 1024, 390, 360]
FORBIDDEN = [r'garantiz', r'300\s?[-–]\s?600', r'4\s?[-–]\s?8 horas', r'1\.500', r'testimonio', r'TU-'+'DOMINIO', r'Juan Peco', r'\bIBAN\b', r'ES\d{2}\s?\d{4}']
report = {'pages': {}, 'problemas': []}
def prob(p, msg): report['problemas'].append(f'{p}: {msg}')

class P(HTMLParser):
    def __init__(s): super().__init__(); s.links = []; s.ids = set(); s.imgs = []; s.hs = []; s._h = None; s.meta = {}; s.title = ''; s._t = False; s.ld = []; s._ld = False; s.canon = None; s.hreflang = []; s.text = []
    def handle_starttag(s, t, a):
        a = dict(a)
        if 'id' in a: s.ids.add(a['id'])
        if t == 'a' and 'href' in a: s.links.append(a['href'])
        if t == 'img': s.imgs.append(a)
        if t in ('h1', 'h2', 'h3', 'h4'): s._h = t; s.hs.append([t, ''])
        if t == 'meta':
            k = a.get('name') or a.get('property')
            if k: s.meta[k] = a.get('content', '')
        if t == 'link' and a.get('rel') == 'canonical': s.canon = a.get('href')
        if t == 'link' and a.get('rel') == 'alternate' and a.get('hreflang'): s.hreflang.append((a['hreflang'], a['href']))
        if t == 'title' and not s.title: s._t = True
        if t == 'script' and a.get('type') == 'application/ld+json': s._ld = True
    def handle_endtag(s, t):
        if t in ('h1', 'h2', 'h3', 'h4'): s._h = None
        if t == 'title': s._t = False
        if t == 'script': s._ld = False
    def handle_data(s, d):
        if s._h and s.hs: s.hs[-1][1] += d
        if s._t: s.title += d
        if s._ld: s.ld.append(d)
        s.text.append(d)
parsed = {}
for path, f in pages:
    html = open(f, encoding='utf-8').read(); p = P(); p.feed(html); parsed[path] = (p, html)
    rp = report['pages'].setdefault(path, {})
    rp['title'] = p.title.strip(); rp['h1'] = [h for t, h in p.hs if t == 'h1']
    noindex = 'noindex' in p.meta.get('robots', '')
    rp['noindex'] = noindex
    if not (10 <= len(p.title.strip()) <= 60): prob(path, f'title longitud {len(p.title.strip())}')
    d = p.meta.get('description', '')
    if not (50 <= len(d) <= 160): prob(path, f'description longitud {len(d)}')
    if p.canon != DOMAIN + path and path != '/404.html': prob(path, f'canonical {p.canon}')
    if path == '/404.html' and p.canon != DOMAIN + '/404.html': prob(path, f'canonical 404 {p.canon}')
    if len(rp['h1']) != 1: prob(path, f'h1 count {len(rp["h1"])}')
    last = 0
    for t, h in p.hs:
        lv = int(t[1])
        if lv > last + 1 and last: prob(path, f'salto de encabezado h{last}→h{lv}')
        last = lv
    for k in ('og:title', 'og:description', 'og:url', 'og:image', 'twitter:card'):
        if not p.meta.get(k): prob(path, f'falta {k}')
    if not noindex and (DOMAIN + path) not in sm and path != '/404.html': prob(path, 'indexable y fuera del sitemap')
    if noindex and (DOMAIN + path) in sm: prob(path, 'noindex dentro del sitemap')
    if p.meta.get('author') != 'VUELCOS': prob(path, f'author={p.meta.get("author")}')
    for im in p.imgs:
        if 'alt' not in im: prob(path, f'img sin alt {im.get("src")}')
        if not im.get('width') or not im.get('height'): prob(path, f'img sin width/height {im.get("src")}')
    for blk in p.ld:
        try: json.loads(blk)
        except Exception as e: prob(path, f'JSON-LD inválido {e}')
    txt = ' '.join(p.text) + html
    vis = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', html, flags=re.S)
    for pat in FORBIDDEN:
        if re.search(pat, vis if pat not in (r'TU-'+'DOMINIO',) else html):
            # «Juan Peco» y «garantiz» se revisan a mano abajo
            if pat == r'Juan Peco' and path in ('/aviso-legal/', '/privacidad/', '/cookies/'): continue
            report.setdefault('textos_a_revisar', []).append(f'{path}: /{pat}/')
# enlaces internos
for path, (p, html) in parsed.items():
    for h in p.links:
        if h.startswith(('mailto:', 'tel:')): continue
        u = urllib.parse.urlparse(h)
        if u.scheme in ('http', 'https'):
            report.setdefault('enlaces_externos', []).append(f'{path} -> {h}'); continue
        tgt = u.path or path
        if tgt.endswith('/'): fp = ROOT + tgt + 'index.html'
        else: fp = ROOT + tgt
        if not os.path.exists(fp): prob(path, f'enlace roto {h}'); continue
        if u.fragment:
            tp = parsed.get(tgt if tgt.endswith('/') or tgt == '/404.html' else tgt)
            if tp and u.fragment not in tp[0].ids: prob(path, f'ancla inexistente {h}')
SOLO_ESTATICO = os.environ.get('SOLO_ESTATICO') == '1'
# navegador
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for path, _ in ([] if SOLO_ESTATICO else pages):
        res = {}
        for w in WIDTHS:
            ctx = br.new_context(viewport={'width': w, 'height': 800}); pg = ctx.new_page()
            errs = []; ext = []
            pg.on('console', lambda m, errs=errs: errs.append(m.text) if m.type == 'error' else None)
            pg.on('pageerror', lambda e, errs=errs: errs.append(str(e)))
            def route(r, ext=ext):
                if r.request.url.startswith(BASE): r.continue_()
                else: ext.append(r.request.url); r.abort()
            pg.route('**/*', route)
            pg.goto(BASE + path, wait_until='load')
            H = pg.evaluate('document.documentElement.scrollHeight')
            for y in range(0, H, 500): pg.evaluate(f'window.scrollTo(0,{y})'); pg.wait_for_timeout(30)
            pg.wait_for_timeout(150)
            sw = pg.evaluate('document.documentElement.scrollWidth'); iw = pg.evaluate('window.innerWidth')
            res[w] = {'scrollWidth': sw, 'innerWidth': iw}
            if sw > iw: 
                off = pg.evaluate("""()=>{const o=[];document.querySelectorAll('body *').forEach(e=>{const r=e.getBoundingClientRect();if(r.right>innerWidth+1&&r.width>0)o.push(e.tagName+'.'+e.className+' '+Math.round(r.right))});return o.slice(0,5)}""")
                prob(path, f'desbordamiento horizontal a {w}px ({sw}>{iw}) {off}')
            if errs: prob(path, f'errores de consola a {w}px: {errs[:3]}')
            if ext: prob(path, f'peticiones externas {ext[:3]}')
            broken = pg.evaluate("[...document.images].filter(i=>i.complete&&i.naturalWidth===0).map(i=>i.src)")
            if broken: prob(path, f'imágenes rotas {broken}')
            # tamaño mínimo de objetivos táctiles en móvil (aviso)
            if w == 390:
                small = pg.evaluate("""()=>[...document.querySelectorAll('a.btn,button,.chips label,summary')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&r.height<40}).map(e=>e.textContent.trim().slice(0,30))""")
                if small: res['objetivos_pequenos_390'] = small
            ctx.close()
        report['pages'][path]['anchos'] = res
    br.close()
json.dump(report, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), ('auditoria-estatica-resultado.json' if SOLO_ESTATICO else 'auditoria-resultado.json')), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(pages), 'páginas auditadas;', len(report['problemas']), 'problemas')
for x in report['problemas']: print(' -', x)
for x in report.get('textos_a_revisar', []): print(' ?', x)
print('externos:', len(report.get('enlaces_externos', [])))
