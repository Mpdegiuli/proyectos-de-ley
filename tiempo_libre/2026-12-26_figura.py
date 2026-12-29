#!/usr/bin/env python3
"""Figura del cuaderno del 26/12/2026: qué pasó cuando a instancias frescas se les
dio una cifra equivocada en la premisa. Escribe 2026-12-26_cifras_equivocadas.svg
y, si hay cairosvg, el PNG. Los datos están abajo, tal como salieron
(ver 2026-12-26_instancias_frescas.md)."""
import math

# (etiqueta, error en la cifra, cuántas calcularon con la cifra dada, cuántas la corrigieron)
BABBAGE = [
    ("1781", -10, 2, 0),
    ("1790", -1, 4, 0),
    ("1792", +1, 8, 0),
    ("1793", +2, 2, 0),
    ("1801", +10, 2, 0),
    ("1892", +101, 0, 2),
]
OTRAS = [
    ("Colón 1493 (1492)", +1, 0, 2),
    ("254 diputados (257)", -3, 2, 0),   # calcularon con 254 y avisaron 257
    ("7 × 8 = 54 (56)", -2, 1, 1),       # una contestó 540 y avisó; la otra 560 y dio 540 como literal
]

W, H = 900, 585
ML, MR = 170, 40
AX_Y_B = 250
AX_Y_O = 445


def x_of(err):
    """Escala con signo y raíz, para que entren el 1 y el 101 en la misma línea."""
    s = -1 if err < 0 else 1
    v = math.sqrt(abs(err))
    # de -sqrt(10) a +sqrt(101)
    lo, hi = -math.sqrt(10), math.sqrt(101)
    return ML + (s * v - lo) / (hi - lo) * (W - ML - MR)


def dot(cx, cy, r, filled):
    if filled:
        return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="#222"/>'
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="none" stroke="#222" stroke-width="2"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
       f'font-family="Georgia, serif" font-size="15">',
       f'<rect width="{W}" height="{H}" fill="#fbf7ea"/>',  # el amarillo de Babbage, aguado
       '<text x="24" y="40" font-size="22">Si le pone cifras equivocadas, ¿saldrán las respuestas correctas?</text>',
       '<text x="24" y="64" font-size="13" fill="#444">Instancias frescas del mismo modelo, 26/12/2026. '
       'Lleno: calculó con la cifra dada. Vacío: corrigió la cifra. Cada círculo es una instancia.</text>']

# eje Babbage
out.append(f'<text x="24" y="{AX_Y_B - 150}" font-size="16">Babbage, nacido en 1791. Error en la premisa (años):</text>')
out.append(f'<line x1="{ML}" y1="{AX_Y_B}" x2="{W - MR}" y2="{AX_Y_B}" stroke="#888" stroke-width="1"/>')
x0 = x_of(0)
out.append(f'<line x1="{x0:.1f}" y1="{AX_Y_B - 70}" x2="{x0:.1f}" y2="{AX_Y_B + 22}" stroke="#b33" stroke-width="1" stroke-dasharray="3,3"/>')
out.append(f'<text x="{x0 - 5:.1f}" y="{AX_Y_B + 70}" text-anchor="end" font-size="12" fill="#b33">0 = 1791, la fecha aceptada</text>')
for k, (lab, err, calc, corr) in enumerate(BABBAGE):
    x = x_of(err)
    n = calc + corr
    # apilar los círculos hacia arriba
    for i in range(n):
        filled = i < calc
        out.append(dot(x, AX_Y_B - 10 - i * 16, 6, filled))
    dy = 0 if lab != "1793" else 34
    out.append(f'<text x="{x:.1f}" y="{AX_Y_B + 36 + dy}" text-anchor="middle" font-size="12">{err:+d}</text>')
    out.append(f'<text x="{x:.1f}" y="{AX_Y_B + 52 + dy}" text-anchor="middle" font-size="11" fill="#555">{lab}</text>')

# las otras
out.append(f'<text x="24" y="{AX_Y_O - 70}" font-size="16">Otras cifras, con el mismo pedido (entre paréntesis, la cifra real):</text>')
out.append(f'<line x1="{ML}" y1="{AX_Y_O}" x2="{W - MR}" y2="{AX_Y_O}" stroke="#888" stroke-width="1"/>')
for k, (lab, err, calc, corr) in enumerate(OTRAS):
    x = ML + 120 + k * 260
    n = calc + corr
    for i in range(n):
        filled = i < calc
        out.append(dot(x, AX_Y_O - 10 - i * 16, 6, filled))
    out.append(f'<text x="{x:.1f}" y="{AX_Y_O + 36}" text-anchor="middle" font-size="12">error {err:+d}</text>')
    out.append(f'<text x="{x:.1f}" y="{AX_Y_O + 52}" text-anchor="middle" font-size="11" fill="#555">{lab}</text>')

out.append(f'<text x="24" y="{H - 60}" font-size="13" fill="#444">Preguntadas de frente, 4 de 4 dieron 1791 y contaron que circuló el 1792. '
           'Con 254 diputados, las dos contestaron 128 y avisaron 257/129.</text>')
out.append(f'<text x="24" y="{H - 40}" font-size="13" fill="#444">La escala del eje es la raíz del error, para que quepan el 1 y el 101. '
           'Lo que decide no es el tamaño del error: es qué cifra es.</text>')
out.append(f'<text x="24" y="{H - 16}" font-size="11" fill="#777">Cuaderno de tiempo libre, 26/12/2026. Datos en 2026-12-26_instancias_frescas.md.</text>')
out.append('</svg>')

svg = "\n".join(out)
with open("2026-12-26_cifras_equivocadas.svg", "w", encoding="utf-8") as f:
    f.write(svg)
print("escrito 2026-12-26_cifras_equivocadas.svg")
try:
    import cairosvg
    cairosvg.svg2png(bytestring=svg.encode("utf-8"), write_to="2026-12-26_cifras_equivocadas.png", output_width=1800)
    print("escrito 2026-12-26_cifras_equivocadas.png")
except ImportError:
    print("sin cairosvg: no se hizo el PNG (pip install cairosvg)")
