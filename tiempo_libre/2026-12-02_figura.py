#!/usr/bin/env python3
"""Figura del cuaderno del 2/12/2026: el cielo sobre el sitio de Mars 3 ese día y la
parte del panorama que llegó.

Arriba: el camino del sol en el cielo de 45° S, 202° E el sol marciano del
2/12/1971, visto mirando al norte (en el hemisferio sur el sol pasa por el norte),
con el momento del aterrizaje (13:52 UTC, 15:50 hora solar local) marcado.
Abajo: el panorama planeado (500 x 6.000 píxeles, 360°, según Perminov) a escala,
y la franja de ~70 líneas que llegó, con una lupa para que se vea.

Escribe 2026-12-02_cuatro_grados.svg y, si hay Playwright con Chromium, el PNG.
Usa las funciones de 2026-12-02_hora_en_ptolemaeus.py (mismo directorio).
"""
import importlib.util
import math
import os
import sys
from datetime import datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("hora", os.path.join(AQUI, "2026-12-02_hora_en_ptolemaeus.py"))
hora = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hora)

LAT, LON = -45.0445, 202.0193
ATERRIZAJE = datetime(1971, 12, 2, 13, 52, tzinfo=timezone.utc)
SOL = 1.0274912517 * 24  # horas terrestres de un sol marciano

# Camino del sol cada 5 minutos a lo largo de ese sol marciano
puntos = []
for k in range(0, 24 * 12 + 1):
    dt = ATERRIZAJE - timedelta(hours=SOL / 2) + timedelta(hours=k * SOL / (24 * 12))
    r = hora.mars(dt, LON, LAT)
    puntos.append((r["ltst"], r["az"], r["alt"]))
r0 = hora.mars(ATERRIZAJE, LON, LAT)

W, H = 900, 600
# --- panel de arriba: cielo mirando al norte ---
cx, horiz, top = 450, 250, 40
esc_x = 300 / 90.0  # píxeles por grado de acimut (hacia el este, derecha)
esc_y = 200 / 90.0  # píxeles por grado de altura


def xy(az, alt):
    s = az if az <= 180 else az - 360  # acimut con signo desde el norte; este positivo
    return cx + s * esc_x, horiz - alt * esc_y


svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif" font-size="13">',
       f'<rect width="{W}" height="{H}" fill="#fbf8f2"/>',
       # cielo
       f'<rect x="60" y="{top}" width="780" height="{horiz - top}" fill="#f1e9dc"/>',
       f'<rect x="60" y="{horiz}" width="780" height="36" fill="#c9a37a"/>',
       f'<line x1="60" y1="{horiz}" x2="840" y2="{horiz}" stroke="#5a4634" stroke-width="1.2"/>']
# puntos cardinales
for az, nombre in [(90, "E"), (0, "N"), (270, "O")]:
    x, _ = xy(az, 0)
    svg.append(f'<text x="{x:.0f}" y="{horiz + 26}" text-anchor="middle" fill="#3b2f24" font-size="14" font-weight="bold">{nombre}</text>')
for az in (45, 315):
    x, _ = xy(az, 0)
    svg.append(f'<text x="{x:.0f}" y="{horiz + 26}" text-anchor="middle" fill="#6a584a" font-size="11">{"NE" if az == 45 else "NO"}</text>')
# alturas de referencia
for alt in (30, 60):
    _, y = xy(0, alt)
    svg.append(f'<line x1="60" y1="{y:.0f}" x2="840" y2="{y:.0f}" stroke="#d8ccb8" stroke-width="0.8" stroke-dasharray="3 4"/>')
    svg.append(f'<text x="64" y="{y - 3:.0f}" fill="#8a7765" font-size="10">{alt}°</text>')
# camino del sol (solo la parte sobre el horizonte)
camino = [(xy(az, alt)) for (_, az, alt) in puntos if alt > 0]
d = "M " + " L ".join(f"{x:.1f},{y:.1f}" for x, y in camino)
svg.append(f'<clipPath id="cielo"><rect x="60" y="{top}" width="780" height="{horiz - top}"/></clipPath>')
svg.append(f'<path d="{d}" fill="none" stroke="#b5651d" stroke-width="2" clip-path="url(#cielo)"/>')
# marcas de hora local cada dos horas
for (t, az, alt) in puntos:
    hh = int(t)
    mm = int(round((t - hh) * 60))
    if alt > 0 and mm == 0 and hh % 2 == 0:
        x, y = xy(az, alt)
        if abs(x - xy(r0["az"], r0["alt"])[0]) < 30:
            continue  # no tapar el sol del aterrizaje
        svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.5" fill="#b5651d"/>')
        svg.append(f'<text x="{x:.1f}" y="{y - 8:.1f}" text-anchor="middle" fill="#7a4a1a" font-size="10">{hh:02d}:00</text>')
# el sol al aterrizar
x0, y0 = xy(r0["az"], r0["alt"])
svg.append(f'<circle cx="{x0:.1f}" cy="{y0:.1f}" r="9" fill="#f4c542" stroke="#8a5a10" stroke-width="1.5"/>')
svg.append(f'<text x="{x0 + 14:.1f}" y="{y0 + 22:.1f}" fill="#3b2f24" font-size="12">aterrizaje: 13:52 UTC · {hora.hhmm(r0["ltst"])} hora solar local</text>')
svg.append(f'<text x="{x0 + 14:.1f}" y="{y0 + 38:.1f}" fill="#3b2f24" font-size="12">altura del sol {r0["alt"]:.0f}°, acimut {r0["az"]:.0f}° (ONO)</text>')
svg.append(f'<text x="60" y="{top - 12}" fill="#3b2f24" font-size="15" font-weight="bold">El cielo sobre el sitio de Mars 3 (45° S, 202° E) el 2 de diciembre de 1971, mirando al norte</text>')
svg.append(f'<text x="60" y="{top + 16}" fill="#6a584a" font-size="11">Ls = {r0["ls"]:.0f}° (verano austral); el sol salió por el ESE, pasó por el norte a {max(p[2] for p in puntos):.0f}° y se puso por el OSO. Sin polvo: así era el cielo detrás del polvo.</text>')

