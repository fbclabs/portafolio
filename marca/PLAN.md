# Plan: unificar la letra y redondear el sitio

**Rama:** `unifica-tipografia`, creada desde `logo-fbc-labs`.
**Resultado:** un solo pull request hacia `main`, que reemplaza al PR #1.

## Decisiones

- **El logo se adapta al sitio, no al revés.** Los títulos en Big Shoulders ya le dan carácter a la página. Cambiar la fuente de todo el sitio costaría más y perdería lo que te gusta.
- **Tres radios para todo.** 8 px en botones y etiquetas, 14 px en tarjetas y 22 px en fotos.
- **Las líneas divisorias siguen rectas.** Son separadores, no cajas.

## Fases

| # | Fase | Archivos | Listo cuando |
|---|---|---|---|
| 1 | Rama nueva | | `git status` muestra `unifica-tipografia` |
| 2 | Logo y favicon | `marca/generar_logo.py`, `assets/` | Se generan los 4 SVG |
| 3 | Encabezado | `build.py` | Las 13 páginas usan el logo nuevo |
| 4 | Bordes redondeados | `assets/styles.css` | Ninguna caja con esquinas rectas |
| 5 | Imagen para compartir | `assets/img/og.jpg` | Muestra el logo y el texto actuales |
| 6 | Documentación | `marca/`, `README.md`, `.vercelignore` | El README enlaza a `TIPOGRAFIA.md` |
| 7 | Revisión | | Pasa la lista del prompt |
| 8 | Commits y PR | | Vista previa de Vercel aprobada por Fernando |

## Errores que ya existían y se corrigen aquí

- `og.jpg`, la imagen que sale al compartir el enlace, todavía dice «FERNANDO EN CAMPO» e «Ingeniero en telecomunicaciones».
- En el celular, el logo y el menú quedan pegados al borde izquierdo.
- El favicon usa texto con Arial Black y se ve distinto según el equipo.
