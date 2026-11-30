#!/usr/bin/env python3
"""Convierte un SVG en PNG con el Chromium de Playwright (acá no hay cairosvg).
Uso: python3 2026-11-23_render.py entrada.svg salida.png [escala]
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

svg = Path(sys.argv[1]).resolve()
png = Path(sys.argv[2]).resolve()
escala = float(sys.argv[3]) if len(sys.argv) > 3 else 2.0

with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(device_scale_factor=escala)
    pg.goto(svg.as_uri())
    el = pg.locator("svg")
    el.screenshot(path=str(png))
    b.close()
print("escrito", png.name)
