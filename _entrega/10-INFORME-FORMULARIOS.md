# 10 · Informe de formularios y validaciones

**Importante:** ninguna prueba envió datos reales. Web3Forms se **simuló**: Playwright interceptó la petición a `api.web3forms.com` y devolvió una respuesta falsa (éxito o fallo); cualquier otra petición externa se abortó. Resultado: `pruebas/formularios-resultado.json`, **96/96 comprobaciones superadas**, repetidas en `/`, `/contacto/` y `/solicitudes-de-presupuesto/`.

## Sin cambios (como pidió el encargo)
- Proveedor: Web3Forms, mismo endpoint, mismo asunto `Nuevo contacto desde la web VUELCOS`.
- **Casilla de consentimiento:** mismo HTML, mismo texto y misma validación (mensaje exacto «Marca la casilla de la política de privacidad para poder enviar el mensaje.»); sin marcarla no se envía nada.
- **Anti-bots:** campo `botcheck` oculto; si se marca, no se envía.
- La clave pública y el correo se inyectan en la compilación (`VUELCOS_WF_KEY`, `VUELCOS_EMAIL`) y no están en el código fuente del generador.

## Qué cambia
- Paso 1: «¿Qué necesitas?» con Solicitudes de presupuesto · Landing · Web de negocio · Tienda online · Otro · Aún no lo sé. Los valores de las webs son los de antes.
- Paso 2: campo opcional «Empresa o actividad»; texto del detalle adaptado («¿Cómo recibes ahora las solicitudes y qué necesitas resolver?»).
- Descuentos: se muestran solo para proyectos web y se ocultan con «Solicitudes de presupuesto» (se envía «ninguno») y a partir del 1 de abril de 2027.
- Botón final «Enviar solicitud»; texto «Qué ocurre cuando envías el formulario» junto al formulario.
- Mensaje enviado: añade una línea `Empresa o actividad: …`; el resto de líneas (`Tipo de proyecto`, `Para cuándo`, `Mi negocio y lo que necesito`, `Descuento que solicito`, `Nombre`, `Contacto`) **conservan el formato**, de modo que la tarea de borradores de Gmail sigue entendiéndolos. La primera línea pasa a «Hola, quiero pedir presupuesto.».

## Casos probados
Errores y foco en cada paso (sin tipo, detalle vacío o corto, sin nombre, sin contacto); consentimiento ausente; éxito simulado («Mensaje enviado», botón copiar oculto); fallo simulado («No se ha podido enviar», botón copiar visible); contenido exacto del mensaje y del asunto; descuento 20 %; tipo «Solicitudes» → «ninguno»; contacto por teléfono sin envío de `email`; honeypot; reinicio; teclado; sin peticiones a terceros; sin JavaScript.

## No probado
- Envío real a Web3Forms y recepción del correo (se hará una vez publicado, con un mensaje a tu propio correo).
- Qué ocurre si Web3Forms cambia su API o limita envíos.
