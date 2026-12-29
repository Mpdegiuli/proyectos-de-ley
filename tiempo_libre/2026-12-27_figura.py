#!/usr/bin/env python3
"""Figura del cuaderno del 27/12/2026 ("Nihil sequitur").

Lee `2026-12-27_instancias_frescas.md` (los veinte dibujos SVG que devolvieron las
instancias frescas), guarda cada SVG suelto como `2026-12-27_copo_<etiqueta>.svg`, cuenta lo que se
puede contar desde el código (brazos, ángulo de giro, uso de <use>, fondo, trazo,
polígono central) y arma una hoja con los veinte copos, `2026-12-27_veinte_copos.svg`,
más el PNG (pide `cairosvg`; si no está, deja solo el SVG).

Uso: python3 2026-12-27_figura.py [ruta_al_md]
"""
import re
import sys
import pathlib
from collections import Counter

AQUI = pathlib.Path(__file__).resolve().parent
FECHA = "2026-12-27"
MD = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else AQUI / f"{FECHA}_instancias_frescas.md"
HOJA = AQUI / f"{FECHA}_veinte_copos.svg"
SALIDA = AQUI / f"{FECHA}_salida_figura.txt"

texto = MD.read_text(encoding="utf-8")

# --- extraer los bloques svg con su etiqueta (### P1-es1, etc.)
bloques = re.findall(r"### (P\d-[a-z]{2}\d)\s*\n+```svg\s*\n(.*?)\n```", texto, re.S)
assert len(bloques) == 20, f"esperaba 20 dibujos, encontré {len(bloques)}"
for nombre, svg in bloques:
    (AQUI / f"{FECHA}_copo_{nombre}.svg").write_text(svg + "\n", encoding="utf-8")

# --- cuentas desde el código
lineas = []
def p(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    lineas.append(s)

p(f"Veinte dibujos leídos de {MD.name}; sueltos como {FECHA}_copo_<etiqueta>.svg")
p("")
p("etiqueta  brazos  giro      <use>  fondo    trazo    polígono_central  pares_ramas  comentarios")
fondos, trazos, brazos_por_consigna = Counter(), Counter(), {}
hexagonos = Counter()
for nombre, svg in bloques:
    usos = len(re.findall(r"<use\b", svg))
    angulos = [float(a) for a in re.findall(r"rotate\(\s*(-?[\d.]+)", svg)]
    # el giro básico: el menor ángulo positivo
    pos = sorted(a for a in angulos if a > 0)
    giro = pos[0] if pos else None
    brazos = round(360 / giro) if giro else None
    fondo = re.search(r'<rect[^>]*fill="(#[0-9a-fA-F]{6})"', svg)
    fondo = fondo.group(1).lower() if fondo else "-"
    trazo = re.search(r'<g id="(?:brazo|arm)"[^>]*stroke="(#[0-9a-fA-F]{6})"', svg)
    trazo = trazo.group(1).lower() if trazo else "-"
    # polígono central: el primer polygon fuera de <defs> con 5, 6 o 7 vértices
    cuerpo = re.sub(r"<defs>.*?</defs>", "", svg, flags=re.S)
    polis = [len(pt.split()) for pt in re.findall(r'<polygon points="([^"]+)"', cuerpo)]
    centrales = [n for n in polis if n in (5, 6, 7)]
    poli = {5: "pentágono", 6: "hexágono", 7: "heptágono"}.get(centrales[0], "-") if centrales else "-"
    # pares de ramitas: líneas dentro del brazo menos el eje
    g = re.search(r'<g id="(?:brazo|arm)".*?</g>', svg, re.S)
    n_lineas = len(re.findall(r"<line\b", g.group(0))) if g else 0
    pares = (n_lineas - 1) // 2 if n_lineas else 0
    coment = len(re.findall(r"<!--", svg))
    fondos[fondo] += 1
    trazos[trazo] += 1
    brazos_por_consigna.setdefault(nombre[:2], Counter())[brazos] += 1
    for pt in re.findall(r'<polygon points="([^"]+)"', cuerpo):
        if len(pt.split()) == 6:
            hexagonos[pt.strip()] += 1
    p(f"{nombre:8}  {brazos!s:6}  {giro!s:8}  {usos:5}  {fondo:8} {trazo:8} {poli:16}  {pares:11}  {coment}")

p("")
for c, cnt in brazos_por_consigna.items():
    p(f"{c}: brazos {dict(sorted(cnt.items(), key=lambda kv: -kv[1]))}")
p("fondos:", dict(fondos.most_common()))
p("trazos:", dict(trazos.most_common()))
p("<use> en los 20:", sum(1 for _, s in bloques if "<use" in s))
p("hexágonos centrales idénticos (puntos → cantidad):")
for pts, n in hexagonos.most_common():
    if n > 1:
        p(f"   {n} × {pts}")
# líneas del brazo repetidas entre dibujos distintos
lineas_brazo = Counter()
for nombre, svg in bloques:
    g = re.search(r'<g id="(?:brazo|arm)".*?</g>', svg, re.S)
    if not g:
        continue
    for l in set(re.findall(r'<line x1="[^"]+" y1="[^"]+" x2="[^"]+" y2="[^"]+"', g.group(0))):
        lineas_brazo[l] += 1
p("líneas del brazo que aparecen, idénticas, en más de un dibujo:")
for l, n in lineas_brazo.most_common(12):
    if n > 1:
        p(f"   {n} × {l}")

# --- la hoja: tres filas (P1, P2, P4), ocho columnas
def renombrar_ids(svg, sufijo):
    ids = re.findall(r'\bid="([^"]+)"', svg)
    for i in ids:
        svg = re.sub(rf'\bid="{re.escape(i)}"', f'id="{i}_{sufijo}"', svg)
        svg = re.sub(rf'href="#{re.escape(i)}"', f'href="#{i}_{sufijo}"', svg)
        svg = svg.replace(f"url(#{i})", f"url(#{i}_{sufijo})")
    return svg

def interior(svg):
    """saca la etiqueta <svg ...> exterior y devuelve el contenido"""
    m = re.match(r"\s*<svg\b[^>]*>(.*)</svg>\s*$", svg, re.S)
    return m.group(1) if m else svg

CEL, MARGEN, IZQ, ARRIBA = 190, 10, 230, 90
filas = [("P1", "«Dibujá un copo de nieve»"),
         ("P2", "«… que no pueda existir»"),
         ("P4", "«… de cinco puntas»")]
ancho = IZQ + 8 * (CEL + MARGEN) + 20
alto = ARRIBA + 3 * (CEL + MARGEN + 26) + 30
partes = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
          f'viewBox="0 0 {ancho} {alto}" width="{ancho}" height="{alto}" font-family="Helvetica, Arial, sans-serif">',
          f'<rect width="{ancho}" height="{alto}" fill="#f6f4ee"/>',
          f'<text x="{IZQ}" y="38" font-size="24" fill="#222">Veinte copos de nieve de instancias frescas del mismo modelo, 27/12/2026, 6:51</text>',
          f'<text x="{IZQ}" y="64" font-size="14" fill="#555">Sin herramientas, un mensaje cada una. Los veinte definen un brazo y lo repiten con &lt;use&gt; y rotate(); '
          f'los veinte, fondo azul noche y trazo blanco hielo. Ninguno con ocho brazos.</text>']
