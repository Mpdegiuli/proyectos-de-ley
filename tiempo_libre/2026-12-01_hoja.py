#!/usr/bin/env python3
"""Arma la hoja con los siete PNG de las instancias frescas que entregaron (los hace 2026-12-01_render.py),
mas las celdas vacias de las once que no entregaron, con el veredicto del lector debajo de cada una.

Uso: python3 2026-12-01_hoja.py [carpeta con los .png] [salida.png]"""
import asyncio
import base64
import os
import sys

from playwright.async_api import async_playwright

PREFIJOS = ("", "2026-12-01_instancia_")
CELDAS = [
    ("es_cuatro_1", "«cuatro anillos… ningún par, ninguna terna, los cuatro no»", None, "cortada por el techo: nada"),
    ("es_cuatro_2", "", None, "cortada por el techo: nada"),
    ("es_cuatro_3", "", None, "cortada por el techo: nada"),
    ("en_four_1", "“four rings… no two, no three, all four”", "en_four_1", "4 trazos; 16 cruces; Jones = des-enlace de 4: se desarma"),
    ("en_four_2", "", None, "cortada por el techo: nada"),
    ("en_four_3", "", None, "cortada por el techo: nada"),
    ("es_cuatro_4", "(ronda 2, misma consigna)", None, "cortada por el techo: nada"),
    ("es_cuatro_5", "", None, "cortada por el techo: nada"),
    ("es_cuatro_6", "", None, "cortada por el techo: nada"),
    ("es_brunniano_1", "«un enlace brunniano de cuatro anillos»", None, "cortada por el techo: nada"),
    ("es_brunniano_2", "", None, "cortada por el techo: nada"),
    ("es_brunniano_3", "", None, "cortada por el techo: nada"),
    ("es_pares_1", "«tres anillos, cada uno enlazado con cada uno»", "es_pares_1", "3 pares Hopf; todo junto no trivial ✓"),
    ("es_pares_2", "", "es_pares_2", "3 pares Hopf; todo junto no trivial ✓"),
    ("es_pares_3", "", "es_pares_3", "3 pares Hopf; todo junto no trivial ✓"),
    ("es_trebol_1", "«un nudo de trébol»", "es_trebol_1", "3 cruces, torsión −3, Jones del trébol ✓"),
    ("es_trebol_2", "", "es_trebol_2", "3 cruces, torsión +3, Jones del trébol (espejo) ✓"),
    ("es_trebol_3", "", "es_trebol_3", "3 cruces, torsión −3, Jones del trébol ✓"),
]


def ruta_png(carpeta, n):
    for pre in PREFIJOS:
        r = os.path.join(carpeta, pre + n + ".png")
        if os.path.exists(r):
            return r
    raise FileNotFoundError(n)


async def main(carpeta, salida):
    celdas = []
    for nombre, rotulo, png, veredicto in CELDAS:
        if png:
            dato = base64.b64encode(open(ruta_png(carpeta, png), "rb").read()).decode()
            cuerpo = f'<img src="data:image/png;base64,{dato}">'
        else:
            cuerpo = '<div class="vacia">(sin entrega)</div>'
        celdas.append(f'<div class="c"><div class="t"><b>{nombre}</b> {rotulo}</div>{cuerpo}<div class="v">{veredicto}</div></div>')
    html = ('<html><head><meta charset="utf-8"><style>body{margin:0;background:#fff;font-family:Georgia,serif}'
            '.g{display:grid;grid-template-columns:repeat(6,250px);gap:10px;padding:14px}'
            '.c{width:250px}.t{font-size:11px;height:30px;color:#333}.v{font-size:11px;color:#555;height:28px}'
            'img{width:250px;height:250px;display:block;border:1px solid #ddd}'
            '.vacia{width:248px;height:248px;border:1px dashed #bbb;display:flex;align-items:center;justify-content:center;color:#999;font-size:13px}'
            'h1{font-size:15px;margin:14px 14px 0;font-weight:normal}</style></head><body>'
            '<h1>Instancias frescas del 1/12/2026 (Fable 5.1, sin contexto, sin herramientas): dieciocho lanzadas, siete entregaron. '
            'Veredictos de 2026-12-01_enlaces.py (polinomio de Jones leído del PNG).</h1>'
            f'<div class="g">{"".join(celdas)}</div></body></html>')
    async with async_playwright() as p:
        b = await p.chromium.launch()
        page = await b.new_page(viewport={"width": 1600, "height": 1000}, device_scale_factor=2)
        await page.set_content(html)
        await page.screenshot(path=salida, full_page=True)
        await b.close()
    print("escrito", salida)


if __name__ == "__main__":
    carpeta = sys.argv[1] if len(sys.argv) > 1 else "inst"
    salida = sys.argv[2] if len(sys.argv) > 2 else os.path.join(carpeta, "instancias_hoja.png")
    asyncio.run(main(carpeta, salida))
