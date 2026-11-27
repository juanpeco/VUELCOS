# 09 · Informe de accesibilidad

## Automático (axe-core 4.10.2, reglas WCAG 2.0/2.1 A y AA + buenas prácticas)
33 páginas × 2 anchos (1280 y 390): **0 infracciones** (`pruebas/accesibilidad-resultado.json`). En el camino se corrigieron dos: contraste del panel oscuro de «Cómo trabajamos» y una lista de definición mal formada en el ejemplo ilustrativo.

## Comprobado con navegador (Chromium)
- Enlace «Saltar al contenido», landmarks (`header`, `nav`, `main`, `footer`), migas con `aria-current`, menú activo con `aria-current="page"`.
- **Menú móvil:** botón con `aria-expanded` y `aria-controls`; se abre y cierra con clic, **Escape** cierra y devuelve el foco al botón; al elegir un enlace se cierra.
- **Formulario:** cada campo con `label`; opciones del paso 1 como `fieldset/legend` con radios navegables con flechas; errores en `role="alert"`; al fallar una validación se marca `aria-invalid` y el foco va al campo; al terminar, el código mueve el foco al resultado (no verificado por separado en las pruebas); **Enter** en «Siguiente» avanza.
- **Foco visible** en todos los controles (contorno de 3 px; blanco sobre fondos oscuros).
- **Móvil 390 px:** ningún objetivo táctil de botones, chips o resúmenes por debajo de 40 px de alto.
- **Movimiento:** `prefers-reduced-motion` desactiva transiciones.
- **Sin JavaScript:** la navegación queda visible, el contenido se lee y el formulario muestra un aviso con el correo de contacto (`noscript`).
- Diagramas e ilustraciones: el esquema de la portada y del servicio tiene `title`/`desc`; los iconos decorativos van `aria-hidden`.

## No comprobado (limitaciones)
- **Lectores de pantalla reales** (NVDA, JAWS, VoiceOver): solo se ha revisado la estructura que usan (encabezados, landmarks, etiquetas, roles). Conviene una prueba manual.
- Zoom al 200 % y modo de alto contraste de Windows: no probados.
- Un análisis automático no sustituye una auditoría completa.
