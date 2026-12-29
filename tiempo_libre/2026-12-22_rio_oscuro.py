#!/usr/bin/env python3
"""
rio_oscuro.py — cuaderno de tiempo libre del 22/12/2026.

Dibuja la franja de la Vía Láctea entre la Cruz del Sur y Sagitario de modo
que se vea lo OSCURO: las nubes de polvo que tres tradiciones del hemisferio
sur leen como un ave grande (el emú de los kamilaroi y euahlayi, el ñandú de
los mocovíes y de los tupí-guaraníes, el yutu de los incas) o como una llama.

No usa catálogos de nubes oscuras: los que hay (Barnard, Lynds) terminan
hacia -35° de declinación y la cabeza del ave está a -62°. Usa la textura
de la Vía Láctea que trae Stellarium (textures/milkyway.png, 2048 × 1024,
todo el cielo) y la muestra por CONTRASTE LOCAL: cada pixel dividido por el
promedio de su entorno de unos 5°. Eso es más o menos lo que hace el ojo, y
hace aparecer las grietas del polvo, que en la textura tal cual son dips de
pocas unidades en un fondo que se apaga hacia el sur.

Probé antes sacar la silueta del ave de manera automática (umbral sobre el
contraste local; transformada de sombrero negro) y no sirvió: en esta
textura el Saco de Carbón es apenas un 40 % más oscuro que su anillo, y
cualquier umbral que lo recorte limpio recorta también los bordes de la
franja. Así que la figura NO trae una silueta calculada. Trae la textura
con el contraste local, las estrellas, los puntos de referencia con que
Fuller, Anderson, Norris y Trudgett (2014) describen las partes del emú, y
el ñandú tupí tal como lo codifica Stellarium (líneas entre estrellas).
El ave la pone el que mira, que es de lo que trata el cuaderno.

Entradas (se bajan solas si no están en datos/):
  - textures/milkyway.png del repositorio Stellarium/stellarium (GitHub).
  - hygdata_v41.csv del repositorio astronexus/HYG-Database (GitHub).
  - tupi/index.json del repositorio Stellarium/stellarium-skycultures.

Salidas:
  - rio_oscuro.svg : la carta (raster de fondo incrustado + vectores).
  - rio_oscuro.png : solo el raster de fondo, por si el SVG no se abre.

Cómo lee la textura: en MilkyWay.cpp de Stellarium el sombreador calcula,
para una dirección J2000 (x, y, z), ángulo cenital = acos(-z) y longitud =
atan(x, y); la columna de la textura es longitud/2π y la fila el ángulo
cenital/π. Eso da columna = ((90° - AR)/360°) mod 1 y fila = 1 -
acos(-sen dec)/π, con el polo norte celeste arriba. Lo comprobé con el
centro galáctico, el Saco de Carbón y los dos polos galácticos antes de
usarlo (los polos dan 0 en la textura; el centro, 90; η Carinae, 227).
"""
import csv, json, math, os, sys, base64, io, urllib.request
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates, gaussian_filter

AQUI = os.path.dirname(os.path.abspath(__file__))
DATOS = os.path.join(AQUI, 'datos')
os.makedirs(DATOS, exist_ok=True)

FUENTES = {
    'milkyway.png': 'https://raw.githubusercontent.com/Stellarium/stellarium/master/textures/milkyway.png',
    'hygdata_v41.csv': 'https://raw.githubusercontent.com/astronexus/HYG-Database/main/hyg/CURRENT/hygdata_v41.csv',
    'tupi_index.json': 'https://raw.githubusercontent.com/Stellarium/stellarium-skycultures/master/tupi/index.json',
}

def bajar(nombre):
    ruta = os.path.join(DATOS, nombre)
    if not os.path.exists(ruta):
        print('bajando', nombre, file=sys.stderr)
        urllib.request.urlretrieve(FUENTES[nombre], ruta)
    return ruta

# ---------------------------------------------------------------- textura
TEX = np.asarray(Image.open(bajar('milkyway.png')).convert('L')).astype(float)
TH, TW = TEX.shape

def muestrear(ra_deg, dec_deg):
    """Brillo de la textura (0-255) en AR/dec J2000, interpolación bilineal."""
    ra_deg = np.asarray(ra_deg, dtype=float); dec_deg = np.asarray(dec_deg, dtype=float)
    u = ((90.0 - ra_deg) / 360.0) % 1.0
    v = np.arccos(-np.sin(np.radians(dec_deg))) / np.pi
    col = u * TW
    fila = (1.0 - v) * TH
    return map_coordinates(TEX, [fila.ravel(), col.ravel()], order=1, mode='wrap').reshape(ra_deg.shape)

# ------------------------------------------------------------- proyección
# Estereográfica centrada en AR0, DEC0. AR crece hacia la izquierda (carta vista desde adentro).
AR0, DEC0 = 234.0, -49.0
ANCHO, ALTO = 1800, 1100
ESCALA = 1020.0  # px por unidad de proyección; ~18 px por grado cerca del centro

