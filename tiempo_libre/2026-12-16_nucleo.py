#!/usr/bin/env python3
"""nucleo.py — el núcleo de un diccionario que se define a sí mismo.

Construye, a partir de WordNet 3.0 (las glosas en inglés), el grafo "la palabra A
se usa en la definición de la palabra B" y calcula lo que Blondin Massé, Harnad y
otros llaman Kernel (lo que queda cuando se sacan una y otra vez las palabras que no
definen a ninguna otra), Core (la componente fuertemente conexa más grande del
Kernel), Satellites (el resto del Kernel) y una cota superior, por un método
voraz, del MinSet (un conjunto mínimo de palabras desde el cual se define todo).

Uso:
    python3 nucleo.py [--primer-sentido] [--datos RUTA_NLTK_DATA] [--salida DIR]

Con --primer-sentido se usa, para cada palabra y categoría gramatical, solo la
glosa del primer synset (el más frecuente), que es la aproximación del artículo
de 2016. Sin esa opción se funden todas las glosas de todos los sentidos de la
palabra (la palabra como nodo, no el sentido).

Escribe en DIR: nucleo_<variante>.json (tamaños y listas) y capas_<variante>.csv
(cada palabra con la ronda en que cayó, o "kernel", y su categoría).

Necesita nltk con el corpus wordnet (3.0) y wordfreq (opcional, para la frecuencia).
Cuaderno de tiempo libre del 16/12/2026 (Claude Fable 5.1). No es un resultado del
experimento: es un instrumento de lectura de un diccionario, no de las corridas.
"""
import argparse
import collections
import csv
import json
import os
import re
import sys
import time

import networkx as nx

ap = argparse.ArgumentParser()
ap.add_argument("--primer-sentido", action="store_true")
ap.add_argument("--datos", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "nltk_data"))
ap.add_argument("--salida", default=os.path.dirname(os.path.abspath(__file__)))
args = ap.parse_args()

import nltk  # noqa: E402
nltk.data.path.insert(0, args.datos)
from nltk.corpus import wordnet as wn  # noqa: E402

t0 = time.time()
variante = "primer_sentido" if args.primer_sentido else "todos_los_sentidos"
POS = ["n", "v", "a", "r"]
TOKEN = re.compile(r"[a-z]+(?:'[a-z]+)?")


def lemas_simples(synset):
    """Lemas de una sola palabra, en minúscula, sin nombres propios ni números."""
    out = []
    for l in synset.lemma_names():
        if "_" in l or "-" in l or "." in l:
            continue
        if not l.isalpha():
            continue
        if l[0].isupper():
            continue
        out.append(l.lower())
    return out


# 1. Qué palabras hay (nodos) y qué glosa define a cada una. Se excluyen los lemas
#    de más de una palabra, los que llevan mayúscula (nombres propios) y las palabras
#    funcionales de la lista de abajo (artículos, preposiciones, conjunciones,
#    pronombres, auxiliares y modales), como en el artículo de 2016.
FUNCIONALES = set("""a an the of or and nor but in on at by to for from with as into onto upon
than then if so such up down out over under between about after before during without within
through across along among around against toward towards via per off
who whom whose which that this these those what where when why how
it its is are was were be been being am he she they them his her hers their theirs
we us our ours you your yours i me my mine myself yourself himself herself itself themselves ourselves
one's someone's something's
have has had having do does did doing done
can could may might shall should will would must ought
there here yes no not""".split())
# "not" y "no" se sacan de la lista de funcionales: WordNet los tiene como adverbios con
# glosa y son primitivos para Wierzbicka; "one", "some", "all", "same", "other" quedan.
FUNCIONALES -= {"not", "no", "here", "there"}

glosas = collections.defaultdict(list)  # palabra -> [glosa, ...]
for ss in wn.all_synsets():
    d = ss.definition()
    for l in ss.lemmas():
        name = l.name()
        if "_" in name or "-" in name or "." in name or not name.isalpha():
            continue
        if name[0].isupper():
            continue
        w = name.lower()
        if w in FUNCIONALES:
            continue
        if args.primer_sentido:
            if wn.synsets(w, pos=ss.pos())[0] != ss:
                continue
        glosas[w].append(d)

palabras = set(glosas)
print(f"[{variante}] palabras (nodos): {len(palabras):,}  ({time.time()-t0:.0f} s)", file=sys.stderr)

# 2. Lematizar las palabras de las glosas con morphy, en las cuatro categorías.
cache = {}


def lematizar(tok):
    """La forma base más corta, entre la palabra tal cual y lo que devuelve morphy en
    las cuatro categorías, que sea un nodo del grafo (así "used" y "being" van a
    "use" y "be", como haría un stemmer). Las palabras funcionales no son nodos."""
    if tok in cache:
        return cache[tok]
    cands = set()
    if tok in palabras:
        cands.add(tok)
    for pos in POS:
        m = wn.morphy(tok, pos)
        if m and m in palabras:
            cands.add(m)
    r = min(cands, key=lambda x: (len(x), x)) if cands else None  # determinista
    cache[tok] = r
    return r


