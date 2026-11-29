# -*- coding: utf-8 -*-
"""Generador de la web VUELCOS v3. Uso: ver build.sh (variables de entorno en LEEME.md)."""
import os, glob, shutil, re
from common import *
import legal, pages_new, legacy_pages
from pages_new import URLS

ROOT = os.path.dirname(BASE)   # raíz del repositorio: aquí viven las imágenes y los iconos fuente
os.makedirs(f'{OUT}/assets/fonts', exist_ok=True)
if os.path.abspath(OUT) != os.path.abspath(ROOT):
    # Construcción en un directorio alternativo: se copian los recursos estáticos que no genera el script
    shutil.copytree(f'{ROOT}/assets/img', f'{OUT}/assets/img', dirs_exist_ok=True)
    for f in ('favicon.ico', 'icon-192.png', 'apple-touch-icon.png'):
        shutil.copy(f'{ROOT}/{f}', f'{OUT}/{f}')

# ---------- recursos: CSS, JS y tipografías propias ----------
FF = ''.join(f"@font-face{{font-family:'{fam}';font-weight:{w};font-display:swap;src:url(/assets/fonts/{fn}-latin-{w}-normal.woff2) format('woff2')}}"
             for fam, fn, ws in (('Big Shoulders Display', 'big-shoulders-display', (700, 800, 900)), ('Schibsted Grotesk', 'schibsted-grotesk', (400, 500, 600, 700))) for w in ws)
FIX = '.band .step p{color:#cbd5e1}footer .fh{margin:0 0 12px;font:700 13px/1 var(--body);letter-spacing:.12em;text-transform:uppercase;color:var(--paper)}'
css = FF + '\n' + read('css/base.css') + '\n' + read('css/extra.css') + '\n' + FIX + '\n' + read('css/v3.css')
open(f'{OUT}/assets/style.css', 'w', encoding='utf-8').write(css)
for f in ('site.js', 'form.js'):
    shutil.copy(os.path.join(BASE, 'js', f), f'{OUT}/assets/{f}')
for f in glob.glob(os.path.join(BASE, 'fonts', '*.woff2')):
    shutil.copy(f, f'{OUT}/assets/fonts/')

# ---------- miniatura de la imagen de la portada (aligera la descarga) ----------
from PIL import Image
os.makedirs(f'{OUT}/assets/img/t', exist_ok=True)
Image.open(f'{ROOT}/assets/img/web-de-negocio.jpg').resize((800, 600), Image.LANCZOS).save(f'{OUT}/assets/img/t/web-de-negocio.jpg', quality=78, optimize=True, progressive=True)

# ---------- páginas ----------
pages_new.build_all()
legacy_pages.build_legacy()

# ---------- legales (noindex) y 404 ----------
for path, title, desc, h1, body in legal.pages():
    items = [('Inicio', '/'), (h1, None)]
    ld = {"@context": "https://schema.org", "@graph": [{"@type": "WebPage", "url": D + path, "name": title, "inLanguage": "es"}]}
    h = head(title, desc, path, ld, noindex=True)
    h += f'<section class="tight"><div class="wrap" style="max-width:760px">{crumbs(items)}<h1>{h1}</h1>{legal.banner()}{body}</div></section>' + foot()
    write(path, h)
h = head('Página no encontrada | VUELCOS', 'La página que buscas no existe o ha cambiado de dirección. Vuelve al inicio de VUELCOS.', '/404.html',
         {"@context": "https://schema.org", "@type": "WebPage", "name": "Página no encontrada"}, noindex=True)
h += '<section class="tight"><div class="wrap" style="max-width:760px"><h1>Esta página no existe</h1><p style="margin-top:16px">Puede que la dirección esté mal escrita o que la página haya cambiado de sitio.</p><p style="margin-top:22px"><a class="btn btn-primary" href="/">Volver al inicio</a> <a class="btn btn-ghost" href="/solicitudes-de-presupuesto/">Ver el servicio principal</a></p></div></section>' + foot()
open(f'{OUT}/404.html', 'w', encoding='utf-8').write(h)

# ---------- sitemap y robots ----------
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url>\n    <loc>{D}{u}</loc>\n    <lastmod>{LAST}</lastmod>\n  </url>\n' for u in URLS) + '</urlset>\n'
open(f'{OUT}/sitemap.xml', 'w', encoding='utf-8').write(sm)
open(f'{OUT}/robots.txt', 'w', encoding='utf-8').write(f'User-agent: *\nAllow: /\n\nSitemap: {D}/sitemap.xml\n')

# ---------- comprobaciones de generación ----------
bad = []
for f in glob.glob(f'{OUT}/**/*.html', recursive=True):
    if '/_' in f or '/node_modules/' in f: continue
    t = open(f, encoding='utf-8').read()
    if 'TU-'+'DOMINIO' in t: bad.append(f)
assert not bad, f'Queda marcador de dominio en: {bad}'
assert 'TU-'+'DOMINIO' not in sm
print(len(URLS), 'URLs en el sitemap | dominio:', D, '| pendientes legales:', legal.pendientes() or 'ninguno')
if not WF_KEY: print('AVISO: VUELCOS_WF_KEY vacío: el formulario no podrá enviar.')
if not EMAIL: print('AVISO: VUELCOS_EMAIL vacío.')
