# VUELCOS v3: entrega para revisión

**Estado: terminada y probada en local. NO publicada.** No se ha hecho push, merge ni despliegue; producción sigue en `898de5e`. Espero tu autorización expresa para cualquier publicación.

La web está en la rama local `v3-reconstruccion` (raíz del repositorio). Estos son los entregables:

| # | Entregable | Dónde |
|---|---|---|
| 1-3 | Web nueva, código fuente y archivos generados | raíz de la rama; código en `_generador/` |
| 4 | Todas las páginas revisadas | informes 07 y 14 |
| 5-6 | Capturas escritorio (1280) y móvil (390) | `capturas/` |
| 7 | Informe técnico | `07-INFORME-TECNICO.md` |
| 8 | Informe SEO | `08-INFORME-SEO.md` |
| 9 | Informe de accesibilidad | `09-INFORME-ACCESIBILIDAD.md` |
| 10 | Formularios y validaciones | `10-INFORME-FORMULARIOS.md` |
| 11 | Archivos modificados y añadidos | `11-ARCHIVOS-MODIFICADOS-Y-ANADIDOS.md` |
| 12 | Diferencias respecto a `898de5e` | `12-DIFERENCIAS-RESPECTO-A-898de5e.md` |
| 13 | Asuntos legales pendientes | `13-ASUNTOS-LEGALES-PENDIENTES.md` |
| 14 | Sectores y nichos conservados | `14-SECTORES-Y-NICHOS-CONSERVADOS.md` |
| 15 | Instrucciones de despliegue | `15-INSTRUCCIONES-DESPLIEGUE.md` |
| 16 | Reversión | `16-PROCEDIMIENTO-REVERSION.md` |
| — | Scripts de prueba y resultados | `pruebas/` |

## Lo que debes saber primero
- `FASE1-DIAGNOSTICO-VUELCOS.md` y la «V2 técnica» **no existen** en el repositorio ni en el entorno; no se han podido leer ni reutilizar (informe 07).
- El envío real del formulario **no se ha probado** (solo simulación). Hay que probarlo tras publicar.
- Datos legales: siguen siendo borrador (informe 13).
- No se ha medido con Lighthouse ni con lectores de pantalla reales.

## Correcciones posteriores a la revisión
- Validación del contacto: solo correos o teléfonos con forma válida (informe 10).
- Generador: `__pycache__` y `*.pyc` fuera de Git y de `.gitignore`; la construcción en un directorio alternativo copia por sí sola las imágenes e iconos que necesita y está probada.
