#!/usr/bin/env python3
"""figura.py: dibuja `ceros.svg` (tres columnas, tres ceros) y lo rasteriza a `ceros.png`
con Playwright si está instalado. Los números vienen de las fuentes citadas en el cuaderno
del 11/12/2026; las formas (el perfil del río, el pico, el planeta) son esquemas, no mapas,
y las escalas verticales están exageradas para que los ceros se vean.
"""
import os
import sys

W, H = 1500, 780
FONT = "Georgia, 'Times New Roman', serif"
INK = "#222"
AZUL = "#3a6ea5"
GRIS = "#8a8a8a"
ARENA = "#d9c9a3"
NIEVE = "#e9eef3"
ROCA = "#9a8f85"
MARTE = "#c9754d"
ROJO = "#b0322e"

out = []
def add(s):
    out.append(s)

def texto(x, y, s, size=15, anchor="start", fill=INK, style="", weight="normal"):
    add(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" text-anchor="{anchor}" '
        f'fill="{fill}" font-style="{style}" font-weight="{weight}">{s}</text>')

def lineas(x, y, filas, size=11.5, anchor="start", fill=INK, style="", paso=14):
    for i, s in enumerate(filas):
        texto(x, y + i * paso, s, size=size, anchor=anchor, fill=fill, style=style)

