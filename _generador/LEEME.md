# Generador de la web VUELCOS (v3)

No se publica: está excluido en `.assetsignore`.

## Uso
    VUELCOS_EMAIL=correo@dominio VUELCOS_WF_KEY=clave-publica-web3forms ./_generador/build.sh

`build.sh` ejecuta `seo.py` (favicon y og.svg), `site.py` (todas las páginas, CSS, JS, sitemap y robots) y `og.py` (renderiza `og-image.png` con Chromium/Playwright; se omite con `VUELCOS_SKIP_OG=1`).
Escribe en la raíz del repositorio (o en `$VUELCOS_OUT`). En un directorio alternativo no hace falta preparar nada: el script copia él mismo `assets/img/`, `favicon.ico`, `icon-192.png` y `apple-touch-icon.png` desde el repositorio. `_entrega/pruebas/build-alternativo.sh` lo comprueba construyendo en un directorio vacío y comparándolo con la raíz. Requiere Python 3 con Pillow (solo para los scripts heredados de fotos) y Playwright (solo `og.py`).

## Variables de entorno
`VUELCOS_DOMAIN` (por defecto `https://vuelcos.juan-peco.workers.dev`), `VUELCOS_EMAIL`, `VUELCOS_WF_KEY` (clave pública de Web3Forms; no se guarda en el código), `VUELCOS_NOMBRE`, `VUELCOS_NIF`, `VUELCOS_DIR`, `VUELCOS_REG`, `VUELCOS_CORREO_PROV`, `VUELCOS_OUT`, `VUELCOS_LASTMOD`.
Los datos legales que falten salen como `[PENDIENTE: ...]` y la página legal muestra el aviso de borrador.

## Estructura
- `common.py`: configuración, cabecera, pie, formulario, iconos.
- `pages_new.py`: portada, solicitudes de presupuesto, páginas web, cómo trabajamos, preguntas y contacto.
- `legacy_pages.py`: servicios web, sectores, nichos y «qué hacemos» (rutas conservadas).
- `legal.py`: borradores legales. `content*.py`: textos de las páginas heredadas. `scenes.py`: ilustraciones SVG.
- `css/` (base de identidad + capa v3), `js/` (menú y formulario), `fonts/`.
- `web/index.html`: plantilla de la versión anterior, ya no se usa para generar (queda como referencia).
- `gen.py`, `watermark.py`, `prepare_fotos.py`, `audit.py`: utilidades de marca y fotos heredadas.
- Pruebas: `_entrega/pruebas/` (auditoría, formularios, accesibilidad, capturas).

## Archivos que no se versionan
`__pycache__/` y `*.pyc` están en `.gitignore` (Python los recrea al ejecutar el generador).
