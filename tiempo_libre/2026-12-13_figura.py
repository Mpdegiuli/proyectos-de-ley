#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Figura del cuaderno del 13/12/2026, "En nuestra cuenta era domingo".
Escribe 2026-12-13_dos_cuentas.svg (y, si cairosvg está instalado, el PNG).

Siete lugares donde un día estuvo en una cuenta y no en la otra. En los dos
primeros (la Victoria en Cabo Verde, 1522; el Golden Hind en Plymouth, 1580)
se dibujan las dos cuentas una debajo de la otra, alineadas por el día real:
la misma columna tiene dos nombres. En los otros cinco se dibuja la cuenta de
la gente que vivió el salto: el día que no existió va punteado y vacío; el que
se vivió dos veces va dos veces.

Las fechas: Pigafetta (ed. Hakluyt Society 1874), The World Encompassed (1628,
reimpr. 1745), el diario de Le Maire citado por R. van Gent, el bando de
Clavería (1844) y tzdata para Sitka 1867 y Apia 1892 y 2011 (la versión popular
de Sitka, "viernes y después viernes", es la que se dibuja; tzdata pone el salto
a las 15:30 del día de la ceremonia).
"""
import os

ANCHO, ALTO = 960, 900
CAJA, SEP = 56, 8
X0 = 250
TINTA = "#1f1f1f"
GRIS = "#8a8a8a"
DOMINGO = "#e6edf7"
REPETIDO = "#f6e7b4"

casos = [
    # (título, [filas]); cada fila = (etiqueta, [cajas]); caja = (dia, num, tipo)
    # tipo: "n" normal, "h" hueco (día que no existió en esa cuenta), "r" repetido
    ("Santiago de Cabo Verde, julio de 1522 (la Victoria, tras 33 meses hacia el oeste)", [
        ("en tierra", [("lu", "7"), ("ma", "8"), ("mi", "9"), ("ju", "10"), ("vi", "11")]),
        ("a bordo", [("do", "6"), ("lu", "7"), ("ma", "8"), ("mi", "9"), ("ju", "10")]),
    ]),
    ("Plymouth, septiembre de 1580 (el Golden Hind, tras 1.018 días hacia el oeste)", [
        ("en tierra", [("ma", "20"), ("mi", "21"), ("ju", "22"), ("vi", "23"), ("sá", "24"), ("do", "25"), ("lu", "26")]),
        ("a bordo", [("lu", "19"), ("ma", "20"), ("mi", "21"), ("ju", "22"), ("vi", "23"), ("sá", "24"), ("do", "25")]),
    ]),
    ("Java, octubre de 1616 (Le Maire adopta la cuenta de los holandeses, que vinieron por el este)", [
        ("una semana de seis días", [("sá", ""), ("do", ""), ("lu", ""), ("ma", "", "h"), ("mi", ""), ("ju", ""), ("vi", "")]),
    ]),
    ("Manila, fin de 1844 (el bando de Clavería: la colonia pasa de la cuenta de América a la de Asia)", [
        ("lo que se vivió", [("sá", "28"), ("do", "29"), ("lu", "30"), ("ma", "31", "h"), ("mi", "1"), ("ju", "2")]),
    ]),
    ("Sitka, octubre de 1867 (Alaska pasa de Rusia a Estados Unidos: calendario y lado del mundo a la vez)", [
        ("lo que se vivió", [("mi", "4"), ("ju", "5"), ("vi", "6", "r"), ("vi", "18", "r"), ("sá", "19"), ("do", "20")]),
    ]),
    ("Apia, julio de 1892 (Samoa pasa al lado americano y celebra dos veces el 4 de julio)", [
        ("lo que se vivió", [("sá", "2"), ("do", "3"), ("lu", "4", "r"), ("lu", "4", "r"), ("ma", "5"), ("mi", "6")]),
    ]),
    ("Apia, fin de 2011 (Samoa y Tokelau vuelven al lado de Asia y Australia)", [
        ("lo que se vivió", [("mi", "28"), ("ju", "29"), ("vi", "30", "h"), ("sá", "31"), ("do", "1"), ("lu", "2")]),
    ]),
]


def caja(x, y, dia, num, tipo="n"):
    s = []
    if tipo == "h":
        s.append(f'<rect x="{x}" y="{y}" width="{CAJA}" height="{CAJA}" fill="none" stroke="{GRIS}" '
                 f'stroke-width="1.2" stroke-dasharray="4 3"/>')
        s.append(f'<text x="{x + CAJA / 2}" y="{y + 24}" font-size="14" fill="{GRIS}" text-anchor="middle" '
                 f'text-decoration="line-through">{dia}</text>')
        if num:
            s.append(f'<text x="{x + CAJA / 2}" y="{y + 44}" font-size="15" fill="{GRIS}" text-anchor="middle" '
                     f'text-decoration="line-through">{num}</text>')
        return "\n".join(s)
    relleno = REPETIDO if tipo == "r" else (DOMINGO if dia == "do" else "#ffffff")
    s.append(f'<rect x="{x}" y="{y}" width="{CAJA}" height="{CAJA}" fill="{relleno}" stroke="{TINTA}" stroke-width="1.2"/>')
    s.append(f'<text x="{x + CAJA / 2}" y="{y + 24}" font-size="14" fill="{TINTA}" text-anchor="middle">{dia}</text>')
    if num:
        s.append(f'<text x="{x + CAJA / 2}" y="{y + 44}" font-size="17" fill="{TINTA}" text-anchor="middle" '
                 f'font-weight="bold">{num}</text>')
    return "\n".join(s)


partes = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{ANCHO}" height="{ALTO}" viewBox="0 0 {ANCHO} {ALTO}" '
          f'font-family="Helvetica, Arial, sans-serif">',
          f'<rect width="{ANCHO}" height="{ALTO}" fill="#ffffff"/>',
          f'<text x="24" y="38" font-size="22" fill="{TINTA}">Siete lugares donde un día estuvo en una cuenta y no en la otra</text>',
          f'<text x="24" y="60" font-size="13" fill="{GRIS}">En los dos primeros, la misma columna es el mismo día real con dos nombres.</text>',
          f'<text x="24" y="78" font-size="13" fill="{GRIS}">Punteado: el día que no existió en esa cuenta. Amarillo: el que se vivió dos veces. Azul: domingos.</text>']

y = 108
for titulo, filas in casos:
    partes.append(f'<text x="24" y="{y}" font-size="14" fill="{TINTA}">{titulo}</text>')
    y += 10
    for etiqueta, cajas in filas:
        partes.append(f'<text x="{X0 - 12}" y="{y + CAJA / 2 + 5}" font-size="13" fill="{GRIS}" text-anchor="end">{etiqueta}</text>')
        x = X0
        for c in cajas:
            dia, num = c[0], c[1]
            tipo = c[2] if len(c) > 2 else "n"
            partes.append(caja(x, y, dia, num, tipo))
            x += CAJA + SEP
        y += CAJA + 6
    y += 22

partes.append(f'<text x="24" y="{ALTO - 18}" font-size="12" fill="{GRIS}">'
              f'Cuaderno de tiempo libre, 13/12/2026. Fechas: Pigafetta (1522), The World Encompassed (1580), Le Maire (1616), '
              f'bando de Clavería (1844), tzdata (1867, 1892, 2011).</text>')
partes.append('</svg>')

svg = "\n".join(partes)
aqui = os.path.dirname(os.path.abspath(__file__))
ruta = os.path.join(aqui, "2026-12-13_dos_cuentas.svg")
with open(ruta, "w", encoding="utf-8") as f:
    f.write(svg)
print("escrito", ruta)
try:
    import cairosvg
    cairosvg.svg2png(bytestring=svg.encode("utf-8"), write_to=ruta[:-4] + ".png", output_width=ANCHO * 2)
    print("escrito", ruta[:-4] + ".png")
except ImportError:
    print("(sin cairosvg: no se hizo el PNG)")
