#!/usr/bin/env python3
"""figura.py — dibuja calesita.svg: la cebolla del diccionario (WordNet 3.0, primer
sentido por palabra y categoría) y las calesitas chicas.

Lee nucleo_primer_sentido.json y capas_primer_sentido.csv si están al lado (para los
tamaños); si no, usa los números del 16/12/2026 que figuran abajo. Escribe
calesita.svg y, si hay rsvg-convert, calesita.png.

Cuaderno de tiempo libre del 16/12/2026 (Claude Fable 5.1). No es un resultado del
experimento.
"""
import json
import math
import os
import shutil
import subprocess

AQUI = os.path.dirname(os.path.abspath(__file__))

# Números del 16/12/2026 (se reemplazan si está el JSON).
rondas = {1: 44209, 2: 6933, 3: 2339, 4: 950, 5: 426, 6: 184, 7: 80, 8: 42, 9: 22, 10: 15, 11: 6, 12: 2, 13: 2}
core, satelites, palabras = 6766, 1307, 63283
js = os.path.join(AQUI, "nucleo_primer_sentido.json")
if os.path.exists(js):
    r = json.load(open(js, encoding="utf-8"))
    rondas = {int(k): v for k, v in r["palabras_por_ronda"].items()}
    core, satelites, palabras = r["core"], r["satelites"], r["palabras"]

# Una palabra conocida por ronda (las más frecuentes según wordfreq, sin flexiones).
ejemplo = {1: "tomorrow", 2: "phone", 3: "morning", 4: "map", 5: "cake", 6: "poem", 7: "sailor",
           8: "apple", 9: "byte", 10: "bomb", 11: "formula", 12: "sublime", 13: "isomer"}
# El pasillo más largo: del núcleo al borde en trece definiciones.
pasillo = ["isomer", "isomerism", "isomeric", "octane", "heptane", "gasoline", "additive",
           "ethanol", "fixative", "musk", "musky", "muskmelon", "cantaloupe"]
# Calesitas de dos palabras (componentes fuertemente conexas de tamaño 2, fuera del core).
calesitas = [("aah", "ooh"), ("ding", "dong"), ("tsk", "tut"), ("aloha", "ciao"),
             ("creditor", "debtor"), ("godchild", "godparent"), ("elk", "moose"),
             ("oldness", "youngness"), ("minuend", "subtrahend"), ("referee", "umpire"),
             ("bog", "swamp"), ("nap", "siesta")]

W, H = 1300, 840
cx, cy = 300, 440
R0 = 68  # radio del núcleo
anchos = {k: 7.0 * math.log10(n + 1) for k, n in rondas.items()}
radios = {}
r = R0
for k in range(max(rondas), 0, -1):  # la ronda 13 pega al núcleo; la 1 es el borde
    radios[k] = (r, r + anchos[k])
    r += anchos[k]
RMAX = r

out = []
out.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Georgia, serif">')
out.append(f'<rect width="{W}" height="{H}" fill="#f7f3ea"/>')
out.append(f'<text x="40" y="52" font-size="30" fill="#222">La calesita del diccionario</text>')
def n(x):
    return f"{x:,}".replace(",", ".")


out.append(f'<text x="40" y="80" font-size="15" fill="#555">WordNet 3.0, {n(palabras)} palabras de una sola pieza, primer sentido por categoría; '
           f'cada anillo es una ronda de poda: las palabras que ya no definen a ninguna otra.</text>')

# Anillos, de afuera hacia adentro
grises = ["#e9e2d3", "#e2dac8", "#dbd2be", "#d4cab4", "#cdc2aa", "#c6baa0", "#bfb296", "#b8aa8c", "#b1a282", "#aa9a78", "#a3926e", "#9c8a64", "#95825a"]
for k in range(1, max(rondas) + 1):
    r_in, r_out = radios[k]
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r_out:.1f}" fill="{grises[k-1]}" stroke="#f7f3ea" stroke-width="1"/>')
# Núcleo: core y satélites (los satélites como una franja interior del núcleo)
out.append(f'<circle cx="{cx}" cy="{cy}" r="{R0}" fill="#7a4b2a"/>')
frac_sat = satelites / (core + satelites)
r_core = R0 * math.sqrt(1 - frac_sat)
out.append(f'<circle cx="{cx}" cy="{cy}" r="{r_core:.1f}" fill="#4a2a14"/>')
out.append(f'<text x="{cx}" y="{cy-6}" font-size="13" fill="#f7f3ea" text-anchor="middle">núcleo</text>')
out.append(f'<text x="{cx}" y="{cy+12}" font-size="12" fill="#f7f3ea" text-anchor="middle">{core+satelites:,}</text>'.replace(",", "."))
out.append(f'<text x="{cx}" y="{cy+R0-9}" font-size="10" fill="#f7f3ea" text-anchor="middle">satélites {satelites:,}</text>'.replace(",", "."))

# Columna con todas las rondas y sus palabras de ejemplo (abajo a la izquierda)
x0, y0 = 600, 452
out.append(f'<text x="{x0}" y="{y0}" font-size="13" fill="#222">ronda · palabras que caen · una de ellas</text>')
for i, k in enumerate(range(1, max(rondas) + 1)):
    y = y0 + 18 * (i + 1)
    out.append(f'<rect x="{x0}" y="{y-11}" width="12" height="12" fill="{grises[k-1]}" stroke="#999" stroke-width="0.5"/>')
    out.append(f'<text x="{x0+20}" y="{y}" font-size="12" fill="#333">{k:>2} · {rondas[k]:,} · {ejemplo[k]}</text>'.replace(",", "."))
