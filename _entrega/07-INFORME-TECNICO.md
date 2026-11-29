# 07 · Informe técnico

## Alcance y entorno
- Trabajo en la rama local **`v3-reconstruccion`**, creada desde `898de5e`, en un directorio de trabajo independiente (`git worktree`). `main` y producción no se han tocado. Sin push, merge, despliegue, formularios reales ni contacto con terceros.
- Mismo stack: HTML, CSS, JavaScript, generador propio en Python y Cloudflare Workers (`wrangler.jsonc` sin cambios).

## Lo que no existía y cómo se resolvió
- `FASE1-DIAGNOSTICO-VUELCOS.md` **no está** en el repositorio ni en el entorno. No se ha leído; se ha trabajado con las decisiones del encargo.
- **No existe una carpeta «V2 técnica»**: el repositorio solo tiene `main` (`898de5e`) y su generador (`_generador/`). No se encontró código de V2 para reutilizar, así que se partió del generador real. Lo que el encargo atribuye a V2 (menú móvil, validación, accesibilidad, SEO) se ha implementado o revisado aquí. Si tienes ese borrador V2 en otro sitio, se puede comparar.
- Se inspeccionó: generador completo (`site.py`, `seo.py`, `legal.py`, `content*.py`, `scenes.py`, `gen.py`), plantilla `web/index.html`, CSS, formulario, páginas legales, `LEEME*.md`, `wrangler.jsonc`, `.assetsignore` y las 24 URLs publicadas.

## Arquitectura del generador (v3)
`build.sh` → `seo.py` (favicon, og.svg) → `site.py` (CSS, JS, fuentes, todas las páginas, sitemap, robots y comprobaciones) → `og.py` (PNG de Open Graph).
- Las rutas ya no están fijadas a otro entorno; todo es relativo al repositorio (`VUELCOS_OUT` para otro destino). La clave de Web3Forms y el correo entran por variables de entorno.
- `common.py` (cabecera, pie, formulario, iconos), `pages_new.py` (páginas nuevas), `legacy_pages.py` (servicios, sectores, nichos, «qué hacemos»: lógica anterior, rutas intactas).
- CSS: identidad existente (`css/base.css`, `css/extra.css`) + capa nueva `css/v3.css`; sin dependencias ni frameworks. JS: `site.js` (menú, 0,7 KB) y `form.js` (formulario, 6,9 KB), ambos con `defer`.
- El generador **falla** si queda un marcador de dominio sin sustituir, y avisa si faltan clave o correo.

## Diseño
Identidad conservada: navy, rojo, papel frío, Big Shoulders Display + Schibsted Grotesk (locales). Capa nueva: más espacio, filetes finos en vez de tarjetas repetidas, una banda oscura para el diagrama y el proceso, diagrama de cuatro pasos en HTML/SVG propio, hero con composición SVG, sombras discretas y transiciones mínimas. Sin degradados decorativos, sin fotos de clientes, sin iconos sin función.

## Rendimiento (medido sobre los archivos generados)
- `assets/style.css`: 30 KB (7,3 KB comprimido). Incluye reglas heredadas que ya no se usan en la portada; se podría podar más adelante.
- HTML de la portada: 31 KB (8,3 KB comprimido). JS total: 7,6 KB.
- Imagen de la portada: miniatura de 44 KB (antes, las fotos de ejemplos se cargaban en la portada).
- Fuentes locales con `font-display: swap`; se precargan 2.
- 0 peticiones a terceros (comprobado interceptando todas las peticiones en las 33 páginas).
- **No se ha ejecutado Lighthouse/PageSpeed** (no disponible aquí); las cifras anteriores son tamaños, no puntuaciones.

## Pruebas ejecutadas (todas sobre la compilación final)
| Prueba | Resultado |
|---|---|
| Auditoría de 33 páginas a 1280, 1024, 390 y 360 px | 0 desbordamientos horizontales, 0 errores de consola, 0 imágenes rotas, 0 peticiones externas |
| Enlaces internos y anclas | 0 rotos |
| SEO estático | 0 incidencias (informe 08) |
| Accesibilidad automática (axe) | 0 infracciones (informe 09) |
| Formulario (incluida la validación de correo y teléfono), menú móvil, teclado, sin JS | 165/165 (informe 10) |
| Construcción en un directorio alternativo (`VUELCOS_OUT`) | Idéntica a la de la raíz (`pruebas/build-alternativo.sh`) |
| Revisión visual de capturas | Portada y las 4-5 páginas nuevas en escritorio y móvil, más servicios y hubs; **las 14 páginas de sectores y nichos no se revisaron una a una**: se comprobaron por los controles automáticos y una muestra |

## Revisión de contenido (encargo §16)
- El servicio principal domina: portada, menú, pie, metadatos y OG. Las webs son secundarias y conservan precios (300/800/1.200 €) y descuentos 10/15/20 % hasta 31/03/2027 sin cambios.
- No hay precio ni plazos del servicio nuevo, ni la cifra de 1.500 €/mes, ni «300-600 €», ni «4-8 horas» (comprobado por búsqueda).
- No hay clientes, testimonios, valoraciones ni porcentajes inventados. El ejemplo de funcionamiento está rotulado «ejemplo ilustrativo · supuesto, no es un caso real» y usa datos ficticios (`.invalid`).
- No se promete que no se pierda ninguna solicitud; la FAQ lo niega expresamente.
- «IA»: solo aparece en la lista de lo que no se incluye (y en las páginas web heredadas, donde describe cómo se trabaja).
- Las páginas legales conservan el recuadro de borrador y los `[PENDIENTE]`.

## Riesgos y puntos de atención
1. Contenidos heredados (sectores/nichos) mencionan «IA» y precios; no se han reescrito (decisión: conservar rutas y contenido, ver informe 14).
2. La tarea de borradores de Gmail interpreta el asunto y las líneas del mensaje: se han mantenido; el tipo «Solicitudes de presupuesto» no tiene precio base definido allí y saldrá como «[PRECIO BASE: A COMPLETAR]».
3. Solo se probó en Chromium.
