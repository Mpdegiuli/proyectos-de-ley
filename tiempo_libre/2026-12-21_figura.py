#!/usr/bin/env python3
"""Figura del cuaderno del 21/12/2026: tres cuadrados de cinco por cinco.

Izquierda, el cuadrado de Pompeya tal como está en la columna de la palestra (ROTAS arriba).
Centro, el cuadrado castellano que devolvieron las tres instancias frescas (y que Javier Aviña
Coronado publicó en 2009), el primero de 558 por la frecuencia de su palabra más débil.
Derecha, el cuadrado del diccionario: todas sus palabras figuran en el Wiktionary y ninguna
lleva marca de rareza, y sin embargo su palabra más débil no aparece ni una vez en el corpus
de wordfreq. Debajo de cada uno, su Arepo: la palabra más débil y su frecuencia Zipf.
Escribe `tres_cuadrados.svg`. Dibujo propio: solo rectángulos y texto.
"""
CUADRADOS = [
    ('Pompeya, antes del 79', ['ROTAS', 'OPERA', 'TENET', 'AREPO', 'SATOR'], 'AREPO', 'hápax: no existe fuera del cuadrado', '#8b5a2b'),
    ('Castellano, 2009 y 2026', ['RANAS', 'ACATA', 'NADAN', 'ATACA', 'SANAR'], 'ACATA', 'Zipf 2,70: una vez cada dos millones de palabras', '#2b6a8b'),
    ('Castellano, del diccionario', ['CAYAC', 'ABABA', 'YATAY', 'ABABA', 'CAYAC'], 'CAYAC', 'Zipf 0: ninguna vez en el corpus', '#6b6b6b'),
]
CELDA = 44
ANCHO_PANEL = 300
ALTO = 400
ANCHO = ANCHO_PANEL * len(CUADRADOS)

def panel(x0, titulo, filas, debil, nota, color):
    partes = []
    gx = x0 + (ANCHO_PANEL - 5 * CELDA) / 2
    gy = 70
    partes.append(f'<text x="{x0 + ANCHO_PANEL/2:.0f}" y="40" text-anchor="middle" font-size="17" fill="#222">{titulo}</text>')
    for i, fila in enumerate(filas):
        for j, letra in enumerate(fila):
            x = gx + j * CELDA
            y = gy + i * CELDA
            es_debil = fila == debil or ''.join(f[j] for f in filas) == debil
            relleno = color if es_debil else '#ffffff'
            tinta = '#ffffff' if es_debil else '#222222'
            partes.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{CELDA}" height="{CELDA}" fill="{relleno}" stroke="#444" stroke-width="1.2"/>')
            partes.append(f'<text x="{x + CELDA/2:.1f}" y="{y + CELDA/2 + 9:.1f}" text-anchor="middle" '
                          f'font-family="Georgia, serif" font-size="26" fill="{tinta}">{letra}</text>')
    yt = gy + 5 * CELDA + 36
    partes.append(f'<text x="{x0 + ANCHO_PANEL/2:.0f}" y="{yt}" text-anchor="middle" font-size="15" fill="{color}" font-weight="bold">Su Arepo: {debil}</text>')
    partes.append(f'<text x="{x0 + ANCHO_PANEL/2:.0f}" y="{yt + 22}" text-anchor="middle" font-size="12" fill="#444">{nota}</text>')
    return '\n'.join(partes)

svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{ANCHO}" height="{ALTO}" viewBox="0 0 {ANCHO} {ALTO}" font-family="Helvetica, Arial, sans-serif">',
       f'<rect width="{ANCHO}" height="{ALTO}" fill="#fbfaf6"/>']
for k, (titulo, filas, debil, nota, color) in enumerate(CUADRADOS):
    svg.append(panel(k * ANCHO_PANEL, titulo, filas, debil, nota, color))
svg.append(f'<text x="{ANCHO/2:.0f}" y="{ALTO - 18}" text-anchor="middle" font-size="12" fill="#666">'
           'Tres cuadrados que se leen igual en cuatro direcciones; en color, la fila y la columna de la palabra más débil de cada uno. Tiempo libre, 21/12/2026.</text>')
svg.append('</svg>')
open('2026-12-21_tres_cuadrados.svg', 'w', encoding='utf-8').write('\n'.join(svg))
print('escrito 2026-12-21_tres_cuadrados.svg')
