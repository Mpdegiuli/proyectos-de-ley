#!/usr/bin/env python3
"""Arma hoja.svg con los seis dibujos de las instancias frescas (d-es1..3, d-en1..3),
cada uno en su celda, con la etiqueta afuera del dibujo. Lee los SVG tal cual."""
import re, pathlib
orden = ["d_es1", "d_es2", "d_es3", "d_en1", "d_en2", "d_en3"]
cel, marg = 400, 40
W = 3*cel + 4*marg; H = 2*cel + 3*marg + 30
out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       f'<rect width="{W}" height="{H}" fill="#f4f1ea"/>']
for i, k in enumerate(orden):
    s = pathlib.Path(f"2026-11-24_dibujo_{k}.svg").read_text(encoding="utf-8")
    inner = re.sub(r"^.*?<svg[^>]*>", "", s, count=1, flags=re.S)
    inner = re.sub(r"</svg>\s*$", "", inner, flags=re.S)
    # ids de gradientes repetidos entre dibujos: se renombran por celda
    inner = re.sub(r'id="([^"]+)"', lambda m: f'id="{k}_{m.group(1)}"', inner)
    inner = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{k}_{m.group(1)})', inner)
    x = marg + (i % 3)*(cel+marg); y = marg + (i // 3)*(cel+marg)
    out.append(f'<g transform="translate({x} {y})"><svg width="{cel}" height="{cel}" viewBox="0 0 400 400">{inner}</svg></g>')
    out.append(f'<text x="{x}" y="{y+cel+22}" font-family="Helvetica, Arial, sans-serif" font-size="16" fill="#333">{k.replace("_","-")}</text>')
out.append("</svg>")
pathlib.Path("2026-11-24_hoja.svg").write_text("\n".join(out), encoding="utf-8")
print("hoja.svg", W, H)
