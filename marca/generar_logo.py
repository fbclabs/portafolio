"""Dibuja el logotipo de fbc-labs con geometría propia (sin archivos de fuente).

Uso: python marca/generar_logo.py   -> escribe los SVG en assets/img/ y assets/favicon.svg

Cada letra es un ESQUELETO de líneas rectas (horizontales y verticales) al que se
le da grosor y se le redondean las esquinas. Cambia los parámetros y vuelve a
ejecutar: todas las letras cambian juntas. Explicación en marca/TIPOGRAFIA.md
"""
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

# --- Parámetros (unidades del dibujo; la línea base es y=0 y arriba es negativo) ---
X = 60        # altura de las minúsculas (b, c, a, s)
ASC = 80      # altura de los ascendentes (f, b, l). X/ASC = 0.75, igual que Big Shoulders
TV = 14.5     # grosor de los trazos verticales
TH = 12       # grosor de los trazos horizontales
ANCHO = 41    # ancho de b, c, a
R = 12        # radio del eje en las esquinas de b, c, a
PUNTA = 2.4   # redondeo de las puntas de los trazos
ESPACIO = 5.5 # aire entre letras

ASFALTO, NARANJA, BLANCO = "#1F2225", "#FF5A1F", "#F6F6F3"

# Letra hebrea yod (10 x 11 aprox.). NO deformar, girar, reflejar ni alargar.
YOD = ("M.7 0C1.5 1.9 3.2 2.1 4.7 2.75C6.5 3.5 7.2 4.7 7.2 6.4C7.2 8.3 6.2 9.8 5 11"
       "C5.2 9.2 4.9 8.3 3.6 7.6C2.4 7 1.3 6.7 .55 5.6C-.3 4.3 .1 1.9 .7 0Z")
YOD_ANCHO, YOD_ALTO = 7.2, 11
YOD_ESCALA = 5.2


def n(v):
    return f"{v:.2f}".rstrip("0").rstrip(".").replace("-0", "0") if abs(v) < .005 else f"{v:.2f}".rstrip("0").rstrip(".")


def _signo(v):
    return (v > 0) - (v < 0)


def _lado(p, lado, radio):
    """Puntos y curvas de un borde del trazo, desplazado medio grosor del esqueleto."""
    dirs = [(_signo(b[0] - a[0]), _signo(b[1] - a[1])) for a, b in zip(p, p[1:])]
    desp = [(-dy * lado * TV / 2, dx * lado * TH / 2) for dx, dy in dirs]
    pasos = [("L", (p[0][0] + desp[0][0], p[0][1] + desp[0][1]))]
    for i in range(1, len(p) - 1):
        d0, d1 = dirs[i - 1], dirs[i]
        esquina = (p[i][0] + desp[i - 1][0] + desp[i][0], p[i][1] + desp[i - 1][1] + desp[i][1])
        giro = d0[0] * d1[1] - d0[1] * d1[0]
        rx = max(0.6, radio - giro * lado * TV / 2)
        ry = max(0.6, radio - giro * lado * TH / 2)
        a = (esquina[0] - d0[0] * rx, esquina[1] - d0[1] * ry)
        b = (esquina[0] + d1[0] * rx, esquina[1] + d1[1] * ry)
        pasos += [("L", a), ("A", b, rx, ry, 1 if giro > 0 else 0)]
    pasos.append(("L", (p[-1][0] + desp[-1][0], p[-1][1] + desp[-1][1])))
    return pasos, dirs


def trazo(p, radio=R):
    """Convierte un esqueleto abierto en un contorno relleno con puntas redondeadas."""
    izq, dirs = _lado(p, 1, radio)
    der, _ = _lado(p[::-1], 1, radio)
    k = PUNTA

    def mover(pt, d, s):
        return pt[0] + d[0] * k * s, pt[1] + d[1] * k * s

    d0, d1 = dirs[0], dirs[-1]
    out = []

    def borde(pasos, dentro, fuera):
        ini, fin = pasos[0][1], pasos[-1][1]
        out.append(f"{'M' if not out else 'L'}{n(mover(ini, dentro, 1)[0])} {n(mover(ini, dentro, 1)[1])}")
        for s in pasos[1:-1]:
            if s[0] == "L":
                out.append(f"L{n(s[1][0])} {n(s[1][1])}")
            else:
                out.append(f"A{n(s[2])} {n(s[3])} 0 0 {s[4]} {n(s[1][0])} {n(s[1][1])}")
        q = mover(fin, fuera, -1)
        out.append(f"L{n(q[0])} {n(q[1])}")
        return fin

    def tapa(esq, otra):
        largo = abs(otra[0] - esq[0]) + abs(otra[1] - esq[1])
        u = ((otra[0] - esq[0]) / largo, (otra[1] - esq[1]) / largo)
        a = (esq[0] + u[0] * k, esq[1] + u[1] * k)
        b = (otra[0] - u[0] * k, otra[1] - u[1] * k)
        out.append(f"Q{n(esq[0])} {n(esq[1])} {n(a[0])} {n(a[1])}L{n(b[0])} {n(b[1])}Q{n(otra[0])} {n(otra[1])} ")

    fin = borde(izq, d0, d1)
    ini2 = der[0][1]
    tapa(fin, ini2)
    q = mover(ini2, d1, -1)
    out.append(f"{n(q[0])} {n(q[1])}")
    fin2 = borde(der, (-d1[0], -d1[1]), (-d0[0], -d0[1]))
    tapa(fin2, izq[0][1])
    q = mover(izq[0][1], d0, 1)
    out.append(f"{n(q[0])} {n(q[1])}Z")
    return "".join(out)


