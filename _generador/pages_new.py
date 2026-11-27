# -*- coding: utf-8 -*-
"""Páginas nuevas de VUELCOS v3: portada, solicitudes de presupuesto, páginas web, cómo trabajamos, preguntas y contacto."""
from common import *
from content import SERVICES

URLS = []

# ---------- textos reutilizables ----------
INCLUYE = [
 ("Formulario guiado adaptado a la actividad", "Preguntas pensadas para tu tipo de trabajo, en pasos cortos."),
 ("Datos necesarios para entender la petición", "Se define contigo qué información hace falta para poder responder."),
 ("Aviso al propietario del negocio", "Cada vez que llega una solicitud, recibes un aviso."),
 ("Confirmación de recepción al solicitante", "Quien escribe sabe que su petición ha llegado."),
 ("Registro ordenado en una hoja de cálculo del cliente", "Las solicitudes quedan en un solo sitio, que es tuyo, para facilitar el seguimiento."),
 ("Configuración inicial", "Lo dejamos montado y adaptado al alcance acordado por escrito."),
 ("Comprobación funcional antes de la entrega", "Probamos el recorrido completo antes de dártelo."),
 ("Explicación básica de uso", "Te enseñamos cómo se usa lo entregado."),
]
NO_INCLUYE = [
 "CRM completo.",
 "Programas de facturación.",
 "Automatización de WhatsApp.",
 "Inteligencia artificial aplicada a los presupuestos.",
 "Integraciones complejas.",
 "Soporte permanente ni mantenimiento recurrente incluido.",
 "Funcionalidades personalizadas que no estén presupuestadas.",
]
PASOS_SOL = [
 ("El cliente solicita presupuesto", "Rellena un formulario claro, en lugar de escribir por varios canales.", 'form'),
 ("El formulario recoge lo necesario", "Las preguntas piden la información que hace falta para poder responder.", 'list'),
 ("El negocio recibe un aviso", "Te llega un aviso cuando entra una solicitud, y el solicitante recibe confirmación.", 'bell'),
 ("La petición queda registrada", "Cada solicitud queda en una hoja de cálculo ordenada, lista para su seguimiento.", 'sheet'),
]
PROCESO6 = [
 ("Conocemos cómo trabaja el negocio", "Nos cuentas cómo recibes hoy las solicitudes y qué tipo de trabajos haces."),
 ("Identificamos qué información necesitas recoger", "Qué datos te hacen falta para poder preparar un presupuesto sin tener que volver a preguntar lo básico."),
 ("Definimos la solución y el alcance", "Qué se configura y qué queda fuera, de forma concreta."),
 ("Enviamos presupuesto por escrito", "Alcance y precio antes de empezar. Sin sorpresas después."),
 ("Configuramos y comprobamos la solución", "La montamos y probamos el recorrido completo, de la solicitud al registro."),
 ("Entregamos instrucciones de uso", "Te explicamos cómo usar lo entregado y qué hacer si necesitas un cambio."),
]
CONFIANZA = [
 ("Alcance por escrito", "Qué se hace, antes de empezar."),
 ("Precio acordado antes de empezar", "Sin cambios de precio por el camino."),
 ("Qué incluye y qué queda fuera", "Los límites están claros desde el principio."),
 ("Comunicación directa", "Hablas con la persona que configura tu solución."),
 ("Solo lo que podemos entregar", "No vendemos funcionalidades que no podemos cumplir."),
]
PROBLEMAS = [
 ("Peticiones por distintos canales", "Una llamada, un mensaje, un correo, un comentario en redes. Cada una llega por un sitio y hay que ir juntándolas."),
 ("Falta de información para presupuestar", "Se contesta y se pregunta lo básico: qué obra, dónde, para cuándo. Se pierde tiempo antes de poder dar un precio."),
 ("Consultas que quedan pendientes", "Con el trabajo en marcha, una petición puede quedarse sin respuesta durante días sin que nadie lo decida así."),
 ("Difícil saber qué se ha enviado", "Sin un registro único cuesta recordar a quién se ha mandado presupuesto y a quién no."),
]

