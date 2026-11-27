# -*- coding: utf-8 -*-
"""Páginas heredadas (servicios web, sectores, nichos y «qué hacemos»), conservadas en sus rutas y adaptadas a la nueva orientación."""
import os, re
from common import *
from content import SERVICES, SECTORS
from content2 import NICHES
from content3 import WHY
import scenes
from pages_new import URLS as urls, DTO_HTML
PHOTO_ALT = {}
try:
    from fotos_alt import PHOTO_ALT
except ImportError:
    pass
ACC={'landing':'#B91C1C','web-de-negocio':'#1D4ED8','tienda-online':'#047857','reservas-y-citas':'#6D28D9','textos-y-seo':'#B45309','mantenimiento':'#475569',
 'abogados':'#1E3A8A','clinicas':'#0E7490','hosteleria':'#B45309','inmobiliarias':'#4D7C0F','reformas':'#C2410C','estetica':'#A21CAF',
 'arquitectos':'#334155','dentistas':'#0E7490','fisioterapia':'#0F766E','psicologos':'#4338CA','fontaneros':'#1D4ED8','cerrajeros':'#78350F','gimnasios':'#BE123C','casas-rurales':'#3F6212'}
def cta(label="Cuéntanos tu caso"):
    return f'<div class="cta-row"><a class="btn btn-primary" href="/contacto/">{label}</a><a class="btn btn-ghost" href="/servicios/">Ver servicios y precios</a></div>'
def cards(items):
    return '<div class="grid g2">'+''.join(f'<article class="card"><h3>{E(t)}</h3><p>{E(p)}</p></article>' for t,p in items)+'</div>'
def ul(items): return '<ul>'+''.join(f'<li>{E(i)}</li>' for i in items)+'</ul>'
def price_html(v):
    a,b,c=v['price']
    return f'<div class="price">{a}<b>{E(b)}</b>{E(c)}</div>' if a else f'<div class="price ask"><b>{E(b)}</b></div>'

XLINK='<section class="tight"><div class="wrap"><div class="crosslink"><p><strong>¿Recibes solicitudes de presupuesto por varios canales?</strong> Además de la web, ofrecemos formularios guiados con aviso y registro ordenado de cada solicitud.</p><a class="card-link" href="/solicitudes-de-presupuesto/"><span class="arrow">Ver solicitudes de presupuesto</span></a></div></div></section>'