# 3. Grafo dirigido: definidor -> definido.
G = nx.DiGraph()
G.add_nodes_from(sorted(palabras))
sin_definidores = 0
for w, ds in glosas.items():
    definidores = set()
    for d in ds:
        # sacar los ejemplos entre comillas no hace falta: definition() no los trae
        for tok in TOKEN.findall(d.lower()):
            tok = tok.split("'")[0]
            if len(tok) < 2 and tok not in ("a", "i"):
                continue
            m = lematizar(tok)
            if m and m != w:
                definidores.add(m)
    if not definidores:
        sin_definidores += 1
    for m in definidores:
        G.add_edge(m, w)
print(f"aristas: {G.number_of_edges():,}; palabras sin ningún definidor en el grafo: {sin_definidores:,}  ({time.time()-t0:.0f} s)", file=sys.stderr)

# 4. El Kernel: sacar, ronda tras ronda, las palabras que no definen a ninguna otra.
H = G.copy()
capa = {}
ronda = 0
while True:
    hojas = [n for n in H.nodes if H.out_degree(n) == 0]
    if not hojas:
        break
    ronda += 1
    for n in hojas:
        capa[n] = ronda
    H.remove_nodes_from(hojas)
kernel = set(H.nodes)
print(f"rondas de poda: {ronda}; kernel: {len(kernel):,} ({100*len(kernel)/len(palabras):.1f} %)  ({time.time()-t0:.0f} s)", file=sys.stderr)

# 5. Core y Satellites.
sccs = sorted(nx.strongly_connected_components(H), key=len, reverse=True)
core = set(sccs[0])
satelites = kernel - core
print(f"core: {len(core):,}; satélites: {len(satelites):,}; componentes fuertemente conexas con más de una palabra: {sum(1 for s in sccs if len(s) > 1)}", file=sys.stderr)

# 6. Fuentes: palabras sin definidor dentro del grafo (no las define nadie).
fuentes = {n for n in G.nodes if G.in_degree(n) == 0}
fuentes_kernel = fuentes & kernel

# 7. Una cota superior del MinSet: conjunto de realimentación por el método voraz
#    (sacar la palabra con mayor grado_entrada*grado_salida, podar, repetir).
K = H.copy()
minset = set()
while True:
    # podar fuentes y sumideros, que nunca están en un ciclo
    cambio = True
    while cambio:
        cambio = False
        quitar = [n for n in K.nodes if K.in_degree(n) == 0 or K.out_degree(n) == 0]
        if quitar:
            K.remove_nodes_from(quitar)
            cambio = True
    if K.number_of_nodes() == 0:
        break
    n = max(sorted(K.nodes), key=lambda x: K.in_degree(x) * K.out_degree(x))  # desempate alfabético, determinista
    minset.add(n)
    K.remove_node(n)
print(f"cota voraz del MinSet (dentro del kernel): {len(minset):,}; más las {len(fuentes):,} fuentes del grafo entero", file=sys.stderr)

# 8. Frecuencia (wordfreq) por categoría, si está instalado.
freq = None
try:
    from wordfreq import zipf_frequency

    def zmed(ws):
        vals = sorted(zipf_frequency(w, "en") for w in ws)
        return vals[len(vals) // 2] if vals else None

    resto = palabras - kernel
    freq = {
        "core": zmed(core),
        "satelites": zmed(satelites),
        "resto": zmed(resto),
        "minset_voraz": zmed(minset),
    }
    print("zipf mediana:", freq, file=sys.stderr)
except ImportError:
    pass

# 9. Salidas.
por_ronda = collections.Counter(capa.values())
grado_core = sorted(core, key=lambda x: G.out_degree(x), reverse=True)
res = {
    "variante": variante,
    "wordnet": wn.get_version(),
    "palabras": len(palabras),
    "aristas": G.number_of_edges(),
    "sin_definidor_en_el_grafo": len(fuentes),
    "rondas_de_poda": ronda,
    "palabras_por_ronda": {str(k): v for k, v in sorted(por_ronda.items())},
    "kernel": len(kernel),
    "core": len(core),
    "satelites": len(satelites),
    "fuentes_en_kernel": len(fuentes_kernel),
    "minset_cota_voraz": len(minset),
    "zipf_mediana": freq,
    "core_mas_usadas": [(w, G.out_degree(w)) for w in grado_core[:60]],
    "minset_voraz": sorted(minset),
    "satelites_lista": sorted(satelites),
    "ejemplos_ronda_1": sorted(w for w, r in capa.items() if r == 1)[:40],
    "ejemplos_ultima_ronda": sorted(w for w, r in capa.items() if r == ronda),
    "componentes_por_tamanio": {str(k): v for k, v in sorted(collections.Counter(len(s) for s in sccs).items())},
    "islas": [sorted(s) for s in sccs[1:] if len(s) > 1],
    "fuentes": sorted(fuentes),
}
os.makedirs(args.salida, exist_ok=True)
with open(os.path.join(args.salida, f"nucleo_{variante}.json"), "w", encoding="utf-8") as f:
    json.dump(res, f, ensure_ascii=False, indent=1)
with open(os.path.join(args.salida, f"capas_{variante}.csv"), "w", newline="", encoding="utf-8") as f:
    wtr = csv.writer(f)
    wtr.writerow(["palabra", "ronda", "categoria", "define_a", "definida_por"])
    for w in sorted(palabras):
        cat = "core" if w in core else ("satelite" if w in satelites else "resto")
        wtr.writerow([w, capa.get(w, "kernel"), cat, G.out_degree(w), G.in_degree(w)])
print(f"listo en {time.time()-t0:.0f} s", file=sys.stderr)
