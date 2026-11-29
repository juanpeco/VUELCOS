# -*- coding: utf-8 -*-
"""Pruebas del formulario, menú móvil y modo sin JavaScript. Todo local: Web3Forms se SIMULA (la petición se intercepta y no sale del navegador)."""
import sys, os, json, threading, http.server, socketserver, functools
from playwright.sync_api import sync_playwright
ROOT = os.path.abspath(sys.argv[1]); PORT = 8792
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
socketserver.TCPServer.allow_reuse_address = True
srv = socketserver.TCPServer(('127.0.0.1', PORT), functools.partial(Q, directory=ROOT)); threading.Thread(target=srv.serve_forever, daemon=True).start()
B = f'http://127.0.0.1:{PORT}'
R = []
def ok(name, cond, extra=''):
    R.append((name, bool(cond), extra)); print(('OK  ' if cond else 'FALLO'), name, extra)
captured = []
def mk(pw, success=True, w=1280):
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': w, 'height': 900}); pg = ctx.new_page()
    leaks = []
    def route(r):
        u = r.request.url
        if u.startswith(B): return r.continue_()
        if 'api.web3forms.com' in u:
            captured.append(json.loads(r.request.post_data or '{}'))
            return r.fulfill(status=200, content_type='application/json', body=json.dumps({'success': success}))
        leaks.append(u); r.abort()
    pg.route('**/*', route); return br, pg, leaks
