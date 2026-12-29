#!/usr/bin/env python3
"""
bebedero.py — cuaderno de tiempo libre del 22/12/2026.

El cielo del sur visto desde Buenos Aires la noche del 22 al 23 de diciembre
de 2026, en tres momentos: el fin del crepúsculo astronómico (21:52), la
medianoche larga (00:50) y el comienzo del crepúsculo del alba (3:51). Cada
panel es una vista en acimut y altura, del sudeste al sudoeste, de 0° a
60°, con la franja de la Vía Láctea tomada de la textura de Stellarium
(ver rio_oscuro.py por la textura y su orientación) y las estrellas hasta
magnitud 4,6 del catálogo HYG.

Lo que quiero ver es dónde queda el Saco de Carbón, la cabeza del ave
oscura: para los kamilaroi y euahlayi, cuando el emú aparece sobre el
horizonte al anochecer, a fin de año, está "sentado en un bebedero" y los
bebederos están llenos (Fuller, Anderson, Norris y Trudgett, 2014). Esta
noche, al terminar el crepúsculo, la cabeza está a unos 9° sobre el
horizonte, al sur-sudeste; el cuerpo (ε y λ Sco, μ Sgr) se puso antes de
que oscureciera; y a lo largo de la noche el ave va saliendo del agua
cabeza primero: a las 3:51 la cabeza está a 39° y el cuerpo empieza a
asomar por el sudeste recién a las 4:20.

Las alturas no llevan refracción (ephem con pressure=0); con refracción
serían unos minutos de arco mayores cerca del horizonte.

Salidas: bebedero.svg (tres paneles, raster incrustado + vectores),
bebedero.png (solo los rasters), bebedero_tabla.csv (alturas por hora).
Requiere: pip install ephem numpy scipy pillow.
"""
import csv, math, os, io, base64, datetime as dt
import numpy as np
import ephem
from PIL import Image
from scipy.ndimage import map_coordinates, gaussian_filter

AQUI = os.path.dirname(os.path.abspath(__file__))
DATOS = os.path.join(AQUI, 'datos')
TEX = np.asarray(Image.open(os.path.join(DATOS, 'milkyway.png')).convert('L')).astype(float)
TH, TW = TEX.shape

def muestrear(ra_deg, dec_deg):
    u = ((90.0 - ra_deg) / 360.0) % 1.0
    v = np.arccos(-np.sin(np.radians(dec_deg))) / np.pi
    return map_coordinates(TEX, [((1.0 - v) * TH).ravel(), (u * TW).ravel()], order=1, mode='wrap').reshape(ra_deg.shape)

# ----------------------------------------------------------- observador
LAT, LON = -34.6037, -58.3816
TZ = dt.timedelta(hours=-3)
obs = ephem.Observer(); obs.lat = str(LAT); obs.lon = str(LON); obs.elevation = 25; obs.pressure = 0

def lst_deg(local):
    obs.date = local - TZ
    return math.degrees(float(obs.sidereal_time()))

def altaz_a_radec(az, alt, lst):
    """az, alt en grados (arrays); devuelve AR, dec en grados (época de la fecha ≈ J2000 a estos fines)."""
    az, alt = np.radians(az), np.radians(alt)
    phi = math.radians(LAT)
    sindec = np.sin(alt) * math.sin(phi) + np.cos(alt) * math.cos(phi) * np.cos(az)
    dec = np.arcsin(np.clip(sindec, -1, 1))
    # acimut desde el norte hacia el este; ángulo horario con el signo de la hora sidérea
    ha = np.arctan2(-np.sin(az), -np.cos(az) * math.sin(phi) + np.tan(alt) * math.cos(phi))
    return (lst - np.degrees(ha)) % 360, np.degrees(dec)

def radec_a_altaz(ra, dec, lst):
    ha = np.radians((lst - ra) % 360)
    dec = np.radians(dec); phi = math.radians(LAT)
    sinalt = np.sin(dec) * math.sin(phi) + np.cos(dec) * math.cos(phi) * np.cos(ha)
    alt = np.arcsin(np.clip(sinalt, -1, 1))
    az = 180.0 + np.degrees(np.arctan2(np.sin(ha), np.cos(ha) * math.sin(phi) - np.tan(dec) * math.cos(phi)))
    return az % 360, np.degrees(alt)