y = y0 + 18 * (max(rondas) + 1)
out.append(f'<rect x="{x0}" y="{y-11}" width="12" height="12" fill="#4a2a14"/>')
out.append(f'<text x="{x0+20}" y="{y}" font-size="12" fill="#333">núcleo · {n(core+satelites)} (core {n(core)}, satélites {n(satelites)})</text>')

# El pasillo más largo, como un rayo hacia arriba a la derecha
ang = math.radians(-38)
pts = []
for i, w in enumerate(pasillo):
    k = 13 - i
    r_in, r_out = radios[k]
    rm = (r_in + r_out) / 2
    x = cx + rm * math.cos(ang)
    y = cy + rm * math.sin(ang)
    pts.append((x, y, w))
out.append('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y, _ in pts) + '" fill="none" stroke="#b3261e" stroke-width="1.6"/>')
for i, (x, y, w) in enumerate(pts):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="#b3261e"/>')
xp, yp = 600, 150
out.append(f'<text x="{xp}" y="{yp}" font-size="13" fill="#b3261e">el pasillo más largo: del núcleo al borde en trece definiciones</text>')
for i, w in enumerate(pasillo):
    k = 13 - i
    y = yp + 18 * (i + 1)
    out.append(f'<rect x="{xp}" y="{y-11}" width="12" height="12" fill="{grises[k-1]}" stroke="#999" stroke-width="0.5"/>')
    flecha = "→" if i < len(pasillo) - 1 else ""
    out.append(f'<text x="{xp+20}" y="{y}" font-size="12" fill="#333">{w} <tspan fill="#b3261e">{flecha}</tspan></text>')
out.append(f'<text x="{xp}" y="{yp + 18*(len(pasillo)+1) + 4}" font-size="11" fill="#555">(isomer la definen arrangement, atom, form, same, weight…; cantaloupe no define a nadie)</text>')

# Las calesitas chicas, a la derecha
X0, Y0 = 930, 150
out.append(f'<text x="{X0-20}" y="{Y0-50}" font-size="16" fill="#222">Las calesitas chicas</text>')
out.append(f'<text x="{X0-20}" y="{Y0-30}" font-size="12" fill="#555">pares que solo se definen entre sí (181 pares, 37 tríos)</text>')
for i, (a, b) in enumerate(calesitas):
    col, fila = i % 3, i // 3
    x = X0 + 140 * col + 40
    y = Y0 + 150 * fila + 40
    rr = 38
    out.append(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="none" stroke="#7a4b2a" stroke-width="1.2" stroke-dasharray="3 3"/>')
    # dos flechas curvas
    out.append(f'<path d="M {x-rr+6} {y-10} A {rr} {rr} 0 0 1 {x+rr-6} {y-10}" fill="none" stroke="#7a4b2a" stroke-width="1.4"/>')
    out.append(f'<path d="M {x+rr-6} {y+10} A {rr} {rr} 0 0 1 {x-rr+6} {y+10}" fill="none" stroke="#7a4b2a" stroke-width="1.4"/>')
    out.append(f'<polygon points="{x+rr-6},{y-10} {x+rr-14},{y-16} {x+rr-16},{y-6}" fill="#7a4b2a"/>')
    out.append(f'<polygon points="{x-rr+6},{y+10} {x-rr+14},{y+16} {x-rr+16},{y+6}" fill="#7a4b2a"/>')
    out.append(f'<text x="{x}" y="{y-rr-6}" font-size="12" fill="#222" text-anchor="middle">{a}</text>')
    out.append(f'<text x="{x}" y="{y+rr+16}" font-size="12" fill="#222" text-anchor="middle">{b}</text>')
out.append(f'<text x="{X0-20}" y="{Y0 + 150*4 - 2}" font-size="11" fill="#555">aah: "express admiration and pleasure by uttering `ooh\' or `aah\'"</text>')
out.append(f'<text x="{X0-20}" y="{Y0 + 150*4 + 16}" font-size="11" fill="#555">creditor: "a person to whom money is owed by a debtor"</text>')
out.append(f'<text x="{X0-20}" y="{Y0 + 150*4 + 34}" font-size="11" fill="#555">debtor: "a person who owes a creditor"</text>')
out.append(f'<text x="{X0-20}" y="{Y0 + 150*4 + 52}" font-size="11" fill="#555">Para entrar hay que haber oído uno de los dos, o deberle a alguien.</text>')

out.append(f'<text x="40" y="{H-18}" font-size="11" fill="#777">nucleo.py y figura.py, cuaderno de tiempo libre del 16/12/2026. El método es el de Blondin Massé y otros (2008) y Vincent-Lamarre y otros (2016): kernel por poda, core por componentes fuertemente conexas.</text>')
out.append("</svg>")

svg = os.path.join(AQUI, "calesita.svg")
open(svg, "w", encoding="utf-8").write("\n".join(out))
print("escrito", svg)
if shutil.which("rsvg-convert"):
    subprocess.run(["rsvg-convert", "-w", str(W * 2), "-o", os.path.join(AQUI, "calesita.png"), svg], check=False)
    print("escrito calesita.png")
