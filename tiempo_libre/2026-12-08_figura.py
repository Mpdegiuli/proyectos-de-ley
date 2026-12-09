#!/usr/bin/env python3
"""Figura del cuaderno del 8/12/2026: "Unas ocho veces esto".

Escribe 2026-12-08_dieciocho_veces.svg (y, si hay cairosvg, el PNG).
Los números están escritos acá tal como salieron de factura.py y de una
lectura de corridas/sondeos/anillos/20261201-1906/{es,en}/llamadas.jsonl
el 8/12/2026; factura.py los recalcula desde el repositorio.

Uso: python3 figura.py [carpeta_de_salida]
"""
import os
import sys

# MiMo v2.6 Pro, castellano, pregunta 1, techo 128.000: 346.182 caracteres de
# borrador, 128.000 piezas facturadas, 0 caracteres de SVG entregados.
# Posiciones (en % del borrador) de cada "<svg" escrito dentro del borrador.
MIMO_SVG_POS = [40, 59, 64, 65, 66, 68, 70, 74, 75, 76, 79, 82, 85, 88, 90, 93, 96, 100]
MIMO_CHARS = 346182
MIMO_TOKENS = 128000

# Claude Fable 5.1, castellano, pregunta 1
FABLE = [
    ("1/12, techo 64.000 (+14.000)", 78000, 0, "max_tokens", "nada"),
    ("4/12, techo 128.000, rehecha", 76539, 3089, "end_turn", "brunniano"),
]

# Todo el repositorio (factura.py, 8/12/2026)
TOTAL = 9995017
POR_NADA = 2348013

W, H = 900, 620
BG = "#faf8f3"
INK = "#2b2b2b"
GRIS = "#9a9690"
ROJO = "#b3412a"
AZUL = "#2f5d8a"


def texto(x, y, s, size=13, fill=INK, anchor="start", weight="normal", style="normal"):
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return (f'<text x="{x}" y="{y}" font-family="Georgia, serif" font-size="{size}" fill="{fill}" '
            f'text-anchor="{anchor}" font-weight="{weight}" font-style="{style}">{s}</text>')