# ------------------------------------------------------------- momentos
MOMENTOS = [
    (dt.datetime(2026, 12, 22, 21, 52), 'martes 22, 21:52 — fin del crepúsculo astronómico'),
    (dt.datetime(2026, 12, 23, 0, 50), 'miércoles 23, 0:50 — mitad de la noche'),
    (dt.datetime(2026, 12, 23, 3, 51), 'miércoles 23, 3:51 — empieza el crepúsculo del alba'),
]
AZ0, AZ1 = 100.0, 260.0      # del este-sudeste al oeste-sudoeste
ALT0, ALT1 = -4.0, 60.0      # un poco bajo el horizonte para dibujar el suelo
PW, PH = 1800, 720           # tamaño de cada panel en píxeles
ESC = PW / (AZ1 - AZ0)       # px por grado (igual en las dos direcciones)
PH = int((ALT1 - ALT0) * ESC)

# ------------------------------------------------------------- estrellas
estrellas = []
with open(os.path.join(DATOS, 'hygdata_v41.csv')) as f:
    for r in csv.DictReader(f):
        try:
            mag = float(r['mag'])
        except ValueError:
            continue
        if mag <= 4.6:
            estrellas.append((float(r['ra']) * 15.0, float(r['dec']), mag, r['proper']))

MARCAS = [  # AR, dec, nombre
    (193.0, -62.0, 'Saco de Carbón'),
    (186.65, -63.1, 'Cruz'),
    (219.9, -60.8, 'α Cen'),
    (210.96, -60.37, 'β Cen'),
    (263.4, -37.1, 'λ Sco'),
    (247.4, -26.4, 'Antares'),
    (95.99, -52.7, 'Canopus'),
    (101.29, -16.72, 'Sirio'),
    (273.4, -21.1, 'μ Sgr'),
]

paneles_png = []
svg = []
filas = []
for i, (local, titulo) in enumerate(MOMENTOS):
    lst = lst_deg(local)
    py, px = np.mgrid[0:PH, 0:PW]
    az = AZ0 + (px + 0.5) / ESC
    alt = ALT1 - (py + 0.5) / ESC
    ra, dec = altaz_a_radec(az, alt, lst)
    brillo = muestrear(ra, dec)
    # el mismo tratamiento que en rio_oscuro.py: contraste local, con peso donde hay franja
    fondo = gaussian_filter(brillo, sigma=60)
    contraste = np.where(fondo > 12, brillo / np.maximum(fondo, 1), 1.0)
    peso = np.clip((gaussian_filter(brillo, 25) - 15) / 45.0, 0, 1)
    g = np.clip((contraste - 0.45) / 1.0, 0, 1) ** 0.9
    g = peso * g + (1 - peso) * 0.28
    rgb = np.stack([12 + 175 * g, 14 + 172 * g, 24 + 178 * g], axis=-1)
    # extinción cerca del horizonte: la franja se apaga en los últimos grados
    ext = np.clip(alt / 12.0, 0, 1)[..., None]
    rgb = rgb * (0.35 + 0.65 * ext) + np.array([12, 14, 24]) * (1 - (0.35 + 0.65 * ext))
    suelo = alt < 0
    rgb[suelo] = [28, 26, 22]
    img = Image.fromarray(rgb.astype(np.uint8), 'RGB')
    paneles_png.append(img)
    buf = io.BytesIO(); img.save(buf, 'PNG', optimize=True)
    y_off = i * (PH + 70)
    svg.append(f'<g transform="translate(0,{y_off})">')
    svg.append(f'<image href="data:image/png;base64,{base64.b64encode(buf.getvalue()).decode()}" width="{PW}" height="{PH}"/>')
    # estrellas
    for ra_s, dec_s, mag, prop in estrellas:
        a, h = radec_a_altaz(np.array([ra_s]), np.array([dec_s]), lst)
        a, h = float(a[0]), float(h[0])
        if AZ0 <= a <= AZ1 and 0 <= h <= ALT1:
            x = (a - AZ0) * ESC; y = (ALT1 - h) * ESC
            r = max(1.3, 6.2 - 1.15 * mag)
            svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#fffae6"/>')
    # marcas
    for ra_m, dec_m, nombre in MARCAS:
        a, h = radec_a_altaz(np.array([ra_m]), np.array([dec_m]), lst)
        a, h = float(a[0]), float(h[0])
        filas.append((local.strftime('%d/%m %H:%M'), nombre, round(h, 1), round(a, 1)))
        if AZ0 <= a <= AZ1 and -30 <= h <= ALT1:
            x = (a - AZ0) * ESC; y = (ALT1 - max(h, 0)) * ESC
            if nombre == 'Saco de Carbón':
                svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="16" fill="none" stroke="#ffb15e" stroke-width="2.5"/>')
                svg.append(f'<text x="{x + 24:.1f}" y="{y - 12:.1f}" fill="#ffd9a8" font-size="24">Saco de Carbón, la cabeza: {h:.0f}° de altura</text>')
            elif h >= 0:
                svg.append(f'<text x="{x + 8:.1f}" y="{y - 8:.1f}" fill="#c9d2e6" font-size="18">{nombre}</text>')
            elif nombre == 'λ Sco':
                svg.append(f'<text x="30" y="{PH - 14}" fill="#c9b8a0" font-size="19">λ Sco, el cuerpo del ave: {h:.0f}°, bajo el horizonte</text>')
    # horizonte y puntos cardinales
    yh = ALT1 * ESC
    svg.append(f'<line x1="0" y1="{yh:.1f}" x2="{PW}" y2="{yh:.1f}" stroke="#d8c9a3" stroke-width="1.5"/>')
    for a, t in ((112.5, 'ESE'), (135, 'SE'), (157.5, 'SSE'), (180, 'S'), (202.5, 'SSO'), (225, 'SO'), (247.5, 'OSO')):
        x = (a - AZ0) * ESC
        svg.append(f'<line x1="{x:.1f}" y1="{yh - 6:.1f}" x2="{x:.1f}" y2="{yh + 6:.1f}" stroke="#d8c9a3"/>')
        svg.append(f'<text x="{x:.1f}" y="{yh + 30:.1f}" fill="#d8c9a3" font-size="20" text-anchor="middle">{t}</text>')
    for h in (15, 30, 45):
        y = (ALT1 - h) * ESC
        svg.append(f'<line x1="0" y1="{y:.1f}" x2="14" y2="{y:.1f}" stroke="#8f99ad"/><text x="20" y="{y + 6:.1f}" fill="#8f99ad" font-size="16">{h}°</text>')
    svg.append(f'<text x="{PW - 20}" y="34" fill="#f3e9d2" font-size="26" text-anchor="end">{titulo}</text>')
    svg.append('</g>')

