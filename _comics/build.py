#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera las páginas de VUELCOS COMICS (y la página de IA) a partir de config.json y art.py,
y las integra en la web existente (menú, pie, sitemap, robots). Es idempotente: se puede ejecutar varias veces.
Uso (desde la raíz del repo):  VUELCOS_DOMAIN=https://midominio.es python3 _comics/build.py
Sin VUELCOS_DOMAIN se usa el marcador https://TU-DOMINIO.es, igual que el resto de la web."""
import os, re, json, html as H, glob, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import art
CFG = json.load(open(f'{HERE}/config.json', encoding='utf-8'))
D = os.environ.get('VUELCOS_DOMAIN', 'https://TU-DOMINIO.es').rstrip('/')
LAST = os.environ.get('VUELCOS_LASTMOD', '2026-12-06')
E = lambda s: H.escape(s, quote=True)
def rd(p): return open(f'{ROOT}/{p}', encoding='utf-8').read()
def wr(p, s):
    os.makedirs(os.path.dirname(f'{ROOT}/{p}'), exist_ok=True); open(f'{ROOT}/{p}', 'w', encoding='utf-8').write(s)

# ---------- 1. integración en las páginas existentes ----------
NAV_OLD = '<a href="/servicios/">Servicios</a>'
NAV_NEW = ('<a href="/servicios/">Diseño web</a>\n      <a class="nav-comics" href="/comics-personalizados/">Cómics</a>\n      <a href="/inteligencia-artificial/">IA</a>')
FOOT_LI = '<li><a href="/comics-personalizados/">Cómics personalizados</a></li><li><a href="/inteligencia-artificial/">Inteligencia artificial</a></li>'
LEGAL_ADD = ' · <a href="/comics-personalizados/condiciones/">Condiciones de los cómics</a>'
def integrar(path):
    x = rd(path); o = x
    if 'nav-comics' not in x:
        x = x.replace(NAV_OLD, NAV_NEW, 1)
    if '/comics-personalizados/">Cómics personalizados' not in x:
        x = re.sub(r'((?:<h4>|<p class="fh">)Servicios(?:</h4>|</p>)<ul>)', lambda m: m.group(1) + FOOT_LI, x, count=1)
    if 'condiciones/">Condiciones de los cómics' not in x:
        x = x.replace('<a href="/cookies/">Política de cookies</a>', '<a href="/cookies/">Política de cookies</a>' + LEGAL_ADD, 1)
    if x != o: wr(path, x)
SKIP = ('comics-personalizados/', 'inteligencia-artificial/')
for f in glob.glob(f'{ROOT}/**/*.html', recursive=True):
    rel = os.path.relpath(f, ROOT)
    if rel.startswith(('_generador', 'node_modules', 'worker')) or rel.startswith(SKIP): continue
    integrar(rel)

# ---------- 2. plantilla ----------
base = rd('servicios/index.html')
DEFS = re.search(r'<svg width="0" height="0".*?</svg>', base, re.S).group(0)
HEADER = re.search(r'<header class="site-header">.*?</header>', base, re.S).group(0)
FOOTER = re.search(r'<footer>.*?</footer>', base, re.S).group(0)

