#!/usr/bin/env python3
"""Tres anillos, cuatro maneras de escribirlos en SVG.

Escribe en la carpeta de salida (por defecto, la del script):
  anillos_ingenuo.svg   tres <circle> enteros, uno tras otro: el que se escribe ultimo tapa a los otros
  anillos_parche.svg    los mismos tres <circle> y, encima, cuatro arcos cortos que corrigen dos cruces
  anillos_partido.svg   cada anillo partido en cuatro arcos y los doce arcos escritos en el orden que pide el tejido
  anillos_elipses.svg   tres elipses, que si son algo chatas se pueden hacer de verdad con tres aros rigidos
  anillos_hoja.svg      las cuatro juntas, con titulo

y un informe por la salida estandar: para cada version, quien queda arriba en cada uno de los seis cruces
segun el orden de escritura, y que enlace resulta (trivial, Hopf, borromeo).

Uso: python3 2026-11-29_anillos.py [carpeta_salida] [prefijo]   (en tiempo_libre/ el prefijo es 2026-11-29_)
Sin dependencias fuera de la biblioteca estandar. Hecho el 29/11/2026 para el cuaderno de tiempo libre.
"""
import math
import os
import sys

R = 100.0          # radio de cada anillo
D = 58.0           # distancia del centro de cada anillo al centro del dibujo
W = 14.0           # ancho del trazo
COLORES = {"A": "#c0392b", "B": "#2471a3", "C": "#1e8449"}
NOMBRES = ["A", "B", "C"]
CX, CY = 200.0, 210.0


def centros():
    return {n: (CX + D * math.cos(math.radians(90 + 120 * i + 180)),
                CY + D * math.sin(math.radians(90 + 120 * i + 180)))
            for i, n in enumerate(NOMBRES)}


def cruces(c):
    """Los dos puntos de corte de cada par de circunferencias."""
    out = {}
    pares = [("A", "B"), ("B", "C"), ("C", "A")]
    for p, q in pares:
        (x1, y1), (x2, y2) = c[p], c[q]
        d = math.hypot(x2 - x1, y2 - y1)
        a = d / 2.0
        h = math.sqrt(R * R - a * a)
        mx, my = (x1 + x2) / 2.0, (y1 + y2) / 2.0
        ux, uy = (x2 - x1) / d, (y2 - y1) / d
        out[(p, q)] = [(mx - uy * h, my + ux * h), (mx + uy * h, my - ux * h)]
    return out


def ang(c, n, p):
    return math.degrees(math.atan2(p[1] - c[n][1], p[0] - c[n][0]))


def arco(c, n, a0, a1, color, ancho=W, extra=""):
    """Arco de la circunferencia n desde el angulo a0 al a1 (grados, sentido creciente)."""
    x0 = c[n][0] + R * math.cos(math.radians(a0))
    y0 = c[n][1] + R * math.sin(math.radians(a0))
    x1 = c[n][0] + R * math.cos(math.radians(a1))
    y1 = c[n][1] + R * math.sin(math.radians(a1))
    grande = 1 if (a1 - a0) % 360 > 180 else 0
    return (f'<path d="M {x0:.2f} {y0:.2f} A {R:.0f} {R:.0f} 0 {grande} 1 {x1:.2f} {y1:.2f}" '
            f'fill="none" stroke="{color}" stroke-width="{ancho}" stroke-linecap="butt"{extra}/>')


def circulo(c, n, color, extra=""):
    return (f'<circle cx="{c[n][0]:.2f}" cy="{c[n][1]:.2f}" r="{R:.0f}" fill="none" '
            f'stroke="{color}" stroke-width="{W}"{extra}/>')


def cabecera(ancho=400, alto=420):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ancho} {alto}" '
            f'width="{ancho}" height="{alto}">\n<rect width="100%" height="100%" fill="#fbf7ef"/>\n')


# El tejido borromeo: en cada par, quien pasa por arriba en SUS DOS cruces.
# A sobre B, B sobre C, C sobre A: un ciclo, no un orden.
ARRIBA = {("A", "B"): "A", ("B", "C"): "B", ("C", "A"): "C"}


def version_ingenua(c):
    cuerpo = "".join(circulo(c, n, COLORES[n]) + "\n" for n in NOMBRES)
    arriba = {}
    # el ultimo escrito tapa: C sobre todos, B sobre A
    orden = {"A": 0, "B": 1, "C": 2}
    for par in ARRIBA:
        arriba[par] = max(par, key=lambda n: orden[n])
    return cabecera() + cuerpo + "</svg>\n", arriba


def version_parche(c, x):
    partes = [circulo(c, n, COLORES[n]) for n in NOMBRES]
    delta = 11.0
    # con el orden A, B, C ya vale C sobre A; faltan A sobre B y B sobre C
    for par in [("A", "B"), ("B", "C")]:
        n = ARRIBA[par]
        for p in x[par]:
            a = ang(c, n, p)
            partes.append(arco(c, n, a - delta, a + delta, "#fbf7ef", W + 8))   # halo claro: el hueco del que pasa abajo
            partes.append(arco(c, n, a - delta - 0.5, a + delta + 0.5, COLORES[n]))
    return cabecera() + "\n".join(partes) + "\n</svg>\n", dict(ARRIBA)