def proyectar(ra, dec):
    ra, dec = np.radians(np.asarray(ra, float)), np.radians(np.asarray(dec, float))
    a0, d0 = math.radians(AR0), math.radians(DEC0)
    cosc = math.sin(d0) * np.sin(dec) + math.cos(d0) * np.cos(dec) * np.cos(ra - a0)
    k = 2.0 / (1.0 + cosc)
    x = k * np.cos(dec) * np.sin(ra - a0)
    y = k * (math.cos(d0) * np.sin(dec) - math.sin(d0) * np.cos(dec) * np.cos(ra - a0))
    return ANCHO / 2 - x * ESCALA, ALTO / 2 - y * ESCALA

def desproyectar(px, py):
    x = (ANCHO / 2 - px) / ESCALA
    y = (ALTO / 2 - py) / ESCALA
    a0, d0 = math.radians(AR0), math.radians(DEC0)
    rho = np.sqrt(x * x + y * y)
    c = 2 * np.arctan(rho / 2)
    with np.errstate(invalid='ignore', divide='ignore'):
        dec = np.arcsin(np.cos(c) * math.sin(d0) + y * np.sin(c) * math.cos(d0) / np.where(rho == 0, 1, rho))
        ra = a0 + np.arctan2(x * np.sin(c), rho * math.cos(d0) * np.cos(c) - y * math.sin(d0) * np.sin(c))
    return np.degrees(ra) % 360, np.degrees(dec)

def P(ra, dec):
    x, y = proyectar([ra], [dec])
    return float(x[0]), float(y[0])

# ------------------------------------------------------------ el raster
py, px = np.mgrid[0:ALTO, 0:ANCHO]
ra_g, dec_g = desproyectar(px.astype(float) + 0.5, py.astype(float) + 0.5)
brillo = muestrear(ra_g, dec_g)
fondo = gaussian_filter(brillo, sigma=100)                    # entorno de ~5°
contraste = np.where(fondo > 12, brillo / np.maximum(fondo, 1), 1.0)
# dónde hay franja, para no amplificar ruido del cielo vacío
peso = np.clip((gaussian_filter(brillo, 40) - 15) / 45.0, 0, 1)
# gris: lo oscuro de la franja queda oscuro, lo brillante claro; afuera, un gris azulado parejo
g = np.clip((contraste - 0.45) / 1.0, 0, 1) ** 0.9
g = peso * g + (1 - peso) * 0.28
rgb = np.stack([12 + 175 * g, 14 + 172 * g, 24 + 178 * g], axis=-1)
Image.fromarray(rgb.astype(np.uint8), 'RGB').save(os.path.join(AQUI, 'rio_oscuro.png'))

# ------------------------------------------------------------- estrellas
estrellas = []
hip_pos = {}
with open(bajar('hygdata_v41.csv')) as f:
    for r in csv.DictReader(f):
        try:
            mag = float(r['mag'])
        except ValueError:
            continue
        ra = float(r['ra']) * 15.0
        dec = float(r['dec'])
        if r['hip']:
            hip_pos[int(float(r['hip']))] = (ra, dec, mag)
        if mag <= 4.6 and 150 <= ra <= 310 and -80 <= dec <= -10:
            estrellas.append((ra, dec, mag))

tupi = json.load(open(bajar('tupi_index.json')))
nhandu = next(c for c in tupi['constellations'] if 'Nhandu' in json.dumps(c.get('common_name', {})))

# ------------------------------------------------------------------ SVG
buf = io.BytesIO()
Image.fromarray(rgb.astype(np.uint8), 'RGB').save(buf, 'PNG', optimize=True)
b64 = base64.b64encode(buf.getvalue()).decode()

svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{ANCHO}" height="{ALTO}" viewBox="0 0 {ANCHO} {ALTO}" font-family="DejaVu Sans, Helvetica, Arial, sans-serif">',
       f'<image href="data:image/png;base64,{b64}" width="{ANCHO}" height="{ALTO}"/>']
for ra, dec, mag in estrellas:
    x, y = P(ra, dec)
    r = max(1.3, 6.5 - 1.2 * mag)
    svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#fffae6"/>')
for linea in nhandu['lines']:
    pts = []
    for h in linea:
        if h in hip_pos:
            x, y = P(hip_pos[h][0], hip_pos[h][1])
            pts.append(f'{x:.1f},{y:.1f}')
    if len(pts) >= 2:
        svg.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#7fd1c9" stroke-width="1.8" stroke-opacity="0.9"/>')

