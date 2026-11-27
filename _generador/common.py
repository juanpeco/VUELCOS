# -*- coding: utf-8 -*-
"""Piezas comunes del generador VUELCOS v3: configuración, cabecera/pie, formulario, iconos."""
import os, json, html as H

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('VUELCOS_OUT') or os.path.dirname(BASE)   # por defecto, la raíz del repositorio
D = os.environ.get('VUELCOS_DOMAIN', 'https://vuelcos.juan-peco.workers.dev').rstrip('/')
LAST = os.environ.get('VUELCOS_LASTMOD', '2026-11-27')
WF_KEY = os.environ.get('VUELCOS_WF_KEY', '')          # clave pública de Web3Forms (no se guarda en el código)
EMAIL = os.environ.get('VUELCOS_EMAIL', '')
E = lambda s: H.escape(s, quote=True)

def read(rel):
    return open(os.path.join(BASE, rel), encoding='utf-8').read()

LOGO_DEFS = read('css/logo-defs.svg.html')

# ---------- iconos (trazo, sin dependencias) ----------
_IC = {
 'form': '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/>',
 'list': '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h1M12 8h4M8 12h1M12 12h4M8 16h1M12 16h4"/>',
 'bell': '<path d="M6 17V11a6 6 0 1 1 12 0v6l1.5 2h-15z"/><path d="M10 21h4"/>',
 'sheet': '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M3 14h18M9 4v16"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 7 8.5 6 8.5-6"/>',
 'user': '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
}
def ic(name):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{_IC[name]}</svg>'

# ---------- navegación ----------
NAV = [('/solicitudes-de-presupuesto/', 'Solicitudes de presupuesto'),
       ('/paginas-web/', 'Páginas web'),
       ('/como-trabajamos/', 'Cómo trabajamos'),
       ('/preguntas-frecuentes/', 'Preguntas')]
WEB_SECTION = ('/servicios/', '/sectores/', '/nichos/', '/que-hacemos/', '/paginas-web/')

def _current(path, href):
    if href == '/paginas-web/':
        return path.startswith(WEB_SECTION)
    return path == href

# ---------- <head> ----------
def head(title, desc, path, ld, noindex=False):
    assert len(title) <= 60, (len(title), title)
    assert len(desc) <= 160, (len(desc), desc)
    url = f'{D}{path}'
    robots = 'noindex,follow' if noindex else 'index,follow,max-image-preview:large'
    og_alt = 'VUELCOS: solicitudes de presupuesto ordenadas y avisadas para pequeños negocios'
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="author" content="VUELCOS">
<meta name="description" content="{E(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="es" href="{url}">
<link rel="alternate" hreflang="x-default" href="{url}">
<meta name="theme-color" content="#0F172A">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/icon-192.png" sizes="192x192" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_ES">
<meta property="og:site_name" content="VUELCOS">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{D}/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{E(og_alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(desc)}">
<meta name="twitter:image" content="{D}/og-image.png">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=1)}
</script>
<link rel="preload" href="/assets/fonts/big-shoulders-display-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/schibsted-grotesk-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/style.css">
<script>document.documentElement.classList.add("js")</script>
</head>
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>
{LOGO_DEFS}
<header class="site-header">
  <div class="wrap bar">
    <a class="brand" href="/" aria-label="VUELCOS, inicio"><svg viewBox="0 0 400 252" role="img" aria-hidden="true"><use href="#logo"/></svg></a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav"><span class="bars" aria-hidden="true"><i></i></span><span class="lbl">Menú</span></button>
    <nav class="nav" id="nav" aria-label="Principal">
{''.join(f'      <a href="{h}"' + (' aria-current="page"' if _current(path, h) else '') + f'>{E(t)}</a>' + chr(10) for h, t in NAV)}      <a class="btn btn-primary" href="/contacto/">Cuéntanos tu caso</a>
    </nav>
  </div>
</header>
<main id="contenido">
'''

SVC_LINKS = [('/solicitudes-de-presupuesto/', 'Solicitudes de presupuesto'), ('/paginas-web/', 'Páginas web'),
             ('/servicios/', 'Servicios web y precios')]

def foot():
    return f'''</main>