FAQ_SOL = [
 ("¿Necesito tener una página web?", "No es imprescindible. Cómo se publica el formulario se valora contigo al definir el alcance. Si ya tienes web, se tiene en cuenta; si no, puede complementarse con una página sencilla, que es un servicio aparte."),
 ("¿Cómo recibo las solicitudes?", "Recibes un aviso cuando llega una solicitud, y esa solicitud queda registrada en una hoja de cálculo. El canal exacto del aviso se concreta contigo al definir el alcance."),
 ("¿Dónde se guardan los datos?", "El registro ordenado se guarda en una hoja de cálculo del cliente. Qué herramientas intervienen y dónde se tratan los datos se detalla por escrito en el presupuesto. Como se trata información de personas, conviene además formalizar las condiciones de tratamiento de esos datos; eso lo revisas con tu asesor."),
 ("¿Puedo adaptar el formulario a mi actividad?", "Sí. El formulario guiado se adapta a tu actividad: las preguntas se acuerdan contigo dentro del alcance presupuestado."),
 ("¿Hay una cuota mensual?", "El servicio no incluye mantenimiento recurrente ni soporte permanente. Algunas herramientas de terceros pueden tener sus propias cuotas o condiciones; se indican en el presupuesto antes de empezar."),
 ("¿Qué pasa si necesito cambios?", "Los cambios que entran en el alcance acordado se hacen dentro del proyecto. Los que no, se presupuestan aparte por escrito antes de hacerlos."),
 ("¿Qué información necesitáis para preparar el presupuesto?", "Cómo recibes hoy las solicitudes, qué datos necesitas de quien te escribe, quién tiene que recibir los avisos y dónde llevas hoy el registro, si lo llevas. Con eso valoramos contigo una solución ajustada a tu negocio."),
]

FAQ_WEB = [
 ("¿Cuánto cuesta una página web?", "Una landing parte de 300 €, una web de negocio de 800 € y una tienda online sencilla de 1.200 €, todo sin IVA. El IVA se añade o no según tu país y si contratas como empresa o como particular. El precio final queda por escrito en la propuesta."),
 ("¿Puedo pedir cambios después?", "Los ajustes de la primera versión se acuerdan en la propuesta. Después puedes pedir cambios sueltos con presupuesto previo. El mantenimiento está disponible bajo petición; no es obligatorio."),
 ("¿De quién es la web y dónde se aloja?", "Dominio, alojamiento y propiedad de los contenidos se definen en la propuesta y quedan por escrito. El coste de dominio y alojamiento va aparte del precio de la web."),
 ("¿Qué necesito para empezar una web?", "Basta con que cuentes qué ofreces, a quién y qué quieres que haga la web. Los textos los aportas tú y nosotros los colocamos. Si prefieres que los redactemos, o necesitas un logo, se presupuesta aparte."),
]
FAQ_GEN = [
 ("¿A qué tipo de negocio os dirigís?", "Empezamos por empresas de reformas y profesionales de oficios (fontaneros, electricistas, instaladores, climatización). Es el punto de partida que estamos validando, no una limitación: si tu caso es parecido, cuéntanoslo."),
 ("¿Enviar el formulario me compromete a algo?", "No. Te respondemos por escrito y, si encaja, te enviamos una propuesta con alcance y precio. Decides tú."),
 ("¿Garantizáis que no se perderá ninguna solicitud?", "No. Ninguna solución puede garantizarlo: hay fallos de servicios externos, errores humanos, correos que no llegan y solicitudes que entran por otros canales. Lo que hacemos es ordenar y avisar, y comprobar el funcionamiento antes de entregar."),
]

