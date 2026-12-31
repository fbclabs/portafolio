# Letra del logo fbc-labs

El logo usa una letra propia, «A. Contraste». Se dibuja con código en `marca/generar_logo.py` y no sale de un archivo de fuente. Este documento explica cómo está hecha y cómo cambiarla.

## Tres voces, un sistema

| Uso | Letra |
|---|---|
| Logo | Contraste, letra propia, solo para «fbc-labs» |
| Títulos y cifras | Belleza 400 |
| Subtítulos, texto, menú y botones | Ysabeau Office 500 y 700 |

Los títulos se adaptan al logo. Belleza comparte con Contraste las astas rectas, las curvas que se afinan y la ausencia de remates. Es libre (SIL Open Font License 1.1). Solo tiene un peso, así que la jerarquía se marca con el tamaño, nunca con negrita. Los títulos van en mayúscula y minúscula, como el logo, y no todo en mayúsculas.

## Cómo se construye una letra

1. **Astas** (f, b, l, a). Son verticales de grosor `T`. Las altas terminan en un corte inclinado, con la punta izquierda más alta, que repite el gesto de la yod.
2. **Cuencos** (b, c, a). Son el espacio entre dos elipses con el mismo centro. La interior es más angosta, y por eso el trazo es grueso a los lados y fino arriba y abajo.
3. **Trazos de grosor variable** (s, barra de la f, guion). Una línea central recibe un grosor distinto en cada punto. En la s es máximo en la diagonal del medio.
4. **Espacios.** Dependen de la forma vecina: dos astas necesitan más aire que dos curvas. Los valores están en `SB`.

| Letra | Construcción |
|---|---|
| f | Asta, gancho con cuenco parcial y barra fina |
| b | Asta alta y cuenco a la derecha |
| c | Cuenco abierto a la derecha |
| - | Barra fina a media altura |
| l | Asta alta |
| a | Cuenco y asta corta a la derecha |
| s | Línea central de cinco curvas con grosor variable |

## Parámetros

| Nombre | Valor | Qué cambia |
|---|---|---|
| `x` | 60 | Altura de las minúsculas |
| `asc` | 97 | Altura de f, b, l |
| `T` / `t` | 12.6 / 3 | Trazo grueso / trazo fino. Su diferencia es el contraste |
| `rx` | 23.5 | Ancho de los cuencos |
| `flare` | 0 | Ensanche de las astas en los extremos |
| `cut` | 7 | Inclinación del remate de las astas altas |
| `open` | 46 | Apertura de la c, en grados |
| `tip` | 1.7 | Grosor de las puntas finas |
| `fr`, `fbar`, `fend` | 14.5, 9, 52 | Radio del gancho, largo de la barra y final del gancho de la f |
| `sw`, `sg`, `sk` | 38, .23, 1.12 | Ancho de la s, extensión y peso de su diagonal |
| `hy`, `hw` | 23, 3.6 | Largo y grosor del guion |
| `sp` | 15 | Espacio entre letras |

`CONTRASTE_PEQUENA` es la misma letra con los trazos finos casi al doble, para que no desaparezcan en tamaños pequeños.

Después de cambiar un valor:

```
python marca/generar_logo.py
```

## La yod

La forma naranja es la letra hebrea yod (י). Cuelga de la parte alta y termina antes de la línea base.

- No girarla, reflejarla ni estirarla.
- No alargarla hasta la línea base: se leería como otra letra, vav (ו).

## Reglas de uso

- El nombre va siempre en minúsculas y con guion.
- Colores: asfalto `#1F2225` o blanco `#F6F6F3` para las letras, naranja `#FF5A1F` para la yod.
- Espacio libre alrededor: el ancho de la yod.
- De 160 px de ancho en adelante, `fbc-labs.svg`. Entre 90 y 160 px, `fbc-labs-pequeno.svg`. Por debajo de 90 px, solo la yod.

## Archivos que genera

| Archivo | Uso |
|---|---|
| `assets/img/fbc-labs.svg` | Fondo claro |
| `assets/img/fbc-labs-sobre-oscuro.svg` | Fondo oscuro |
| `assets/img/fbc-labs-negro.svg` | Una tinta |
| `assets/img/fbc-labs-pequeno.svg` | Tamaños pequeños |
| `assets/favicon.svg` | Pestaña del navegador, solo la yod |