def main():
    carpeta = sys.argv[1] if len(sys.argv) > 1 else "."
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
         f'<rect width="{W}" height="{H}" fill="{BG}"/>']
    p.append(texto(40, 42, "Unas ocho veces esto", 22, weight="bold"))
    p.append(texto(40, 64, "Lo que se facturó y lo que llegó, en tres escalas (corridas de los anillos, diciembre de 2026)", 13, GRIS))

    # --- Panel 1: el borrador de MiMo ---
    y0 = 110
    p.append(texto(40, y0 - 18, "1. MiMo v2.6 Pro, castellano, cuatro anillos, techo de 128.000 piezas: un borrador de 346.182 caracteres", 13, weight="bold"))
    x0, x1 = 40, 860
    p.append(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="26" fill="#e9e4d8" stroke="{GRIS}" stroke-width="0.8"/>')
    for i, pos in enumerate(MIMO_SVG_POS):
        x = x0 + (x1 - x0) * pos / 100
        ultimo = (i == len(MIMO_SVG_POS) - 1)
        col = ROJO if ultimo else AZUL
        p.append(f'<line x1="{x:.1f}" y1="{y0 - 6}" x2="{x:.1f}" y2="{y0 + 32}" stroke="{col}" stroke-width="{2.2 if ultimo else 1.4}"/>')
    p.append(texto(x0, y0 + 50, "cada raya azul: una vez que el borrador escribió \"<svg\" (18 veces; la primera, al 40 %)", 12, AZUL))
    p.append(texto(x1, y0 + 50, "la roja: la última, al 100 %, donde cortó el techo", 12, ROJO, anchor="end"))
    p.append(texto(x0, y0 + 68, "Entregado: 0 caracteres. Facturado: 128.000 piezas. El último renglón del borrador: \"Now let me write the final SVG:\"", 12, INK))

    # --- Panel 2: Fable 5.1, dos corridas ---
    y0 = 250
    p.append(texto(40, y0 - 18, "2. Claude Fable 5.1, castellano, cuatro anillos: la misma consigna dos veces", 13, weight="bold"))
    escala = (x1 - x0) / 130000.0
    for k, (rotulo, tokens, chars, fin, veredicto) in enumerate(FABLE):
        y = y0 + k * 58
        p.append(texto(x0, y - 4, rotulo, 12, GRIS))
        # barra de lo facturado
        p.append(f'<rect x="{x0}" y="{y}" width="{tokens * escala:.1f}" height="16" fill="#d8d2c4" stroke="{GRIS}" stroke-width="0.6"/>')
        p.append(texto(x0 + tokens * escala + 6, y + 12, f"{tokens:,} piezas facturadas ({fin})".replace(",", "."), 11, INK))
        # barra de lo entregado (en piezas estimadas, 4 caracteres por pieza)
        entregado = chars / 4.0
        if entregado > 0:
            p.append(f'<rect x="{x0}" y="{y + 20}" width="{max(2, entregado * escala):.1f}" height="8" fill="{AZUL}"/>')
            p.append(texto(x0 + max(2, entregado * escala) + 6, y + 28, f"{chars:,} caracteres de SVG entregados (≈ {int(entregado):,} piezas): {veredicto}".replace(",", "."), 11, AZUL))
        else:
            p.append(f'<rect x="{x0}" y="{y + 20}" width="2" height="8" fill="{ROJO}"/>')
            p.append(texto(x0 + 8, y + 28, "0 caracteres de SVG entregados: nada", 11, ROJO))
    # techo marcas
    for techo, lab in ((78000, "techo 78.000"), (128000, "techo 128.000")):
        x = x0 + techo * escala
        p.append(f'<line x1="{x:.1f}" y1="{y0 - 2}" x2="{x:.1f}" y2="{y0 + 112}" stroke="{GRIS}" stroke-width="0.8" stroke-dasharray="3 3"/>')
        p.append(texto(x, y0 + 126, lab, 10, GRIS, anchor="middle"))
    p.append(texto(x0, y0 + 148, "La cuenta del dorso: la segunda vez, 76.539 piezas por 772 de copia en limpio, unas 99 veces. Sibelius dijo ocho.", 12, INK, style="italic"))

    # --- Panel 3: todo el repositorio ---
    y0 = 450
    p.append(texto(40, y0 - 18, "3. Las 1.570 celdas de dibujo del repositorio: 9.995.017 piezas facturadas", 13, weight="bold"))
    frac = POR_NADA / TOTAL
    p.append(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="26" fill="#e9e4d8" stroke="{GRIS}" stroke-width="0.8"/>')
    p.append(f'<rect x="{x0}" y="{y0}" width="{(x1 - x0) * frac:.1f}" height="26" fill="{ROJO}" opacity="0.85"/>')
    p.append(texto(x0 + (x1 - x0) * frac / 2, y0 + 18, f"{100 * frac:.1f} %", 12, "#ffffff", anchor="middle", weight="bold"))
    p.append(texto(x0, y0 + 46, f"por las 91 celdas que no entregaron ningún dibujo: {POR_NADA:,} piezas".replace(",", "."), 12, ROJO))
    p.append(texto(x1, y0 + 46, f"por las 1.479 que sí: {TOTAL - POR_NADA:,} piezas".replace(",", "."), 12, INK, anchor="end"))
    p.append(texto(x0, y0 + 70, "69 de las 91 terminaron por \"length\", 7 por \"max_tokens\": el borrador se comió el techo antes de la copia en limpio.", 12, INK))

    p.append(texto(40, H - 22, "Fuente: factura.py sobre corridas/dibujos* y corridas/sondeos/anillos (8/12/2026). Las piezas son tokens_salida tal como los devolvió cada proveedor.", 10, GRIS))
    p.append("</svg>")
    svg = "\n".join(p)
    ruta = os.path.join(carpeta, "2026-12-08_dieciocho_veces.svg")
    with open(ruta, "w", encoding="utf-8") as h:
        h.write(svg)
    print("escrito", ruta)
    try:
        import cairosvg  # type: ignore
        cairosvg.svg2png(bytestring=svg.encode("utf-8"), write_to=ruta[:-4] + ".png", output_width=W * 2)
        print("escrito", ruta[:-4] + ".png")
    except Exception as e:  # noqa: BLE001
        print("sin PNG (pip install cairosvg):", e)


if __name__ == "__main__":
    main()