def _svg_hero():
    return '''<svg viewBox="0 0 520 430" role="img" aria-labelledby="hv-t hv-d" focusable="false">
<title id="hv-t">Recorrido de una solicitud de presupuesto</title>
<desc id="hv-d">Un formulario envía la solicitud; el negocio recibe un aviso y la solicitud queda registrada como una fila en una hoja de cálculo.</desc>
<rect x="8" y="10" width="236" height="196" rx="12" fill="#fff" stroke="#CBD5E1" stroke-width="1.5"/>
<text x="26" y="40" font-size="13" font-weight="700" fill="#0F172A">Solicitud de presupuesto</text>
<rect x="26" y="54" width="200" height="8" rx="4" fill="#E2E8F0"/>
<rect x="26" y="74" width="200" height="24" rx="5" fill="#F1F5F9" stroke="#E2E8F0"/><text x="36" y="91" font-size="11" fill="#64748B">¿Qué trabajo necesitas?</text>
<rect x="26" y="106" width="200" height="24" rx="5" fill="#F1F5F9" stroke="#E2E8F0"/><text x="36" y="123" font-size="11" fill="#64748B">¿En qué zona?</text>
<rect x="26" y="138" width="200" height="24" rx="5" fill="#F1F5F9" stroke="#E2E8F0"/><text x="36" y="155" font-size="11" fill="#64748B">¿Para cuándo?</text>
<rect x="26" y="172" width="104" height="24" rx="4" fill="#DC2626"/><text x="42" y="188" font-size="12" font-weight="700" fill="#fff">Enviar</text>
<path d="M244 108h26a8 8 0 0 0 8-8V80" fill="none" stroke="#94A3B8" stroke-width="2" stroke-dasharray="4 4"/>
<rect x="276" y="10" width="236" height="96" rx="12" fill="#0F172A"/>
<circle cx="308" cy="58" r="20" fill="#DC2626"/>
<path d="M300 66v-8a8 8 0 1 1 16 0v8l2 3h-20z" fill="none" stroke="#fff" stroke-width="2" stroke-linejoin="round"/><path d="M305 72h6" stroke="#fff" stroke-width="2" stroke-linecap="round"/>
<text x="338" y="52" font-size="13" font-weight="700" fill="#fff">Nueva solicitud</text>
<text x="338" y="70" font-size="11" fill="#CBD5E1">Aviso para el negocio</text>
<path d="M394 106v28" fill="none" stroke="#94A3B8" stroke-width="2" stroke-dasharray="4 4"/>
<path d="M244 160h20a8 8 0 0 1 8 8v30" fill="none" stroke="#94A3B8" stroke-width="2" stroke-dasharray="4 4" opacity="0"/>
<rect x="8" y="232" width="504" height="188" rx="12" fill="#fff" stroke="#CBD5E1" stroke-width="1.5"/>
<text x="26" y="262" font-size="13" font-weight="700" fill="#0F172A">Registro de solicitudes</text>
<rect x="26" y="276" width="468" height="26" fill="#E2E8F0"/>
<text x="36" y="293" font-size="11" font-weight="700" fill="#334155">Fecha</text><text x="116" y="293" font-size="11" font-weight="700" fill="#334155">Trabajo</text><text x="236" y="293" font-size="11" font-weight="700" fill="#334155">Zona</text><text x="356" y="293" font-size="11" font-weight="700" fill="#334155">Estado</text>
<rect x="26" y="302" width="468" height="30" fill="#FEF2F2"/><rect x="36" y="313" width="52" height="8" rx="4" fill="#CBD5E1"/><rect x="116" y="313" width="90" height="8" rx="4" fill="#CBD5E1"/><rect x="236" y="313" width="70" height="8" rx="4" fill="#CBD5E1"/><rect x="356" y="309" width="96" height="16" rx="8" fill="#DC2626"/><text x="368" y="321" font-size="10" font-weight="700" fill="#fff">Por responder</text>
<rect x="26" y="332" width="468" height="30" fill="#fff" stroke="#E2E8F0"/><rect x="36" y="343" width="52" height="8" rx="4" fill="#E2E8F0"/><rect x="116" y="343" width="110" height="8" rx="4" fill="#E2E8F0"/><rect x="236" y="343" width="60" height="8" rx="4" fill="#E2E8F0"/><rect x="356" y="343" width="70" height="8" rx="4" fill="#CBD5E1"/>
<rect x="26" y="362" width="468" height="30" fill="#fff" stroke="#E2E8F0"/><rect x="36" y="373" width="52" height="8" rx="4" fill="#E2E8F0"/><rect x="116" y="373" width="80" height="8" rx="4" fill="#E2E8F0"/><rect x="236" y="373" width="80" height="8" rx="4" fill="#E2E8F0"/><rect x="356" y="373" width="90" height="8" rx="4" fill="#CBD5E1"/>
<path d="M394 134v-0" stroke="#94A3B8"/>
<path d="M394 134v82" fill="none" stroke="#94A3B8" stroke-width="2" stroke-dasharray="4 4"/>
<path d="M388 208l6 8 6-8" fill="none" stroke="#94A3B8" stroke-width="2"/>
</svg>'''

def flow(items, band=False):
    return '<ol class="flow">' + ''.join(f'<li><span class="ico">{ic(i)}</span><span class="no"></span><h3>{E(t)}</h3><p>{E(p)}</p></li>' for t, p, i in items) + '</ol>'

def rules(items):
    return '<div class="rules">' + ''.join(f'<div class="rule"><span class="k">{i+1}</span><h3>{E(t)}</h3><p>{E(p)}</p></div>' for i, (t, p) in enumerate(items)) + '</div>'

def timeline(items):
    return '<ol class="timeline">' + ''.join(f'<li><h3>{E(t)}</h3><p>{E(p)}</p></li>' for t, p in items) + '</ol>'

def panel_yes(items):
    return '<div class="panel yes"><h3>Qué incluye</h3><ul>' + ''.join(f'<li>{E(t)}<span>{E(p)}</span></li>' for t, p in items) + '</ul></div>'

def panel_no(items):
    return '<div class="panel no"><h3>Qué no incluye</h3><ul>' + ''.join(f'<li>{E(t)}</li>' for t in items) + '</ul><p class="note" style="margin-top:18px">Cualquier cosa fuera del alcance acordado se presupuesta aparte, por escrito, antes de hacerla.</p></div>'

def trust():
    return '<div class="trust">' + ''.join(f'<div><b>{E(t)}</b><span>{E(p)}</span></div>' for t, p in CONFIANZA) + '</div>'

def sec_head(eyebrow, h2, p=None):
    return f'<div class="sec-head"><span class="eyebrow">{E(eyebrow)}</span><h2>{E(h2)}</h2>' + (f'<p>{E(p)}</p>' if p else '') + '</div>'

