# -*- coding: utf-8 -*-
"""Renderiza og.svg a og-image.png (1200x630) con Chromium/Playwright, usando las tipografías propias."""
import os, sys, pathlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import OUT, BASE
from playwright.sync_api import sync_playwright
svg = open(os.path.join(BASE, 'og.svg'), encoding='utf-8').read()
fonts = ''.join(f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(file://{BASE}/fonts/{fn}-latin-{w}-normal.woff2) format('woff2')}}"
                for fam, fn, w in (('Big Shoulders Display', 'big-shoulders-display', 800), ('Schibsted Grotesk', 'schibsted-grotesk', 400), ('Schibsted Grotesk', 'schibsted-grotesk', 600)))
html = f'<!doctype html><meta charset="utf-8"><style>{fonts}html,body{{margin:0}}svg{{display:block}}</style>{svg}'
tmp = pathlib.Path(BASE) / '_og.html'
tmp.write_text(html, encoding='utf-8')
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1200, 'height': 630})
    pg.goto(f'file://{tmp}'); pg.wait_for_timeout(300)
    pg.screenshot(path=f'{OUT}/og-image.png'); b.close()
tmp.unlink()
print('ok og-image.png')
