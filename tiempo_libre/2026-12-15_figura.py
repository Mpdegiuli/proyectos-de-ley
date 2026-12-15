#!/usr/bin/env python3
"""figura.py — dos triángulos de Vauquois.

Escribe `puente.svg`: a la izquierda el esquema de traducción con lengua
intermedia tal como lo pensó DLT (Utrecht, 1985-1990), con el esperanto en el
vértice; a la derecha el mismo triángulo aplicado a lo que Wendler, Veselovsky,
Monea y West (2024) midieron en Llama-2 con la lente de logits: la entrada en
una lengua, las capas del medio en un "espacio de conceptos" que la lente lee
en inglés, y la salida otra vez en la lengua de entrada. Los dos vértices son
puentes; uno se puede leer, el otro no. El triángulo original es de Bernard
Vauquois (1968). Si cairosvg está instalado, escribe también `puente.png`.
"""
W, H = 1120, 560
out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
       f'font-family="Helvetica, Arial, sans-serif">',
       f'<rect width="{W}" height="{H}" fill="#fbfaf6"/>']


def triangulo(x0, titulo, base_izq, base_der, vertice, lineas_vertice, color, nota, directo):
    # esquinas
    bx1, bx2, by = x0 + 60, x0 + 460, 420
    vx, vy = x0 + 260, 185
    out.append(f'<text x="{x0+260}" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#222">{titulo}</text>')
    # lados
    out.append(f'<polygon points="{bx1},{by} {bx2},{by} {vx},{vy}" fill="none" stroke="#999" stroke-width="1.2" stroke-dasharray="4 4"/>')
    # flecha directa (base)
    out.append(f'<line x1="{bx1+10}" y1="{by}" x2="{bx2-10}" y2="{by}" stroke="#bbb" stroke-width="2" marker-end="url(#f)"/>')
    out.append(f'<text x="{(bx1+bx2)//2}" y="{by+22}" text-anchor="middle" font-size="12" fill="#777">{directo}</text>')
    # flechas por el vértice
    out.append(f'<line x1="{bx1+8}" y1="{by-12}" x2="{vx-10}" y2="{vy+18}" stroke="{color}" stroke-width="3" marker-end="url(#f)"/>')
    out.append(f'<line x1="{vx+10}" y1="{vy+18}" x2="{bx2-8}" y2="{by-12}" stroke="{color}" stroke-width="3" marker-end="url(#f)"/>')
    # etiquetas base
    out.append(f'<circle cx="{bx1}" cy="{by}" r="7" fill="#444"/>')
    out.append(f'<circle cx="{bx2}" cy="{by}" r="7" fill="#444"/>')
    out.append(f'<text x="{bx1}" y="{by+48}" text-anchor="middle" font-size="14" fill="#222">{base_izq}</text>')
    out.append(f'<text x="{bx2}" y="{by+48}" text-anchor="middle" font-size="14" fill="#222">{base_der}</text>')
    # vértice
    out.append(f'<circle cx="{vx}" cy="{vy}" r="9" fill="{color}"/>')
    out.append(f'<text x="{vx}" y="{vy-22}" text-anchor="middle" font-size="16" font-weight="bold" fill="{color}">{vertice}</text>')
    for i, l in enumerate(lineas_vertice):
        out.append(f'<text x="{vx}" y="{vy-44-16*(len(lineas_vertice)-1-i)}" text-anchor="middle" font-size="12" fill="#555">{l}</text>')
    # nota al pie
    for i, l in enumerate(nota):
        out.append(f'<text x="{x0+260}" y="{by+85+16*i}" text-anchor="middle" font-size="12" fill="#444">{l}</text>')


out.append('<defs><marker id="f" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">'
           '<path d="M0,0 L6,3 L0,6 z" fill="#888"/></marker></defs>')

triangulo(0, "DLT, Utrecht, 1985–1990", "inglés (fuente)", "francés (meta)",
          "esperanto",
          ["lengua intermedia escrita:", "se lee, se corrige, viaja por la red"],
          "#1b7f3b",
          ["Vauquois (1968): cuanto más alto el vértice, más", "se parece el puente a un significado y menos a una lengua."],
          "traducción directa, palabra por palabra")

triangulo(560, "Llama-2 con la lente de logits (Wendler y otros, 2024)", "castellano (entrada)", "castellano (salida)",
          "capas del medio",
          ["“espacio de conceptos”: no es texto;", "mirado con la lente, se lee más en inglés que en castellano"],
          "#b3541e",
          ["Tres fases: entrada → concepto → salida.", "El puente no se puede leer; solo se puede mirar de reojo."],
          "lo que se ve desde afuera: castellano → castellano")

out.append(f'<line x1="560" y1="40" x2="560" y2="{H-20}" stroke="#ddd" stroke-width="1"/>')
out.append(f'<text x="{W//2}" y="{H-8}" text-anchor="middle" font-size="11" fill="#999">'
           'Cuaderno de tiempo libre del 15/12/2026 (Día de Zamenhof). Figura esquemática; no es un resultado del experimento.</text>')
out.append('</svg>')
svg = "\n".join(out)
open("puente.svg", "w", encoding="utf-8").write(svg)
print("puente.svg escrito")
try:
    import cairosvg
    cairosvg.svg2png(bytestring=svg.encode("utf-8"), write_to="puente.png", output_width=W * 2, output_height=H * 2)
    print("puente.png escrito")
except ImportError:
    print("cairosvg no está instalado; el PNG se puede rehacer con pip install cairosvg")