def page(path, title, desc, name, body, ld_extra=None, crumb=True, service_ld=None):
    URLS.append(path)
    items = [("Inicio", "/"), (name, None)]
    graph = org_nodes() + [{"@type": "WebPage", "@id": D + path + "#page", "url": D + path, "name": title, "description": desc, "inLanguage": "es", "isPartOf": {"@id": f"{D}/#web"}}, bc_ld(items, path)]
    if service_ld: graph.append(service_ld)
    if ld_extra: graph += ld_extra
    ld = {"@context": "https://schema.org", "@graph": graph}
    html = head(title, desc, path, ld) + crumbs(items) + body + foot()
    write(path, html)

# ================= PORTADA =================
def home():
    path = '/'
    URLS.append(path)
    title = "Solicitudes de presupuesto ordenadas y avisadas | VUELCOS"
    desc = "Para reformas y oficios: formulario claro, aviso cuando llega una solicitud y registro ordenado. Alcance y precio por escrito antes de empezar."
    graph = org_nodes() + [
        {"@type": "WebPage", "@id": D + "/#page", "url": D + "/", "name": title, "description": desc, "inLanguage": "es", "isPartOf": {"@id": f"{D}/#web"}},
        {"@type": "Service", "name": "Solicitudes de presupuesto ordenadas y avisadas", "description": "Formulario guiado, aviso al negocio, confirmación al solicitante y registro ordenado de las solicitudes de presupuesto en una hoja de cálculo del cliente.", "provider": {"@id": f"{D}/#org"}, "areaServed": "ES", "url": D + "/solicitudes-de-presupuesto/"},
        faq_ld(FAQ_SOL)]
    ld = {"@context": "https://schema.org", "@graph": graph}
    body = f'''
<section class="hero3" id="inicio">
  <div class="wrap hero3-grid">
    <div>
      <span class="pill">Pensado para reformas y profesionales de oficios</span>
      <h1>Recibe las solicitudes de presupuesto <em>ordenadas y avisadas</em>, listas para responder</h1>
      <p class="lead">Un formulario claro, un aviso y un registro ordenado. Alcance y precio por escrito antes de empezar.</p>
      <div class="cta-row"><a class="btn btn-primary btn-lg" href="#contacto"><span class="arrow">Cuéntanos tu caso</span></a><a class="btn btn-ghost btn-lg" href="#como-funciona">Ver cómo funciona</a></div>
      <p class="fine">Pedir información no te compromete a nada. Te respondemos por escrito.</p>
    </div>
    <figure class="figure-card">{_svg_hero()}<figcaption>Esquema ilustrativo del recorrido de una solicitud. No es una instalación real.</figcaption></figure>
  </div>
</section>

<section id="problema">
  <div class="wrap">
    {sec_head("El problema", "Cuando las solicitudes llegan de cualquier manera", "Situaciones habituales en negocios de reformas y oficios, a modo de ejemplo.")}
    {rules(PROBLEMAS)}
    <p class="note">Son ejemplos ilustrativos de situaciones que pueden darse; no proceden de un estudio ni de datos propios.</p>
  </div>
</section>

<section class="band" id="como-funciona">
  <div class="wrap">
    {sec_head("La solución", "De la solicitud al seguimiento, en cuatro pasos")}
    {flow(PASOS_SOL)}
    <p class="note" style="color:#CBD5E1">Qué herramientas se usan en cada paso se concreta contigo en el alcance, por escrito.</p>
  </div>
</section>

<section id="incluye">
  <div class="wrap">
    {sec_head("Qué incluye", "Lo que recibes, y lo que no ofrecemos", "Un servicio acotado: resolver bien una cosa concreta.")}
    <div class="duo">{panel_yes(INCLUYE)}{panel_no(NO_INCLUYE)}</div>
    <p style="margin-top:28px"><a class="card-link" href="/solicitudes-de-presupuesto/"><span class="arrow">Ver el servicio con un ejemplo ilustrativo</span></a></p>
  </div>
</section>

<section class="band" id="proceso">
  <div class="wrap">
    {sec_head("Cómo trabajamos", "Seis pasos, con el alcance cerrado antes de empezar")}
    {timeline(PROCESO6)}
    <p style="margin-top:28px"><a class="btn btn-ghost" href="/como-trabajamos/">Más sobre cómo trabajamos</a></p>
  </div>
</section>

<section id="confianza">
  <div class="wrap">
    {sec_head("Confianza", "Compromisos que puedes comprobar", "Sin clientes inventados ni promesas de resultados: solo lo que podemos cumplir.")}
    {trust()}
  </div>
</section>

<section class="tight" id="web">
  <div class="wrap aside-split">
    <div>
      <span class="eyebrow">Servicio complementario</span>
      <h2 style="font-size:clamp(28px,3.6vw,42px)">¿También necesitas una página web?</h2>
      <p class="lead" style="margin-top:14px">Para negocios que necesitan una presencia digital sencilla, también creamos páginas web, con alcance y precio por escrito.</p>
      <ul class="mini-prices">
        <li><span>Landing de una oferta</span><b>desde 300 €</b></li>
        <li><span>Web de negocio</span><b>desde 800 €</b></li>
        <li><span>Tienda online sencilla</span><b>desde 1.200 €</b></li>
      </ul>
      <p class="note" style="margin:-10px 0 22px">Precios sin IVA. Reservas, contenidos y otros trabajos, según presupuesto.</p>
      <a class="btn btn-ghost" href="/paginas-web/"><span class="arrow">Ver páginas web</span></a>
    </div>
    <img src="/assets/img/t/web-de-negocio.jpg" width="800" height="600" loading="lazy" alt="Ilustración de una web de negocio sencilla en un portátil">
  </div>
</section>

<section id="preguntas">
  <div class="wrap">
    {sec_head("Preguntas frecuentes", "Antes de escribirnos")}
    {faq(FAQ_SOL)}
    <p style="margin-top:24px"><a class="card-link" href="/preguntas-frecuentes/"><span class="arrow">Ver todas las preguntas</span></a></p>
  </div>
</section>

''' + form_block()
    html = head(title, desc, path, ld) + body + foot()
    write(path, html)

