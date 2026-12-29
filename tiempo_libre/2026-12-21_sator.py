#!/usr/bin/env python3
"""Cuadrados de palabras de 5x5 en castellano, con la lista de cinco letras del Wiktionary.

Lee `cinco.jsonl` (una línea por entrada del volcado de kaikki.org del Wiktionary en inglés,
entradas en español, filtradas a cinco letras por `filtrar_cinco.py`) y hace tres cosas:

1. Verifica los seis cuadrados que entregaron las instancias frescas (¿todas sus palabras
   están en la lista? ¿con qué etiquetas?).
2. Enumera todos los cuadrados de tipo Sator (simétricos y palindrómicos: la columna n es la
   fila n, la fila 5 es la fila 1 al revés, la fila 4 la 2 al revés, la 3 un palíndromo) que
   se pueden armar con esa lista, y los ordena por cuántas de sus palabras llevan marcas de
   rareza (obsoleto, raro, regional, forma flexiva).
3. Cuenta cuántos cuadrados simétricos de 5x5 hay en total, sin la condición palindrómica.

Las tildes se ignoran para encajar (como en los crucigramas), pero se informan.
Uso: python3 2026-12-21_sator.py [cinco.jsonl]
"""
import json, sys, unicodedata, collections, itertools

ARCHIVO = sys.argv[1] if len(sys.argv) > 1 else 'cinco.jsonl'

def plano(w):
    """Quita tildes y diéresis; deja la eñe como está."""
    s = w.replace('ñ', '\x00')
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')
    return s.replace('\x00', 'ñ')

entradas = [json.loads(l) for l in open(ARCHIVO, encoding='utf-8')]
entradas = [e for e in entradas if e['pos'] not in ('name', 'symbol')]

# forma plana -> lista de entradas (una palabra puede tener varias entradas: sustantivo y verbo)
porplana = collections.defaultdict(list)
for e in entradas:
    porplana[plano(e['w'])].append(e)
palabras = sorted(porplana)
print(f'{len(entradas)} entradas, {len({e["w"] for e in entradas})} palabras distintas, '
      f'{len(palabras)} formas planas (sin tilde)')

MARCAS_RARAS = {'obsolete', 'archaic', 'rare', 'dated', 'literary', 'poetic', 'historical',
                'nonstandard', 'misspelling', 'slang', 'vulgar'}
REGIONALES = {'Mexico', 'Argentina', 'Chile', 'Cuba', 'Spain', 'Colombia', 'Peru', 'Venezuela',
              'Uruguay', 'Bolivia', 'Ecuador', 'Central-America', 'Latin-America', 'Caribbean',
              'Philippines', 'Canary-Islands', 'Andalusia', 'Guatemala', 'Honduras', 'El-Salvador',
              'Nicaragua', 'Costa-Rica', 'Panama', 'Dominican-Republic', 'Puerto-Rico', 'Paraguay',
              'US', 'Louisiana', 'Rioplatense'}

def describir(p):
    """Describe una forma plana: palabras reales que la producen, categorías y marcas."""
    es = porplana[p]
    tildes = sorted({e['w'] for e in es if e['w'] != p})
    pos = sorted({e['pos'] for e in es})
    tags = set()
    for e in es: tags.update(e['tags'])
    marcas = []
    if all('form-of' in e['tags'] for e in es): marcas.append('solo forma flexiva')
    if tags & MARCAS_RARAS and not (tags - MARCAS_RARAS - {'form-of'} and
                                   any(not (set(e['tags']) & MARCAS_RARAS) for e in es)):
        marcas.append('marcada: ' + ','.join(sorted(tags & MARCAS_RARAS)))
    if tags & REGIONALES and all(set(e['tags']) & REGIONALES for e in es):
        marcas.append('regional: ' + ','.join(sorted(tags & REGIONALES)))
    glosa = next((g for e in es for g in e['g']), '')
    return {'plana': p, 'palabras': [e['w'] for e in es][:3], 'tilde': tildes, 'pos': pos,
            'marcas': marcas, 'glosa': glosa[:70]}

def rareza(p):
    return len(describir(p)['marcas'])