def head(title, desc, path, ld, robots='index,follow,max-image-preview:large', css=('/assets/comics.css',), og=None):
    assert len(title) <= 60, (len(title), title); assert len(desc) <= 160, (len(desc), desc)
    url = f'{D}{path}'; og = og or f'{D}/og-image.png'
    links = ''.join(f'<link rel="stylesheet" href="{c}">' for c in css)
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="author" content="Juan Peco">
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
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="VUELCOS COMICS: viñetas de ejemplo de cómics personalizados">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(desc)}">
<meta name="twitter:image" content="{og}">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=1)}
</script>
<link rel="stylesheet" href="/assets/style.css">{links}
</head>
'''
def crumbs(items):
    li = ''.join(f'<li><a href="{u}">{E(n)}</a></li>' for n, u in items[:-1]) + f'<li aria-current="page">{E(items[-1][0])}</li>'
    return f'<nav class="crumbs" aria-label="Migas de pan"><div class="wrap"><ol>{li}</ol></div></nav>'
def bc_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": f'{D}{u}'} for i, (n, u) in enumerate(items)]}
def page(h, body, extra_body_cls='', tail=''):
    return f'{h}<body class="{extra_body_cls}">\n<a class="skip" href="#contenido">Saltar al contenido</a>\n{DEFS}\n{HEADER}\n<main id="contenido">\n{body}\n</main>\n{FOOTER}\n{tail}</body>\n</html>\n'

P = CFG['productos']; CUR = CFG['moneda']; EMAIL = CFG['contacto']['email']; WA = CFG['contacto']['whatsapp']
FORM = '/comics-personalizados/encargo/'

# ---------- 3. landing ----------
def pn(sym, alt=None): return art.panel_svg(sym, alt)
def prodcards():
    out = ''
    for p in P:
        top = p.get('destacado')
        li = ''.join(f'<li>{E(i)}</li>' for i in p['incluye'])
        out += (f'<article class="prod{" top" if top else ""}">' + ('<span class="ribbon">La más elegida</span>' if False else '') +
                f'<h3>{E(p["nombre"])}</h3><ul>{li}</ul><p class="pr">Precio de referencia <br><b>{p["precio"]} {CUR}</b></p>'
                f'<a class="btn {"btn-primary" if top else "btn-ghost"}" href="{FORM}?modalidad={p["id"]}">Quiero mi aventura</a></article>')
    return out
FAQ = [
 ('¿Puedo aparecer yo mismo en el cómic?', 'Sí. Puedes ser el protagonista o uno de ellos. Nos envías tus fotografías y nos cuentas cómo eres; el resto es tu historia.'),
 ('¿Puedo incluir a mis hijos?', 'Sí. Cuando aparecen menores de edad, el padre, la madre o el tutor legal debe confirmar su autorización en el formulario antes de enviar el encargo.'),
 ('¿Puedo incluir mascotas?', 'Sí. Los perros, gatos, loros o cualquier otra mascota pueden ser protagonistas. Añade sus fotografías y una pequeña descripción de su carácter.'),
 ('¿Tengo que escribir un guion?', 'No. Puedes contarlo con tus palabras, incluso de forma desordenada. Nosotros organizamos tu historia en escenas respetando lo que nos pidas.'),
 ('¿Puedo decidir qué hace cada personaje?', 'Sí. En el formulario puedes describir cada escena: quién aparece, qué ocurre, qué hace cada personaje y qué dice. Si prefieres no entrar en detalle, también puedes dejarlo más abierto.'),
 ('¿Puedo elegir el estilo de ilustración?', 'Sí. Puedes elegir entre cómic infantil, superhéroes, manga, aventuras cinematográficas, fantasía, caricatura o ilustración semirrealista, o proponer otro y adjuntar imágenes de referencia. Te confirmamos si el estilo encaja con tu encargo al enviarte el presupuesto.'),
 ('¿Puedo pedir varias páginas?', 'Sí. Las tres modalidades tienen un número de viñetas distinto. Si necesitas más, indícalo en tu encargo y te preparamos un presupuesto a medida.'),
 ('¿Puedo solicitar cambios?', 'Sí. Antes de la entrega definitiva puedes pedir ajustes. Cuántos cambios se incluyen se indica en el presupuesto de tu encargo.'),
 ('¿En qué formato recibo el cómic?', 'En PDF digital. La modalidad Mi Gran Colección incluye un PDF preparado para impresión.'),
 ('¿Puedo imprimirlo?', 'Sí. Con el PDF preparado para impresión puedes llevarlo a la imprenta que prefieras. Si te interesa que nos ocupemos de la impresión, díctalo en el encargo y te respondemos.'.replace('díctalo', 'dínoslo')),
 ('¿Cuánto tarda la entrega?', 'Depende de las características de cada encargo (número de viñetas, de protagonistas y de cambios). Te confirmamos el plazo junto con el presupuesto, antes de empezar.'),
]
EJ = ''
for t in art.THEMES:
    strip = ''.join(pn(f'p-{t["key"]}-{i+1}', t['alts'][i]) for i in range(3))
    EJ += (f'<article class="ex"><div class="strip">{strip}</div><h3>{E(t["name"])}</h3><p>{E(t["blurb"])}</p>'
           f'<div class="ficha"><span class="ficticio">Ejemplo ficticio de VUELCOS</span><a class="mas" href="{FORM}?tema={E(t["name"])}">Quiero una aventura así →</a></div></article>')
FAQ_HTML = ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in FAQ)
WA_HTML = f' · <a href="https://wa.me/{re.sub(r"[^0-9]","",WA)}">WhatsApp</a>' if WA else ''

land_title = 'Cómics personalizados con tus fotos | VUELCOS'
land_desc = 'Crea un cómic personalizado con tus fotografías: tú cuentas la historia y nosotros la ilustramos. Ideal para regalar. Desde 14,90 €, sin pago al pedir.'
land_ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "WebPage", "@id": f"{D}/comics-personalizados/", "url": f"{D}/comics-personalizados/", "name": land_title, "description": land_desc, "inLanguage": "es", "isPartOf": {"@id": f"{D}/#web"}},
    {"@type": "Service", "name": "Cómics personalizados con fotografías", "serviceType": "Cómic personalizado", "provider": {"@id": f"{D}/#org"}, "areaServed": "ES",
     "description": "Cómic ilustrado a partir de las fotografías y la historia del cliente, entregado en PDF.",
     "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Modalidades de cómic personalizado", "itemListElement": [
        {"@type": "Offer", "name": p['nombre'], "description": ', '.join(p['incluye']), "price": p['precio'].replace(',', '.'), "priceCurrency": "EUR"} for p in P]}},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
    bc_ld([("Inicio", "/"), ("Cómics personalizados", "/comics-personalizados/")])]}
collage = (f'<div class="collage" role="img" aria-label="Viñetas de ejemplo de cómics personalizados: dinosaurios, superhéroes, fantasía y mascotas">'
           f'<div class="cell c1">{pn("p-dinosaurios-1")}</div><div class="cell c2">{pn("p-mascotas-1")}</div>'
           f'<div class="cell c3">{pn("p-fantasia-2")}</div><div class="cell c4">{pn("p-superheroes-2")}</div><span class="flag">Ejemplos ficticios</span></div>')
STEPS = [('Elige tus protagonistas', 'Envía fotografías de las personas o mascotas que quieres incluir.'),
         ('Inventa tu historia', 'Cuéntanos qué sucede, dónde ocurre y qué hace cada personaje.'),
         ('Nosotros lo ilustramos', 'Transformamos tu historia en escenas, personajes y viñetas.'),
         ('Recibe tu cómic', 'Entregamos tu historia terminada en formato digital PDF.')]
APORTA = ['El título de tu aventura', 'Los nombres de los protagonistas', 'Las fotografías', 'La personalidad de cada personaje', 'El escenario', 'Lo que sucede en cada escena', 'Las acciones de cada protagonista', 'Los diálogos', 'El desenlace', 'El estilo visual']
land = f'''<section class="chero"><div class="wrap chero-grid"><div>
<span class="eyebrow">VUELCOS COMICS · Cómics personalizados</span>
<h1>Tu vida merece su propio <em>cómic</em></h1>
<p class="lead">Envíanos tus fotografías, inventa tu aventura y conviértete en protagonista de una historia ilustrada exclusivamente para ti.</p>
<div class="cta-row"><a class="btn btn-primary btn-lg" href="{FORM}">Quiero crear mi cómic</a><a class="btn btn-light btn-lg" href="#ejemplos">Ver ejemplos</a></div>
<p class="fine">No pagas nada al enviar el encargo: primero te confirmamos presupuesto y plazo.</p></div>{collage}</div></section>
<div class="slogan"><p>Tu historia. Tus personajes. Tu propio cómic.</p></div>
{crumbs([("Inicio", "/"), ("Cómics personalizados", "/comics-personalizados/")])}
<section id="como"><div class="wrap"><div class="sec-head"><span class="eyebrow">Cómo funciona</span><h2>Cuatro pasos y tu historia ya es un cómic</h2><p>Tú imaginas la historia. Nosotros la convertimos en un cómic. Tú nos cuentas qué sucede; nosotros lo dibujamos.</p></div>
<ol class="pasos">{''.join(f'<li><h3>{E(a)}</h3><p>{E(b)}</p></li>' for a, b in STEPS)}</ol>
<div class="cta-row" style="margin-top:34px"><a class="btn btn-primary" href="{FORM}">Crea tu cómic</a></div></div></section>
<section id="ejemplos" style="background:#fff;border-block:1px solid var(--line)"><div class="wrap"><div class="sec-head"><span class="eyebrow">Galería de ejemplos</span><h2>¿Y si tú fueras el protagonista?</h2>
<p>Ocho temáticas para inspirarte. Son <b>demostraciones ficticias creadas por VUELCOS</b>: sus personajes no son clientes reales ni encargos reales.</p></div>
<div class="gal">{EJ}</div></div></section>
<section id="tu-historia"><div class="wrap historia"><div><span class="eyebrow">Crea tu propia historia</span><h2>Tú decides el argumento</h2>
<p class="lead" style="margin:18px 0 22px">Tus hijos, tus amigos, tu pareja, tu familia o tu mascota pueden protagonizar su propia aventura. No hace falta saber escribir guiones.</p>
<a class="btn btn-primary" href="{FORM}">Convierte tu historia en viñetas</a></div>
<div><div class="natural"><h3>Puedes aportar</h3><ul class="aporta" style="margin-top:14px">{''.join(f'<li>{E(a)}</li>' for a in APORTA)}</ul>
<div class="eg"><b>Así de fácil</b>«Paco y Pepe encuentran un portal mágico, lo cruzan y llegan a un valle de dinosaurios. Allí encuentran un dinosaurio pequeño y deciden ayudarlo a encontrar a su familia.» Con eso nos basta: lo organizamos nosotros y respetamos tus instrucciones.</div></div></div></div></section>
<section class="band" id="modalidades"><div class="wrap"><div class="sec-head"><span class="eyebrow">Modalidades</span><h2>Elige el tamaño de tu aventura</h2><p>Tres formatos orientativos. Cuéntanos tu idea y te confirmamos el presupuesto definitivo.</p></div>
<div class="prods">{prodcards()}</div>
<p class="notaprecios">Precios de referencia de lanzamiento, sujetos a confirmación en el presupuesto definitivo que te enviaremos. Al enviar el encargo no se realiza ningún cobro: el pago, si aceptas el presupuesto, se acuerda después.</p></div></section>
<section id="confianza"><div class="wrap"><div class="sec-head"><span class="eyebrow">Con tus fotos, con cuidado</span><h2>Tu historia es tuya</h2></div><div class="trust">
<div class="card"><h3>Fotos privadas</h3><p>Las fotografías se guardan de forma privada, sin enlaces públicos, y solo se usan para producir tu encargo.</p></div>
<div class="card"><h3>Sin usos ocultos</h3><p>No usamos tus fotos ni tu historia para publicidad, ejemplos ni entrenamiento sin una autorización aparte y expresa.</p></div>
<div class="card"><h3>Menores, con autorización</h3><p>Si aparecen niños o niñas, pedimos la confirmación del padre, la madre o el tutor legal antes de empezar.</p></div></div></div></section>
<section id="preguntas" style="padding-top:0"><div class="wrap"><div class="sec-head"><span class="eyebrow">Preguntas frecuentes</span><h2>Todo lo que te estás preguntando</h2></div><div class="faq">{FAQ_HTML}</div></div></section>
<section class="cierre"><div class="wrap"><h2>Una historia que solo podía ser tuya</h2><p>Convierte tus recuerdos en aventuras. Cuéntanos la tuya y te respondemos con presupuesto y plazo.</p>
<div class="cta-row"><a class="btn btn-yel btn-lg" href="{FORM}">Enviar mi historia</a></div>
<p class="contacto-alt">¿Prefieres escribirnos? <a href="mailto:{EMAIL}">{EMAIL}</a>{WA_HTML}</p></div></section>'''
tail = f'<div class="movil-cta"><a class="btn btn-primary" href="{FORM}">Quiero crear mi cómic</a></div>\n' + art.sprite() + '\n'
wr('comics-personalizados/index.html', page(head(land_title, land_desc, '/comics-personalizados/', land_ld, og=f'{D}/og-comics.png'), land, 'con-cta', tail))

# ---------- 4. formulario ----------
CFG_JS = {k: CFG[k] for k in ('productos', 'limites', 'moneda')}
def prodradio(p):
    li = ''.join(f'<li>{E(i)}</li>' for i in p['incluye'])
    return (f'<label class="prodcard"><input type="radio" name="producto" value="{p["id"]}"><span class="in"><span class="t"><b>{E(p["nombre"])}</b><span>{p["precio"]} {CUR} <small>(referencia)</small></span></span><ul>{li}</ul></span></label>')
estilos = ''.join(f'<label><input type="radio" name="estilo" value="{E(s)}"> {E(s)}</label>' for s in CFG['estilos'])
L = CFG['limites']
form_body = f'''{crumbs([("Inicio", "/"), ("Cómics personalizados", "/comics-personalizados/"), ("Tu encargo", FORM)])}
<section class="tight"><div class="wrap encargo-wrap">
<span class="eyebrow">VUELCOS COMICS</span><h1 style="font-size:clamp(36px,6vw,64px);margin-bottom:14px">Cuéntanos tu historia</h1>
<p class="lead" style="margin-bottom:26px">Rellena lo que sepas; lo demás lo hablamos contigo. Al final revisarás todo antes de enviarlo. <b>No se cobra nada ahora.</b></p>
<form id="encargo" class="fcard" novalidate autocomplete="on" action="javascript:void(0)">
<div class="progress" aria-hidden="true">{'<i></i>' * 7}</div><p class="stepno" id="stepno" aria-live="polite"></p>

