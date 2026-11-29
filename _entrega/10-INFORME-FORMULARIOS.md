# 10 · Informe de formularios y validaciones

**Importante:** ninguna prueba envió datos reales. Web3Forms se **simuló**: Playwright interceptó la petición a `api.web3forms.com` y devolvió una respuesta falsa (éxito o fallo); cualquier otra petición externa se abortó. Resultado: `pruebas/formularios-resultado.json`, **165/165 comprobaciones superadas**, repetidas en `/`, `/contacto/` y `/solicitudes-de-presupuesto/`.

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

## Validación del contacto (corregida tras la revisión)
El campo «Correo o teléfono» ya no acepta cualquier texto. Se acepta:
- **Correo** con forma `usuario@dominio.tld` (sin espacios, dominio con punto y extensión de 2 o más caracteres).
- **Teléfono** de **9 a 15 cifras**, con `+` inicial opcional y espacios, puntos, guiones o paréntesis como separadores (por ejemplo `600 000 000`, `+34 600-000-000`, `(91) 123 45 67`). Las letras se rechazan.
Si no cumple, se muestra «Escribe un correo válido (nombre@dominio.es) o un teléfono de 9 a 15 cifras.», se marca el campo (`aria-invalid`), el foco vuelve a él y no se envía nada. Se recortan los espacios alrededor. El campo `email` de Web3Forms solo se envía si el contacto es un correo válido.
Probado con 15 contactos inválidos (`hola`, `12345`, `abc@`, `a@b`, `a@b.`, `@dominio.es`, `nombre@dominio`, `nombre@dominio.c`, `600000000x`, 16 cifras…) y 6 válidos, en las tres páginas con formulario.
Límite: la validación comprueba la forma, no que el correo o el teléfono existan; eso no es posible en el navegador.

## Casos probados
Errores y foco en cada paso (sin tipo, detalle vacío o corto, sin nombre, sin contacto); consentimiento ausente; éxito simulado («Mensaje enviado», botón copiar oculto); fallo simulado («No se ha podido enviar», botón copiar visible); contenido exacto del mensaje y del asunto; descuento 20 %; tipo «Solicitudes» → «ninguno»; contacto por teléfono sin envío de `email`; honeypot; reinicio; teclado; sin peticiones a terceros; sin JavaScript.

## No probado
- Envío real a Web3Forms y recepción del correo (se hará una vez publicado, con un mensaje a tu propio correo).
- Qué ocurre si Web3Forms cambia su API o limita envíos.
