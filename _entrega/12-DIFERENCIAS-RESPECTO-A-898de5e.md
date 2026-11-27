# 12 · Diferencias respecto al commit de producción `898de5e`

Rama de trabajo: `v3-reconstruccion` (local, creada desde `898de5e`). `main` y el commit de producción **no se han tocado**.

Totales (sin `_entrega/`): 70 files changed, 5084 insertions(+), 2164 deletions(-).

Para verlas completas:
    git diff 898de5e..v3-reconstruccion -- . ':(exclude)_entrega'
    git diff --stat 898de5e..v3-reconstruccion

## Resumen funcional
| Área | Antes (898de5e) | Ahora (v3) |
|---|---|---|
| Posicionamiento | «Tu web, hecha con IA y sin vueltas»; servicio principal = creación de webs | «Solicitudes de presupuesto ordenadas y avisadas» para reformas y oficios; webs como complemento |
| Páginas | Portada + hubs + 6 servicios + 6 sectores + 8 nichos + «qué hacemos» + legales + 404 (24 URLs en sitemap) | Todo lo anterior **conservado**, más 5 páginas nuevas: solicitudes de presupuesto, páginas web, cómo trabajamos, preguntas frecuentes, contacto (29 URLs) |
| Navegación | Servicios · Sectores · Qué hacemos · Pide tu web; en móvil desaparecían los enlaces | Solicitudes de presupuesto · Páginas web · Cómo trabajamos · Preguntas · Cuéntanos tu caso; menú móvil con botón, Escape y sin JavaScript |
| Precios web / descuentos | 300 / 800 / 1.200 €; 10-15-20 % hasta 31/03/2027 | **Sin cambios** (en `/paginas-web/`, `/servicios/` y formulario) |
| Servicio nuevo | — | Sin precio ni plazos publicados; fórmula «cuéntanos cómo recibes tus solicitudes» |
| Mantenimiento | Tarjeta de 25 €/mes en portada y FAQ | Fuera de la portada; solo en `/servicios/` y su página, marcado como opcional bajo petición |
| Formulario | 3 pasos, Web3Forms, consentimiento, anti-bots | **Igual** (consentimiento y botcheck sin tocar). Cambian las opciones del paso 1 y se añade «empresa o actividad» (opcional); asunto y líneas del mensaje **idénticos** (más una línea «Empresa o actividad») |
| SEO | Referencias a `TU-DOMINIO.es` en HTML, sitemap y robots; autor «Juan Peco» | Dominio real en todo; autor «VUELCOS»; títulos y descripciones únicos; JSON-LD sin datos inventados |
| Tipografías | Locales | Locales (sin Google Fonts); precarga de 2 fuentes |
| Generador | Rutas fijas a otro entorno | Rutas relativas al repositorio; `build.sh` documentado; CSS/JS en archivos |
