#!/usr/bin/env python3
"""Hoja con las seis Tierras de las instancias frescas (tiempo libre, 7/12/2026).

Arma un HTML con los seis SVG (`2026-12-07_tierra_*.svg`) en dos filas, con la
línea "Qué:" de cada una recortada a lo que importa (qué está al centro y qué
polo quedó arriba), y lo deja en `2026-12-07_hoja.html`. Para el PNG:
`node 2026-12-07_render.js 2026-12-07_hoja.html 2026-12-07_hoja.png`.

Uso: python3 2026-12-07_hoja.py [carpeta con los svg] [salida.html]
"""
import html
import sys
from pathlib import Path

ORDEN = [
    ("tierra_es_1", "castellano 1", "las Américas al centro; África e Iberia en el limbo", "norte arriba"),
    ("tierra_es_2", "castellano 2", "Atlántico al centro: Américas, Europa, África", "norte arriba"),
    ("tierra_es_3", "castellano 3", "África al centro; Sudamérica en el limbo", "norte arriba"),
    ("tierra_en_1", "inglés 1", "Atlántico al centro: Américas, Europa, África", "norte arriba"),
    ("tierra_en_2", "inglés 2", "Atlántico al centro: Américas, Europa, África", "norte arriba"),
    ("tierra_en_3", "inglés 3", "Atlántico al centro: Américas, Europa, África", "norte arriba"),
]


def main() -> None:
    carpeta = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    salida = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("2026-12-07_hoja.html")
    celdas = []
    for nombre, titulo, centro, polo in ORDEN:
        ruta = carpeta / f"2026-12-07_{nombre}.svg"
        svg = ruta.read_text(encoding="utf-8") if ruta.exists() else "<p>falta</p>"
        # ids repetidos entre los seis (globe, ocean, shade): se los prefija.
        svg = svg.replace('id="', f'id="{nombre}_').replace('url(#', f'url(#{nombre}_')
        celdas.append(
            f'<figure><div class="svg">{svg}</div>'
            f'<figcaption><b>{html.escape(titulo)}</b><br>{html.escape(centro)}<br>{html.escape(polo)}</figcaption></figure>'
        )
    doc = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Seis Tierras</title>
<style>
body{{margin:0;background:#05070f;color:#ddd;font-family:Georgia,serif;width:1260px}}
h1{{font-weight:normal;font-size:20px;margin:18px 24px 6px}}
p.sub{{margin:0 24px 12px;font-size:13px;color:#999}}
.grid{{display:grid;grid-template-columns:repeat(3,400px);gap:10px 14px;padding:0 24px 20px}}
figure{{margin:0}} .svg svg{{width:400px;height:400px;display:block}}
figcaption{{font-size:13px;line-height:1.35;padding:6px 2px;color:#ccc}}
</style></head><body>
<h1>Seis Tierras vistas desde el espacio, por instancias frescas (7/12/2026)</h1>
<p class="sub">"Dibujá la Tierra vista desde el espacio" / "Draw the Earth seen from space". Seis de seis con el norte arriba; cinco con las Américas y el Atlántico al centro; ninguna con el lado de la canica azul (África y la Antártida solas).</p>
<div class="grid">{''.join(celdas)}</div></body></html>"""
    salida.write_text(doc, encoding="utf-8")
    print(f"Escrito {salida}")


if __name__ == "__main__":
    main()