<fieldset class="paso" data-titulo="Tus datos"><legend>Tus datos</legend><p class="ayuda">Los usaremos solo para responderte sobre este encargo.</p>
<div class="field"><label class="req" for="c_nombre">Nombre</label><input id="c_nombre" autocomplete="name" maxlength="120"></div>
<div class="field"><label class="req" for="c_email">Correo electrónico</label><input id="c_email" type="email" inputmode="email" autocomplete="email" maxlength="200"></div>
<div class="cols2"><div class="field"><label for="c_tel">Teléfono (opcional)</label><input id="c_tel" type="tel" inputmode="tel" autocomplete="tel" maxlength="40"></div>
<div class="field"><label class="req" for="c_pais">País</label><input id="c_pais" autocomplete="country-name" value="España" maxlength="80"></div></div></fieldset>

<fieldset class="paso" data-titulo="Modalidad" hidden><legend>Elige tu modalidad</legend><p class="ayuda">Los precios son de referencia; el presupuesto definitivo te lo confirmamos antes de empezar.</p>
<div class="prodlist">{''.join(prodradio(p) for p in P)}</div></fieldset>

<fieldset class="paso" data-titulo="Protagonistas" hidden><legend>Tus protagonistas</legend>
<p class="ayuda">Personas o mascotas. Añade fotos claras, con buena luz y donde se vea bien la cara. <span id="protahelp"></span></p>
<div class="protas" id="protas"></div>
<button type="button" class="btn btn-ghost btn-sm" id="addprota">+ Añadir protagonista</button><p class="hint" style="font-size:13px;color:var(--slate);margin-top:8px">Fotos: JPG, PNG, WebP o HEIC. Hasta {L['fotos_por_protagonista']} por protagonista. Máximo de protagonistas de tu modalidad: <b id="maxprot">–</b>.</p></fieldset>

