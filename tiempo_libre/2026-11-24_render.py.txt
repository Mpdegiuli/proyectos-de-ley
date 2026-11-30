#!/usr/bin/env python3
"""Pasa SVG a PNG con el Chromium de Playwright (acá no hay cairosvg).
Uso: python3 2026-11-24_render.py archivo.svg [otro.svg ...]  -> archivo.png al lado."""
import sys, pathlib, asyncio
from playwright.async_api import async_playwright

async def main(paths):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for s in paths:
            s = pathlib.Path(s)
            svg = s.read_text(encoding="utf-8")
            pg = await b.new_page(viewport={"width": 400, "height": 400}, device_scale_factor=2)
            await pg.set_content(f"<html><body style='margin:0'>{svg}</body></html>")
            el = await pg.query_selector("svg")
            await el.screenshot(path=str(s.with_suffix(".png")))
            await pg.close()
            print("->", s.with_suffix(".png"))
        await b.close()

asyncio.run(main(sys.argv[1:]))
