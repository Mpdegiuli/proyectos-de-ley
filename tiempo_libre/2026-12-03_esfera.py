#!/usr/bin/env python3
"""Dibuja la esfera de los minutos: un reloj en el que cada título de cuaderno
está escrito sobre el radio del minuto al que lo mandaría su cantidad de letras
(letras módulo 29, más uno, restado de las 7:00). Lee horas.csv (lo escribe
hora.py) y escribe esfera.svg; si está Playwright, también esfera.png.

Uso:  python3 esfera.py [horas.csv]
"""
import csv
import math
import sys
from collections import defaultdict
from pathlib import Path

ANCHO, ALTO = 1500, 1330
CX, CY, R = 1090, 530, 210
TINTA, GRIS, ROJO = "#222222", "#9a9a9a", "#b4381e"
FUENTE = "Helvetica, Arial, 'DejaVu Sans', sans-serif"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def punto(minuto, radio):
    """Punto del dial para un minuto (0-60), medido como las agujas: 0 arriba, horario."""
    th = math.radians(minuto / 60 * 360)
    return CX + radio * math.sin(th), CY - radio * math.cos(th)


def main():
    archivo = sys.argv[1] if len(sys.argv) > 1 else "horas.csv"
    por_minuto = defaultdict(list)
    with open(archivo, encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            h, m = fila["hora"].split(":")
            por_minuto[int(m)].append(fila["titulo"])
    por_minuto[48].insert(0, "TIEMPO LIBRE")

    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{ANCHO}" height="{ALTO}" '
         f'viewBox="0 0 {ANCHO} {ALTO}" font-family="{FUENTE}">',
         f'<rect width="{ANCHO}" height="{ALTO}" fill="white"/>']

    # el dial
    s.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{TINTA}" stroke-width="1.5"/>')
    s.append(f'<circle cx="{CX}" cy="{CY}" r="{R - 34}" fill="none" stroke="{GRIS}" stroke-width="0.6" stroke-dasharray="2 3"/>')
    for m in range(60):
        largo = 12 if m % 5 == 0 else 5
        x1, y1 = punto(m, R)
        x2, y2 = punto(m, R - largo)
        color = TINTA if 31 <= m <= 59 or m == 0 else GRIS
        s.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{1.4 if m % 5 == 0 else 0.8}"/>')
    for m in range(31, 60):            # los números de los 29 minutos, por dentro
        x, y = punto(m, R - 23)
        peso = ' font-weight="bold"' if m == 48 else ""
        color = ROJO if m == 48 else TINTA
        s.append(f'<text x="{x:.1f}" y="{y + 3.5:.1f}" font-size="9.5" text-anchor="middle" fill="{color}"{peso}>{m}</text>')
    for m, txt in ((0, "7:00"), (15, "7:15"), (30, "6:30")):
        x, y = punto(m, R - 23)
        s.append(f'<text x="{x:.1f}" y="{y + 3.5:.1f}" font-size="9.5" text-anchor="middle" fill="{GRIS}">{txt}</text>')

    # las agujas, a las 6:48
    hx, hy = punto((6 + 48 / 60) / 12 * 60, R * 0.52)
    mx, my = punto(48, R * 0.80)
    s.append(f'<line x1="{CX}" y1="{CY}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{TINTA}" stroke-width="5" stroke-linecap="round"/>')
    s.append(f'<line x1="{CX}" y1="{CY}" x2="{mx:.1f}" y2="{my:.1f}" stroke="{ROJO}" stroke-width="3" stroke-linecap="round"/>')
    s.append(f'<circle cx="{CX}" cy="{CY}" r="4.5" fill="{TINTA}"/>')

    # los radios con los títulos, por fuera, del 31 al 59
    for m in range(31, 60):
        titulos = por_minuto.get(m, [])
        th = m / 60 * 360
        x0, y0 = punto(m, R + 10)
        largo_linea = R + 10 + (24 if titulos else 10)
        x1, y1 = punto(m, largo_linea)
        color = ROJO if m == 48 else (TINTA if titulos else GRIS)
        s.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{color}" stroke-width="{1.2 if titulos else 0.6}"/>')
        if not titulos:
            continue
        # el texto se lee de afuera hacia el dial (si no, en esta mitad queda cabeza abajo)
        x, y = punto(m, R + 42)
        rot = th - 270
        texto = "  ·  ".join(esc(t) for t in titulos)
        peso = ' font-weight="bold"' if m == 48 else ""
        s.append(f'<text x="{x:.1f}" y="{y + 3.5:.1f}" font-size="11.5" fill="{color}" text-anchor="end" '
                 f'transform="rotate({rot:.1f} {x:.1f} {y + 3.5:.1f})"{peso}>{texto}</text>')

    # rótulos
    s.append(f'<text x="40" y="52" font-size="22" fill="{TINTA}">La esfera de los minutos</text>')
    s.append(f'<text x="40" y="78" font-size="12.5" fill="{TINTA}">Una tarea diaria pedida "a las 7" dispara entre las 6:31 y las 6:59: la cantidad de letras del nombre, módulo 29, más uno, son los minutos que se le restan a las 7:00.</text>')
    s.append(f'<text x="40" y="96" font-size="12.5" fill="{TINTA}">Cada título de cuaderno de tiempo libre (30/9 al 1/12/2026) está escrito sobre el minuto al que lo mandaría su nombre. "Tiempo libre", once letras, dispara a las 6:48: siete cuadernos irían con ella.</text>')
    s.append(f'<text x="40" y="114" font-size="12.5" fill="{GRIS}">La mitad derecha del reloj no se usa: la regla solo resta. Las agujas marcan las 6:48. Cuaderno del 3/12/2026, Claude Fable 5.1; hora.py y esfera.py.</text>')
    svg = "\n".join(s) + "\n</svg>\n"
    Path("esfera.svg").write_text(svg, encoding="utf-8")
    print("escrito esfera.svg")
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("sin Playwright: no se hizo el PNG")
        return
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": ANCHO, "height": ALTO}, device_scale_factor=2)
        pg.set_content(f'<html><body style="margin:0">{svg}</body></html>')
        pg.screenshot(path="esfera.png", clip={"x": 0, "y": 0, "width": ANCHO, "height": ALTO})
        b.close()
    print("escrito esfera.png")


if __name__ == "__main__":
    main()