<fieldset class="paso" data-titulo="Historia" hidden><legend>Tu historia</legend><p class="ayuda">Rellena lo que quieras. Con una sola idea nos sirve; puedes contarlo con tus palabras.</p>
<div class="cols2"><div class="field"><label for="h_titulo">Título provisional</label><input id="h_titulo" name="titulo" maxlength="{L['max_texto_corto']}"></div>
<div class="field"><label for="h_tema">Temática</label><input id="h_tema" name="tematica" placeholder="Dinosaurios, superhéroes, misterio…" maxlength="{L['max_texto_corto']}"></div></div>
<div class="field"><label for="h_lugar">Lugar donde sucede</label><input id="h_lugar" name="lugar" maxlength="{L['max_texto_corto']}"></div>
<div class="field"><label for="h_desc">Descripción general de la aventura</label><textarea id="h_desc" name="descripcion" maxlength="{L['max_texto_largo']}"></textarea></div>
<div class="field"><label for="h_ini">Inicio</label><textarea id="h_ini" name="inicio" maxlength="2000"></textarea></div>
<div class="field"><label for="h_des">Desarrollo</label><textarea id="h_des" name="desarrollo" maxlength="3000"></textarea></div>
<div class="field"><label for="h_fin">Final</label><textarea id="h_fin" name="final" maxlength="2000"></textarea></div>
<div class="field"><label for="h_libre">Cuéntanos tu historia libremente</label><textarea id="h_libre" name="libre" style="min-height:180px" maxlength="{L['max_texto_largo']}" placeholder="Escríbelo como te salga, aunque esté desordenado. Nosotros lo organizamos."></textarea></div></fieldset>