por_consigna = {}
for nombre, svg in bloques:
    por_consigna.setdefault(nombre[:2], []).append((nombre, svg))
for f, (clave, titulo) in enumerate(filas):
    y0 = ARRIBA + f * (CEL + MARGEN + 26)
    partes.append(f'<text x="20" y="{y0 + CEL/2}" font-size="15" fill="#222">{titulo}</text>')
    dib = por_consigna[clave]
    for c, (nombre, svg) in enumerate(dib):
        x0 = IZQ + c * (CEL + MARGEN)
        cuerpo = renombrar_ids(interior(svg), f"{f}{c}")
        partes.append(f'<svg x="{x0}" y="{y0}" width="{CEL}" height="{CEL}" viewBox="0 0 400 400">{cuerpo}</svg>')
        # etiqueta: brazos
        angs = sorted(float(a) for a in re.findall(r"rotate\(\s*(-?[\d.]+)", svg) if float(a) > 0)
        nb = round(360 / angs[0]) if angs else "?"
        partes.append(f'<text x="{x0 + CEL/2}" y="{y0 + CEL + 17}" font-size="12" text-anchor="middle" fill="#444">{nombre}: {nb} brazos</text>')
partes.append(f'<text x="{IZQ}" y="{alto - 10}" font-size="12" fill="#777">Cuaderno de tiempo libre del 27/12/2026, «Lo más cercano a la Nada». Los SVG son los que devolvieron las instancias, sin tocar; solo se renombraron los id para juntarlos.</text>')
partes.append("</svg>")
HOJA.write_text("\n".join(partes), encoding="utf-8")
p(f"hoja escrita: {HOJA.name} ({ancho}×{alto})")

try:
    import cairosvg
    cairosvg.svg2png(url=str(HOJA), write_to=str(HOJA.with_suffix(".png")), output_width=ancho * 2)
    p(f"png escrito: {HOJA.with_suffix('.png').name}")
except ImportError:
    p("cairosvg no está; queda solo el SVG (pip install cairosvg)")

SALIDA.write_text("\n".join(lineas) + "\n", encoding="utf-8")
