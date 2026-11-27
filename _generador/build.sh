#!/bin/sh
# Genera la web VUELCOS v3 en la raíz del repositorio (o en $VUELCOS_OUT).
# Uso (ejemplo):
#   VUELCOS_EMAIL=correo@dominio VUELCOS_WF_KEY=clave-publica-web3forms ./_generador/build.sh
# Variables: VUELCOS_DOMAIN (por defecto https://vuelcos.juan-peco.workers.dev), VUELCOS_EMAIL, VUELCOS_WF_KEY,
#            VUELCOS_NOMBRE, VUELCOS_NIF, VUELCOS_DIR, VUELCOS_REG, VUELCOS_CORREO_PROV, VUELCOS_OUT, VUELCOS_LASTMOD.
set -e
cd "$(dirname "$0")"
python3 seo.py
python3 site.py
[ -n "$VUELCOS_SKIP_OG" ] || python3 og.py