# --- panel de abajo: el panorama ---
py, ph = 380, 50  # 6000 x 500 → 12:1; 600 px de ancho → 50 de alto
px = 150
svg.append(f'<text x="60" y="{py - 40}" fill="#3b2f24" font-size="15" font-weight="bold">El panorama planeado y lo que llegó</text>')
svg.append(f'<text x="60" y="{py - 20}" fill="#6a584a" font-size="11">Panorama circular de 500 × 6.000 píxeles (360°), a transmitir en una sesión de 18–23 minutos (Perminov, 1999). A escala:</text>')
svg.append(f'<rect x="{px}" y="{py}" width="600" height="{ph}" fill="#e6ded0" stroke="#5a4634" stroke-width="1"/>')
for deg in (0, 90, 180, 270, 360):
    x = px + 600 * deg / 360
    svg.append(f'<line x1="{x:.1f}" y1="{py + ph}" x2="{x:.1f}" y2="{py + ph + 6}" stroke="#5a4634"/>')
    svg.append(f'<text x="{x:.1f}" y="{py + ph + 18}" text-anchor="middle" fill="#5a4634" font-size="10">{deg}°</text>')
# la franja que llegó: 70 a 79 líneas de 6000 → 4,2° a 4,7°
lineas = 72
ancho_deg = 360 * lineas / 6000
fx = px + 20
fw = 600 * ancho_deg / 360
svg.append(f'<rect x="{fx:.1f}" y="{py}" width="{fw:.1f}" height="{ph}" fill="#8c8c8c"/>')
svg.append(f'<text x="{fx + fw / 2:.1f}" y="{py - 5}" text-anchor="middle" fill="#3b2f24" font-size="10">lo que llegó</text>')
# lupa
lx, ly, lw, lh = 150, 470, 180, 90  # la franja de 4,3° ampliada 25 veces en ancho
svg.append(f'<line x1="{fx:.1f}" y1="{py + ph}" x2="{lx}" y2="{ly}" stroke="#8a7765" stroke-width="0.8" stroke-dasharray="2 3"/>')
svg.append(f'<line x1="{fx + fw:.1f}" y1="{py + ph}" x2="{lx + lw}" y2="{ly}" stroke="#8a7765" stroke-width="0.8" stroke-dasharray="2 3"/>')
svg.append(f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" fill="#8c8c8c" stroke="#5a4634"/>')
# líneas de barrido verticales (72), como las de un telefotómetro que gira
for i in range(lineas):
    x = lx + lw * (i + 0.5) / lineas
    g = 120 + int(25 * math.sin(i * 1.7) + 15 * math.cos(i * 0.4))
    svg.append(f'<line x1="{x:.2f}" y1="{ly}" x2="{x:.2f}" y2="{ly + lh}" stroke="rgb({g},{g},{g})" stroke-width="{lw / lineas:.2f}"/>')
svg.append(f'<text x="{lx}" y="{ly + lh + 16}" fill="#3b2f24" font-size="11">≈ 70 líneas de barrido ≈ 4° de horizonte (ampliado 25× a lo ancho; los grises son inventados)</text>')
# el disco del sol a la misma escala de la lupa: 0,35° de 4,3° → 8 % del ancho
sw = lw * 0.35 / ancho_deg
svg.append(f'<circle cx="{lx + lw + 60:.1f}" cy="{ly + lh / 2:.1f}" r="{sw / 2:.1f}" fill="#f4c542" stroke="#8a5a10"/>')
svg.append(f'<text x="{lx + lw + 80:.1f}" y="{ly + lh / 2 + 4:.1f}" fill="#3b2f24" font-size="11">el disco del sol visto desde Marte (0,35°), a la misma escala</text>')
svg.append(f'<text x="{lx + lw + 80:.1f}" y="{ly + lh / 2 + 22:.1f}" fill="#6a584a" font-size="10">un puño con el brazo estirado tapa unos 10°; la franja, menos de la mitad</text>')
svg.append(f'<text x="60" y="{H - 10}" fill="#8a7765" font-size="9">Hora y sol: Allison y McEwen (2000). Panorama y sesión: Perminov, The Difficult Road to Mars (NASA, 1999). Líneas recibidas: 70 (Wikipedia) o 79 (RFE/RL, 2020). Reconstrucción, no dato.</text>')
svg.append('</svg>')

salida = os.path.join(AQUI, "2026-12-02_cuatro_grados.svg")
with open(salida, "w", encoding="utf-8") as f:
    f.write("\n".join(svg))
print("escrito", salida)

try:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=2)
        pg.set_content("<html><body style='margin:0'>" + "\n".join(svg) + "</body></html>")
        pg.locator("svg").screenshot(path=salida[:-4] + ".png", timeout=60000, animations="disabled")
        b.close()
    print("escrito", salida[:-4] + ".png")
except Exception as e:  # sin Playwright queda el SVG
    print("sin PNG:", e)
