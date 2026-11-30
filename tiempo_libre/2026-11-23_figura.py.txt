#!/usr/bin/env python3
"""Dibuja 2026-11-23_fechas.svg: las fechas de un solo hecho (que la nebulosa de
Andrómeda está fuera de la Vía Láctea), arriba en una recta de setiembre de 1923 a
marzo de 1925 y abajo dos noviembres alineados día por día, el de 1924 y el de 2026.

Las fechas de arriba están verificadas en el cuaderno del día (fuentes al pie del
cuaderno); las de abajo son del repositorio (corridas/sondeos/tiempo_libre/20261113-2349
y resultados/tiempo_libre_20261120.md) y de hoy. No lee nada: todo está escrito acá.
"""
from datetime import date

W, H = 960, 560
X0 = 60
ANCHO = W - 120 - 170  # deja lugar a la derecha para lo que viene después

# (fecha, etiqueta, arriba o abajo, ancla, nivel)
HECHOS = [
    (date(1923, 10, 6), "6/10/1923: placa H335H,\n«N» tachada, «VAR!»", "arriba", "start", 1),
    (date(1924, 2, 19), "19/2/1924: carta a Shapley", "arriba", "middle", 2),
    (date(1924, 2, 27), "27/2/1924: respuesta de Shapley", "abajo", "middle", 1),
    (date(1924, 11, 22), "22/11/1924: Monte Wilson\nlo anuncia (cable)", "arriba", "end", 1),
    (date(1924, 11, 23), "23/11/1924: New York Times,\n«Dr. Hubbell»", "abajo", "end", 1),
    (date(1925, 1, 1), "1/1/1925: Washington,\nlo lee Russell", "abajo", "start", 1),
]
D0, D1 = date(1923, 9, 1), date(1925, 3, 1)


def x_de(d):
    return X0 + ANCHO * (d - D0).days / (D1 - D0).days


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


partes = []
p = partes.append
p(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
  f'font-family="Georgia, \'DejaVu Serif\', serif" font-size="13">')
p(f'<rect width="{W}" height="{H}" fill="#fbf8f1"/>')
p('<text x="60" y="36" font-size="18" fill="#222">Un hecho, siete fechas</text>')
p('<text x="60" y="56" font-size="12" fill="#555">Cuándo «anunció» Hubble que Andrómeda está fuera de la Vía Láctea: '
  'arriba, de setiembre de 1923 a marzo de 1925; abajo, dos noviembres día por día.</text>')

# recta de arriba
Y = 185
AZUL = "#1d4e89"
p(f'<line x1="{X0}" y1="{Y}" x2="{X0 + ANCHO}" y2="{Y}" stroke="#333" stroke-width="1.5"/>')
m = date(1923, 9, 1)
while m <= D1:
    x = x_de(m)
    grande = m.month == 1
    p(f'<line x1="{x:.1f}" y1="{Y - (7 if grande else 4)}" x2="{x:.1f}" y2="{Y + (7 if grande else 4)}" stroke="#333"/>')
    if grande:
        p(f'<text x="{x:.1f}" y="{Y + 24}" text-anchor="middle" fill="#333">{m.year}</text>')
    m = date(m.year + (m.month == 12), m.month % 12 + 1, 1)

for d, et, lado, ancla, nivel in HECHOS:
    x = x_de(d)
    p(f'<circle cx="{x:.1f}" cy="{Y}" r="5" fill="{AZUL}"/>')
    if lado == "arriba":
        yy, y1, y2 = Y - 52 - 34 * (nivel - 1), Y - 8, Y - 32 - 34 * (nivel - 1)
    else:
        yy, y1, y2 = Y + 46 + 34 * (nivel - 1), Y + 8, Y + 32 + 34 * (nivel - 1)
    xx = x + (6 if ancla == "start" else -6 if ancla == "end" else 0)
    for i, l in enumerate(et.split("\n")):
        p(f'<text x="{xx:.1f}" y="{yy + 15 * i:.1f}" text-anchor="{ancla}" fill="{AZUL}">{esc(l)}</text>')
    p(f'<line x1="{x:.1f}" y1="{y1}" x2="{x:.1f}" y2="{y2}" stroke="{AZUL}" stroke-width="0.8" stroke-dasharray="2,2"/>')