def build_legacy():
    # ---------- variedad visual por página ----------
    def _cut(t,n=22):
        t=t.strip()
        return t if len(t)<=n else t[:n-1].rsplit(' ',1)[0]+'…'
    def mock(key,name,labels,slug):
        c=ACC[key]; L=[_cut(x) for x in labels[:4]]+['']*4
        lay=sum(map(ord,key))%4
        top=f'<rect x="1" y="1" width="458" height="378" rx="10" fill="#fff" stroke="#CBD5E1" stroke-width="2"/><rect x="1" y="1" width="458" height="30" rx="10" fill="#E2E8F0"/><rect x="1" y="20" width="458" height="11" fill="#E2E8F0"/><circle cx="18" cy="16" r="4" fill="#94A3B8"/><circle cx="32" cy="16" r="4" fill="#94A3B8"/><circle cx="46" cy="16" r="4" fill="#94A3B8"/><rect x="66" y="8" width="250" height="16" rx="8" fill="#fff"/><text x="78" y="20" font-size="10" fill="#475569">tu-dominio.es/{E(slug)}</text><rect x="20" y="44" width="70" height="14" rx="3" fill="{c}"/>'
        nav=''.join(f'<rect x="{250+i*62}" y="48" width="48" height="6" rx="3" fill="#CBD5E1"/>' for i in range(3))
        def tile(x,y,w,h,t,dark=False):
            return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{"#F1F5F9" if not dark else c}" stroke="#CBD5E1"/><rect x="{x+12}" y="{y+12}" width="22" height="22" rx="5" fill="{c if not dark else "#fff"}" opacity=".9"/><text x="{x+12}" y="{y+h-14}" font-size="12.5" font-weight="700" fill="{"#0F172A" if not dark else "#fff"}">{E(t)}</text>'
        hero=lambda x,y,w,h:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{c}"/><text x="{x+18}" y="{y+34}" font-size="15" font-weight="800" fill="#fff">{E(_cut(name,24))}</text><rect x="{x+18}" y="{y+46}" width="{w-90}" height="6" rx="3" fill="#fff" opacity=".7"/><rect x="{x+18}" y="{y+58}" width="{w-130}" height="6" rx="3" fill="#fff" opacity=".5"/><rect x="{x+18}" y="{y+h-36}" width="92" height="24" rx="4" fill="#fff"/><text x="{x+30}" y="{y+h-20}" font-size="11" font-weight="700" fill="{c}">Contactar</text>'
        if lay==0:
            b=hero(20,74,420,116)+tile(20,198,204,80,L[0])+tile(236,198,204,80,L[1])+tile(20,290,204,76,L[2])+tile(236,290,204,76,L[3])
        elif lay==1:
            b=''.join(tile(20,74+i*72,140,62,L[i]) for i in range(4))+hero(172,74,268,288)
        elif lay==2:
            b=hero(20,74,420,100)+''.join(tile(20+i*142,184,134,92,L[i]) for i in range(3))+f'<rect x="20" y="290" width="420" height="72" rx="6" fill="#0F172A"/><text x="36" y="322" font-size="13" font-weight="700" fill="#fff">{E(_cut(L[3],34))}</text><rect x="36" y="334" width="160" height="6" rx="3" fill="#fff" opacity=".5"/>'
        else:
            b=tile(20,74,204,130,L[0],True)+hero(236,74,204,130)+tile(20,216,204,70,L[1])+tile(236,216,204,70,L[2])+f'<rect x="20" y="298" width="420" height="64" rx="6" fill="#F1F5F9" stroke="#CBD5E1"/><text x="36" y="326" font-size="12.5" font-weight="700" fill="#0F172A">{E(L[3])}</text><rect x="36" y="338" width="200" height="6" rx="3" fill="#CBD5E1"/>'
        return f'<figure class="mock"><svg viewBox="0 0 460 380" role="img" aria-label="Esquema orientativo de cómo se organizaría esta web">{top}{nav}{b}</svg><figcaption>Esquema orientativo con las piezas de esta página. No es un trabajo real.</figcaption></figure>'
    def phero(key,eyebrow,h1,lead,labels,slug,name):
        img=f'{OUT}/assets/img/{key}.jpg'
        if os.path.exists(img):
            fig=f'<figure class="scene photo"><img src="/assets/img/{key}.jpg" width="1200" height="900" alt="{E(PHOTO_ALT.get(key,name))}" fetchpriority="high"><span class="badge">{scenes.S(key,ACC[key])}</span></figure>'
        else:
            fig=f'<figure class="scene">{scenes.S(key,ACC[key])}</figure>'
        return f'<section class="phero"><div class="wrap phero-grid"><div><span class="eyebrow">{E(eyebrow)}</span><h1>{E(h1)}</h1><p class="lead">{E(lead)}</p>{cta()}</div>{fig}</div></section>'
    def split(inner,key,labels,slug,name):
        return f'<div class="split"><div>{inner}</div>{mock(key,name,labels,slug)}</div>'
    def numbered(items):
        return '<ol class="steps">'+''.join(f'<li><h3>{E(t)}</h3><p>{E(p)}</p></li>' for t,p in items)+'</ol>'
    def checks(items):
        return '<ul class="checks">'+''.join(f'<li><b>{E(t)}</b><span>{E(p)}</span></li>' for t,p in items)+'</ul>'
    def accord(items):
        return '<div class="faq acc">'+''.join(f'<details{" open" if i==0 else ""}><summary>{E(t)}</summary><p>{E(p)}</p></details>' for i,(t,p) in enumerate(items))+'</div>'
    def journey(items):
        return '<div class="journey">'+''.join(f'<article><span class="n">{i+1:02d}</span><h3>{E(t)}</h3><p>{E(p)}</p></article>' for i,(t,p) in enumerate(items))+'</div>'
    def themed(h,key):
        return h.replace('<body>',f'<body style="--acc:{ACC[key]}">',1)

    def niche_rel(sk):
        ns=[(n,v) for n,v in NICHES.items() if v['parent']==sk]
        if not ns: return ''
        return '<section class="tight"><div class="wrap"><h3 style="margin-bottom:12px">Nichos de este sector</h3><div class="rel">'+''.join(f'<a href="/nichos/{n}/">{E(v["name"])}</a>' for n,v in ns)+'</div></div></section>'

    def svc_card(k,page=None):
        v=SERVICES[k]; t=WHY.get((page,k)) or v["lead"].split(".")[0]+"."; return f'<article class="card"><h3><a href="/servicios/{k}/">{E(v["name"])}</a></h3><p>{E(t)}</p>{price_html(v)}</article>'

    # ---------- servicios ----------
    for k,v in SERVICES.items():
        path=f'/servicios/{k}/'; urls.append(path)
        items=[("Inicio","/"),("Servicios","/servicios/"),(v['name'],None)]
        svc={"@type":"Service","name":v['name'],"description":v['desc'],"provider":{"@type":"Organization","name":"VUELCOS","url":D+"/"},"areaServed":"ES","url":D+path}
        if v['pn']: svc["offers"]={"@type":"Offer","priceSpecification":{"@type":"PriceSpecification","minPrice":v['pn'],"priceCurrency":"EUR","valueAddedTaxIncluded":False}}
        ld={"@context":"https://schema.org","@graph":[svc,bc_ld(items,path)]}
        rel_sec=[s for s,sv in SECTORS.items() if k in sv['services']]
        rel=''.join(f'<a href="/sectores/{s}/">{E(SECTORS[s]["name"])}</a>' for s in rel_sec)
        others=''.join(f'<a href="/servicios/{o}/">{E(SERVICES[o]["short"])}</a>' for o in SERVICES if o!=k)
        h=head(v['title'],v['desc'],path,ld)+crumbs(items)+f'''
    {phero(k,'Servicio',v['h1'],v['lead'],[t for t,_ in v['incl']],'servicios/'+k+'/',v['name'])}
    {('<section class="tight"><div class="wrap"><div class="crosslink"><p><strong>Servicio opcional, bajo petición.</strong> El mantenimiento no es una cuota obligatoria ni forma parte de las demás propuestas. Se contrata solo si lo quieres, con el alcance definido por escrito.</p></div></div></section>' if k=='mantenimiento' else '')}
    <section class="tight band"><div class="wrap">
      <div class="sec-head"><span class="eyebrow">Para quién es</span><h2>Encaja si…</h2></div>
      <div class="grid g3">{''.join(f'<article class="card"><p>{E(x)}</p></article>' for x in v['who'])}</div>
    </div></section>
    <section class="tight"><div class="wrap">
      <div class="sec-head"><span class="eyebrow">Qué incluye</span><h2>Lo que recibes</h2></div>
      {split(numbered(v['incl']),k,[t for t,_ in v['incl']],'servicios/'+k+'/',v['name'])}
    </div></section>
    <section class="tight"><div class="wrap"><div class="lists">
      <div class="box"><h3>Lo que no incluye</h3>{ul(v['notin'])}</div>
      <div class="box"><h3>Qué necesito de ti</h3>{ul(v['need'])}</div>
    </div></div></section>
    <section class="tight"><div class="wrap">
      <div class="callout"><h3>{E(v['name'])}</h3>{price_html(v)}<p class="muted" style="margin-top:12px">Alcance, plazo y precio, por escrito antes de empezar. Dominio y alojamiento se presupuestan aparte. El IVA se indica en la propuesta según tu país y si contratas como empresa o como particular.</p><div style="margin-top:16px">{cta("Cuéntanos tu caso")}</div></div>
    </div></section>
    <section class="tight"><div class="wrap">
      <div class="sec-head"><span class="eyebrow">Preguntas</span><h2>Antes de decidir</h2></div>
      {faq(v['faq'])}
    </div></section>
    <section class="tight"><div class="wrap">
      {('<h3 style="margin-bottom:12px">Sectores donde más encaja</h3><div class="rel" style="margin-bottom:28px">'+rel+'</div>') if rel else ''}
      <h3 style="margin-bottom:12px">Otros servicios</h3><div class="rel">{others}</div>
    </div></section>
    '''+foot()
        write(path,themed(h,k))

    # ---------- sectores ----------
    for k,v in SECTORS.items():
        path=f'/sectores/{k}/'; urls.append(path)
        items=[("Inicio","/"),("Sectores","/sectores/"),(v['name'],None)]
        ld={"@context":"https://schema.org","@graph":[{"@type":"WebPage","@id":D+path+"#page","url":D+path,"name":v['title'],"description":v['desc'],"inLanguage":"es","isPartOf":{"@type":"WebSite","name":"VUELCOS","url":D+"/"}},bc_ld(items,path)]}
        svcs=''.join(svc_card(s,k) for s in v['services'])
        others=''.join(f'<a href="/sectores/{o}/">{E(SECTORS[o]["name"])}</a>' for o in SECTORS if o!=k)
        h=head(v['title'],v['desc'],path,ld)+crumbs(items)+f'''
    {phero(k,v['name'],v['h1'],v['lead'],[t for t,_ in v['must']],'sectores/'+k+'/',v['name'])}
    <section class="tight band"><div class="wrap">
      <div class="sec-head"><span class="eyebrow">Quién llega a tu web</span><h2>Qué busca tu cliente</h2></div>
      {journey(v['visitors'])}
    </div></section>
    <section class="tight"><div class="wrap">
      <div class="sec-head"><span class="eyebrow">Qué tiene que tener</span><h2>La web, pieza a pieza</h2></div>
      {split(checks(v['must']),k,[t for t,_ in v['must']],'sectores/'+k+'/',v['name'])}
    </div></section>
    <section class="tight"><div class="wrap"><div class="lists">
      <div class="box"><h3>Con qué cuidado se hace</h3>{ul(v['care'])}</div>
      <div class="box"><h3>Qué necesito de ti</h3>{ul(v['need'])}</div>
    </div></div></section>
    <section class="tight"><div class="wrap">
      <div class="sec-head"><span class="eyebrow">Servicios que encajan</span><h2>Por dónde empezar</h2></div>
      <div class="grid g3">{svcs}</div>
      <p class="pricenote" style="color:var(--slate)">Precios «desde» sin IVA; el punto de partida, no el precio final. Alcance y precio por escrito antes de empezar.</p>
    </div></section>
    <section class="tight"><div class="wrap">
      <div class="sec-head"><span class="eyebrow">Preguntas</span><h2>Antes de decidir</h2></div>
      {faq(v['faq'])}
    </div></section>
    {niche_rel(k)}{XLINK if k=='reformas' else ''}<section class="tight"><div class="wrap"><h3 style="margin-bottom:12px">Otros sectores</h3><div class="rel">{others}</div></div></section>
    '''+foot()
        write(path,themed(h,k))

    # ---------- hubs ----------
    def hub(path,name,title,desc,h1,lead,cardsx):
        items=[("Inicio","/"),(name,None)]; urls.append(path)
        ld={"@context":"https://schema.org","@graph":[{"@type":"CollectionPage","url":D+path,"name":title,"description":desc,"inLanguage":"es"},bc_ld(items,path)]}
        h=head(title,desc,path,ld)+crumbs(items)+f'''
    <section class="phero"><div class="wrap"><span class="eyebrow">{E(name)}</span><h1>{E(h1)}</h1><p class="lead">{E(lead)}</p></div></section>
    <section class="tight"><div class="wrap"><h2 class="sr">{E(name)}</h2>{cardsx}</div></section>
    <section class="tight band"><div class="wrap"><div class="sec-head"><h2>¿No ves tu caso?</h2><p>Cuéntalo en el formulario. Si no encaja, te lo digo antes de que gastes nada.</p></div>{cta()}</div></section>
    '''+foot()
        write(path,h)
    hub('/servicios/','Servicios',"Servicios web y precios | VUELCOS","Landing desde 300 €, web de negocio desde 800 €, tienda online desde 1.200 €, reservas, textos y SEO, y mantenimiento. Precios sin IVA.","Servicios de creación de webs y cuánto cuestan","Detalle de los servicios de páginas web, complementarios a las solicitudes de presupuesto. Alcance y precio por escrito antes de empezar. Los «desde» no incluyen IVA.",'<div class="grid g3">'+''.join(svc_card(k) for k in SERVICES)+'</div><p class="note">El mantenimiento es un servicio opcional, disponible bajo petición: no es obligatorio para tener una web.</p><div class="crosslink" style="margin-top:28px"><p><strong>Servicio principal.</strong> Si lo que necesitas es recibir y ordenar solicitudes de presupuesto, mira <a href="/solicitudes-de-presupuesto/">Solicitudes de presupuesto</a>.</p></div>'+DTO_HTML)
    hub('/sectores/','Sectores',"Webs para abogados, clínicas, hostelería y más | VUELCOS","Webs pensadas para abogados, clínicas, restaurantes y hoteles, inmobiliarias, reformas y oficios, y centros de estética. Desde 800 € sin IVA.","Ejemplos de web por sector","Planteamientos de ejemplo de cómo se organizaría la web de cada tipo de negocio. No son trabajos de clientes reales.",'<div class="sectors">'+''.join(f'<a class="sector" href="/sectores/{k}/"><h3>{E(v["name"])}</h3><p>{E(v["lead"].split(".")[0])}.</p><span class="more">Ver cómo lo hacemos →</span></a>' for k,v in SECTORS.items())+'</div><h2 style="margin:56px 0 24px;font-size:clamp(30px,4.4vw,48px)">Nichos con página propia</h2><div class="sectors">'+''.join(f'<a class="sector" href="/nichos/{k}/"><h3>{E(v["name"])}</h3><p>{E(v["lead"].split(".")[0])}.</p><span class="more">Ver cómo lo hacemos →</span></a>' for k,v in NICHES.items())+'</div>')


    # ---------- qué hacemos ----------
    def honest():
        path='/que-hacemos/'; urls.append(path)
        items=[("Inicio","/"),("Páginas web","/paginas-web/"),("Qué hacemos y qué no",None)]
        t="Páginas web: qué hacemos y qué no | VUELCOS"; d="Sin letra pequeña: qué entregamos (webs en HTML, textos, logos sencillos), qué no (WordPress, apps, garantías de posición) y cómo usamos la IA."
        ld={"@context":"https://schema.org","@graph":[{"@type":"WebPage","url":D+path,"name":t,"description":d,"inLanguage":"es"},bc_ld(items,path)]}
        si=["Webs en HTML estático: las escribimos, las probamos en local y te las entregamos listas para publicar.","Maquetamos los textos que tú nos pasas. Son tu responsabilidad; si prefieres que los redactemos nosotros, se presupuesta aparte.","Logos sencillos en vectorial (SVG y PNG), con favicon e imagen para redes, si los necesitas. Se cobran aparte si se piden por separado o no figuran en el precio de tu propuesta. No es identidad corporativa completa.","SEO técnico: títulos, descripciones, datos estructurados, mapa del sitio y velocidad.","Guía para publicar la web de forma gratuita o barata y para registrar tu dominio.","Alcance, plazo y precio por escrito antes de empezar."]
        no=["No hacemos WordPress ni otros gestores de contenido. Si lo necesitas, no es esto.","No programamos aplicaciones, ni backends a medida, ni integraciones con tu software de gestión sin valorarlas antes y decírtelo.","No garantizamos posiciones ni plazos en Google. Nadie puede hacerlo con honestidad.","No hacemos fotografía ni vídeo. Usamos tus fotos; si no tienes, te lo decimos antes de poner imágenes genéricas.","No gestionamos redes sociales ni campañas de anuncios.","No damos asesoramiento jurídico, fiscal ni sanitario: los textos legales y la publicidad regulada los revisas tú con tu gestor o tu colegio profesional.","No compramos enlaces ni inventamos reseñas."]
        ia=["La IA es la herramienta con la que trabajamos: nos ahorra tiempo en la producción.","No inventamos datos, cifras ni casos: si algo no se puede comprobar, no se escribe.","Los logos e imágenes se hacen con formas vectoriales propias; no copiamos marcas ni personajes de otros."]
        terc=["Dominio y alojamiento: los contratas tú, a tu nombre. Su coste es aparte.","Reservas, pagos y cuotas de las herramientas que se integren: los cobra cada proveedor.","Tipografías: se sirven desde la propia web, sin cargarlas de servidores externos."]
        h=head(t,d,path,ld)+crumbs(items)+f'''
    <section class="phero"><div class="wrap"><span class="eyebrow">Sin letra pequeña</span><h1>Páginas web: qué hacemos y qué no</h1><p class="lead">Si algo no lo podemos entregar, no lo ofrecemos. Esta página es el compromiso de que lo que ves en la web es lo que recibes.</p>{cta()}</div></section>
    <section class="tight"><div class="wrap"><h2 class="sr">Qué hacemos y qué no</h2><div class="lists"><div class="box"><h3>Lo que sí hacemos</h3>{ul(si)}</div><div class="box"><h3>Lo que no hacemos</h3>{ul(no)}</div></div></div></section>
    <section class="tight"><div class="wrap"><div class="lists"><div class="box"><h3>Cómo usamos la IA</h3>{ul(ia)}</div><div class="box"><h3>Lo que depende de terceros</h3>{ul(terc)}</div></div></div></section>
    <section class="tight band"><div class="wrap"><div class="sec-head"><h2>¿Dudas sobre si encaja?</h2><p>Cuéntanos tu caso. Si no es para nosotros, te lo decimos antes de que gastes nada.</p></div>{cta()}</div></section>
    '''+foot()
        write(path,h)
    honest()


    # ---------- nichos ----------
    for k,v in NICHES.items():
        path=f'/nichos/{k}/'; urls.append(path)
        items=[("Inicio","/"),("Sectores","/sectores/")]
        if v['parent']: items.append((SECTORS[v['parent']]['name'],f'/sectores/{v["parent"]}/'))
        items.append((v['name'],None))
        ld={"@context":"https://schema.org","@graph":[{"@type":"WebPage","@id":D+path+"#page","url":D+path,"name":v['title'],"description":v['desc'],"inLanguage":"es","isPartOf":{"@type":"WebSite","name":"VUELCOS","url":D+"/"}},bc_ld(items,path)]}
        svcs=''.join(svc_card(x,k) for x in v['services'])
        sibs=[(n,w) for n,w in NICHES.items() if n!=k and w['parent']==v['parent'] and v['parent']]
        rel=''.join(f'<a href="/nichos/{n}/">{E(w["name"])}</a>' for n,w in sibs)
        if v['parent']: rel+=f'<a href="/sectores/{v["parent"]}/">Sector: {E(SECTORS[v["parent"]]["name"])}</a>'
        else: rel+='<a href="/sectores/">Todos los sectores</a>'
        h=head(v['title'],v['desc'],path,ld)+crumbs(items)+f'''
    {phero(k,v['name'],v['h1'],v['lead'],[t for t,_ in v['must']],'nichos/'+k+'/',v['name'])}
    <section class="tight"><div class="wrap">
      <div class="sec-head"><span class="eyebrow">Qué tiene que tener</span><h2>La web, pieza a pieza</h2></div>
      {split(accord(v['must']),k,[t for t,_ in v['must']],'nichos/'+k+'/',v['name'])}
    </div></section>
    <section class="tight band"><div class="wrap">
      <div class="sec-head"><span class="eyebrow">Quién llega a tu web</span><h2>Qué busca tu cliente</h2></div>
      {journey(v['visitors'])}
    </div></section>
    <section class="tight"><div class="wrap"><div class="lists">
      <div class="box"><h3>Con qué cuidado se hace</h3>{ul(v['care'])}</div>
      <div class="box"><h3>Qué necesito de ti</h3>{ul(v['need'])}</div>
    </div></div></section>
    <section class="tight"><div class="wrap">
      <div class="sec-head"><span class="eyebrow">Servicios que encajan</span><h2>Por dónde empezar</h2></div>
      <div class="grid g3">{svcs}</div>
      <p class="pricenote" style="color:var(--slate)">Precios «desde» sin IVA; el punto de partida, no el precio final. Los textos los aportas tú; redactarlos o hacer un logo se presupuesta aparte.</p>
    </div></section>
    <section class="tight"><div class="wrap">
      <div class="sec-head"><span class="eyebrow">Preguntas</span><h2>Antes de decidir</h2></div>
      {faq(v['faq'])}
    </div></section>
    {XLINK if k=='fontaneros' else ''}<section class="tight"><div class="wrap"><h3 style="margin-bottom:12px">Relacionado</h3><div class="rel">{rel}</div></div></section>
    '''+foot()
        write(path,themed(h,k))

