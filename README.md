# Portafolio de Fernando Chicas

Sitio estático (HTML + CSS) con los proyectos del programa CUBO AI 2026.

- `build.py` genera todas las páginas a partir de los datos de los proyectos: `python build.py`
- `vercel.json` activa URLs limpias (`/proyectos`, `/sobre-mi`, `/contacto`).

## Marca

Manual de marca: [`marca/MANUAL.md`](marca/MANUAL.md) y su versión visual, [`marca/manual-de-marca.pdf`](marca/manual-de-marca.pdf).

La letra del logo fbc-labs y la yod se dibujan con código, sin archivos de fuente. Cómo están hechas, sus parámetros y las reglas de uso: [`marca/TIPOGRAFIA.md`](marca/TIPOGRAFIA.md).

Para regenerar el logo, sus variantes y el favicon:

```
python marca/generar_logo.py
```