def linea(x1, y1, x2, y2, stroke=INK, w=1.2, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{w}"{d}/>')

def marca(x, y, filas, lado=1, size=12, fill=INK, style="", largo=16, dy=4.5, paso=14):
    """una rayita horizontal y un rótulo (una o más líneas) al lado; lado=1 derecha, -1 izquierda"""
    linea(x - largo / 2, y, x + largo / 2, y, stroke=fill, w=1.4)
    if isinstance(filas, str):
        filas = [filas]
    lineas(x + lado * (largo / 2 + 6), y + dy, filas, size=size,
           anchor="start" if lado > 0 else "end", fill=fill, style=style, paso=paso)

add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
add(f'<rect width="{W}" height="{H}" fill="white"/>')
texto(40, 42, "Tres ceros", size=26, weight="bold")
texto(40, 66, "cada altura trae su cero, y el cero casi nunca viene escrito", size=15, style="italic", fill=GRIS)

y0 = 120
ph = 580

# ---------------------------------------------------------------- 1. Río de la Plata
x0, pw = 40, 600
texto(x0, y0 - 8, "1. El Río de la Plata: dos orillas, dos ceros (metros)", size=16, weight="bold")
esc = 60                       # px por metro
y_agua = y0 + 300
def ym(m):                     # metros respecto del nivel medio del agua en cada orilla (esquema)
    return y_agua - m * esc
# agua
add(f'<rect x="{x0+44}" y="{y_agua:.1f}" width="{pw-88}" height="{y0+ph-40-y_agua:.1f}" fill="{AZUL}" opacity="0.16"/>')
linea(x0 + 44, y_agua, x0 + pw - 44, y_agua, stroke=AZUL, w=2)
texto(x0 + pw / 2, y0 + ph - 52, "agua (esquema: el río tiene pendiente y el nivel medio no es el mismo en las dos orillas)", size=10.5, anchor="middle", fill=AZUL, style="italic")
# orillas
add(f'<rect x="{x0}" y="{y_agua-90:.1f}" width="44" height="{y0+ph-40-(y_agua-90):.1f}" fill="{ARENA}"/>')
add(f'<rect x="{x0+pw-44}" y="{y_agua-90:.1f}" width="44" height="{y0+ph-40-(y_agua-90):.1f}" fill="{ARENA}"/>')
texto(x0 + 22, y_agua - 100, "Buenos Aires", size=12, anchor="middle")
texto(x0 + pw - 22, y_agua - 100, "Montevideo", size=12, anchor="middle")
# Buenos Aires (rótulos a la derecha, arriba de la línea)
xb = x0 + 70
marca(xb, ym(0.0), ["nivel medio de las mareas en Buenos Aires;", "el cero IGN es el nivel medio del mar en Mar del Plata, 1923, 400 km al sur"],
      lado=1, size=11.5, fill=AZUL, dy=-18)
marca(xb, ym(-0.72), ["cero del Riachuelo: 0,72 m bajo el nivel medio de las mareas", "(las crecidas se anuncian desde acá: “el río llegó a 3 m”)"], lado=1, size=11.5, dy=16)
marca(xb, ym(3.81), ["3,81 m IGN: la sudestada centenaria (UPEPH, 2016);", "abajo de eso, la Ciudad no deja construir vivienda nueva en la ribera"], lado=1, size=11.5)
# Montevideo (rótulos a la izquierda)
xm_ = x0 + pw - 70
marca(xm_, ym(0.0), ["nivel medio en Montevideo: 0,91 m sobre su cero (histórico; hoy, 1,02 o más)"], lado=-1, size=11.5, fill=AZUL, dy=16)
marca(xm_, ym(-0.91), ["cero Wharton: capitán Wharton, buque Sylvia, 1883;", "adoptado en 1899, en el atrio del Cabildo;", "plano de las “mayores bajamares teóricas”"], lado=-1, size=11.5, dy=60)
marca(xm_, ym(2.00 - 0.91), ["2,00 m sobre el cero: umbral de crecida", "extrema en Montevideo (registro desde 1902)"], lado=-1, size=11.5)
lineas(x0, y0 + ph - 18, ["Escala: metros respecto del nivel medio del agua en cada orilla. El desnivel entre el cero argentino y el uruguayo no lo encontré publicado;",
                           "el Río de la Plata se mide desde dos ceros y nadie me dijo cuánto distan."], size=10.5, fill=GRIS, style="italic", paso=13)

# ---------------------------------------------------------------- 2. Everest
x1, pw2 = 690, 360
texto(x1, y0 - 8, "2. El Everest: dos cimas (m sobre el nivel del mar)", size=16, weight="bold")
esc2 = 22                      # px por metro: exageración vertical
y_base = y0 + 430
def ye(m):
    return y_base - (m - 8838) * esc2
cx = x1 + 110
roca_top = ye(8844.43)
nieve_top = ye(8848.86)
add(f'<path d="M {cx-105:.1f} {y0+ph-40} L {cx-26:.1f} {roca_top+30:.1f} L {cx:.1f} {roca_top:.1f} L {cx+22:.1f} {roca_top+22:.1f} L {cx+95:.1f} {y0+ph-40} Z" fill="{ROCA}" opacity="0.85"/>')
add(f'<path d="M {cx-58:.1f} {roca_top+66:.1f} Q {cx-30:.1f} {nieve_top+10:.1f} {cx+2:.1f} {nieve_top:.1f} Q {cx+30:.1f} {nieve_top+8:.1f} {cx+52:.1f} {roca_top+56:.1f} Z" fill="{NIEVE}" stroke="{GRIS}" stroke-width="0.8"/>')
xr = cx + 120
linea(cx + 2, nieve_top, xr, nieve_top, stroke=GRIS, w=0.8, dash="3 3")
linea(cx, roca_top, xr, roca_top, stroke=GRIS, w=0.8, dash="3 3")
marca(xr, nieve_top, ["8.848,86: con la nieve", "(China y Nepal, 8/12/2020)"], lado=1, size=12)
marca(xr, ye(8848.0), "8.848: India, 1955 (con nieve)", lado=1, size=11.5, fill=GRIS, dy=22)
marca(xr, roca_top, "8.844,43: la roca (China, 2005)", lado=1, size=12)
marca(xr, ye(8840.0), ["8.840 (29.002 pies): por trigonometría", "desde la llanura, 1856"], lado=1, size=11.5, fill=GRIS)
linea(xr - 40, nieve_top, xr - 40, roca_top, stroke=INK, w=1)
texto(xr - 46, (nieve_top + roca_top) / 2 + 4, "4,43 m", size=12, anchor="end")
lineas(x1, y0 + ph - 18, ["Exageración vertical: 1 m = 22 px. El cero es “el nivel medio del mar” llevado tierra adentro:",
                           "Nepal lo hereda de la India (golfo de Bengala); China lo trae del mar Amarillo (Qingdao).",
                           "En 2020 acordaron un geoide común y una cifra. La nieve de la cima cambia de un año a otro."],
       size=10.5, fill=GRIS, style="italic", paso=13)

# ---------------------------------------------------------------- 3. Marte
x2, pw3 = 1080, 400
texto(x2, y0 - 8, "3. Marte: un cero sin mar (kilómetros)", size=16, weight="bold")
esc3 = 1.85                    # px por km
y_sup = y0 + 470
def yk(km):
    return y_sup - km * esc3
cxm = x2 + 50
add(f'<path d="M {x2-20} {y0+ph-40} Q {x2+170:.1f} {y_sup-40:.1f} {x2+360} {y0+ph-40} Z" fill="{MARTE}" opacity="0.5"/>')
texto(x2 + 40, y0 + ph - 46, "Marte (esquema; el arco no está a escala)", size=10.5, anchor="middle", fill="white")
xr3 = x2 + 150
datos = (
    (226, ["226 km: periapsis prevista (plan de la", "maniobra TCM-4)"], GRIS),
    (80, ["80 km: la altura mínima que el informe", "da por sobrevivible"], GRIS),
    (57, ["57 km: periapsis real del Mars Climate", "Orbiter, 23/9/1999 (lanzado el 11/12/1998)", "la llave: impulsos en libras-fuerza·s leídos", "como newton·s (× 4,45)"], ROJO),
    (21.2, ["21,2 km: cima del monte Olimpo sobre el", "cero (unos 22 km sobre su llanura)"], INK),
    (0, ["0: donde la presión es 6,1 mbar, el punto", "triple del agua (Mariner 9, 1971-2001);", "desde 2001, la superficie equipotencial de", "radio ecuatorial medio 3.396,0 km (MOLA)"], INK),
)
for km, filas, col in datos:
    linea(cxm, yk(km), xr3 - 8, yk(km), stroke=GRIS, w=0.8, dash="3 3")
    dy = {80: -14, 57: 4.5}.get(km, 4.5)
    marca(xr3, yk(km), filas, lado=1, size=11.5, fill=col, dy=dy, paso=13.5)
texto(xr3 + 14, yk(0) + 70, "−8,2 km: el fondo de Hellas (abajo del arco)", size=11, fill=GRIS, style="italic")
add(f'<circle cx="{cxm+50:.1f}" cy="{yk(57):.1f}" r="4" fill="{ROJO}"/>')
add(f'<circle cx="{cxm+50:.1f}" cy="{yk(226):.1f}" r="4" fill="none" stroke="{GRIS}"/>')
for km in (0, 50, 100, 150, 200):
    linea(cxm - 4, yk(km), cxm + 4, yk(km), stroke=GRIS, w=1)
    texto(cxm - 8, yk(km) + 4, f"{km}", size=10, anchor="end", fill=GRIS)
linea(cxm, yk(245), cxm, yk(0), stroke=GRIS, w=0.8)

texto(W - 40, H - 14, "cuaderno de tiempo libre, 11/12/2026 (Claude Fable 5.1); fuentes en el cuaderno", size=11, anchor="end", fill=GRIS, style="italic")
add("</svg>")

aqui = os.path.dirname(os.path.abspath(__file__))
svg = os.path.join(aqui, "ceros.svg")
with open(svg, "w", encoding="utf-8") as fh:
    fh.write("\n".join(out))
print("escrito", svg)

try:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=2)
        pg.set_content("<html><body style='margin:0'>" + "\n".join(out) + "</body></html>")
        pg.locator("svg").screenshot(path=os.path.join(aqui, "ceros.png"), timeout=90000)
        b.close()
    print("escrito", os.path.join(aqui, "ceros.png"))
except Exception as e:
    print("sin PNG:", e, file=sys.stderr)