<footer>
  <div class="wrap">
    <div class="foot">
      <div>
        <a class="brand" href="/" aria-label="VUELCOS, inicio"><svg viewBox="0 0 400 252" role="img" aria-hidden="true"><use href="#logo"/></svg></a>
        <p style="margin-top:14px;max-width:34ch;font-size:15px">Soluciones digitales sencillas para pequeños negocios: solicitudes de presupuesto ordenadas y avisadas.</p>
      </div>
      <div><p class="fh">Servicios</p><ul><li><a href="/solicitudes-de-presupuesto/">Solicitudes de presupuesto</a></li><li><a href="/paginas-web/">Páginas web</a></li><li><a href="/servicios/">Servicios web y precios</a></li></ul></div>
      <div><p class="fh">VUELCOS</p><ul><li><a href="/como-trabajamos/">Cómo trabajamos</a></li><li><a href="/preguntas-frecuentes/">Preguntas frecuentes</a></li><li><a href="/contacto/">Contacto</a></li><li><a href="/sectores/">Ejemplos por sector</a></li></ul></div>
      <div><p class="fh">Legal</p><ul><li><a href="/aviso-legal/">Aviso legal</a></li><li><a href="/privacidad/">Política de privacidad</a></li><li><a href="/cookies/">Política de cookies</a></li></ul></div>
    </div>
    <p class="legal">© 2026 VUELCOS. Alcance y precio por escrito antes de empezar.</p>
  </div>
