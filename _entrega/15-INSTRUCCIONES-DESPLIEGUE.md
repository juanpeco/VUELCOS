# 15 · Instrucciones exactas para desplegar (cuando lo autorices)

**No se ha publicado nada. No se ha hecho push, merge ni despliegue.** El trabajo está en la rama local `v3-reconstruccion`, creada desde `898de5e`, y en un directorio de trabajo independiente.

## 0. Antes
1. Revisa la web: `_entrega/capturas/` y, si quieres verla viva, `python3 -m http.server 8000` desde la raíz de la rama y abre `http://127.0.0.1:8000/`.
2. Decide qué haces con los asuntos de `13-ASUNTOS-LEGALES-PENDIENTES.md` (puedes publicar con el recuadro de borrador, como ya está hoy en producción).
3. Anota el estado actual de producción: commit `898de5e`.

## 1. Reconstruir (opcional, para comprobar que el generador es reproducible)
    VUELCOS_EMAIL=<correo del formulario> VUELCOS_WF_KEY=<clave pública de Web3Forms> ./_generador/build.sh
(la clave y el correo actuales están en el `index.html` de producción; no se guardan en el código del generador). Después `git status` no debería mostrar cambios.

## 2. Publicar (solo con tu autorización expresa)
1. `git push origin v3-reconstruccion` y abrir una *pull request* contra `main` para revisar el diff.
2. Si el proyecto de Cloudflare está conectado a GitHub (Workers Builds), al fusionar en `main` se despliega solo. Comprueba en el panel de Cloudflare → Workers & Pages → `vuelcos` → Settings → Builds cuál es la rama de producción.
3. Si no está conectado: desde la raíz, `npx wrangler deploy` (usa `wrangler.jsonc`; el directorio de assets es la raíz y `.assetsignore` excluye `_generador`, `_entrega`, `LEEME-SEO.md` y archivos de configuración).
4. Tras publicar: abrir `/`, `/contacto/` y `/sitemap.xml`; **enviar un formulario real de prueba** a tu propio correo; confirmar que llega con el asunto «Nuevo contacto desde la web VUELCOS» (tu tarea de borradores de Gmail depende de ese asunto y de las líneas del cuerpo).
5. Search Console: enviar de nuevo `https://vuelcos.juan-peco.workers.dev/sitemap.xml` y solicitar indexación de la portada y de `/solicitudes-de-presupuesto/`.
