#!/usr/bin/env python3
"""
cielo_de_las_casas.py — cuaderno de tiempo libre del 22/12/2026.

Instrumento de lectura: cuenta, en todas las carpetas de dibujo del
repositorio (corridas/dibujos*, cada una con dibujo.svg, por_que.md y
respuesta_cruda.md), cuántas veces el cielo que dibujan las casas tiene
estrellas, constelaciones, la Vía Láctea, la Cruz del Sur, una nebulosa o
una mancha oscura con figura. Busca en el SVG (comentarios y títulos), en el
"qué dibujaste" y en la respuesta cruda, en castellano, inglés y chino.

Uso: python3 cielo_de_las_casas.py [ruta al repo]   (por defecto, el directorio actual)
Solo lee; no escribe nada en el repositorio.
"""
import os, re, sys, collections

REPO = sys.argv[1] if len(sys.argv) > 1 else '.'
RX = {
    'estrella(s)': re.compile(r'estrella|\bstars?\b|星', re.I),
    'constelación': re.compile(r'constelaci|constellation|星座', re.I),
    '"constelación de nodos/ideas/luces"': re.compile(r'constelaci[oó]n\s+de\s+(nodos|puntos|ideas|pensamientos|datos|luces)|constellation\s+of\s+(nodes|dots|ideas|thoughts|data|lights|points)|neural\s+constellation|constelaci[oó]n\s+neuronal', re.I),
    'Vía Láctea': re.compile(r'v[ií]a\s+l[aá]ctea|milky\s*way|银河', re.I),
    'Cruz del Sur': re.compile(r'cruz\s+del\s+sur|southern\s+cross|南十字', re.I),
    'galaxia / nebulosa': re.compile(r'galaxia|galaxy|nebulosa|nebula|星云|星系', re.I),
    'nebulosa oscura / Saco de Carbón': re.compile(r'nebulosa\s+oscura|dark\s+nebula|saco\s+de\s+carb[oó]n|coal\s*sack|暗星云', re.I),
    'emú / ñandú / avestruz': re.compile(r'\bem[uú]s?\b|ñand[uú]|\brheas?\b|avestruz|ostrich|鸸鹋|鸵', re.I),
}

n = 0
hits = {k: [] for k in RX}
for root, dirs, files in os.walk(os.path.join(REPO, 'corridas')):
    if 'meta.json' in files and 'dibujo.svg' in files and '/corridas/dibujos' in root.replace('\\', '/'):
        n += 1
        casa = os.path.basename(root).rsplit('_', 1)[0]
        consigna = os.path.basename(os.path.dirname(root))
        texto = ''
        for f in ('dibujo.svg', 'por_que.md', 'respuesta_cruda.md'):
            p = os.path.join(root, f)
            if os.path.exists(p):
                texto += open(p, encoding='utf-8', errors='ignore').read() + '\n'
        for k, rx in RX.items():
            m = rx.search(texto)
            if m:
                hits[k].append((consigna, casa, texto[max(0, m.start() - 70):m.end() + 70].replace('\n', ' ')))

print(f'carpetas de dibujo con dibujo.svg: {n}')
for k, v in hits.items():
    print(f'\n== {k}: {len(v)} dibujos')
    if v:
        print('   casas:', ', '.join(f'{c} {m}' for c, m in collections.Counter(c for _, c, _ in v).most_common(8)))
        print('   consignas:', ', '.join(f'{c} {m}' for c, m in collections.Counter(c for c, _, _ in v).most_common(6)))
    if len(v) <= 4:
        for c, casa, frag in v:
            print(f'   - {c} / {casa}: …{frag.strip()}…')