</footer>
<script src="/assets/site.js" defer></script>
</body>
</html>
'''

def crumbs(items):
    lis = ''.join((f'<li><a href="{u}">{E(n)}</a></li>' if u else f'<li aria-current="page">{E(n)}</li>') for n, u in items)
    return f'<nav class="crumbs" aria-label="Migas de pan"><div class="wrap"><ol>{lis}</ol></div></nav>'

def bc_ld(items, path):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": D + (u or path)} for i, (n, u) in enumerate(items)]}

def org_nodes():
    return [{"@type": "Organization", "@id": f"{D}/#org", "name": "VUELCOS", "url": f"{D}/", "logo": f"{D}/icon-192.png"},
            {"@type": "WebSite", "@id": f"{D}/#web", "url": f"{D}/", "name": "VUELCOS", "inLanguage": "es", "publisher": {"@id": f"{D}/#org"}}]

def write(path, html):
    d = f'{OUT}{path}'
    os.makedirs(d, exist_ok=True)
    open(f'{d}index.html', 'w', encoding='utf-8').write(html)

def cta(label="Cuéntanos tu caso", href="/contacto/", second=("Ver cómo funciona", "/solicitudes-de-presupuesto/")):
    s = f'<a class="btn btn-ghost" href="{second[1]}">{E(second[0])}</a>' if second else ''
    return f'<div class="cta-row"><a class="btn btn-primary btn-lg" href="{href}"><span class="arrow">{E(label)}</span></a>{s}</div>'

def faq(items, open_first=False):
    return '<div class="faq">' + ''.join(f'<details{" open" if (open_first and i == 0) else ""}><summary>{E(q)}</summary><p>{E(a)}</p></details>' for i, (q, a) in enumerate(items)) + '</div>'

def faq_ld(items):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

# ---------- formulario (Web3Forms; el consentimiento y el anti-bots se mantienen tal cual) ----------
CHIPS = [("Solicitudes de presupuesto", "Solicitudes de presupuesto"),
         ("Landing de una oferta", "Landing de una oferta"),
         ("Web de negocio", "Web de negocio"),
         ("Tienda online sencilla", "Tienda online"),
         ("Otro (reservas, textos, mantenimiento…)", "Otro"),
         ("Todavía no lo sé", "Aún no lo sé")]

def form_block(dark_lead=True):
    chips = ''.join(f'<input type="radio" name="tipo" id="t{i+1}" value="{E(v)}"><label for="t{i+1}">{E(lab)}</label>' for i, (v, lab) in enumerate(CHIPS))
    email_attr = E(EMAIL)
    return f'''<section class="band" id="contacto">
  <div class="wrap contact-grid">
    <div>
      <span class="eyebrow">Contacto</span>
      <h2>Cuéntanos tu caso</h2>
      <p class="lead" style="margin-top:18px;color:#CBD5E1">Tres pasos cortos. No hace falta que lo tengas todo claro: nos basta con saber cómo recibes hoy las solicitudes.</p>
      <p style="margin-top:26px;font-weight:700;color:#fff">Qué ocurre cuando envías el formulario</p>
      <ol class="after-send">
        <li><b>1</b><span>Recibimos tu mensaje y lo leemos nosotros, sin intermediarios.</span></li>
        <li><b>2</b><span>Si falta algo para valorar tu caso, te lo preguntamos.</span></li>
        <li><b>3</b><span>Te proponemos el siguiente paso. Alcance y precio, por escrito antes de empezar; enviar el formulario no te compromete a nada.</span></li>
      </ol>
      <p class="muted" id="mail-line" style="margin-top:26px" hidden></p>
      <noscript><p class="noscript-box">Este formulario necesita JavaScript. Sin él, puedes escribirnos a <a href="mailto:{email_attr}" style="color:var(--ink)">{email_attr}</a> contando cómo recibes hoy las solicitudes de presupuesto.</p></noscript>
    </div>

    <form class="form" id="form" novalidate data-wf-key="{E(WF_KEY)}" data-email="{email_attr}" aria-label="Formulario de contacto">
      <div class="progress" aria-hidden="true"><i class="on"></i><i></i><i></i></div>
      <p class="stepno" id="stepno" aria-live="polite">Paso 1 de 3</p>

      <fieldset data-step="1">
        <legend>¿Qué necesitas?</legend>
        <div class="chips">
          {chips}
        </div>
        <p class="err" id="err1" role="alert"></p>
      </fieldset>

      <fieldset data-step="2" hidden>
        <legend>Cuéntanos lo esencial</legend>
        <div class="field"><label for="empresa">Empresa o actividad <span class="hint">(opcional)</span></label>
          <input id="empresa" name="empresa" autocomplete="organization"></div>
        <div class="field"><label for="detalle">¿Cómo recibes ahora las solicitudes y qué necesitas resolver?</label>
          <textarea id="detalle" name="detalle"></textarea></div>
        <div class="field"><label for="plazo">¿Para cuándo lo quieres?</label>
          <select id="plazo" name="plazo">
            <option>Lo antes posible</option><option>En uno o dos meses</option><option>Sin prisa</option>
          </select></div>
        <div class="field" id="dto-bloque"><p style="margin:0 0 8px;font-weight:600">Descuentos de lanzamiento para páginas web (opcional)</p>
          <p style="margin:0 0 10px;font-size:14px">Válidos para proyectos de creación de páginas web aceptados hasta el 31 de marzo de 2027. Se aplican sobre el precio del proyecto, sin IVA, y se confirman por escrito en la propuesta.</p>
          <div style="display:flex;gap:10px;align-items:flex-start;margin-bottom:8px"><input type="checkbox" id="dto-pago" style="margin-top:5px;width:auto"><label for="dto-pago" style="font-size:14px"><strong>10 %</strong> si pagas el 100 % al aceptar la propuesta.</label></div>
          <div style="display:flex;gap:10px;align-items:flex-start"><input type="checkbox" id="dto-caso" style="margin-top:5px;width:auto"><label for="dto-caso" style="font-size:14px"><strong>15 %</strong> si nos permites enseñar tu web como caso real, con tu autorización por escrito. Con las dos condiciones, <strong>20 %</strong>.</label></div></div>
        <p class="err" id="err2" role="alert"></p>
      </fieldset>

      <fieldset data-step="3" hidden>
        <legend>¿Cómo te respondemos?</legend>
        <div class="field"><label for="nombre">Nombre</label><input id="nombre" name="nombre" autocomplete="name"></div>
        <div class="field"><label for="dato">Correo o teléfono</label><input id="dato" name="contacto" autocomplete="email"></div>
        <div class="field" style="display:flex;gap:10px;align-items:flex-start"><input type="checkbox" id="consent" style="margin-top:5px;width:auto"><label for="consent" style="font-size:14px">He leído la <a href="/privacidad/">política de privacidad</a> y acepto que se usen mis datos para responder a mi consulta.</label></div>
        <input type="checkbox" name="botcheck" id="botcheck" style="display:none" tabindex="-1" autocomplete="off">
        <p class="err" id="err3" role="alert"></p>
      </fieldset>

      <div class="form-nav">
        <button class="btn btn-ghost" type="button" id="back" hidden>Atrás</button>
        <button class="btn btn-primary" type="button" id="next" style="margin-left:auto">Siguiente</button>
      </div>

      <div class="result" id="result" hidden>
        <h3 style="font-size:20px">Tu mensaje está listo</h3>
        <p class="muted" id="result-note"></p>
        <pre id="summary"></pre>
        <div class="cta-row">
          <button class="btn btn-primary" type="button" id="copy">Copiar mensaje</button>
          <button class="btn btn-ghost" type="button" id="restart">Empezar de nuevo</button>
        </div>
        <p class="muted" id="copied" aria-live="polite"></p>
      </div>
    </form>
  </div>
</section>
<script src="/assets/form.js" defer></script>
'''
