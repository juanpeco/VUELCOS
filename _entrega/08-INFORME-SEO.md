# 08 · Informe SEO

Verificado con `_entrega/pruebas/auditoria.py` (33 páginas, resultado en `pruebas/auditoria-estatica-resultado.json`): **0 incidencias**.

## Comprobado
- **Dominio:** `https://vuelcos.juan-peco.workers.dev` en canonical, hreflang, Open Graph, JSON-LD, sitemap y robots. Ya no queda ninguna referencia a `TU-DOMINIO.es` (el generador falla si aparece). `VUELCOS_DOMAIN` tiene ese valor por defecto.
- **Title** (≤ 60) y **meta description** (≤ 160) únicos en las 33 páginas; sin duplicados.
- **Canonical** = URL de la propia página; **hreflang** `es` y `x-default` autorreferenciados (sitio monolingüe).
- **Un solo H1** por página y sin saltos de nivel (se corrigieron los de los hubs, «qué hacemos» y el ejemplo ilustrativo).
- **Open Graph / Twitter**: título, descripción, URL e imagen en todas. `og-image.png` (1200×630) nueva con el mensaje actual; texto alternativo actualizado.
- **Autor:** `<meta name="author" content="VUELCOS">` en todas; el SVG de marca usa `dc:creator` VUELCOS. El nombre del titular solo aparece donde la ley lo exige (aviso legal y privacidad).
- **Indexación:** 29 URLs en `sitemap.xml` (`lastmod` 2026-11-27). `aviso-legal`, `privacidad`, `cookies` y `404.html` llevan `noindex,follow` y no están en el sitemap. `robots.txt` permite todo y apunta al sitemap.
- **Datos estructurados** (JSON-LD válido en todas): `Organization` y `WebSite` (sin dirección, sin reseñas, sin valoraciones, sin `sameAs`), `WebPage`, `BreadcrumbList`, `Service` (el servicio principal **sin** `Offer`/precio; los servicios web conservan `minPrice` 300/800/1200 y 25 €), `FAQPage` en portada, servicio, preguntas y páginas web (el contenido coincide con el visible) y `ContactPage`.
- **Imágenes:** todas con `alt`, `width` y `height`; las de la portada y las de ejemplos con `loading="lazy"`; miniatura de 800 px para la portada.
- **Enlaces internos:** 0 rotos, 0 anclas inexistentes, 0 enlaces externos.
- **Texto:** no se ha duplicado contenido de sectores para ampliar el SEO.

## Títulos
| Ruta | Title (longitud) | Indexación |
|---|---|---|
| `/` | Solicitudes de presupuesto ordenadas y avisadas | VUELCOS (57) | index |
| `/404.html` | Página no encontrada | VUELCOS (30) | noindex |
| `/aviso-legal/` | Aviso legal — VUELCOS (21) | noindex |
| `/como-trabajamos/` | Cómo trabajamos | VUELCOS (25) | index |
| `/contacto/` | Contacto: cuéntanos tu caso | VUELCOS (37) | index |
| `/cookies/` | Política de cookies — VUELCOS (29) | noindex |
| `/nichos/arquitectos/` | Diseño web para arquitectos y estudios | VUELCOS (48) | index |
| `/nichos/casas-rurales/` | Diseño web para casas rurales y alojamientos | VUELCOS (54) | index |
| `/nichos/cerrajeros/` | Diseño web para cerrajeros | VUELCOS (36) | index |
| `/nichos/dentistas/` | Diseño web para clínicas dentales | VUELCOS (43) | index |
| `/nichos/fisioterapia/` | Diseño web para clínicas de fisioterapia | VUELCOS (50) | index |
| `/nichos/fontaneros/` | Diseño web para fontaneros | VUELCOS (36) | index |
| `/nichos/gimnasios/` | Diseño web para gimnasios y centros deportivos | VUELCOS (56) | index |
| `/nichos/psicologos/` | Diseño web para psicólogos y terapeutas | VUELCOS (49) | index |
| `/paginas-web/` | Creación de páginas web para pequeños negocios | VUELCOS (56) | index |
| `/preguntas-frecuentes/` | Preguntas frecuentes | VUELCOS (30) | index |
| `/privacidad/` | Política de privacidad — VUELCOS (32) | noindex |
| `/que-hacemos/` | Páginas web: qué hacemos y qué no | VUELCOS (43) | index |
| `/sectores/` | Webs para abogados, clínicas, hostelería y más | VUELCOS (56) | index |
| `/sectores/abogados/` | Diseño web para abogados y despachos | VUELCOS (46) | index |
| `/sectores/clinicas/` | Diseño web para clínicas dentales y de salud | VUELCOS (54) | index |
| `/sectores/estetica/` | Diseño web para estética y peluquerías | VUELCOS (48) | index |
| `/sectores/hosteleria/` | Diseño web para restaurantes y hoteles | VUELCOS (48) | index |
| `/sectores/inmobiliarias/` | Diseño web para inmobiliarias | VUELCOS (39) | index |
| `/sectores/reformas/` | Diseño web para reformas, fontaneros y oficios | VUELCOS (56) | index |
| `/servicios/` | Servicios web y precios | VUELCOS (33) | index |
| `/servicios/landing/` | Landing page para tu oferta, desde 300 € | VUELCOS (50) | index |
| `/servicios/mantenimiento/` | Mantenimiento web desde 25 €/mes | VUELCOS (42) | index |
| `/servicios/reservas-y-citas/` | Reservas y citas online para tu negocio | VUELCOS (49) | index |
| `/servicios/textos-y-seo/` | Textos, imágenes y SEO para tu web | VUELCOS (44) | index |
| `/servicios/tienda-online/` | Tienda online sencilla, desde 1.200 € | VUELCOS (47) | index |
| `/servicios/web-de-negocio/` | Web de negocio profesional, desde 800 € | VUELCOS (49) | index |
| `/solicitudes-de-presupuesto/` | Solicitudes de presupuesto para reformas y oficios | VUELCOS (60) | index |

## No comprobado
- Prueba de resultados enriquecidos de Google y Search Console (requieren la web publicada).
- Nota: Google limita los resultados enriquecidos de FAQ a ciertos sitios; el marcado es válido y fiel, pero puede no mostrarse.
- Posicionamiento: no se promete ni se mide.