# ================= SOLICITUDES DE PRESUPUESTO =================
def servicio_principal():
    path = '/solicitudes-de-presupuesto/'
    title = "Solicitudes de presupuesto para reformas y oficios | VUELCOS"
    desc = "Formulario guiado, aviso al negocio, confirmación al solicitante y registro ordenado en una hoja de cálculo. Alcance y precio por escrito."
    svc = {"@type": "Service", "name": "Solicitudes de presupuesto ordenadas y avisadas", "serviceType": "Configuración de formulario de solicitud de presupuesto con aviso y registro", "description": desc, "provider": {"@id": f"{D}/#org"}, "areaServed": "ES", "url": D + path}
    demo = '''<div class="demo"><span class="tag">Ejemplo ilustrativo · supuesto, no es un caso real</span>
  <p>Imagina una pequeña empresa de reformas que quiere dejar de recibir las peticiones sueltas. Así podría ser el recorrido de una solicitud, con datos inventados para la demostración:</p>
  <div class="demo-grid">
    <div class="demo-box"><h3 class="dh">1 · Lo que rellena el solicitante</h3><dl><dt>Trabajo</dt><dd>Reforma de baño (ejemplo)</dd><dt>Zona</dt><dd>Localidad de ejemplo</dd><dt>Para cuándo</dt><dd>En uno o dos meses</dd><dt>Contacto</dt><dd>contacto@ejemplo.invalid</dd></dl></div>
    <div class="demo-box"><h3 class="dh">2 · Lo que recibe el negocio</h3><dl><dt>Aviso</dt><dd>«Nueva solicitud de presupuesto»</dd><dt>Contenido</dt><dd>Los datos del formulario, tal como se rellenaron.</dd></dl><h3 class="dh" style="margin-top:16px">Y el solicitante</h3><p style="color:var(--slate)">Una confirmación de que su petición ha llegado.</p></div>
    <div class="demo-box"><h3 class="dh">3 · Lo que queda registrado</h3><div class="tablewrap"><table class="sheet"><caption class="sr" style="position:absolute;left:-9999px">Fila de ejemplo en la hoja de registro</caption><thead><tr><th>Trabajo</th><th>Zona</th><th>Estado</th></tr></thead><tbody><tr><td>Reforma de baño</td><td>Ejemplo</td><td>Por responder</td></tr></tbody></table></div><p style="margin-top:10px;color:var(--slate)">Las columnas se definen contigo para tu actividad.</p></div>
  </div></div>'''
    body = f'''
<section class="phero"><div class="wrap phero-grid wide">
  <div><span class="eyebrow">Servicio principal</span><h1>Solicitudes de presupuesto ordenadas y avisadas</h1>
  <p class="lead">Un formulario claro, un aviso cuando llega una solicitud y un registro ordenado para responder y hacer seguimiento. Pensado para reformas y oficios.</p>
  {cta("Cuéntanos tu caso", "#contacto", ("Ver qué incluye", "#incluye"))}</div>
  <figure class="figure-card">{_svg_hero()}<figcaption>Esquema ilustrativo. No es una instalación real.</figcaption></figure>
</div></section>

<section class="tight"><div class="wrap">
  {sec_head("El problema", "Las peticiones llegan por todas partes", "Ejemplos habituales; no proceden de un estudio.")}
  {rules(PROBLEMAS)}
</div></section>

<section class="tight band"><div class="wrap">
  {sec_head("Para quién es", "Para negocios que presupuestan trabajos a medida")}
  <div class="duo">
    <div><p class="lead" style="color:#CBD5E1">Empezamos por empresas de reformas y profesionales de oficios: fontaneros, electricistas, instaladores, empresas de climatización y servicios técnicos.</p></div>
    <div><p style="color:#CBD5E1">Es el punto de partida que estamos validando, no un límite. Encaja si recibes peticiones por varios canales, si necesitas datos concretos antes de poder dar un precio y si quieres llevar un registro de lo que has recibido y respondido.</p></div>
  </div>
</div></section>

<section class="tight" id="como-funciona"><div class="wrap">
  {sec_head("Cómo funciona", "El recorrido de una solicitud")}
  {flow(PASOS_SOL)}
</div></section>

<section class="tight" id="incluye"><div class="wrap">
  {sec_head("Alcance", "Qué incluye y qué no")}
  <div class="duo">{panel_yes(INCLUYE)}{panel_no(NO_INCLUYE)}</div>
</div></section>

<section class="tight"><div class="wrap">
  {sec_head("Ejemplo", "Cómo se vería, con datos ficticios")}
  {demo}
</div></section>

<section class="tight band"><div class="wrap">
  {sec_head("Cómo se contrata", "Del primer mensaje a la entrega")}
  {timeline(PROCESO6)}
</div></section>

<section class="tight"><div class="wrap">
  {sec_head("Precio", "Presupuesto por escrito, ajustado a tu caso")}
  <div class="price-box"><div><p class="quote">Cuéntanos cómo recibes actualmente tus solicitudes</p><p>Valoramos contigo una solución ajustada a tu negocio. El presupuesto se define por escrito después de conocer el alcance, antes de empezar y sin compromiso.</p></div>
  <div>{cta("Cuéntanos tu caso", "#contacto", None)}</div></div>
  <p class="note">El servicio no incluye mantenimiento recurrente ni soporte permanente. Las herramientas de terceros que se usen pueden tener sus propias condiciones, que se indican en el presupuesto.</p>
</div></section>

<section class="tight"><div class="wrap">
  {sec_head("Preguntas", "Antes de decidir")}
  {faq(FAQ_SOL)}
</div></section>

''' + form_block()
    page(path, title, desc, "Solicitudes de presupuesto", body, service_ld=svc, ld_extra=[faq_ld(FAQ_SOL)])

