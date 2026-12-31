# Prompt para Claude Code

Abre Claude Code en `E:\FBC-LABS\pagina-web` y pega lo que sigue.

---

Trabaja en el repo de mi portafolio (sitio estático; `build.py` genera los 13 HTML). Quiero dos cambios: que la letra del logo armonice con los títulos y que el sitio deje de verse tan cuadrado.

Lee primero `marca/PLAN.md`, `marca/TIPOGRAFIA.md`, `marca/generar_logo.py`, `marca/redondeado.css`, `build.py` y `assets/styles.css`. Mira también `marca/referencia.png`, que es el resultado esperado del inicio.

**1. Rama**
- Ejecuta `git status`. Los archivos de `marca/` sin seguimiento son esperados. Si hay otros cambios sin guardar, detente y pregúntame.
- Ejecuta `git fetch`. Si `logo-fbc-labs` ya se fusionó en `origin/main`, crea `unifica-tipografia` desde `origin/main`. Si no, créala desde `logo-fbc-labs`.

**2. Logo**
- Ejecuta `python marca/generar_logo.py`. Reemplaza `assets/img/fbc-labs.svg` y `assets/favicon.svg`, y crea las versiones sobre oscuro y en negro.
- No rediseñes las letras ni modifiques la yod.

**3. Encabezado**
- En `build.py`, deja la imagen del enlace `.mark` así: `<img src="/assets/img/fbc-labs.svg" alt="" width="352" height="80">`. El tamaño visible lo define el CSS.
- No edites los HTML a mano. Ejecuta `python build.py` (necesita Python 3.12 o superior).

**4. Bordes redondeados**
- Integra las reglas de `marca/redondeado.css` en `assets/styles.css`. Pon las variables en el `:root` existente y cada regla junto al componente que modifica, sin duplicar selectores. Respeta el orden de las media queries.
- Borra `.mark span` y las propiedades de texto de `.mark`, que ya no se usan.
- Elimina `marca/redondeado.css` cuando esté integrado.
- Si encuentras otra caja con esquinas rectas, usa uno de los tres radios. No agregues radios nuevos ni sombras, y deja rectas las líneas divisorias.

**5. Imagen para compartir**
- Regenera `assets/img/og.jpg` (1200 x 630) con una captura del inicio servido localmente, en Chrome o Edge sin interfaz. Debe verse el logo nuevo, sin textos cortados. Si no puedes hacerla, dímelo y sigue con el resto.

**6. Documentación**
- Conserva en `marca/`: `TIPOGRAFIA.md`, `generar_logo.py`, `PLAN.md`, `PROMPT.md` y `referencia.png`.
- Si cambias algún parámetro, actualiza `TIPOGRAFIA.md`.
- Agrega al `README.md` una sección «Marca» con el enlace a `marca/TIPOGRAFIA.md` y el comando del generador.
- Crea `.vercelignore` con `marca/` para que esa carpeta no se publique en el sitio.

**7. Revisión**

Sirve el sitio con `python -m http.server` y comprueba:
- Inicio, Proyectos, un proyecto, Sobre mí y Contacto, a 1440, 1000 y 390 px de ancho, sin desplazamiento horizontal. Este servidor no resuelve las URL limpias: abre los archivos con `.html`.
- Las imágenes no se salen de las esquinas redondeadas.
- El foco del teclado se ve en enlaces, botones y tarjetas.
- En 390 px, el logo y el menú tienen margen a los lados.
- El favicon se reconoce a 16 px.
- `git grep "EN CAMPO" -- "*.html" build.py` no devuelve nada.
- Los textos del sitio no cambiaron.

**8. Entrega**
- Haz tres commits: letra del logo, bordes redondeados y documentación.
- Muéstrame el resumen de cambios y espera mi aprobación antes del push.
- Cuando apruebe, sube la rama y abre el PR hacia `main`. No lo fusiones: primero reviso la vista previa de Vercel.

**Si algo falla al escribir archivos** con «No such file or directory» en carpetas que sí existen, es probable que sea el Acceso controlado a carpetas de Windows. No lo desactives ni lo evites: dime qué programa bloqueó y yo lo autorizo.
