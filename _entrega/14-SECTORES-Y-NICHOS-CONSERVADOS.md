# 14 · Páginas de sectores y nichos conservadas

Se conservan **las 14 páginas y sus rutas** (6 sectores + 8 nichos) más los hubs `/sectores/` y `/servicios/`. No se ha creado ninguna página sectorial nueva ni se han duplicado textos.

## Qué cambia
- Salen de la navegación principal (que ahora es: Solicitudes de presupuesto · Páginas web · Cómo trabajamos · Preguntas · «Cuéntanos tu caso»). Siguen enlazadas desde el pie («Ejemplos por sector»), desde `/paginas-web/` y entre sí. El elemento «Páginas web» del menú aparece activo en todas ellas.
- Su CTA ahora lleva a `/contacto/`, y el pie, la cabecera y los metadatos (autor VUELCOS) son los nuevos.
- `/sectores/` aclara que son «planteamientos de ejemplo, no trabajos de clientes reales» (coherente con el aviso legal).
- `/sectores/reformas/` y `/nichos/fontaneros/` (las dos del segmento inicial) llevan un recuadro que enlaza al servicio principal.
- `/servicios/` mantiene los 6 servicios web y los descuentos; añade que el mantenimiento es opcional y un enlace al servicio principal. `/servicios/mantenimiento/` indica que es «servicio opcional, bajo petición».
- `/que-hacemos/` se presenta como «Páginas web: qué hacemos y qué no» (ruta intacta).

## Inventario
| Ruta | Tipo | Relación con el segmento inicial |
|---|---|---|
| /sectores/reformas/ | sector | **Núcleo** (reformas y oficios) |
| /nichos/fontaneros/ | nicho de reformas | **Núcleo** |
| /nichos/cerrajeros/ | nicho de reformas | Cercano (oficios) |
| /sectores/abogados/ · clinicas/ · hosteleria/ · inmobiliarias/ · estetica/ | sector | Fuera del segmento |
| /nichos/arquitectos/ · dentistas/ · fisioterapia/ · psicologos/ · gimnasios/ · casas-rurales/ | nicho | Fuera del segmento |

## Recomendaciones para más adelante (no ejecutadas)
1. **No retirar nada todavía**: llevan tiempo indexadas en producción; conviene ver en Search Console si reciben tráfico antes de decidir.
2. Si se decide consolidar, las páginas fuera del segmento podrían unificarse en `/sectores/` y redirigirse con 301 (Cloudflare: archivo `_redirects` o reglas de redirección) a ese hub o a `/paginas-web/`.
3. Las de sectores sanitarios y jurídicos contienen texto regulado que exige revisión periódica; son las primeras candidatas a retirar si no aportan consultas.
4. Si en el futuro se valida el segmento de reformas y oficios, crear páginas de **electricistas, instaladores y climatización** solo con contenido propio, no copiando las existentes.