# ================= PÁGINAS WEB =================
DTO_HTML = '''<div class="card" id="descuentos" style="margin-top:32px"><h2 style="font-size:clamp(24px,3.2vw,34px);margin:0 0 12px">Descuentos de lanzamiento</h2>
<p>Válidos para proyectos aceptados hasta el 31 de marzo de 2027, incluido. Se aplican sobre el precio acordado del proyecto, sin IVA, y se confirman por escrito en la propuesta. Puedes marcarlos en el formulario.</p>
<ul><li><strong>10 %</strong> si pagas el 100 % al aceptar la propuesta.</li>
<li><strong>15 %</strong> si nos permites enseñar tu web como caso real. Lo pedimos por escrito y puedes decir que no.</li>
<li><strong>20 %</strong> si se cumplen las dos condiciones.</li></ul>
<p>Ejemplo sobre una landing de 300 €: 270 € con el 10 %, 255 € con el 15 % y 240 € con el 20 %, más IVA.</p>
<p>Si prefieres pagar en dos plazos, 50 % al empezar y 50 % al entregar la web completa, también se puede. Ese pago fraccionado no lleva el descuento del 10 %.</p></div>
<script>if(new Date()>=new Date("2027-04-01T00:00:00+02:00")){var d=document.getElementById("descuentos");if(d){d.style.display="none";}}</script>'''

