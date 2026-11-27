# VUELCOS: publicación y SEO (versión v3)

Este archivo no se publica (está en `.assetsignore`).

## Dominio
El dominio actual es `https://vuelcos.juan-peco.workers.dev`. El generador lo usa por defecto; no hay marcadores que sustituir.
Para usar otro dominio en el futuro, ejecuta el generador con `VUELCOS_DOMAIN=https://nuevo-dominio` (ver `_generador/LEEME.md`).

## Qué genera el sitio
29 URLs indexables en `sitemap.xml`: portada, solicitudes de presupuesto, páginas web, cómo trabajamos, preguntas frecuentes, contacto, hub y 6 páginas de servicios web, qué hacemos, hub y 6 sectores y 8 nichos.
Con `noindex`: aviso legal, privacidad, cookies y 404 (no están en el sitemap).

## Antes de publicar
1. Datos legales: busca `[PENDIENTE` en `aviso-legal`, `privacidad` y `cookies`. Mientras queden, se muestra el recuadro de borrador. Revisión por gestor o abogado.
2. Probar el formulario real una vez publicado (en esta fase solo se probó con simulación local).
3. Search Console: añadir la propiedad, enviar `https://vuelcos.juan-peco.workers.dev/sitemap.xml` y solicitar indexación de la portada.
4. Comprobar con la prueba de resultados enriquecidos de Google los datos estructurados, y con PageSpeed Insights el rendimiento móvil.

## Despliegue y reversión
Ver `_entrega/15-INSTRUCCIONES-DESPLIEGUE.md` y `_entrega/16-PROCEDIMIENTO-REVERSION.md`.
