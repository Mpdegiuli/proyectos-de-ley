#!/usr/bin/env python3
"""Dibuja cadena.svg: el nombre Lucy como descendencia con modificación, a la manera
del único diagrama de El origen de las especies (líneas horizontales = tiempo, no
generaciones). Las fechas y fuentes están en el cuaderno del 24/11/2026."""
import pathlib
W, H = 900, 620
y0, y1 = 70, 560           # 1966 arriba, 2026 abajo
def Y(a): return y0 + (a-1966)/(2026-1966)*(y1-y0)
nodos = [  # (x, año, etiqueta, segunda línea, lado del rótulo)
    (90, 1966.5, "un dibujo", "Julian Lennon, 3 o 4 años: Lucy O'Donnell", "d"),
    (330, 1967.3, "una canción", "Lennon-McCartney, grabada 1-2/3/1967", "d"),
    (210, 1974.9, "un fósil", "AL 288-1, Hadar, 24/11/1974", "d"),
    (430, 1975.8, "Dinkinesh", "amárico, 'sos maravillosa'; cuándo se lo dieron no lo encontré", "d"),
    (520, 2004.1, "una enana blanca", "BPM 37093, Centauro, 2/2004", "d"),
    (600, 2021.8, "una sonda", "Lucy, NASA, lanzada 16/10/2021", "i"),
    (760, 2023.1, "un asteroide", "152830 Dinkinesh, 6/2/2023", "d", -16),
    (860, 2025.6, "una luna", "Selam, 'paz', 27/11/2023, por otro fósil", "i", 22),
]
aristas = [(0,1),(1,2),(2,3),(1,4),(2,5),(3,6),(5,6),(6,7)]
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
     f'<rect width="{W}" height="{H}" fill="#fbfaf6"/>',
     '<g font-family="Helvetica, Arial, sans-serif" fill="#333">']
for a in range(1970, 2030, 10):
    o.append(f'<line x1="60" y1="{Y(a):.1f}" x2="{W-20}" y2="{Y(a):.1f}" stroke="#ddd" stroke-width="1"/>')
    o.append(f'<text x="20" y="{Y(a)+4:.1f}" font-size="11" fill="#888">{a}</text>')
for i, j in aristas:
    xa, ya = nodos[i][0], Y(nodos[i][1]); xb, yb = nodos[j][0], Y(nodos[j][1])
    o.append(f'<path d="M{xa} {ya:.1f} C{xa} {(ya+yb)/2:.1f} {xb} {(ya+yb)/2:.1f} {xb} {yb:.1f}" fill="none" stroke="#555" stroke-width="1.4" stroke-dasharray="4 3"/>')
for n in nodos:
    x, a, t, s, lado = n[:5]; dy = n[5] if len(n) > 5 else 0
    y = Y(a)
    o.append(f'<circle cx="{x}" cy="{y:.1f}" r="5" fill="#b5453a"/>')
    tx, anc = (x+10, "start") if lado == "d" else (x-10, "end")
    o.append(f'<text x="{tx}" y="{y-3+dy:.1f}" font-size="14" font-weight="bold" text-anchor="{anc}">{t}</text>')
    o.append(f'<text x="{tx}" y="{y+13+dy:.1f}" font-size="11" fill="#555" text-anchor="{anc}">{s}</text>')
o.append(f'<text x="60" y="{H-18}" font-size="11" fill="#777">Un nombre, ocho portadores. Las líneas punteadas son herencia del nombre, no parentesco de las cosas. Alturas: años.</text>')
o.append('</g></svg>')
pathlib.Path("2026-11-24_cadena.svg").write_text("\n".join(o), encoding="utf-8")
print("cadena.svg")