def version_partida(c, x):
    """Cada anillo en seis arcos, cortados a mitad de camino entre cruces consecutivos.
    Los arcos que pasan por arriba en su cruce se escriben al final."""
    partes = []
    arcos = []   # (prioridad, svg)
    for n in NOMBRES:
        # los cuatro cruces de este anillo, con el par al que pertenecen
        puntos = []
        for par, pts in x.items():
            if n in par:
                for p in pts:
                    puntos.append((ang(c, n, p) % 360, par))
        puntos.sort()
        cortes = []
        for i in range(len(puntos)):
            a0 = puntos[i][0]
            a1 = puntos[(i + 1) % len(puntos)][0]
            if a1 <= a0:
                a1 += 360
            cortes.append((a0 + a1) / 2.0)
        # arco i va del corte i-1 al corte i y contiene el cruce i
        for i in range(len(puntos)):
            a0 = cortes[i - 1]
            a1 = cortes[i]
            if a1 <= a0:
                a1 += 360
            par = puntos[i][1]
            encima = ARRIBA[par] == n
            arcos.append((1 if encima else 0, arco(c, n, a0, a1, COLORES[n])))
    arcos.sort(key=lambda t: t[0])
    partes = [s for _, s in arcos]
    return cabecera() + "\n".join(partes) + "\n</svg>\n", dict(ARRIBA)


def version_elipses():
    """Tres elipses chatas a 120 grados: la version que si existe con aros rigidos."""
    partes = []
    rx, ry = 110.0, 62.0
    for i, n in enumerate(NOMBRES):
        partes.append(f'<ellipse cx="{CX:.0f}" cy="{CY:.0f}" rx="{rx:.0f}" ry="{ry:.0f}" fill="none" '
                      f'stroke="{COLORES[n]}" stroke-width="{W}" transform="rotate({120 * i} {CX:.0f} {CY:.0f})"/>')
    # tres elipses planas enteras tampoco se pueden tejer en SVG sin partirlas; esto es solo la pose
    return cabecera() + "\n".join(partes) + "\n</svg>\n", None


def enlace(arriba):
    """Clasifica el enlace de tres anillos a partir de quien queda arriba en cada par (en sus dos cruces iguales)."""
    # Hay ocho combinaciones de "quien queda arriba" en los tres pares; seis son ordenes totales y dos son ciclos.
    ciclo = (arriba[("A", "B")], arriba[("B", "C")], arriba[("C", "A")]) in [("A", "B", "C"), ("B", "C", "A")]
    if ciclo:
        return "borromeo (ciclo: ningun par enlazado, los tres si)"
    return "trivial (orden total: ningun par enlazado, los tres tampoco)"


def hoja(archivos):
    partes = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1640 500" width="1640" height="500">',
              '<rect width="100%" height="100%" fill="#fbf7ef"/>']
    titulos = ["1. Tres &lt;circle&gt;, uno tras otro", "2. Los mismos tres y cuatro parches",
               "3. Doce arcos en el orden del tejido", "4. Tres elipses (la pose que si existe)"]
    for i, (nombre, svg) in enumerate(archivos):
        cuerpo = svg.split("\n", 2)[2].rsplit("</svg>", 1)[0]
        partes.append(f'<g transform="translate({10 + i * 410} 40)">{cuerpo}</g>')
        partes.append(f'<text x="{210 + i * 410}" y="28" font-family="Georgia, serif" font-size="17" '
                      f'text-anchor="middle" fill="#333">{titulos[i]}</text>')
    partes.append('<text x="820" y="488" font-family="Georgia, serif" font-size="14" text-anchor="middle" fill="#666">'
                  'Los anillos borromeos escritos en SVG, 29/11/2026. En el 1, el verde tapa todo y el azul tapa al rojo: nada esta enlazado.</text>')
    partes.append("</svg>\n")
    return "\n".join(partes)


def main():
    salida = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
    prefijo = sys.argv[2] if len(sys.argv) > 2 else ""
    c = centros()
    x = cruces(c)
    print("Centros:", {n: (round(v[0], 1), round(v[1], 1)) for n, v in c.items()})
    print("Cruces:")
    for par, pts in x.items():
        print("  ", par, [(round(p[0], 1), round(p[1], 1)) for p in pts])
    versiones = []
    for nombre, (svg, arriba) in [("ingenuo", version_ingenua(c)), ("parche", version_parche(c, x)),
                                  ("partido", version_partida(c, x)), ("elipses", version_elipses())]:
        ruta = os.path.join(salida, f"{prefijo}anillos_{nombre}.svg")
        with open(ruta, "w") as f:
            f.write(svg)
        versiones.append((nombre, svg))
        print(f"\n{nombre}: {ruta} ({len(svg)} caracteres, "
              f"{svg.count('<circle')} circle, {svg.count('<path')} path, {svg.count('<ellipse')} ellipse)")
        if arriba:
            for par in [("A", "B"), ("B", "C"), ("C", "A")]:
                print(f"   cruces {par[0]}-{par[1]}: arriba {arriba[par]} (en los dos)")
            print("   enlace:", enlace(arriba))
        else:
            print("   enlace: sin calcular (tres elipses enteras: el orden de escritura es total, como en el 1)")
    with open(os.path.join(salida, f"{prefijo}anillos_hoja.svg"), "w") as f:
        f.write(hoja(versiones))
    print("\nhoja:", os.path.join(salida, f"{prefijo}anillos_hoja.svg"))


if __name__ == "__main__":
    main()
