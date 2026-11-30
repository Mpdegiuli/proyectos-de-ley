#!/usr/bin/env python3
"""Renderiza uno o mas SVG a PNG (escala 2) con el Chromium de Playwright, cada uno en su propia pagina.
Uso: python3 2026-11-29_render.py archivo1.svg [archivo2.svg ...]; escribe archivo1.png al lado.
Lo use para las cuatro versiones propias (anillos_*.svg); las instancias las renderiza 2026-11-29_hoja.py."""
import asyncio, sys, os
from playwright.async_api import async_playwright
async def main(paths):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for path in paths:
            svg = open(path).read()
            page = await b.new_page(viewport={"width": 1700, "height": 600}, device_scale_factor=2)
            await page.set_content(f'<html><body style="margin:0;background:#fff">{svg}</body></html>')
            el = await page.query_selector("svg")
            out = os.path.splitext(path)[0] + ".png"
            await el.screenshot(path=out)
            print("->", out)
            await page.close()
        await b.close()
asyncio.run(main(sys.argv[1:]))