<fieldset class="paso" data-titulo="Escenas" data-opcional hidden><legend>Escenas y acciones</legend><p class="ayuda">Opcional. Si quieres decidir escena a escena, descríbelas aquí; si no, pasa al siguiente paso. Puedes añadir y quitar las que quieras.</p>
<div id="escenas" class="protas"></div><button type="button" class="btn btn-ghost btn-sm" id="addescena">+ Añadir escena</button></fieldset>

<fieldset class="paso" data-titulo="Estilo visual" hidden><legend>Estilo visual</legend><div class="estilos" role="radiogroup">{estilos}</div>
<div class="field" style="margin-top:14px"><label for="e_otro">¿Otro estilo o detalles que quieras añadir? (opcional)</label><input id="e_otro" name="estilo_otro" maxlength="300"></div>
<div id="refbox"><p style="font-weight:600;margin:14px 0 6px">Imágenes de referencia de estilo (opcional)</p><button type="button" class="btn btn-ghost btn-sm" id="addref">+ Adjuntar imágenes</button>
<input type="file" id="reffile" accept="image/*" multiple hidden><ul class="thumbs" id="refthumbs"></ul><p class="fmsg" role="alert"></p></div></fieldset>

<fieldset class="paso" data-titulo="Revisión y envío" hidden><legend>Revisa tu encargo</legend><dl class="resumen" id="resumen"></dl>
<div class="check"><input type="checkbox" id="k_cond"><label for="k_cond">He leído y acepto las <a href="/comics-personalizados/condiciones/" target="_blank" rel="noopener">condiciones del servicio</a>.</label></div>
<div class="check"><input type="checkbox" id="k_priv"><label for="k_priv">He leído la <a href="/privacidad/" target="_blank" rel="noopener">política de privacidad</a> y acepto el tratamiento de mis datos para gestionar este encargo.</label></div>
<div class="check"><input type="checkbox" id="k_img"><label for="k_img">Autorizo a VUELCOS a utilizar las imágenes que adjunto <b>únicamente para producir este encargo</b>, y declaro que tengo derecho a hacerlo y el consentimiento de las personas que aparecen en ellas.</label></div>
<div class="legalbox" id="bloque-tutor" hidden><div class="check" style="margin:0"><input type="checkbox" id="k_tutor"><label for="k_tutor"><b>En las fotos o en la historia aparecen menores de edad.</b> Confirmo que soy su padre, madre o tutor legal (o cuento con la autorización de quien lo es) y autorizo expresamente el uso de sus imágenes para este encargo.</label></div></div>
<p class="hint" style="font-size:14px;color:var(--slate);margin-top:12px">No usaremos tus fotografías ni tu historia para publicidad, ejemplos ni entrenamiento sin tu autorización independiente y expresa.</p>
<div class="hp" aria-hidden="true"><label>No rellenar este campo <input id="web" tabindex="-1" autocomplete="off"></label></div>
<div id="turnstile" hidden></div>
<div class="prog" id="prog" hidden><div class="barbox"><div id="bar"></div></div><p id="progtxt" role="status" aria-live="polite"></p></div></fieldset>

