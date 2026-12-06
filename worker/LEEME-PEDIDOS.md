# VUELCOS COMICS: puesta en marcha y administración de pedidos

Rama: `comics-personalizados` (sin publicar). Nada de esto está en producción.

## Qué hay
- `comics-personalizados/` landing, `/encargo/` formulario (noindex), `/condiciones/` (borrador). `inteligencia-artificial/` página nueva.
- `worker/src/index.js` Worker: `POST /api/pedidos` (recibe el encargo y las fotos), `/admin` (panel), cron diario de borrado. `worker/src/admin.js` el panel.
- Datos: D1 (`worker/migrations/0001_init.sql`). Fotos: R2, privadas (solo se sirven desde `/admin/foto/…` con contraseña; no hay URL públicas).
- `_comics/config.json`: precios, límites, estados y plazos de conservación. Tras cambiarlo: `python3 _comics/build.py` y desplegar.
- `_comics/build.py` regenera las páginas e integra menú/pie/sitemap/robots (idempotente). `_comics/art.py` son las ilustraciones SVG originales.
- OJO: `_generador/` (el generador antiguo de la web) NO conoce estas páginas. Si lo vuelves a ejecutar, ejecuta después `_comics/build.py`.

## Antes de publicar (lo hace el titular, en su cuenta de Cloudflare)
1. `npx wrangler d1 create vuelcos-comics` y copiar el `database_id` en `wrangler.jsonc` (ahora pone `REEMPLAZAR-CON-EL-ID-REAL`: mientras no se cambie, el despliegue falla a propósito).
2. `npx wrangler r2 bucket create vuelcos-comics-fotos` (R2 pide método de pago en la cuenta; tiene uso gratuito inicial).
3. `npx wrangler d1 migrations apply vuelcos-comics --remote`
4. Secretos: `npx wrangler secret put ADMIN_PASSWORD` (mínimo 12 caracteres; sin él el panel queda desactivado) y `npx wrangler secret put SALT` (texto aleatorio largo).
5. Correo de confirmación (opcional): cuenta en Resend con dominio verificado y `RESEND_API_KEY`, `MAIL_FROM`, `OWNER_EMAIL` como secretos. Sin ellos el pedido se guarda igual y el panel marca «no-configurado».
6. Antispam reforzado (opcional): Cloudflare Turnstile → `TURNSTILE_SECRET` (secreto) y `TURNSTILE_SITEKEY` (variable). Ya hay señuelo, tiempo mínimo y límite por persona.
7. Recomendado: proteger también `/admin*` con Cloudflare Access (segunda capa, con tu correo).
8. Dominio real: `VUELCOS_DOMAIN=https://tudominio python3 _comics/build.py` y sustituir `TU-DOMINIO.es` en el resto como indica `LEEME-SEO.md`.
9. Completar los `[PENDIENTE]` de condiciones y privacidad con tu gestor/abogado (y quitar el recuadro de borrador).

## Uso del panel
`https://tudominio/admin` → usuario `admin` + `ADMIN_PASSWORD`. Lista de pedidos con filtro por estado; en cada pedido: datos, historia, protagonistas con sus fotos, escenas, consentimientos, notas internas, historial y botones para cambiar el estado, borrar las fotos o eliminar el pedido. Estados: Recibido, En revisión, Presupuesto enviado, Pendiente de pago, En producción, Pendiente de aprobación, Finalizado, Entregado.

## Seguridad y conservación (lo que hace el código)
- Contraseña en tiempo constante, bloqueo tras 8 intentos fallidos/15 min, panel `no-store`, `noindex`, CSP.
- Las acciones de escritura del panel exigen cabecera propia + mismo origen (anti-CSRF).
- Se valida el contenido real de cada imagen (JPG/PNG/WebP/HEIC), tamaños y número de fotos; el pedido se guarda entero o no se guarda.
- De la IP solo se guarda un hash con sal (para el límite de envíos).
- Borrado automático (cron 03:17 UTC), plazos PROPUESTOS en `config.json`: fotos 60 días tras «Entregado»; pedidos sin avanzar 90 días; pedido entregado 730 días. Validar con tu gestor.

## Pruebas realizadas (en local, con wrangler dev; D1 y R2 simulados)
Formulario móvil de 7 pasos con validaciones y subida de fotos; pedido guardado con sus ficheros; rechazo de un fichero falso con extensión .jpg; envío demasiado rápido rechazado; señuelo; pedido sin datos; fichero grande; foto de 15 MB reducida en el móvil a 2,6 MB y aceptada; los intentos fallidos no gastan la cuota de pedidos (20 intentos/h, 4 pedidos/h); enlaces internos e ids sin duplicados; panel sin clave (401), con clave incorrecta (401) y correcto; foto solo con sesión; cambio de estado con y sin cabecera anti-CSRF y con origen ajeno; cron de borrado; ficheros internos (wrangler.jsonc, worker/, _comics/, LEEME…) devuelven 404.
## NO probado
Despliegue real en Cloudflare, D1/R2 reales, envío de correos (Resend), Turnstile, Cloudflare Access, HEIC con fotos reales, subida en móviles reales con 4G, lectores de pantalla, rendimiento (PageSpeed) y validación de datos estructurados de Google.