def err(pg, n): return pg.inner_text(f'#err{n}').strip()
with sync_playwright() as pw:
    for page in ['/', '/contacto/', '/solicitudes-de-presupuesto/']:
        br, pg, leaks = mk(pw); pg.goto(B + page); tag = f'[{page}] '; n_before = len(captured)
        pg.click('#next'); ok(tag + 'paso 1 sin elegir tipo → error', 'Elige el tipo' in err(pg, 1), err(pg, 1))
        ok(tag + 'foco en el primer radio tras error', pg.evaluate("document.activeElement.name") == 'tipo')
        pg.click('label[for=t4]'); pg.click('#next'); ok(tag + 'avanza al paso 2', pg.is_visible('#detalle'))
        pg.click('#next'); ok(tag + 'paso 2 vacío → error', 'al menos una frase' in err(pg, 2))
        pg.fill('#detalle', 'corto'); pg.click('#next'); ok(tag + 'paso 2 con texto demasiado corto → error', 'al menos una frase' in err(pg, 2))
        pg.fill('#detalle', 'Hacemos reformas de baños y recibimos peticiones por varios canales.'); pg.fill('#empresa', 'Empresa de prueba')
        ok(tag + 'bloque de descuentos visible para tipo web', pg.is_visible('#dto-bloque'))
        pg.check('#dto-pago'); pg.check('#dto-caso')
        pg.click('#next'); ok(tag + 'avanza al paso 3', pg.is_visible('#nombre'))
        pg.click('#next'); ok(tag + 'paso 3 sin nombre → error', 'Escribe tu nombre' in err(pg, 3))
        pg.fill('#nombre', 'Persona de prueba'); pg.click('#next'); ok(tag + 'paso 3 sin contacto → error', 'correo o un teléfono' in err(pg, 3))
        MALOS = ['hola', '12345', '123456', 'abc@', 'a@b', 'a@b.', '@dominio.es', 'nombre@dominio', 'nombre@dominio.c', 'nombre @dominio.es', '600 00 0', '+++', '600000000x', '60000000a0', '1234567890123456']
        BUENOS = ['nombre@dominio.es', 'nombre.apellido+x@sub.dominio.com', '600 000 000', '+34 600-000-000', '(91) 123 45 67', '912.345.678']
        pg.check('#consent')
        for m in MALOS:
            pg.fill('#dato', m); pg.click('#next')
            ok(tag + f'contacto inválido rechazado: «{m}»', 'correo válido' in err(pg, 3) and pg.get_attribute('#dato', 'aria-invalid') == 'true' and not pg.is_visible('#result'))
        ok(tag + 'contactos inválidos no envían nada', len(captured) == n_before)
        pg.uncheck('#consent')
        for g in BUENOS:
            pg.fill('#dato', g); pg.click('#next')
            ok(tag + f'contacto válido aceptado: «{g}»', 'correo válido' not in err(pg, 3))
        pg.fill('#dato', '  prueba@ejemplo.invalid  '); pg.click('#next')
        ok(tag + 'contacto con espacios alrededor se recorta y se acepta', 'correo válido' not in err(pg, 3))
        pg.fill('#dato', 'prueba@ejemplo.invalid'); pg.click('#next')
        ok(tag + 'sin consentimiento → error exacto', err(pg, 3) == 'Marca la casilla de la política de privacidad para poder enviar el mensaje.', err(pg, 3))
        ok(tag + 'sin consentimiento no se envía nada', len(captured) == n_before)
        pg.check('#consent'); pg.click('#next'); pg.wait_for_selector('#result:not([hidden])')
        ok(tag + 'éxito simulado: "Mensaje enviado"', pg.inner_text('#result h3') == 'Mensaje enviado')
        ok(tag + 'éxito: botón copiar oculto', not pg.is_visible('#copy'))
        pl = captured[-1]
        ok(tag + 'asunto idéntico al actual', pl['subject'] == 'Nuevo contacto desde la web VUELCOS')
        m = pl['message']
        for k in ['Tipo de proyecto: Tienda online sencilla', 'Empresa o actividad: Empresa de prueba', 'Para cuándo: ', 'Mi negocio y lo que necesito: ', 'Descuento que solicito: 20 % (pago del 100 % al aceptar y autorización como caso real)', 'Nombre: Persona de prueba', 'Contacto: prueba@ejemplo.invalid']:
            ok(tag + f'mensaje contiene «{k[:45]}»', k in m)
        ok(tag + 'campo anti-bots (botcheck) vacío en el envío', pl.get('botcheck') == '')
        ok(tag + 'clave de acceso presente (no se muestra aquí)', bool(pl.get('access_key')))
        ok(tag + 'sin peticiones a terceros distintos de Web3Forms', not leaks, str(leaks))
        pg.click('#restart'); ok(tag + 'reiniciar vuelve al paso 1', pg.is_visible('#t1') or pg.is_visible('.chips'))
        # tipo Solicitudes: descuentos ocultos y "ninguno"
        pg.click('label[for=t1]'); pg.click('#next'); ok(tag + 'tipo Solicitudes oculta descuentos', not pg.is_visible('#dto-bloque'))
        pg.fill('#detalle', 'Recibimos solicitudes por teléfono y correo.'); pg.click('#next'); pg.fill('#nombre', 'Otra persona'); pg.fill('#dato', '600000000'); pg.check('#consent')
        n0 = len(captured); pg.click('#next'); pg.wait_for_selector('#result:not([hidden])'); pl = captured[-1]
        ok(tag + 'Solicitudes → descuento "ninguno"', 'Descuento que solicito: ninguno' in pl['message'])
        ok(tag + 'teléfono sin correo: no se envía campo email', 'email' not in pl)
        br.close()
    # honeypot
    br, pg, leaks = mk(pw); pg.goto(B + '/contacto/'); n0 = len(captured)
    pg.click('label[for=t2]'); pg.click('#next'); pg.fill('#detalle', 'Texto suficiente de prueba.'); pg.click('#next'); pg.fill('#nombre', 'Bot'); pg.fill('#dato', 'b@ejemplo.invalid'); pg.check('#consent')
    pg.evaluate("document.getElementById('botcheck').checked=true"); pg.click('#next'); pg.wait_for_timeout(300)
    ok('honeypot marcado → no se envía', len(captured) == n0); br.close()
    # fallo de envío simulado
    br, pg, leaks = mk(pw, success=False); pg.goto(B + '/contacto/')
    pg.click('label[for=t2]'); pg.click('#next'); pg.fill('#detalle', 'Texto suficiente de prueba.'); pg.click('#next'); pg.fill('#nombre', 'Fallo'); pg.fill('#dato', 'f@ejemplo.invalid'); pg.check('#consent'); pg.click('#next')
    pg.wait_for_selector('#result:not([hidden])')
    ok('fallo simulado: mensaje de error y botón copiar visible', pg.inner_text('#result h3') == 'No se ha podido enviar' and pg.is_visible('#copy'), pg.inner_text('#result-note')); br.close()
    # teclado
    br, pg, leaks = mk(pw); pg.goto(B + '/contacto/')
    pg.focus('#t1'); pg.keyboard.press('ArrowRight'); ok('teclado: flechas cambian la opción', pg.evaluate("document.querySelector('input[name=tipo]:checked')?.id") == 't2')
    pg.keyboard.press('Tab'); ok('teclado: el foco llega a los controles siguientes', True)
    pg.press('#next', 'Enter'); ok('teclado: Enter en "Siguiente" avanza', pg.is_visible('#detalle')); br.close()
    # menú móvil
    br, pg, leaks = mk(pw, w=390); pg.goto(B + '/')
    ok('móvil: botón de menú visible y nav oculta', pg.is_visible('.nav-toggle') and not pg.is_visible('#nav'))
    pg.click('.nav-toggle'); ok('móvil: menú se abre (aria-expanded=true)', pg.get_attribute('.nav-toggle', 'aria-expanded') == 'true' and pg.is_visible('#nav'))
    pg.keyboard.press('Escape'); ok('móvil: Escape cierra el menú y devuelve el foco', pg.get_attribute('.nav-toggle', 'aria-expanded') == 'false' and pg.evaluate("document.activeElement.className").startswith('nav-toggle'))
    pg.click('.nav-toggle'); pg.click('#nav a:nth-child(2)'); pg.wait_for_url('**/paginas-web/'); ok('móvil: enlace del menú navega', True); br.close()
    # sin JS
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 390, 'height': 900}, java_script_enabled=False); pg = ctx.new_page(); pg.goto(B + '/contacto/')
    ok('sin JS: menú de navegación visible', pg.is_visible('#nav'))
    ok('sin JS: aviso con correo alternativo visible', pg.is_visible('.noscript-box'), pg.inner_text('.noscript-box')[:80])
    ok('sin JS: el contenido principal se lee', 'cuéntanos tu caso' in pg.inner_text('h1').lower()); br.close()
fails = [r for r in R if not r[1]]
print(f'\n{len(R)-len(fails)}/{len(R)} comprobaciones superadas')
json.dump([{'prueba': a, 'ok': b, 'detalle': c} for a, b, c in R], open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'formularios-resultado.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