def paginas_web():
    path = '/paginas-web/'
    title = "Creación de páginas web para pequeños negocios | VUELCOS"
    desc = "Landing desde 300 €, web de negocio desde 800 € y tienda online desde 1.200 € (sin IVA). Alcance y precio por escrito antes de empezar."
    cards = ''.join(f'<article class="card"><h3><a href="/servicios/{k}/">{E(SERVICES[k]["name"])}</a></h3><p>{E(SERVICES[k]["lead"].split(".")[0])}.</p><div class="price">{SERVICES[k]["price"][0]}<b>{E(SERVICES[k]["price"][1])}</b>{E(SERVICES[k]["price"][2])}</div></article>' for k in ('landing', 'web-de-negocio', 'tienda-online'))
    otros = ''.join(f'<a href="/servicios/{k}/">{E(SERVICES[k]["name"])}</a>' for k in ('reservas-y-citas', 'textos-y-seo', 'mantenimiento'))
    web_pasos = [("Conversación y diagnóstico", "Nos cuentas qué haces, a quién vendes y qué quieres que consiga la web."),
                 ("Propuesta cerrada", "Alcance, plazo y precio por escrito. Si te encaja, empezamos."),
                 ("Primera versión y ajustes", "Ves una web real, nos dices qué cambiar y lo ajustamos."),
                 ("Publicación y entrega", "La ponemos en línea y te explicamos cómo usarla.")]
    body = f'''
<section class="phero"><div class="wrap"><span class="eyebrow">Servicio complementario</span><h1>Páginas web para pequeños negocios</h1>
<p class="lead">Si necesitas una presencia digital sencilla, creamos la web de tu negocio en HTML estático: alcance, plazo y precio por escrito antes de empezar.</p>
{cta("Cuéntanos tu caso", "/contacto/", ("Ver servicios y precios", "/servicios/"))}</div></section>

<section class="tight"><div class="wrap">
  {sec_head("Precios", "Tres formas de empezar", "Precios «desde», sin IVA: son el punto de partida, no el precio final.")}
  <div class="grid g3">{cards}</div>
  <p class="pricenote" style="color:var(--slate)">El IVA se añade o no según tu país y si contratas como empresa o como particular, y se indica en la propuesta. Dominio y alojamiento se presupuestan aparte. Redactar los textos o hacer un logo se presupuesta aparte.</p>
  <p style="margin-top:18px">Reservas, contenidos y otros trabajos, según presupuesto: <span class="rel" style="display:inline-flex;margin-left:6px">{otros}</span></p>
  {DTO_HTML}
</div></section>

<section class="tight band"><div class="wrap">
  {sec_head("Cómo trabajamos", "Cuatro pasos, de la idea a la web publicada")}
  <div class="steps">{''.join(f'<div class="step"><span class="n">{i+1:02d}</span><h3>{E(t)}</h3><p>{E(p)}</p></div>' for i, (t, p) in enumerate(web_pasos))}</div>
</div></section>

<section class="tight"><div class="wrap">
  {sec_head("Alcance", "Qué hacemos y qué no")}
  <p class="lead">Webs en HTML estático probadas en local y entregadas listas para publicar, con los textos que aportas, SEO técnico y una guía para publicarla de forma gratuita o barata. No hacemos WordPress, aplicaciones ni garantías de posición en Google.</p>
  <p style="margin-top:18px"><a class="card-link" href="/que-hacemos/"><span class="arrow">Leer el detalle de lo que sí y lo que no</span></a></p>
  <div class="crosslink" style="margin-top:28px"><p><strong>Mantenimiento.</strong> No es una cuota obligatoria. Si más adelante quieres que nos ocupemos de cambios o revisiones, está disponible bajo petición y el alcance se define por escrito.</p></div>
</div></section>

<section class="tight"><div class="wrap">
  {sec_head("Preguntas", "Sobre las páginas web")}
  {faq(FAQ_WEB)}
</div></section>

<section class="tight"><div class="wrap">
  {sec_head("Ejemplos", "Cómo se plantea la web de cada negocio")}
  <p class="lead">Tenemos páginas con planteamientos de ejemplo por sector y por nicho. No son trabajos de clientes reales.</p>
  <p style="margin-top:18px"><a class="card-link" href="/sectores/"><span class="arrow">Ver ejemplos por sector</span></a></p>
</div></section>
''' + form_block()
    page(path, title, desc, "Páginas web", body, ld_extra=[faq_ld(FAQ_WEB)])