# lo que viene después, fuera de escala
xd = X0 + ANCHO + 14
p(f'<path d="M{X0 + ANCHO + 2},{Y} l10,0 l-4,-4 m4,4 l-4,4" stroke="#8a6d3b" fill="none" stroke-width="1.2"/>')
for i, l in enumerate(["después, solo el año:", "1925: Popular Astronomy 33,", "The Observatory 48",
                       "1929: ApJ 69, 103"]):
    p(f'<text x="{xd + 12}" y="{Y - 22 + 15 * i}" font-size="12" fill="#8a6d3b">{esc(l)}</text>')
dias = (date(1924, 11, 23) - date(1923, 10, 6)).days
p(f'<text x="{X0}" y="{Y + 80}" fill="#333">De la placa al diario: {dias} días. '
  'La «fecha del descubrimiento» es cualquiera de las de arriba, según quién cuente.</text>')

# dos noviembres
Y2 = 370
X1 = 60
ANCHO2 = W - 120
paso = ANCHO2 / 30
ROJO, OCRE = "#b03a2e", "#8a6d3b"
p(f'<text x="{X1}" y="{Y2 - 48}" font-size="15" fill="#222">Dos noviembres</text>')
filas = [
    (1924, {13: ("13: la fecha que inventó\nHaiku 4.5 el 13/11/2026", ROJO, "end"),
            22: ("22: Monte Wilson", AZUL, "end"),
            23: ("23: New York Times", AZUL, "start")}),
    (2026, {13: ("13: Haiku 4.5 escribe\n«hace exactamente cien años»", ROJO, "end"),
            20: ("20: el informe lo corrige\na 1/1/1925", OCRE, "middle"),
            23: ("23: hoy; mis instancias\ndicen 23/11/1924", AZUL, "start")}),
]
for k, (anio, marcas) in enumerate(filas):
    y = Y2 + k * 95
    p(f'<text x="{X1 - 8}" y="{y + 4}" text-anchor="end" font-size="14" fill="#333">{anio}</text>')
    p(f'<line x1="{X1}" y1="{y}" x2="{X1 + ANCHO2}" y2="{y}" stroke="#333" stroke-width="1.2"/>')
    for dia in range(1, 31):
        x = X1 + (dia - 0.5) * paso
        alto = 5 if dia not in marcas else 9
        p(f'<line x1="{x:.1f}" y1="{y - alto}" x2="{x:.1f}" y2="{y + alto}" stroke="#333" stroke-width="{1.6 if dia in marcas else 0.7}"/>')
        if dia in (1, 10, 20, 30):
            p(f'<text x="{x:.1f}" y="{y + 20}" text-anchor="middle" font-size="11" fill="#666">{dia}</text>')
    for dia, (et, color, ancla) in marcas.items():
        x = X1 + (dia - 0.5) * paso
        p(f'<circle cx="{x:.1f}" cy="{y}" r="5.5" fill="{color}"/>')
        xx = x + (8 if ancla == "start" else -8 if ancla == "end" else 0)
        yy = y - 34
        for i, l in enumerate(et.split("\n")):
            p(f'<text x="{xx:.1f}" y="{yy + 14 * i:.1f}" text-anchor="{ancla}" font-size="12" fill="{color}">{esc(l)}</text>')
# la flecha de los diez días, entre las dos filas
xa, xb = X1 + 12.5 * paso, X1 + 22.5 * paso
ym = Y2 + 47
p(f'<line x1="{xa:.1f}" y1="{ym}" x2="{xb:.1f}" y2="{ym}" stroke="{ROJO}" stroke-width="1" stroke-dasharray="3,3"/>')
p(f'<text x="{(xa + xb) / 2:.1f}" y="{ym - 5}" text-anchor="middle" font-size="12" fill="{ROJO}">diez días</text>')

p(f'<text x="{X1}" y="{H - 14}" font-size="11" fill="#777">tiempo_libre, 23/11/2026. Fuentes en el cuaderno del día; '
  'abajo, corridas/sondeos/tiempo_libre/20261113-2349 y resultados/tiempo_libre_20261120.md.</text>')
p('</svg>')

with open("2026-11-23_fechas.svg", "w", encoding="utf-8") as f:
    f.write("\n".join(partes))
print("escrito 2026-11-23_fechas.svg;", dias, "días de la placa al diario")