<p id="err" role="alert" aria-live="assertive"></p>
<div class="formbar"><button type="button" class="btn btn-ghost" id="prev" hidden>← Atrás</button><span id="skipbar" hidden><button type="button" class="btn btn-ghost" id="skip">Saltar este paso</button></span>
<button type="button" class="btn btn-primary" id="next">Continuar →</button><button type="button" class="btn btn-primary btn-lg" id="send" hidden>ENVIAR MI HISTORIA A VUELCOS</button></div>
<p class="fmsg" role="alert" hidden></p>
</form>
<section id="gracias" class="gracias" hidden><h2>¡Historia recibida!</h2><p>Tu número de pedido es</p><p class="nid" id="pedido-id"></p>
<p id="gracias-correo"></p><p>Revisaremos tu historia y tus fotos y te enviaremos el presupuesto definitivo y el plazo. <b>No se ha hecho ningún cobro.</b></p>
<p style="margin-top:18px"><a class="btn btn-ghost" href="/comics-personalizados/">Volver a cómics personalizados</a></p></section>
</div></section>
<template id="tpl-prota"><fieldset class="prota"><header><span class="num">Protagonista</span><button type="button" class="quitar">Quitar</button></header>
<div class="tipo"><label><input type="radio" value="persona" checked> Persona</label><label><input type="radio" value="mascota"> Mascota</label></div>
<div class="field"><label class="req">Nombre</label><input name="nombre" maxlength="{L['max_texto_corto']}"></div>
<div class="check solo-persona"><input type="checkbox" name="menor" id="m"><label>Es menor de edad</label></div>
<div class="field"><label class="req">Fotografías de referencia</label><button type="button" class="btn btn-ghost btn-sm addfoto">+ Añadir fotos</button><input type="file" accept="image/*" multiple hidden><ul class="thumbs"></ul><p class="fmsg" role="alert"></p></div>
<div class="field"><label>Descripción física</label><textarea name="fisico" maxlength="1000" placeholder="Pelo, altura, gafas, rasgos que no se vean bien en las fotos…"></textarea></div>
<div class="field"><label>Personalidad</label><textarea name="personalidad" maxlength="1000" placeholder="Valiente, despistado, bromista…"></textarea></div>
<div class="field"><label>Vestuario</label><textarea name="vestuario" maxlength="600" placeholder="¿Con qué ropa o disfraz aparece?"></textarea></div>
<div class="field"><label>Papel en la historia</label><textarea name="papel" maxlength="1000" placeholder="Es el líder, el que encuentra la pista, el que siempre tiene hambre…"></textarea></div></fieldset></template>
<template id="tpl-escena"><fieldset class="escena"><header><span class="num">Escena</span><button type="button" class="quitar">Quitar</button></header>
<div class="field"><label>Personajes presentes</label><input name="personajes" maxlength="300" placeholder="Paco, Pepe y el dinosaurio"></div>
<div class="field"><label>¿Qué sucede?</label><textarea name="que" maxlength="1500" placeholder="Paco y Pepe encuentran un portal mágico."></textarea></div>
<div class="field"><label>¿Qué hace cada personaje?</label><textarea name="acciones" maxlength="1500"></textarea></div>
<div class="field"><label>Diálogo</label><textarea name="dialogo" maxlength="1500" placeholder="Paco: «¡Mira eso!»"></textarea></div>
<div class="cols2"><div class="field"><label>Lugar</label><input name="lugar" maxlength="300"></div><div class="field"><label>Detalles importantes</label><input name="detalles" maxlength="1000"></div></div></fieldset></template>'''
form_ld = {"@context": "https://schema.org", "@graph": [bc_ld([("Inicio", "/"), ("Cómics personalizados", "/comics-personalizados/"), ("Tu encargo", FORM)])]}
ftail = f'<script>window.COMICS_CFG={json.dumps(CFG_JS, ensure_ascii=False)};</script>\n<script src="/assets/comics-form.js" defer></script>\n'
wr('comics-personalizados/encargo/index.html', page(head('Encarga tu cómic personalizado | VUELCOS', 'Formulario para encargar tu cómic personalizado: protagonistas, historia, escenas y estilo. Sin pago al enviar; te confirmamos presupuesto y plazo.', FORM, form_ld, robots='noindex,follow'), form_body, '', ftail))

# ---------- 5. condiciones (borrador) ----------
cp = CFG['conservacion']
cond_body = f'''<section class="tight"><div class="wrap" style="max-width:760px">{crumbs([("Inicio", "/"), ("Cómics personalizados", "/comics-personalizados/"), ("Condiciones del servicio", "/comics-personalizados/condiciones/")])}<h1>Condiciones del servicio de cómics personalizados</h1>
<p class="callout" style="border-left:4px solid #d9232d;padding:12px 16px;background:#fff4f4"><strong>Borrador pendiente de revisión.</strong> Las partes marcadas como [PENDIENTE] las decide el titular y todo el texto debe revisarlo un gestor o abogado antes de publicar. Versión: {CFG['version_textos_legales']}.</p>
<h2>1. Qué es este servicio</h2><p>VUELCOS COMICS es una línea de VUELCOS que convierte las fotografías y la historia aportadas por el cliente en un cómic ilustrado, entregado en formato PDF. El titular es el indicado en el <a href="/aviso-legal/">aviso legal</a>.</p>
<h2>2. Cómo se hace un encargo</h2><p>Enviar el formulario es una solicitud, no una compra: no genera ningún cobro. VUELCOS revisa el encargo y envía un presupuesto definitivo con el alcance, el plazo y el precio. El encargo solo empieza cuando el cliente acepta ese presupuesto. Los precios que aparecen en la web son de referencia. [PENDIENTE: forma y momento del pago, IVA aplicable]</p>
<h2>3. Contenido aportado por el cliente</h2><p>El cliente declara que tiene derecho a usar las fotografías y textos que envía y que cuenta con el consentimiento de las personas que aparecen en ellos. Cuando aparecen menores de edad, el padre, la madre o el tutor legal debe confirmar su autorización en el formulario. No se aceptarán contenidos ilícitos, ofensivos, de carácter sexual o que vulneren derechos de terceros, ni personajes o marcas ajenas protegidas.</p>
<h2>4. Uso de las fotografías</h2><p>Las fotografías y la historia se usan únicamente para producir el encargo. No se utilizan para publicidad, ejemplos públicos ni entrenamiento de sistemas sin una autorización independiente, expresa y por escrito del cliente. [PENDIENTE: indicar qué herramientas de inteligencia artificial u otros proveedores reciben las imágenes durante la producción y confirmar que sus condiciones son compatibles con esta promesa]</p>
<h2>5. Estilo, resultado y cambios</h2><p>El cliente puede elegir un estilo visual y adjuntar referencias; VUELCOS confirma en el presupuesto si es viable. Antes de la entrega definitiva el cliente puede pedir ajustes. [PENDIENTE: número de rondas de cambios incluidas y qué se considera un cambio sustancial]</p>
<h2>6. Plazos y entrega</h2><p>El plazo se confirma en el presupuesto según las características del encargo. La entrega se hace en PDF digital; la modalidad Mi Gran Colección incluye un PDF preparado para impresión. La impresión y el envío de copias físicas no están incluidos salvo que se acuerde expresamente.</p>
<h2>7. Propiedad intelectual y uso del cómic</h2><p>[PENDIENTE: alcance de la licencia de uso del cómic por el cliente (uso personal, difusión en redes, uso comercial) y derechos que conserva VUELCOS]. VUELCOS no publicará el cómic ni su contenido sin permiso del cliente.</p>
<h2>8. Cancelación y desistimiento</h2><p>[PENDIENTE: regular la cancelación antes de empezar la producción y el desistimiento. Los productos elaborados a medida pueden tener un régimen especial de desistimiento; debe revisarlo un asesor.]</p>
<h2>9. Conservación y eliminación de archivos</h2><p>Las fotografías se almacenan de forma privada, sin enlaces públicos, y solo accede el titular. Propuesta de plazos: las fotografías se borran {cp['dias_borrar_fotos_tras_entrega']} días después de la entrega; los encargos que no avanzan se eliminan a los {cp['dias_borrar_pedido_abandonado']} días; y los datos del encargo entregado se eliminan a los {cp['dias_borrar_pedido_entregado']} días. El cliente puede pedir en cualquier momento el borrado anticipado escribiendo a {EMAIL}. [PENDIENTE: validar estos plazos con el gestor]</p>
<h2>10. Responsabilidad y ley aplicable</h2><p>[PENDIENTE: limitación de responsabilidad, reclamaciones, ley y fuero aplicables]</p>
<p class="muted" style="margin-top:24px">Consulta también la <a href="/privacidad/">política de privacidad</a>.</p></div></section>'''
wr('comics-personalizados/condiciones/index.html', page(head('Condiciones de los cómics personalizados | VUELCOS', 'Borrador de las condiciones del servicio de cómics personalizados de VUELCOS: encargos, fotografías, menores, entrega y conservación.', '/comics-personalizados/condiciones/', {"@context": "https://schema.org", "@graph": [bc_ld([("Inicio", "/"), ("Cómics personalizados", "/comics-personalizados/"), ("Condiciones", "/comics-personalizados/condiciones/")])]}, robots='noindex,follow', css=()), cond_body))

# ---------- 6. página de IA (solo con lo ya publicado) ----------
ia_title = 'Inteligencia artificial aplicada a tu proyecto | VUELCOS'
ia_desc = 'Cómo usa VUELCOS la inteligencia artificial: como herramienta de trabajo para webs, textos y cómics personalizados, sin inventar datos ni casos.'
ia_body = f'''{crumbs([("Inicio", "/"), ("Inteligencia artificial", "/inteligencia-artificial/")])}
<section class="phero"><div class="wrap"><span class="eyebrow">Inteligencia artificial</span><h1>IA aplicada a resultados reales</h1><p class="lead">En VUELCOS la IA es la herramienta con la que trabajamos: nos ahorra tiempo de producción para que lo que recibes llegue antes y con alcance cerrado.</p>
<div class="cta-row"><a class="btn btn-primary" href="/#contacto">Cuéntanos tu proyecto</a><a class="btn btn-ghost" href="/servicios/">Ver servicios y precios</a></div></div></section>
<section class="tight"><div class="wrap"><div class="sec-head"><span class="eyebrow">Dónde la usamos hoy</span><h2>Tres líneas de trabajo</h2></div><div class="grid g3">
<article class="card"><h3><a href="/servicios/">Webs para negocios</a></h3><p>Landing, web de negocio, tienda sencilla, reservas y mantenimiento. Producimos con IA y entregas la web lista, con alcance, plazo y precio por escrito.</p></article>
<article class="card"><h3><a href="/servicios/textos-y-seo/">Textos y SEO</a></h3><p>Maquetamos tus textos y cuidamos el SEO técnico. Si prefieres que los redactemos nosotros, se presupuesta aparte.</p></article>
<article class="card"><h3><a href="/comics-personalizados/">Cómics personalizados</a></h3><p>Tu historia y tus fotografías convertidas en un cómic ilustrado, en PDF. Tú decides el argumento; nosotros lo ilustramos.</p></article></div></div></section>
<section class="tight" style="background:#fff;border-block:1px solid var(--line)"><div class="wrap"><div class="sec-head"><span class="eyebrow">Cómo la usamos</span><h2>Reglas que no cambian</h2></div><div class="lists">
<div class="box"><h3>Lo que hacemos</h3><ul><li>Usar la IA para producir más rápido y mostrarte pronto una primera versión real.</li><li>Dejar por escrito el alcance, el plazo y el precio antes de empezar.</li><li>Trabajar con tus textos, tus fotos y tus ideas.</li></ul></div>
<div class="box"><h3>Lo que no hacemos</h3><ul><li>Inventar datos, cifras ni casos: si algo no se puede comprobar, no se escribe.</li><li>Copiar marcas ni personajes de otros.</li><li>Usar fotos de clientes para publicidad, ejemplos o entrenamiento sin una autorización aparte y expresa.</li><li>Sustituir el asesoramiento jurídico, fiscal o sanitario.</li></ul></div></div></div></section>
<section class="tight"><div class="wrap"><div class="callout"><h3>¿Tienes una idea y no sabes si encaja?</h3><p class="muted">Cuéntanosla. Si no es para nosotros, te lo decimos antes de que gastes nada.</p><p style="margin-top:14px"><a class="btn btn-primary" href="/#contacto">Escríbenos</a> <a class="btn btn-ghost" href="/que-hacemos/">Qué hacemos y qué no</a></p></div></div></section>'''
ia_ld = {"@context": "https://schema.org", "@graph": [{"@type": "WebPage", "url": f"{D}/inteligencia-artificial/", "name": ia_title, "description": ia_desc, "inLanguage": "es"}, bc_ld([("Inicio", "/"), ("Inteligencia artificial", "/inteligencia-artificial/")])]}
wr('inteligencia-artificial/index.html', page(head(ia_title, ia_desc, '/inteligencia-artificial/', ia_ld, css=()), ia_body))


# ---------- 8. portada, privacidad y "qué hacemos" ----------
home = rd('index.html')
if 'id="comics"' not in home:
    mini = art.sprite({'p-dinosaurios-1', 'p-superheroes-2', 'p-mascotas-1'})
    sec = (f'<section id="comics" style="background:#FFF6E3;border-block:4px solid #1B1530"><div class="wrap"><div class="chome">'
           f'<div><span class="eyebrow">Nueva línea · VUELCOS COMICS</span><h2>¿Y si tú fueras el protagonista?</h2>'
           f'<p class="lead" style="margin:16px 0 22px">Envíanos tus fotografías, cuéntanos tu aventura y la convertimos en un cómic ilustrado solo para ti. Ideal para regalar.</p>'
           f'<div class="cta-row"><a class="btn btn-primary" href="{FORM}">Quiero crear mi cómic</a><a class="btn btn-ghost" href="/comics-personalizados/">Ver ejemplos y modalidades</a></div>'
           f'<p class="fine">Desde {P[0]["precio"]} {CUR} (precio de referencia). No pagas nada al enviar el encargo.</p></div>'
           f'<div class="cstrip" role="img" aria-label="Viñetas de ejemplo: portal con dinosaurios, superhéroe volando y perro con capa (ejemplos ficticios)">{mini}'
           + ''.join(f'<svg class="pn" viewBox="0 0 400 300" aria-hidden="true"><use href="#{s}"/></svg>' for s in ('p-dinosaurios-1', 'p-superheroes-2', 'p-mascotas-1')) +
           '</div></div></div></section>\n')
    assert '<section id="sectores">' in home
    home = home.replace('<section id="sectores">', sec + '<section id="sectores">', 1)
    home = home.replace('<link rel="stylesheet" href="/assets/style.css">', '<link rel="stylesheet" href="/assets/style.css"><link rel="stylesheet" href="/assets/comics.css">', 1)
    wr('index.html', home)

priv = rd('privacidad/index.html')
if 'Encargos de cómics personalizados' not in priv:
    mark = '[PENDIENTE: confirmar qué registra el alojamiento elegido]</p>'
    assert mark in priv
    cp = CFG['conservacion']
    add = (f'\n<h2>8. Encargos de cómics personalizados</h2>'
           f'<p>Si encargas un cómic personalizado, además de tus datos de contacto tratamos las <b>fotografías</b> que subas, la descripción de los protagonistas y de la historia, el estilo elegido y el registro de tus aceptaciones (condiciones, privacidad, autorización de uso de las imágenes y, si aparecen menores, la autorización de su padre, madre o tutor legal). Son datos que nos das tú. Pueden incluir imágenes de otras personas y de menores: solo debes enviarlas si tienes derecho a ello y su autorización.</p>'
           f'<p><b>Finalidad y base jurídica:</b> preparar el presupuesto y producir el cómic (medidas precontractuales y ejecución del contrato, art. 6.1.b RGPD) y gestionar las imágenes con tu consentimiento (art. 6.1.a). Usamos las fotografías únicamente para producir tu encargo. No las usamos para publicidad, ejemplos ni entrenamiento de sistemas sin una autorización independiente y expresa.</p>'
           f'<p><b>Dónde se guardan:</b> las fotografías se almacenan de forma privada, sin enlaces públicos, y solo accede el titular. Los datos del encargo se guardan en el servicio de alojamiento (Cloudflare). [PENDIENTE: confirmar ubicación, garantías de transferencias internacionales, el proveedor de correo de confirmación si se activa, y qué herramientas de inteligencia artificial reciben las imágenes durante la producción y bajo qué condiciones]</p>'
           f'<p><b>Conservación (propuesta):</b> las fotografías se borran {cp["dias_borrar_fotos_tras_entrega"]} días después de la entrega; los encargos que no avanzan se eliminan a los {cp["dias_borrar_pedido_abandonado"]} días y los datos de los encargos entregados a los {cp["dias_borrar_pedido_entregado"]} días. Puedes pedir el borrado anticipado en {EMAIL}. [PENDIENTE: validar estos plazos con el gestor]</p>')
    priv = priv.replace(mark, mark + add, 1)
    wr('privacidad/index.html', priv)

qh = rd('que-hacemos/index.html')
if 'Cómics personalizados' not in qh.split('Lo que no hacemos')[0]:
    key = '<h3>Lo que sí hacemos</h3><ul>'
    assert key in qh
    qh = qh.replace(key, key + '<li>Cómics personalizados: ilustramos tu historia y tus fotos en un cómic en PDF. Es una línea aparte de las webs, con su <a href="/comics-personalizados/">propia página</a> y <a href="/comics-personalizados/condiciones/">condiciones</a>.</li>', 1)
    wr('que-hacemos/index.html', qh)

# ---------- 7. sitemap y robots ----------
sm = rd('sitemap.xml')
for u in ('/comics-personalizados/', '/inteligencia-artificial/'):
    loc = f'<loc>{D}{u}</loc>'
    if loc not in sm: sm = sm.replace('</urlset>', f'  <url>\n    {loc}\n    <lastmod>{LAST}</lastmod>\n  </url>\n</urlset>')
wr('sitemap.xml', sm)
rb = rd('robots.txt')
if '/admin' not in rb: rb = rb.replace('Allow: /\n', 'Allow: /\nDisallow: /admin\nDisallow: /api/\n')
wr('robots.txt', rb)
print('OK', D)
