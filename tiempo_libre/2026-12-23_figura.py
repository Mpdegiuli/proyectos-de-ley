#!/usr/bin/env python3
"""
figura.py — dibuja 2026-12-23_ero_cras.svg: los dos órdenes atestiguados de las
antífonas de la O (Roma y Metz según Amalario), la lectura al revés de las
iniciales, y los 2.520 órdenes posibles de las siete letras como una grilla de
84 × 30 cuadraditos, con los que se dejan leer en latín marcados.

Lee 2026-12-23_cras.json (lo escribe cras.py). Uso: python3 figura.py
Si está instalado cairosvg, escribe también el PNG.
"""
import itertools
import json
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
datos = json.load(open(os.path.join(AQUI, "2026-12-23_cras.json"), encoding="utf-8"))
legibles = datos["legibles_hasta2"]          # orden -> [palabras]
comunes = datos["comunes_hasta2"]

ROMA = [("17", "Sapientia"), ("18", "Adonai"), ("19", "Radix Jesse"), ("20", "Clavis David"),
        ("21", "Oriens"), ("22", "Rex gentium"), ("23", "Emmanuel")]
METZ = ["Sapientia", "Clavis David", "Emmanuel", "Radix Jesse", "Oriens", "Adonai", "Rex gentium", "Virgo virginum"]

W, H = 1100, 870
TINTA = "#1d1d1b"
GRIS = "#8a8a86"
CLARO = "#e9e6df"
ROJO = "#b5321f"
AZUL = "#2a5d8f"
FUENTE = "Georgia, 'Times New Roman', serif"

s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FUENTE}">')
s.append(f'<rect width="{W}" height="{H}" fill="#fbfaf6"/>')
s.append(f'<text x="40" y="52" font-size="30" fill="{TINTA}">Ero cras</text>')
s.append(f'<text x="40" y="78" font-size="14" fill="{GRIS}">Las iniciales de las antífonas de la O, leídas de la última a la primera. Cuaderno de tiempo libre, 23/12/2026.</text>')


def columna(x, y, titulo, filas, inicial_color, con_fecha=True):
    s.append(f'<text x="{x}" y="{y}" font-size="15" fill="{GRIS}">{titulo}</text>')
    yy = y + 32
    for fila in filas:
        fecha, nombre = fila if con_fecha else ("", fila)
        ini, resto = nombre[0], nombre[1:]
        if con_fecha:
            s.append(f'<text x="{x}" y="{yy}" font-size="15" fill="{GRIS}">{fecha}</text>')
        s.append(f'<text x="{x + 36}" y="{yy}" font-size="19" fill="{TINTA}">O <tspan fill="{inicial_color}" font-weight="bold">{ini}</tspan>{resto}</text>')
        yy += 30
    return yy


# Roma
y_fin = columna(40, 120, "Roma, breviario (y el calendario de hoy)", ROMA, ROJO)
# flecha hacia arriba junto a las iniciales
x_fl = 40 + 36 + 22
s.append(f'<path d="M{x_fl + 110},{y_fin - 20} L{x_fl + 110},{150}" stroke="{ROJO}" stroke-width="1.2" fill="none" marker-end="url(#punta)"/>')
s.append('<defs><marker id="punta" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="' + ROJO + '"/></marker></defs>')
s.append(f'<text x="{x_fl + 120}" y="{(y_fin + 150) // 2}" font-size="13" fill="{ROJO}">de abajo hacia arriba</text>')
s.append(f'<text x="40" y="{y_fin + 12}" font-size="22" fill="{TINTA}" letter-spacing="4"><tspan fill="{ROJO}" font-weight="bold">ERO CRAS</tspan></text>')
s.append(f'<text x="40" y="{y_fin + 34}" font-size="14" fill="{GRIS}">«mañana estaré»: la respuesta, escondida en las súplicas</text>')

# Metz
x2 = 620
y_fin2 = columna(x2, 120, "Metz, según Amalario (hacia 830), sin fechas", METZ, AZUL, con_fecha=False)
s.append(f'<text x="{x2}" y="{y_fin2 + 12}" font-size="22" fill="{TINTA}" letter-spacing="4"><tspan fill="{AZUL}" font-weight="bold">VRAORECS</tspan></text>')
s.append(f'<text x="{x2}" y="{y_fin2 + 34}" font-size="14" fill="{GRIS}">nada, en ningún sentido. Amalario comparó los dos órdenes</text>')
s.append(f'<text x="{x2}" y="{y_fin2 + 52}" font-size="14" fill="{GRIS}">y no supo decir cuál era el viejo.</text>')

# Grilla de los 2520 órdenes
letras = "sarcore"
ordenes = sorted(set("".join(p) for p in itertools.permutations(letras)))
assert len(ordenes) == 2520
gx, gy = 40, 510
lado, paso = 8, 10
cols = 84
s.append(f'<text x="{gx}" y="{gy - 14}" font-size="15" fill="{GRIS}">Los 2.520 órdenes posibles de las letras S A R C O R E. '
         f'Gris: no dice nada. Azul: se lee como dos palabras latinas ({len(legibles)}). Rojo: ERO CRAS.</text>')
for i, o in enumerate(ordenes):
    c, r = i % cols, i // cols
    x, y = gx + c * paso, gy + r * paso
    if o == "erocras":
        fill = ROJO
    elif o in comunes:
        fill = AZUL
    elif o in legibles:
        fill = "#9ab7d3"
    else:
        fill = CLARO
    s.append(f'<rect x="{x}" y="{y}" width="{lado}" height="{lado}" fill="{fill}"/>')
y_grilla_fin = gy + 30 * paso
s.append(f'<text x="{gx}" y="{y_grilla_fin + 22}" font-size="13" fill="{GRIS}">Azul oscuro: las dos palabras aparecen al menos 50 veces en The Latin Library ({len(comunes)}); azul claro: al menos 5 ({len(legibles) - len(comunes)}). '
         f'Palabra = forma del Wikcionario latino presente en ese corpus.</text>')
s.append(f'<text x="{gx}" y="{y_grilla_fin + 40}" font-size="13" fill="{GRIS}">Siete iniciales al azar, con la frecuencia de las iniciales latinas, se leen en dos palabras (al derecho o al revés) '
         f'en el {100*datos["azar"]["por tipo, 7 letras"]["hasta2_alguno"]:.1f} % de los casos; ocho letras, en el {100*datos["azar"]["por tipo, 8 letras"]["hasta2_alguno"]:.2f} %.</text>')
s.append('</svg>')

svg = "\n".join(s)
salida = os.path.join(AQUI, "2026-12-23_ero_cras.svg")
open(salida, "w", encoding="utf-8").write(svg)
print("escrito", salida)
try:
    import cairosvg
    cairosvg.svg2png(bytestring=svg.encode("utf-8"), write_to=salida.replace(".svg", ".png"), output_width=W * 2)
    print("escrito", salida.replace(".svg", ".png"))
except ImportError:
    print("sin cairosvg: el PNG no se escribió (pip install cairosvg)")
