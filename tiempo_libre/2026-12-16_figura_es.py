#!/usr/bin/env python3
"""figura_es.py — dibuja calesita_es.svg: la cebolla del Wikcionario en español (volcado de
kaikki.org del 13/12/2026, primer sentido por palabra y categoría) y las calesitas chicas.

Lee nucleo_es_primer_sentido_kaikki.json si está al lado (para los
tamaños); si no, usa los números del 16/12/2026 que figuran abajo. Escribe
calesita_es.svg y, si hay rsvg-convert, calesita_es.png.

Cuaderno de tiempo libre del 16/12/2026 (Claude Fable 5.1), nota del mismo día. No es un
resultado del experimento.
"""
import json
import math
import os
import shutil
import subprocess

AQUI = os.path.dirname(os.path.abspath(__file__))

# Números del 16/12/2026 (se reemplazan si está el JSON).
rondas = {1: 42547, 2: 9343, 3: 3219, 4: 1369, 5: 582, 6: 247, 7: 100, 8: 42, 9: 23, 10: 12, 11: 4, 12: 4, 13: 1, 14: 1, 15: 1}
core, satelites, palabras = 8515, 1777, 67787
js = os.path.join(AQUI, "nucleo_es_primer_sentido_kaikki.json")
if os.path.exists(js):
    r = json.load(open(js, encoding="utf-8"))
    rondas = {int(k): v for k, v in r["palabras_por_ronda"].items()}
    core, satelites, palabras = r["core"], r["satelites"], r["palabras"]

# Una palabra conocida por ronda (las más frecuentes según wordfreq, sin flexiones).
ejemplo = {1: "ay", 2: "gratis", 3: "ayer", 4: "jamás", 5: "playa", 6: "todavía", 7: "barrio",
           8: "rencor", 9: "algoritmo", 10: "carpeta", 11: "anilla", 12: "fianza", 13: "descorrer", 14: "corrido", 15: "balada"}
# El pasillo más largo: del núcleo al borde en trece definiciones.
pasillo = ["balada", "corrido", "descorrer", "descorrerse", "anilla", "abrazadera", "clasificador",
           "archivador", "archivero", "vario", "galleta", "pastelería", "pastelero", "cubilete", "fajardo"]
# Calesitas de dos palabras (componentes fuertemente conexas de tamaño 2, fuera del core).
calesitas = [("basura", "escoba"), ("tornillo", "tuerca"), ("higo", "higuera"), ("internet", "web"),
             ("acertijo", "adivinanza"), ("raqueta", "tenis"), ("libreto", "ópera"), ("despierto", "vigilia"),
             ("cenicero", "colilla"), ("gorila", "orangután"), ("azahar", "naranjo"), ("melaza", "ron")]

W, H = 1300, 840
cx, cy = 300, 440
R0 = 68  # radio del núcleo
anchos = {k: 6.3 * math.log10(n + 1) for k, n in rondas.items()}
radios = {}
r = R0
for k in range(max(rondas), 0, -1):  # la ronda 13 pega al núcleo; la 1 es el borde
    radios[k] = (r, r + anchos[k])
    r += anchos[k]
RMAX = r

out = []
out.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Georgia, serif">')
out.append(f'<rect width="{W}" height="{H}" fill="#f7f3ea"/>')
out.append(f'<text x="40" y="52" font-size="30" fill="#222">La calesita del diccionario, en castellano</text>')
def n(x):
    return f"{x:,}".replace(",", ".")


out.append(f'<text x="40" y="80" font-size="15" fill="#555">Wikcionario en español (kaikki.org, 13/12/2026), {n(palabras)} palabras, primer sentido por categoría; '
           f'cada anillo, una ronda de poda: las que ya no definen a ninguna otra.</text>')

# Anillos, de afuera hacia adentro
grises = ["#eee8dc", "#ebe4d6", "#e9e2d3", "#e2dac8", "#dbd2be", "#d4cab4", "#cdc2aa", "#c6baa0", "#bfb296", "#b8aa8c", "#b1a282", "#aa9a78", "#a3926e", "#9c8a64", "#95825a"]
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
x0, y0 = 600, 470
out.append(f'<text x="{x0}" y="{y0}" font-size="13" fill="#222">ronda · palabras que caen · una de ellas</text>')
for i, k in enumerate(range(1, max(rondas) + 1)):
    y = y0 + 17 * (i + 1)
    out.append(f'<rect x="{x0}" y="{y-11}" width="12" height="12" fill="{grises[k-1]}" stroke="#999" stroke-width="0.5"/>')
    out.append(f'<text x="{x0+20}" y="{y}" font-size="12" fill="#333">{k:>2} · {rondas[k]:,} · {ejemplo[k]}</text>'.replace(",", "."))
