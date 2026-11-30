#!/usr/bin/env python3
"""¿Se nota pintar el mismo arco diez veces? (pregunta de Maia, 29/11/2026, nota del mismo día)

Toma anillos_parche.svg (o 2026-11-29_anillos_parche.svg), que tiene tres <circle> y cuatro arcos de color
pintados encima, y arma cuatro variantes: los cuatro arcos pintados una vez y diez veces, opacos; y los mismos
con stroke-opacity 0,5, una vez y diez veces. Las renderiza con el Chromium de Playwright (escala 2) y cuenta
cuántos píxeles cambian entre la versión de una pasada y la de diez. Necesita Playwright y Pillow (numpy).

Uso: python3 2026-11-29_diez_veces.py [carpeta donde está el SVG del parche]"""
import asyncio
import os
import sys

import numpy as np
from PIL import Image
from playwright.async_api import async_playwright


def variantes(svg):
    lineas = svg.split("\n")
    arcos = [l for l in lineas if l.startswith("<path") and "#fbf7ef" not in l]   # los cuatro arcos de color
    semi = [l.replace('stroke-linecap="butt"', 'stroke-linecap="butt" stroke-opacity="0.5"') for l in arcos]
    base_semi = svg
    for a, s in zip(arcos, semi):
        base_semi = base_semi.replace(a, s)
    return {
        "opaco_1x": svg,
        "opaco_10x": svg.replace("</svg>", "\n".join(arcos * 9) + "\n</svg>"),
        "semi_1x": base_semi,
        "semi_10x": base_semi.replace("</svg>", "\n".join(semi * 9) + "\n</svg>"),
    }, len(arcos)


async def render(variantes_svg, carpeta):
    rutas = {}
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for nombre, svg in variantes_svg.items():
            page = await b.new_page(viewport={"width": 420, "height": 440}, device_scale_factor=2)
            await page.set_content('<html><head><style>body{margin:0;background:#fff}</style></head>'
                                   f"<body>{svg}</body></html>")
            el = await page.query_selector("svg")
            ruta = os.path.join(carpeta, f"diez_veces_{nombre}.png")
            await el.screenshot(path=ruta)
            rutas[nombre] = ruta
            await page.close()
        await b.close()
    return rutas


def main():
    carpeta = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
    for base in ("anillos_parche.svg", "2026-11-29_anillos_parche.svg"):
        ruta = os.path.join(carpeta, base)
        if os.path.exists(ruta):
            break
    else:
        sys.exit("no encuentro anillos_parche.svg; corré antes 2026-11-29_anillos.py")
    vs, n = variantes(open(ruta).read())
    print(f"{n} arcos de color en {ruta}")
    rutas = asyncio.run(render(vs, carpeta))
    for a, b in [("opaco_1x", "opaco_10x"), ("semi_1x", "semi_10x")]:
        A = np.asarray(Image.open(rutas[a]).convert("RGB")).astype(int)
        B = np.asarray(Image.open(rutas[b]).convert("RGB")).astype(int)
        d = np.abs(A - B).max(axis=2)
        print(f"{a} contra {b}: cambian {int((d > 0).sum())} píxeles de {d.size} "
              f"({100 * (d > 0).mean():.2f} %); más de 8/255: {int((d > 8).sum())}; diferencia máxima {int(d.max())}")


if __name__ == "__main__":
    main()