total_h = len(MOMENTOS) * (PH + 70) - 70
cab = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{PW}" height="{total_h + 60}" viewBox="0 0 {PW} {total_h + 60}" font-family="DejaVu Sans, Helvetica, Arial, sans-serif">',
       f'<rect width="{PW}" height="{total_h + 60}" fill="#0c0e18"/>']
pie = [f'<text x="20" y="{total_h + 40}" fill="#8f99ad" font-size="17">Buenos Aires (34,6° S, 58,4° O), noche del 22 al 23/12/2026, hora local, sin refracción. Franja: textura de la Vía Láctea de Stellarium con contraste local; estrellas hasta mag 4,6 (HYG v4.1); ephem para la hora sidérea.</text>',
       '</svg>']
open(os.path.join(AQUI, 'bebedero.svg'), 'w').write('\n'.join(cab + svg + pie))

# PNG solo rasters, apilados
tira = Image.new('RGB', (PW, total_h), (12, 14, 24))
for i, im in enumerate(paneles_png):
    tira.paste(im, (0, i * (PH + 70)))
tira.save(os.path.join(AQUI, 'bebedero.png'))

# tabla hora por hora
with open(os.path.join(AQUI, 'bebedero_tabla.csv'), 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['hora_local', 'objeto', 'altura_grados', 'acimut_grados'])
    t = dt.datetime(2026, 12, 22, 20, 0)
    while t <= dt.datetime(2026, 12, 23, 6, 0):
        lst = lst_deg(t)
        for ra_m, dec_m, nombre in MARCAS[:5] + [MARCAS[8]]:
            a, h = radec_a_altaz(np.array([ra_m]), np.array([dec_m]), lst)
            w.writerow([t.strftime('%d/%m %H:%M'), nombre, f'{float(h[0]):.1f}', f'{float(a[0]):.1f}'])
        t += dt.timedelta(minutes=30)

for fila in filas:
    print(*fila, sep='\t')