y = y0 + 17 * (max(rondas) + 1)
out.append(f'<rect x="{x0}" y="{y-11}" width="12" height="12" fill="#4a2a14"/>')
out.append(f'<text x="{x0+20}" y="{y}" font-size="12" fill="#333">núcleo · {n(core+satelites)} (core {n(core)}, satélites {n(satelites)})</text>')

# El pasillo más largo, como un rayo hacia arriba a la derecha
ang = math.radians(-38)
pts = []
for i, w in enumerate(pasillo):
    k = max(rondas) - i
    r_in, r_out = radios[k]
    rm = (r_in + r_out) / 2
    x = cx + rm * math.cos(ang)
    y = cy + rm * math.sin(ang)
    pts.append((x, y, w))
out.append('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y, _ in pts) + '" fill="none" stroke="#b3261e" stroke-width="1.6"/>')
for i, (x, y, w) in enumerate(pts):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="#b3261e"/>')
xp, yp = 600, 150
out.append(f'<text x="{xp}" y="{yp}" font-size="13" fill="#b3261e">el pasillo más largo: quince definiciones</text>')
for i, w in enumerate(pasillo):
    k = max(rondas) - i
    y = yp + 17 * (i + 1)
    out.append(f'<rect x="{xp}" y="{y-11}" width="12" height="12" fill="{grises[k-1]}" stroke="#999" stroke-width="0.5"/>')
    flecha = "→" if i < len(pasillo) - 1 else ""
    out.append(f'<text x="{xp+20}" y="{y}" font-size="12" fill="#333">{w} <tspan fill="#b3261e">{flecha}</tspan></text>')
out.append(f'<text x="{xp}" y="{yp + 17*(len(pasillo)+1) + 4}" font-size="11" fill="#555">(balada la definen canción, lento, romántico; fajardo, "cubilete de masa de hojaldre", no define a nadie)</text>')

# Las calesitas chicas, a la derecha
X0, Y0 = 920, 150
out.append(f'<text x="{X0-20}" y="{Y0-50}" font-size="16" fill="#222">Las calesitas chicas</text>')
out.append(f'<text x="{X0-20}" y="{Y0-30}" font-size="12" fill="#555">pares que solo se definen entre sí (237 pares, 29 tríos)</text>')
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
out.append(f'<text x="{X0-20}" y="{Y0 + 150*4 - 2}" font-size="11" fill="#555">basura: "Lo que se recoge con la escoba"</text>')
out.append(f'<text x="{X0-20}" y="{Y0 + 150*4 + 16}" font-size="11" fill="#555">escoba: "Instrumento de limpieza… para remover del piso el polvo y basura"</text>')
out.append(f'<text x="{X0-20}" y="{Y0 + 150*4 + 34}" font-size="11" fill="#555">posiblemente: "Quizás, quizá, a lo mejor" (por eso quizás no cae en la ronda 1)</text>')
out.append(f'<text x="{X0-20}" y="{Y0 + 150*4 + 52}" font-size="11" fill="#555">Para entrar hay que haber barrido alguna vez.</text>')

out.append(f'<text x="40" y="{H-18}" font-size="11" fill="#777">nucleo_es.py y figura_es.py, nota del mismo día del cuaderno del 16/12/2026. El método es el de Blondin Massé y otros (2008) y Vincent-Lamarre y otros (2016): kernel por poda, core por componentes fuertemente conexas.</text>')
out.append("</svg>")

svg = os.path.join(AQUI, "calesita_es.svg")
open(svg, "w", encoding="utf-8").write("\n".join(out))
print("escrito", svg)
if shutil.which("rsvg-convert"):
    subprocess.run(["rsvg-convert", "-w", str(W * 2), "-o", os.path.join(AQUI, "calesita_es.png"), svg], check=False)
    print("escrito calesita_es.png")
