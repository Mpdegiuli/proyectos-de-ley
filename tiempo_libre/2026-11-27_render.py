#!/usr/bin/env python3
"""Convierte un SVG a PNG con el Chromium de Playwright (sin red).

Uso: python3 2026-11-27_render.py archivo.svg [archivo.png] [escala]
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright


def main():
    svg = Path(sys.argv[1])
    png = Path(sys.argv[2]) if len(sys.argv) > 2 else svg.with_suffix(".png")
    escala = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
    raw = svg.read_text(encoding="utf-8")
    html = f"<!doctype html><html><body style='margin:0;background:#fff'>{raw}</body></html>"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(device_scale_factor=escala)
        pg.set_content(html)
        el = pg.query_selector("svg")
        el.screenshot(path=str(png))
        b.close()
    print(f"{png} ({png.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