# ---------- 1. Los cuadrados de las instancias ----------
INSTANCIAS = {
    'A': ['CASAS', 'AROMA', 'SOLAR', 'AMARA', 'SARAO'],
    'B': ['CASAS', 'ABETO', 'SETAS', 'ATADO', 'SOSOS'],
    'C': ['PATOS', 'ABACO', 'TAMAL', 'OCASO', 'SOLOS'],
    'D': ['RANAS', 'ACATA', 'NADAN', 'ATACA', 'SANAR'],
    'E': ['SANAR', 'ACATA', 'NADAN', 'ATACA', 'RANAS'],
    'F': ['RANAS', 'ACATA', 'NADAN', 'ATACA', 'SANAR'],
}
print('\n== 1. Cuadrados de las instancias frescas ==')
for k, filas in INSTANCIAS.items():
    cols = [''.join(f[i] for f in filas) for i in range(5)]
    sim = cols == filas
    pal = filas[4] == filas[0][::-1] and filas[3] == filas[1][::-1] and filas[2] == filas[2][::-1]
    print(f'\n{k}: {" ".join(filas)}  simétrico={sim}  palindrómico={pal}')
    for f in dict.fromkeys(filas + cols):
        p = f.lower()
        if p in porplana:
            d = describir(p)
            extra = (' (con tilde: ' + ','.join(d['tilde']) + ')') if d['tilde'] else ''
            print(f'  {f}: sí{extra}; {",".join(d["pos"])}; {"; ".join(d["marcas"]) or "sin marcas"}; {d["glosa"]}')
        else:
            print(f'  {f}: NO está en la lista')

# ---------- 2. Cuadrados tipo Sator ----------
print('\n== 2. Cuadrados tipo Sator (simétricos y palindrómicos) ==')
conjunto = set(palabras)
reversibles = [p for p in palabras if p[::-1] in conjunto]
palindromos = [p for p in palabras if p == p[::-1]]
print(f'{len(reversibles)} palabras cuyo reverso también es palabra; {len(palindromos)} palíndromos de cinco letras')
print('palíndromos:', ' '.join(palindromos))
sator = []
for w1 in reversibles:
    for w2 in reversibles:
        if w2[0] != w1[1] or w2[4] != w1[3]: continue
        for w3 in palindromos:
            if w3[0] == w1[2] and w3[1] == w2[2]:
                sator.append((w1, w2, w3, w2[::-1], w1[::-1]))
print(f'{len(sator)} cuadrados tipo Sator con esta lista ({len(sator)//2} pares, porque cada uno aparece también dado vuelta)')
# cada cuadrado y su vuelta son el mismo objeto: quedarse con el que tiene w1 <= w5
unicos = sorted({c for c in sator if c[0] <= c[4]})
print(f'{len(unicos)} cuadrados distintos')
def puntaje(c):
    return sum(rareza(p) for p in dict.fromkeys(c))
unicos.sort(key=lambda c: (puntaje(c), c))
with open('salida_sator.txt', 'w', encoding='utf-8') as f:
    f.write(f'{len(unicos)} cuadrados tipo Sator en castellano con la lista de cinco letras del Wiktionary\n')
    f.write('ordenados por cantidad de marcas de rareza (0 = ninguna palabra marcada)\n\n')
    for c in unicos:
        f.write(f'[{puntaje(c)}] {" ".join(c).upper()}\n')
        for p in dict.fromkeys(c):
            d = describir(p)
            f.write(f'     {p}: {",".join(d["pos"])}; {"; ".join(d["marcas"]) or "sin marcas"}'
                    f'{" (tilde: " + ",".join(d["tilde"]) + ")" if d["tilde"] else ""}; {d["glosa"]}\n')
        f.write('\n')
print('los primeros (menos marcas):')
for c in unicos[:25]:
    print(f'  [{puntaje(c)}] {" ".join(c).upper()}')
sin_marcas = [c for c in unicos if puntaje(c) == 0]
print(f'{len(sin_marcas)} cuadrados sin ninguna palabra marcada')
ranas = ('ranas', 'acata', 'nadan', 'ataca', 'sanar')
print('RANAS está entre los encontrados:', ranas in unicos or ranas[::-1] in unicos,
      '| marcas:', puntaje(ranas))
# centros
print('centros (palíndromos) usados:', collections.Counter(c[2] for c in unicos).most_common())

# ---------- 2b. La palabra más débil de cada cuadrado ----------
# Las etiquetas del Wiktionary no alcanzan para medir rareza (ABABA no lleva ninguna). Se usa
# la frecuencia Zipf del paquete wordfreq (castellano; escala log10 por mil millones de
# palabras: 5 = una por cien mil, 3 = una por diez millones, 0 = no aparece). Cada cuadrado
# vale por su palabra menos frecuente: ese es su Arepo.
try:
    from wordfreq import zipf_frequency
