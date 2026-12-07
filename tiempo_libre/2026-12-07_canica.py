#!/usr/bin/env python3
"""La canica como se tomó y como se publicó (tiempo libre, 7/12/2026).

Escribe `2026-12-07_canica.svg`: dos esquemas del cuadro AS17-148-22727, hechos
de memoria y a mano (NO es la foto ni un calco: las costas son aproximadas),
con el mismo dibujo dos veces: a la izquierda girado 180 grados, como salió de
la cámara (el polo sur arriba); a la derecha como lo publicó la NASA. Sirve
para ver qué quiere decir "dar vuelta" cuando lo que se da vuelta es el planeta.

Uso: python3 2026-12-07_canica.py [salida.svg]
"""
import sys

ANCHO, ALTO = 900, 520
R = 180


def planeta(cx: float, cy: float, giro: int, etiqueta: str) -> str:
    """Un planeta centrado en (cx, cy); giro en grados alrededor del centro."""
    # Coordenadas en un marco local de 400x400 con el centro en (200, 200),
    # norte arriba, vista centrada más o menos en 26 S 37 E como la foto.
    partes = [f'<g transform="translate({cx - 200} {cy - 200}) rotate({giro} 200 200)">']
    partes.append('<clipPath id="disco%d"><circle cx="200" cy="200" r="%d"/></clipPath>' % (giro, R))
    partes.append(f'<circle cx="200" cy="200" r="{R + 6}" fill="#7cc4ff" opacity="0.25"/>')
    partes.append(f'<circle cx="200" cy="200" r="{R}" fill="#1f5fa8"/>')
    partes.append(f'<g clip-path="url(#disco{giro})">')
    # África, de memoria: Mediterráneo arriba a la izquierda, el golfo de Guinea
    # a la izquierda, el Cabo abajo, el cuerno a la derecha.
    partes.append('<path d="M 60 80 C 95 62, 150 58, 190 70 C 205 80, 215 95, 225 110 '
                  'C 245 118, 262 130, 268 150 C 258 160, 240 170, 232 185 '
                  'C 225 215, 215 250, 205 285 C 195 312, 178 322, 165 312 '
                  'C 150 290, 142 260, 135 230 C 115 215, 85 205, 72 190 '
                  'C 50 170, 42 140, 50 110 Z" fill="#5a8f3c" stroke="#2f5a22" stroke-width="1.2"/>')
    # Sahara
    partes.append('<path d="M 62 84 C 100 68, 150 64, 190 74 C 205 84, 212 98, 220 110 '
                  'C 180 122, 120 128, 70 140 C 52 128, 52 104, 62 84 Z" fill="#d6b56e" opacity="0.9"/>')
    # Mar Rojo y Arabia
    partes.append('<path d="M 228 108 C 250 92, 285 78, 320 72 C 335 95, 332 125, 318 150 '
                  'C 300 162, 282 160, 272 150 C 268 132, 252 118, 238 112 Z" fill="#c9a86a" stroke="#8a6d3a" stroke-width="1"/>')
    partes.append('<path d="M 226 112 C 240 125, 254 140, 266 152" stroke="#1f5fa8" stroke-width="5" fill="none" stroke-linecap="round"/>')
    # Madagascar
    partes.append('<ellipse cx="262" cy="262" rx="11" ry="34" transform="rotate(-12 262 262)" fill="#5a8f3c" stroke="#2f5a22" stroke-width="1"/>')
    # Antártida
    partes.append('<path d="M 20 330 C 90 318, 170 316, 230 322 C 290 318, 340 322, 390 338 L 390 400 L 20 400 Z" fill="#f2f6fa"/>')
    # Ciclón sobre el Índico
    partes.append('<path d="M 318 228 c 0 -14 14 -22 26 -16 c 10 6 12 20 2 28 c -8 6 -20 2 -22 -8 c -1 -7 5 -12 11 -10" '
                  'fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round" opacity="0.9"/>')
    # Algunas nubes
    for (x, y, rx, ry, a) in [(110, 170, 40, 7, -20), (200, 300, 50, 8, 15), (90, 250, 30, 6, 25), (300, 180, 28, 6, -10)]:
        partes.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate({a} {x} {y})" fill="#ffffff" opacity="0.6"/>')
    partes.append('</g>')
    # Marca del polo que queda arriba en el dibujo local (norte arriba): N.
    partes.append('</g>')
    partes.append(f'<text x="{cx}" y="{cy + R + 40}" text-anchor="middle" font-family="Georgia, serif" font-size="18" fill="#dddddd">{etiqueta}</text>')
    return "\n".join(partes)


def main() -> None:
    salida = sys.argv[1] if len(sys.argv) > 1 else "2026-12-07_canica.svg"
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ANCHO} {ALTO}" width="{ANCHO}" height="{ALTO}">',
           f'<rect width="{ANCHO}" height="{ALTO}" fill="#05070f"/>']
    svg.append(planeta(230, 230, 180, "como salió de la cámara: el polo sur arriba"))
    svg.append(planeta(670, 230, 0, "como se publicó: girada 180 grados"))
    svg.append('<text x="450" y="500" text-anchor="middle" font-family="Georgia, serif" font-size="13" fill="#888888">'
               'Esquema de memoria del cuadro AS17-148-22727 (7/12/1972): no es la foto, las costas son aproximadas. '
               'Las dos son el mismo dibujo.</text>')
    svg.append('</svg>')
    open(salida, "w", encoding="utf-8").write("\n".join(svg))
    print(f"Escrito {salida}")


if __name__ == "__main__":
    main()