# ================= CÓMO TRABAJAMOS =================
def como_trabajamos():
    path = '/como-trabajamos/'
    title = "Cómo trabajamos | VUELCOS"
    desc = "Qué información necesitamos, cómo definimos el alcance, presupuestamos, configuramos, comprobamos y entregamos. Y qué no hacemos."
    necesito = ["Cómo recibes hoy las solicitudes de presupuesto.", "Qué datos necesitas de quien te escribe para poder responder.", "Quién debe recibir los avisos.", "Dónde llevas hoy el registro, si lo llevas."]
    nohacemos = ["Desarrollos complejos ni aplicaciones a medida.", "Servicios ilimitados: todo se limita a lo que está en el alcance escrito.", "Mantenimiento ni soporte permanentes por defecto.", "Promesas de resultados: no garantizamos que no se pierda ninguna solicitud ni cuántos presupuestos se cerrarán.", "Vender funcionalidades que no podemos entregar."]
    detalle = [("Qué información necesitamos", "Cómo recibes hoy las solicitudes, qué datos te hacen falta y quién debe enterarse de cada una."),
               ("Cómo analizamos la necesidad", "Repasamos contigo el recorrido actual, de la primera petición hasta el presupuesto enviado, y vemos dónde se desordena."),
               ("Cómo definimos el alcance", "Dejamos por escrito qué se configura y qué queda fuera."),
               ("Cómo presupuestamos", "Con el alcance definido, te enviamos el presupuesto por escrito. No empezamos sin tu aceptación."),
               ("Cómo configuramos", "Montamos la solución acordada, sin añadir cosas que no se hayan hablado."),
               ("Cómo comprobamos", "Probamos el recorrido completo antes de entregar: solicitud, aviso, confirmación y registro."),
               ("Cómo entregamos", "Te damos instrucciones de uso y te explicamos qué hacer si necesitas un cambio.")]
    body = f'''
<section class="phero"><div class="wrap"><span class="eyebrow">Cómo trabajamos</span><h1>Claridad antes de empezar</h1>
<p class="lead">Para que sepas qué pasa en cada paso, qué te toca a ti y qué queda fuera, antes de pagar nada.</p>{cta()}</div></section>

<section class="tight"><div class="wrap">
  {sec_head("El proceso", "De la primera conversación a la entrega")}
  {timeline(detalle)}
</div></section>

<section class="tight band"><div class="wrap">
  {sec_head("Qué necesitamos de ti", "Cuatro cosas para poder presupuestar")}
  <div class="duo"><div class="panel yes dark"><h3>Información</h3><ul>{''.join(f'<li>{E(x)}</li>' for x in necesito)}</ul></div>
  <div><p class="lead" style="color:#CBD5E1">No hace falta que lo tengas todo claro. Si algo no lo sabes, lo vemos juntos en la primera conversación.</p></div></div>
</div></section>

<section class="tight"><div class="wrap">
  {sec_head("Qué no hacemos", "Lo que queda fuera, dicho claramente")}
  <div class="duo"><div class="panel no"><h3>No hacemos</h3><ul>{''.join(f'<li>{E(x)}</li>' for x in nohacemos)}</ul></div>
  <div><p class="lead">VUELCOS resuelve problemas concretos con soluciones proporcionadas al tamaño del negocio. No somos una agencia digital generalista: si lo que necesitas queda fuera de lo que hacemos bien, te lo decimos antes de que gastes nada.</p>
  <p style="margin-top:18px">Sobre las páginas web, tienes el detalle en <a href="/que-hacemos/">Qué hacemos y qué no hacemos con las webs</a>.</p></div></div>
</div></section>

<section class="tight"><div class="wrap">
  {sec_head("Compromisos", "Lo que sí puedes comprobar")}
  {trust()}
</div></section>
''' + form_block()
    page(path, title, desc, "Cómo trabajamos", body)

# ================= PREGUNTAS FRECUENTES =================
def preguntas():
    path = '/preguntas-frecuentes/'
    title = "Preguntas frecuentes | VUELCOS"
    desc = "Respuestas claras sobre las solicitudes de presupuesto ordenadas y avisadas, las páginas web, el precio y el tratamiento de datos."
    allq = FAQ_SOL + FAQ_GEN + FAQ_WEB
    body = f'''
<section class="phero"><div class="wrap"><span class="eyebrow">Preguntas frecuentes</span><h1>Antes de escribirnos</h1>
<p class="lead">Si no encuentras tu duda, cuéntanosla en el formulario y te respondemos por escrito.</p></div></section>
<section class="tight"><div class="wrap">
  <h2 style="font-size:clamp(26px,3.4vw,38px);margin-bottom:22px">Solicitudes de presupuesto</h2>{faq(FAQ_SOL)}
  <h2 style="font-size:clamp(26px,3.4vw,38px);margin:56px 0 22px">Sobre VUELCOS</h2>{faq(FAQ_GEN)}
  <h2 style="font-size:clamp(26px,3.4vw,38px);margin:56px 0 22px">Páginas web</h2>{faq(FAQ_WEB)}
</div></section>
''' + form_block()
    page(path, title, desc, "Preguntas frecuentes", body, ld_extra=[faq_ld(allq)])

# ================= CONTACTO =================
def contacto():
    path = '/contacto/'
    title = "Contacto: cuéntanos tu caso | VUELCOS"
    desc = "Cuéntanos cómo recibes hoy las solicitudes de presupuesto. Te respondemos por escrito; enviar el formulario no te compromete a nada."
    body = '''
<section class="phero" style="padding-bottom:24px"><div class="wrap"><span class="eyebrow">Contacto</span><h1>Cuéntanos tu caso</h1>
<p class="lead">Dinos cómo recibes hoy las solicitudes y qué quieres resolver. Valoramos contigo una solución ajustada a tu negocio.</p></div></section>
''' + form_block()
    page(path, title, desc, "Contacto", body, ld_extra=[{"@type": "ContactPage", "url": D + path, "name": title}])

def build_all():
    home(); servicio_principal(); paginas_web(); como_trabajamos(); preguntas(); contacto()