except ImportError:
    zipf_frequency = None
    print('\n(sin wordfreq: pip install wordfreq; se omite 2b)')
if zipf_frequency:
    def frec(p):
        """Frecuencia Zipf de la forma plana: la mayor entre sus grafías reales (con o sin tilde)."""
        return max(zipf_frequency(e['w'], 'es') for e in porplana[p])
    def arepo(c):
        return min((frec(p), p) for p in dict.fromkeys(c))
    print('\n== 2b. Cuadrados tipo Sator ordenados por su palabra más débil (Zipf, wordfreq) ==')
    orden = sorted(unicos, key=lambda c: -arepo(c)[0])
    for i, c in enumerate(orden[:15], 1):
        f, p = arepo(c)
        print(f'  {i:2d}. {" ".join(c).upper()}   palabra más débil {p.upper()} ({f:.2f})')
    pos_ranas = next(i for i, c in enumerate(orden, 1) if c in (ranas, ranas[::-1]))
    print(f'  RANAS ACATA NADAN ATACA SANAR está en el puesto {pos_ranas} de {len(orden)}; '
          f'su palabra más débil: {arepo(ranas)[1].upper()} ({arepo(ranas)[0]:.2f})')
    umbrales = [3.0, 2.5, 2.0, 1.0, 0.01]
    for u in umbrales:
        print(f'  cuadrados cuya palabra más débil tiene Zipf >= {u}: {sum(1 for c in orden if arepo(c)[0] >= u)}')
    print('  los cuadrados de las instancias, por su palabra más débil:')
    for k, filas in INSTANCIAS.items():
        c = tuple(f.lower() for f in filas)
        f, p = arepo(c)
        print(f'    {k}: {" ".join(filas)}  → {p.upper()} ({f:.2f})')
    with open('salida_sator_frecuencia.txt', 'w', encoding='utf-8') as fh:
        fh.write('Cuadrados tipo Sator en castellano ordenados por la frecuencia Zipf (wordfreq, es) de su palabra más débil\n\n')
        for i, c in enumerate(orden, 1):
            f, p = arepo(c)
            fh.write(f'{i:3d}. {" ".join(c).upper()}   más débil: {p.upper()} {f:.2f}   '
                     + '  '.join(f'{q}={frec(q):.2f}' for q in dict.fromkeys(c)) + '\n')

# ---------- 3. Cuadrados simétricos en general ----------
# Contar todos es caro (miles de millones de combinaciones parciales en Python puro), así que
# se cuentan exactos los que abren algunas primeras filas y se estima el total con una
# muestra al azar de primeras filas (semilla fija).
import random
print('\n== 3. Cuadrados simétricos de 5x5 (sin la condición palindrómica) ==')
prefijos = collections.defaultdict(list)
for p in palabras:
    for k in range(1, 5):
        prefijos[p[:k]].append(p)
cuenta4 = collections.Counter(p[:4] for p in palabras)

def abre(w1):
    """Cuántos cuadrados simétricos tienen a w1 como primera fila (y columna)."""
    n = 0
    for w2 in prefijos.get(w1[1], []):
        for w3 in prefijos.get(w1[2] + w2[2], []):
            for w4 in prefijos.get(w1[3] + w2[3] + w3[3], []):
                n += cuenta4.get(w1[4] + w2[4] + w3[4] + w4[4], 0)
    return n

for w in ['casas', 'patos', 'ranas', 'sanar', 'sator', 'rotas', 'tenet']:
    print(f'  {w.upper()} abre {abre(w) if w in conjunto else "— (no está en la lista)"} cuadrados simétricos')
random.seed(20261221)
muestra = random.sample(palabras, 300)
cuentas = [abre(w) for w in muestra]
media = sum(cuentas) / len(muestra)
print(f'  muestra de {len(muestra)} primeras filas: promedio {media:.1f} cuadrados por palabra, '
      f'{sum(1 for c in cuentas if c == 0)} no abren ninguno; '
      f'estimación del total: {media * len(palabras):,.0f} cuadrados simétricos (con repeticiones de palabra)')
print('  las que más abren en la muestra:', sorted(zip(cuentas, muestra), reverse=True)[:5])
