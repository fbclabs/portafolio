# Letra del logo fbc-labs

Las letras del logo se dibujan con código en `marca/generar_logo.py`. No salen de un archivo de fuente. Este documento explica cómo están hechas y cómo cambiarlas.

## Por qué esta letra

La versión anterior era fina y de alto contraste. Junto a los títulos del sitio, que son condensados y muy gruesos, parecía de otra marca. La nueva toma las proporciones de Big Shoulders Display 900, la fuente de los títulos:

| Medida | Big Shoulders 900 | Logo |
|---|---|---|
| Minúscula / ascendente | 1200 / 1600 = 0.75 | 60 / 80 = 0.75 |
| Grosor vertical / ascendente | 300 / 1600 = 0.19 | 14.5 / 80 = 0.18 |
| Ancho de la b / ascendente | 847 / 1600 = 0.53 | 41 / 80 = 0.51 |

El dibujo es propio: la «a» es de un solo piso y las puntas son redondeadas, igual que las tarjetas y los botones del sitio.

## Tres voces, un sistema

| Uso | Letra |
|---|---|
| Logo | Letra propia, solo para «fbc-labs» |
| Títulos y cifras | Big Shoulders Display 800 y 900 |
| Texto, menú y botones | IBM Plex Sans 400, 500 y 600 |

No se agregan más fuentes. La letra del logo no se usa para escribir otros textos.

## Cómo se construye una letra

1. **Esqueleto.** Cada letra es una lista de puntos unidos por líneas horizontales y verticales que pasan por el centro del trazo. La línea base es `y = 0` y hacia arriba los valores son negativos.
2. **Grosor.** La función `trazo()` separa los bordes del esqueleto: 14.5 en los tramos verticales (`TV`) y 12 en los horizontales (`TH`). El horizontal es menor porque a igual grosor se ve más pesado.
3. **Esquinas.** Cada giro se convierte en una curva. El radio exterior es mayor que el interior, y así el trazo conserva el grosor al doblar.
4. **Puntas.** Los extremos se redondean con `PUNTA`.

| Letra | Construcción |
|---|---|
| f | Asta con gancho hacia la derecha y una barra a la altura de las minúsculas |
| b | Asta alta y cuenco a la derecha |
| c | Cuenco abierto a la derecha |
| - | Barra de 20 unidades a media altura de las minúsculas |
| l | Asta alta |
| a | Asta corta y cuenco a la izquierda |
| s | Un solo trazo con seis giros |

## Parámetros

| Nombre | Valor | Qué cambia |
|---|---|---|
| `X` | 60 | Altura de b, c, a, s |
| `ASC` | 80 | Altura de f, b, l |
| `TV` / `TH` | 14.5 / 12 | Peso de la letra |
| `ANCHO` | 41 | Ancho de b, c, a |
| `R` | 12 | Curva de los cuencos. Debe ser menor que `(ANCHO - TV) / 2`, o las curvas forman un pico |
| `PUNTA` | 2.4 | Redondeo de los extremos |
| `ESPACIO` | 5.5 | Aire entre letras |
| `YOD_ESCALA` | 5.2 | Tamaño de la yod |

Después de cambiar un valor:

```
python marca/generar_logo.py
```

Para agregar una letra, añade su esqueleto en `letras()` y pásala en `palabra()`.

## La yod

La forma naranja es la letra hebrea yod (י). Cuelga de la altura de los ascendentes y termina antes de la línea base.

- No girarla, reflejarla ni estirarla.
- No alargarla hasta la línea base: se leería como otra letra, vav (ו).

## Reglas de uso

- El nombre va siempre en minúsculas y con guion.
- Colores: asfalto `#1F2225` o blanco `#F6F6F3` para las letras, naranja `#FF5A1F` para la yod.
- Espacio libre alrededor: el ancho de la yod.
- Ancho mínimo del logo completo: 90 px. Por debajo, solo la yod.

## Archivos que genera

| Archivo | Uso |
|---|---|
| `assets/img/fbc-labs.svg` | Fondo claro |
| `assets/img/fbc-labs-sobre-oscuro.svg` | Fondo oscuro |
| `assets/img/fbc-labs-negro.svg` | Una tinta |
| `assets/favicon.svg` | Pestaña del navegador, solo la yod |
