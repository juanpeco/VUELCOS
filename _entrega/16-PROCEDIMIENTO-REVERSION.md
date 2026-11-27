# 16 · Procedimiento de reversión a la versión actual

La versión actual de producción es el commit **`898de5e`** (rama `main`). Sigue intacta.

## Si aún no se ha fusionado nada
No hay nada que revertir: basta con no fusionar la rama `v3-reconstruccion`.

## Si ya se desplegó y quieres volver atrás
**Opción A, más rápida (Cloudflare):** panel → Workers & Pages → `vuelcos` → Deployments → elige el despliegue anterior → *Rollback*. Es inmediato y no toca Git.

**Opción B (Git, deja el historial limpio):**
    git checkout main
    git revert -m 1 <commit-de-la-fusion>      # si se fusionó con merge commit
    git push origin main
**Opción C (volver exactamente a la versión actual):**
    git checkout main
    git reset --hard 898de5e
    git push --force-with-lease origin main    # reescribe historial: solo si estás seguro y nadie más ha subido cambios
Después, si el despliegue no es automático: `npx wrangler deploy`.

## Comprobar la reversión
`/` debe mostrar de nuevo «Tu web, hecha con IA y sin vueltas», y el formulario debe seguir enviando con el mismo asunto.
