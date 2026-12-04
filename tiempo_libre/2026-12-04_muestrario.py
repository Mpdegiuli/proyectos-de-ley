#!/usr/bin/env python3
"""El muestrario: escribe muestrario.svg (y, si hay cairosvg o playwright,
muestrario.png) a partir de colores_con_nombre.csv.

Tres tiras:
  1. Los 25 claros de arriba de rgb.txt (los de las muestras de Sinclair Paints,
     1989), con su nombre; marcado el único que alguna casa escribió.
  2. Los nombres que las casas sí escriben, con el ancho proporcional a los
     dibujos en que aparecen.
  3. Cuatro maneras de decir oro sin oro: la palabra (gold, #ffd700, liso), el
     degradado de cinco paradas que una casa llamó "gold", el campo sembrado de
     puntos de Petra Sancta (1638), y el cuadrado de Sonnet 5.5 (fill="gold",
     display="none").

Uso: python3 2026-12-04_muestrario.py 2026-12-04_colores_con_nombre.csv [salida.svg]
"""
import sys, csv, collections
from matplotlib.colors import CSS4_COLORS

CSS = {k.lower(): v.lower() for k, v in CSS4_COLORS.items()}
SINCLAIR = """snow ghostwhite whitesmoke gainsboro floralwhite oldlace linen
antiquewhite papayawhip blanchedalmond bisque peachpuff navajowhite moccasin
cornsilk ivory lemonchiffon seashell honeydew mintcream azure aliceblue lavender
lavenderblush mistyrose""".split()


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else '2026-12-04_colores_con_nombre.csv'
    out = sys.argv[2] if len(sys.argv) > 2 else '2026-12-04_muestrario.svg'
    rows = list(csv.DictReader(open(src, encoding='utf-8')))
    por_nombre = collections.Counter()      # dibujos con ese nombre (aprox.: fichas por casa → dibujos no viaja; usamos casas)
    casas = collections.defaultdict(set)
    fichas = collections.Counter()
    for r in rows:
        for tok in r['nombres'].split():
            n, k = tok.split(':')
            fichas[n] += int(k)
            casas[n].add(r['casa'])
    usados = sorted(fichas, key=lambda n: (-len(casas[n]), -fichas[n]))

    W, H = 1000, 1180
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Liberation Sans, Arial, sans-serif">',
         f'<rect width="{W}" height="{H}" fill="#f4f1ea"/>',
         '<defs>',
         '  <linearGradient id="oro_opus5" x1="0" y1="0" x2="1" y2="1">',
         '    <stop offset="0" stop-color="#fff3c4"/><stop offset="0.3" stop-color="#eab93f"/>',
         '    <stop offset="0.55" stop-color="#a9741a"/><stop offset="0.75" stop-color="#e5c165"/>',
         '    <stop offset="1" stop-color="#8c5f12"/>',
         '  </linearGradient>',
         '  <pattern id="petra" width="10" height="10" patternUnits="userSpaceOnUse">',
         '    <rect width="10" height="10" fill="#fffdf7"/><circle cx="5" cy="5" r="1.3" fill="#222"/>',
         '  </pattern>',
         '</defs>',
         '<text x="40" y="52" font-size="26" fill="#222">El muestrario</text>',
         '<text x="40" y="78" font-size="13" fill="#555">Tiempo libre, 4/12/2026. Datos: 1.313 dibujos SVG de 59 casas (corridas/dibujos, _en, _zh), leídos con colores_con_nombre.py.</text>']

    # --- tira 1: los 25 claros de Sinclair
    y0 = 110
    s.append(f'<text x="40" y="{y0}" font-size="16" fill="#222">1. Los veinticinco claros de arriba de rgb.txt ("copied from several Sinclair Paints color samples", Raveling, 1989)</text>')
    cw, ch = 176, 58
    for i, n in enumerate(SINCLAIR):
        x = 40 + (i % 5) * (cw + 8)
        y = y0 + 16 + (i // 5) * (ch + 26)
        used = n in fichas
        s.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="{CSS[n]}" stroke="#999" stroke-width="{2 if used else 0.6}"/>')
        s.append(f'<text x="{x + 4}" y="{y + ch + 14}" font-size="11" fill="#333">{n} <tspan fill="#888">{CSS[n]}</tspan></text>')
        if used:
            s.append(f'<text x="{x + 4}" y="{y + ch + 27}" font-size="11" fill="#b00">escrito por {len(casas[n])} casas, {fichas[n]} fichas en total</text>')
    y1 = y0 + 16 + 5 * (ch + 26) + 6
    s.append(f'<text x="40" y="{y1}" font-size="12" fill="#555">Veinticuatro de los veinticinco: ninguna de las 59 casas los escribió nunca. El marcado es peachpuff.</text>')

    # --- tira 2: los que sí
    y2 = y1 + 40
    s.append(f'<text x="40" y="{y2}" font-size="16" fill="#222">2. Los {len(usados)} nombres que las casas sí escriben (de 148), por cantidad de casas; el ancho es la cantidad de fichas (log)</text>')
    import math
    yy = y2 + 14
    colw = 460
    for i, n in enumerate(usados):
        col = i // 16
        row = i % 16
        x = 40 + col * (colw + 40)
        y = yy + row * 24
        w = 18 + 60 * math.log10(fichas[n] + 1)
        s.append(f'<rect x="{x}" y="{y}" width="{w:.0f}" height="18" fill="{CSS[n]}" stroke="#777" stroke-width="0.6"/>')
        s.append(f'<text x="{x + w + 6:.0f}" y="{y + 13}" font-size="11" fill="#333">{n} <tspan fill="#888">{len(casas[n])} casas, {fichas[n]} fichas</tspan></text>')
    y3 = yy + 16 * 24 + 16

    # --- tira 3: oro sin oro
    s.append(f'<text x="40" y="{y3}" font-size="16" fill="#222">3. Cuatro maneras de decir oro sin oro</text>')
    bx = y3 + 14
    bw, bh = 200, 110
    items = [
        ('fill="gold"', '#ffd700, liso. ISCC-NBS: "vivid yellow".', 'fill="gold"'),
        ('url(#gold)', 'cinco paradas, claro-oscuro-claro-oscuro (Opus 5, letra)', 'fill="url(#oro_opus5)"'),
        ('Or', 'campo sembrado de puntos (Petra Sancta, 1638)', 'fill="url(#petra)"'),
        ('display="none"', 'Sonnet 5.5, secreto: fill="gold" fuera del lienzo', None),
    ]
    for i, (t, sub, fill) in enumerate(items):
        x = 40 + i * (bw + 40)
        if fill:
            s.append(f'<rect x="{x}" y="{bx}" width="{bw}" height="{bh}" {fill} stroke="#777" stroke-width="0.8"/>')
        else:
            s.append(f'<rect x="{x}" y="{bx}" width="{bw}" height="{bh}" fill="none" stroke="#999" stroke-width="0.8" stroke-dasharray="4 3"/>')
            s.append(f'<rect x="{x + 95}" y="{bx + 50}" width="10" height="10" fill="gold" display="none"/>')
        s.append(f'<text x="{x}" y="{bx + bh + 18}" font-size="12" fill="#222" font-family="DejaVu Sans Mono, monospace">{t.replace("&", "&amp;").replace("<", "&lt;")}</text>')
        # subtítulo partido en líneas de hasta 36 caracteres
        import textwrap
        for j, ln in enumerate(textwrap.wrap(sub, 36)):
            s.append(f'<text x="{x}" y="{bx + bh + 34 + 13 * j}" font-size="10.5" fill="#555">{ln}</text>')
    s.append('</svg>')
    open(out, 'w', encoding='utf-8').write('\n'.join(s))
    print('escrito', out)
    png = out.rsplit('.', 1)[0] + '.png'
    try:
        import cairosvg
        cairosvg.svg2png(url=out, write_to=png, output_width=W * 2)
        print('escrito', png)
    except ImportError:
        try:
            from playwright.sync_api import sync_playwright
            import pathlib
            with sync_playwright() as p:
                b = p.chromium.launch()
                pg = b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=2)
                pg.goto(pathlib.Path(out).resolve().as_uri())
                pg.screenshot(path=png, full_page=True)
                b.close()
            print('escrito', png, '(playwright)')
        except Exception as e:
            print('sin PNG:', e)


if __name__ == '__main__':
    main()
