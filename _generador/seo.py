# -*- coding: utf-8 -*-
"""Recursos de marca y SEO que no son páginas: favicon.svg y og.svg (el PNG de og se renderiza con og.py)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen
from common import OUT

S = gen.S_PATH
fav = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64" role="img" aria-label="VUELCOS">
{gen.META}
<rect width="64" height="64" rx="12" fill="#0F172A"/>
<g transform="rotate(12 32 32) translate(16.5 7) scale(.5)"><path d="{S}" fill="none" stroke="#EF4444" stroke-width="22"/></g>
</svg>
'''
open(f'{OUT}/favicon.svg', 'w', encoding='utf-8').write(fav)

comp, (cw, ch), _o = gen.composition(gen.NAVY, gen.RED, tw=2.4)
s = 0.85
og = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630" width="1200" height="630" role="img" aria-label="VUELCOS: solicitudes de presupuesto ordenadas y avisadas">
{gen.META}
<rect width="1200" height="630" fill="#F8FAFC"/>
<rect x="0" y="618" width="1200" height="12" fill="#DC2626"/>
<g transform="translate(70 120) scale({s})">
{comp}
</g>
<g font-family="'Big Shoulders Display','Arial Narrow',Impact,sans-serif" font-weight="800" fill="#0F172A" font-size="72" letter-spacing="1">
<text x="470" y="150">SOLICITUDES DE</text>
<text x="470" y="222">PRESUPUESTO</text>
<text x="470" y="294" fill="#DC2626">ORDENADAS Y AVISADAS</text>
</g>
<g font-family="'Schibsted Grotesk',Arial,sans-serif" fill="#475569" font-size="28">
<text x="470" y="364">Formulario claro, aviso y registro ordenado</text>
<text x="470" y="402">para reformas y oficios.</text>
<text x="470" y="470" font-size="26" fill="#0F172A" font-weight="600">Alcance y precio por escrito antes de empezar.</text>
</g>
</svg>
'''
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'og.svg'), 'w', encoding='utf-8').write(og)
print('ok seo.py')