def letras():
    """Esqueletos. Las coordenadas pasan por el CENTRO del trazo. Devuelve {letra: (trazos, ancho)}."""
    i, d = TV / 2, ANCHO - TV / 2            # eje izquierdo y derecho
    arr, aba = -X + TH / 2, -TH / 2          # eje superior e inferior
    ws = 37                                  # la s es un poco más angosta
    sd = ws - TV / 2
    med, rs = (arr + aba) / 2, (aba - arr) / 4
    fw = 30                                  # ancho de la f
    fx = 6 + TV / 2
    # medio cuenco: sale del asta, rodea y vuelve al asta
    cuenco_der = [(i, arr), (d, arr), (d, aba), (i, aba)]
    cuenco_izq = [(d, arr), (i, arr), (i, aba), (d, aba)]
    return {
        "f": ([trazo([(fx, 0), (fx, -ASC + TH / 2), (fw, -ASC + TH / 2)]),
               trazo([(0, arr), (fw - 1, arr)])], fw),
        "b": ([trazo([(i, 0), (i, -ASC)]), trazo(cuenco_der)], ANCHO),
        "c": ([trazo([(d, -X * .62), (d, arr), (i, arr), (i, aba), (d, aba), (d, -X * .38)])], ANCHO),
        "-": ([trazo([(0, med), (20, med)])], 20),
        "l": ([trazo([(i, 0), (i, -ASC)])], TV),
        "a": ([trazo([(d, 0), (d, -X)]), trazo(cuenco_izq)], ANCHO),
        "s": ([trazo([(sd, arr + rs + 2.5), (sd, arr), (i, arr), (i, med), (sd, med), (sd, aba),
                      (i, aba), (i, aba - rs - 2.5)], 10.5)], ws),
    }


def palabra(texto="fbc-labs"):
    G, x, partes = letras(), 0, []
    for ch in texto:
        trazos, ancho = G[ch]
        partes.append(f'<path transform="translate({n(x)} 0)" d="{" ".join(trazos)}"/>')
        x += ancho + ESPACIO
    return "".join(partes), x - ESPACIO


def logo(tinta, acento):
    p, w = palabra()
    yw, hueco = YOD_ANCHO * YOD_ESCALA, 11
    total = yw + hueco + w
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {-ASC} {n(total)} {ASC}" role="img" aria-label="fbc-labs">'
            f'<path fill="{acento}" transform="translate(0 {-ASC}) scale({YOD_ESCALA})" d="{YOD}"/>'
            f'<g fill="{tinta}" transform="translate({n(yw + hueco)} 0)">{p}</g></svg>\n')


def favicon():
    e = 4
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="{ASFALTO}"/>'
            f'<path fill="{NARANJA}" transform="translate({n(32 - YOD_ANCHO * e / 2)} {n(32 - YOD_ALTO * e / 2)}) scale({e})" d="{YOD}"/></svg>\n')


def main():
    img = RAIZ / "assets" / "img"
    img.mkdir(parents=True, exist_ok=True)
    for ruta, svg in {
        img / "fbc-labs.svg": logo(ASFALTO, NARANJA),
        img / "fbc-labs-sobre-oscuro.svg": logo(BLANCO, NARANJA),
        img / "fbc-labs-negro.svg": logo("#000000", "#000000"),
        RAIZ / "assets" / "favicon.svg": favicon(),
    }.items():
        ruta.write_text(svg, encoding="utf-8", newline="\n")
        print("ok:", ruta.relative_to(RAIZ).as_posix())


if __name__ == "__main__":
    main()