# Puntos de referencia de Fuller y otros (2014) para las partes del emú: cabeza en el Saco de Carbón;
# cuello desde β y α Cen por las vetas de polvo hasta η Lup y γ Nor; el cuerpo se ensancha en ε y λ Sco,
# se afina hacia 36 Oph y 3 Sgr y termina cerca de μ Sgr.
REF = [
    (193.0, -62.0, 'Saco de Carbón', ''),
    (219.9, -60.8, 'α Cen', 'donde empieza el cuello; con β, los ojos de la llama'),
    (240.0, -38.4, 'η Lup', 'fin del cuello'),
    (245.2, -50.2, 'γ Nor', ''),
    (252.5, -34.3, 'ε Sco', 'el cuerpo se ensancha'),
    (263.4, -37.1, 'λ Sco', ''),
    (258.0, -26.6, '36 Oph', 'se afina'),
    (271.2, -27.0, '3 Sgr', ''),
    (273.4, -21.1, 'μ Sgr', 'donde termina'),
]
for ra, dec, nombre, nota in REF:
    x, y = P(ra, dec)
    svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="none" stroke="#ffb15e" stroke-width="2.2"/>')
    texto = nombre + (': ' + nota if nota else '')
    svg.append(f'<text x="{x + 16:.1f}" y="{y - 10:.1f}" fill="#ffd9a8" font-size="21">{texto}</text>')

def rotulo(ra, dec, texto, dx=10, dy=-10, color='#fffae6', tam=19, ancla='start'):
    x, y = P(ra, dec)
    svg.append(f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" fill="{color}" font-size="{tam}" text-anchor="{ancla}">{texto}</text>')

rotulo(186.65, -63.1, 'Cruz del Sur', -14, 36, ancla='end')
rotulo(193.0, -62.0, 'la cabeza del emú y del ñandú; el yutu de los incas', 16, 30, '#ffd9a8', 21)
rotulo(247.4, -26.4, 'Antares', 12, -6)
rotulo(266.4, -29.0, 'centro galáctico', 12, 26, '#c9d2e6', 18)
# leyenda
y0 = 46
X0 = ANCHO - 1210
svg.append(f'<rect x="{X0 - 22}" y="{y0 - 24}" width="1210" height="114" rx="8" fill="#0a0c14" fill-opacity="0.72"/>')
svg.append(f'<circle cx="{X0}" cy="{y0}" r="9" fill="none" stroke="#ffb15e" stroke-width="2.2"/><text x="{X0 + 20}" y="{y0 + 7}" fill="#f3e9d2" font-size="20">estrellas de referencia de las partes del emú (Fuller, Anderson, Norris y Trudgett, 2014); la figura la pone el que mira</text>')
svg.append(f'<line x1="{X0 - 10}" y1="{y0 + 36}" x2="{X0 + 12}" y2="{y0 + 36}" stroke="#7fd1c9" stroke-width="3"/><text x="{X0 + 20}" y="{y0 + 43}" fill="#f3e9d2" font-size="20">Guirá Nhandu, el ñandú tupí tal como lo codifica Stellarium: líneas entre estrellas, no la mancha</text>')
svg.append(f'<text x="{X0 + 20}" y="{y0 + 79}" fill="#c9d2e6" font-size="17">fondo: textura de la Vía Láctea de Stellarium dividida por su promedio local (~5°); estereográfica, AR {AR0:.0f}° dec {DEC0:.0f}°, AR crece a la izquierda; estrellas hasta mag 4,6 (HYG v4.1)</text>')
svg.append('</svg>')
open(os.path.join(AQUI, 'rio_oscuro.svg'), 'w').write('\n'.join(svg))

# ------------------------------------------------------------- números
def anillo(ra0, dec0, r_in, r_out):
    """Promedio de la textura en un anillo esférico alrededor de (ra0, dec0), en grados."""
    sep = np.degrees(np.arccos(np.clip(np.sin(np.radians(dec_g)) * math.sin(math.radians(dec0)) +
                                       np.cos(np.radians(dec_g)) * math.cos(math.radians(dec0)) * np.cos(np.radians(ra_g - ra0)), -1, 1)))
    m = (sep >= r_in) & (sep < r_out)
    return float(brillo[m].mean())

saco_centro = anillo(194.0, -61.5, 0, 2.0)
saco_anillo = anillo(194.0, -61.5, 4.0, 7.0)
print(f'textura {TW}x{TH}; carta {ANCHO}x{ALTO}; centro AR {AR0} dec {DEC0}')
print(f'textura en el Saco de Carbón (disco de 2°): {saco_centro:.0f}; anillo de 4° a 7°: {saco_anillo:.0f}; cociente {saco_centro / saco_anillo:.2f}')
print(f'centro galáctico: {muestrear([266.4], [-29.0])[0]:.0f}; η Car: {muestrear([161.3], [-59.7])[0]:.0f}; polo galáctico norte: {muestrear([192.86], [27.13])[0]:.0f}; polo sur: {muestrear([12.86], [-27.13])[0]:.0f}')
print(f'estrellas dibujadas: {len(estrellas)}; estrellas del ñandú tupí: {len({h for l in nhandu["lines"] for h in l})}')
