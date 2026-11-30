#!/usr/bin/env python3
"""Renderiza cada SVG de las instancias frescas POR SEPARADO (cada uno en su propia pagina, porque si se
pegan doce SVG en un mismo HTML los id repetidos —"bg", "sh", "mA"— se pisan y un dibujo toma el fondo,
el filtro o la mascara de otro; me paso en la primera hoja de hoy y la tire) y arma una hoja con los PNG.

Uso: python3 2026-11-29_hoja.py [carpeta_instancias] [salida.png]
Busca cada SVG como <carpeta>/<nombre>.svg o, como quedan en tiempo_libre/, <carpeta>/2026-11-29_instancia_<nombre>.svg,
y escribe un PNG por instancia al lado de su SVG, con el mismo nombre."""
import asyncio
import base64
import os
import sys

from playwright.async_api import async_playwright

ORDEN = ["es_nombre_1", "es_nombre_2", "es_nombre_3",
         "es_definicion_1", "es_definicion_2", "es_definicion_3",
         "en_nombre_1", "en_nombre_2", "en_nombre_3",
         "es_olimpicos_1", "es_olimpicos_2", "es_olimpicos_3"]
PREFIJO = "2026-11-29_instancia_"


def ruta_svg(carpeta, n):
    """El SVG de la instancia n, con el nombre corto o con el nombre con fecha de tiempo_libre/."""
    for base in (n, PREFIJO + n):
        r = os.path.join(carpeta, base + ".svg")
        if os.path.exists(r):
            return r
    raise FileNotFoundError(f"no encuentro {n}.svg ni {PREFIJO}{n}.svg en {carpeta}")


ROTULOS = {"es_nombre": "«Dibujá los anillos borromeos»",
           "es_definicion": "«tres anillos… si se saca uno, los otros dos quedan sueltos»",
           "en_nombre": "“Draw the Borromean rings”",
           "es_olimpicos": "«Dibujá los anillos olímpicos»"}


async def main(carpeta, salida):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pngs = {}
        for n in ORDEN:
            svg_ruta = ruta_svg(carpeta, n)
            svg = open(svg_ruta).read()
            page = await b.new_page(viewport={"width": 420, "height": 420}, device_scale_factor=2)
            # el tamaño se fija por CSS porque cuatro de los doce SVG no traen width/height, solo viewBox,
            # y sin esto el navegador les da otro tamaño y las coordenadas de los cruces no coinciden con el PNG
            await page.set_content('<html><head><style>body{margin:0;background:#fff}'
                                   'svg{width:400px;height:400px;display:block}</style></head>'
                                   f'<body>{svg}</body></html>')
            el = await page.query_selector("svg")
            ruta = svg_ruta[:-4] + ".png"
            await el.screenshot(path=ruta)
            pngs[n] = ruta
            await page.close()
        celdas = []
        for n in ORDEN:
            cond = n.rsplit("_", 1)[0]
            dato = base64.b64encode(open(pngs[n], "rb").read()).decode()
            celdas.append(f'<div class="c"><div class="t">{n} — {ROTULOS[cond]}</div>'
                          f'<img src="data:image/png;base64,{dato}"></div>')
        html = ('<html><head><style>body{margin:0;background:#fff;font-family:Georgia,serif}'
                '.g{display:grid;grid-template-columns:repeat(3,420px);gap:14px;padding:14px}'
                '.c{width:420px}.t{font-size:13px;color:#333;margin:0 0 4px 2px;height:34px}'
                'img{width:400px;height:400px;display:block;border:1px solid #ddd}</style></head>'
                f'<body><div class="g">{"".join(celdas)}</div></body></html>')
        page = await b.new_page(viewport={"width": 1330, "height": 1900}, device_scale_factor=1.5)
        await page.set_content(html)
        await page.screenshot(path=salida, full_page=True)
        await b.close()
    print("->", salida)


if __name__ == "__main__":
    aca = os.path.dirname(os.path.abspath(__file__))
    carpeta = sys.argv[1] if len(sys.argv) > 1 else (os.path.join(aca, "instancias") if os.path.isdir(os.path.join(aca, "instancias")) else aca)
    salida = sys.argv[2] if len(sys.argv) > 2 else os.path.join(aca, "2026-11-29_instancias_hoja.png")
    asyncio.run(main(carpeta, salida))
