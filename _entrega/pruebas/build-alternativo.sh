#!/bin/sh
# Comprueba que el generador construye en un directorio vacío (VUELCOS_OUT) y que el resultado coincide con el de la raíz del repositorio.
# Uso: VUELCOS_EMAIL=... VUELCOS_WF_KEY=... ./build-alternativo.sh
set -e
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
TMP="$(mktemp -d)"
VUELCOS_OUT="$TMP" VUELCOS_SKIP_OG=1 "$REPO/_generador/build.sh"
# og-image.png se renderiza aparte (depende de Chromium) y no se compara
diff -rq "$REPO" "$TMP" -x .git -x _generador -x _entrega -x node_modules -x .wrangler -x wrangler.jsonc -x .assetsignore -x .gitignore -x LEEME-SEO.md -x og-image.png -x __pycache__ && echo "OK: el directorio alternativo es idéntico a la raíz del repositorio" 
echo "Directorio de prueba: $TMP"
