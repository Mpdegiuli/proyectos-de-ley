#!/usr/bin/env python3
"""nucleo_es.py — el núcleo de un diccionario en castellano que se define a sí mismo.

Misma idea que nucleo.py (WordNet, inglés), sobre un volcado del Wikcionario en
español. Acepta dos formatos de entrada:

  --formato hf      el JSONL de carloscapote/es.wiktionary.org (Hugging Face), una
                    definición por línea: {"word", "classification", "definition"}
  --formato kaikki  el JSONL de kaikki.org (wiktextract), una entrada por línea:
                    {"word", "pos", "lang_code", "senses": [{"glosses": [...]}, ...]}

Construye el grafo "A aparece en la definición de B" sobre las palabras de una sola
pieza, en minúscula, sin nombres propios ni palabras funcionales, lematizando las
definiciones con spaCy (es_core_news_sm), y calcula el núcleo por poda, el core
(componente fuertemente conexa mayor), los satélites, las islas y una cota voraz del
MinSet. Con --primer-sentido usa solo la primera acepción de cada palabra y
categoría (en el formato hf las acepciones vienen en orden alfabético, no en el del
diccionario, así que ahí esa opción no significa "primer sentido").

Uso: python3 nucleo_es.py RUTA.jsonl [--formato hf|kaikki] [--primer-sentido] [--salida DIR]
Escribe nucleo_es_<variante>.json y capas_es_<variante>.csv.

Cuaderno de tiempo libre del 16/12/2026 (Claude Fable 5.1), nota del mismo día.
No es un resultado del experimento.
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
ap.add_argument("ruta")
ap.add_argument("--formato", choices=["hf", "kaikki"], default="hf")
ap.add_argument("--primer-sentido", action="store_true")
ap.add_argument("--salida", default=os.path.dirname(os.path.abspath(__file__)))
ap.add_argument("--aristas", action="store_true", help="escribe también aristas_es_<variante>.csv (definidor, definida)")
args = ap.parse_args()
t0 = time.time()
variante = ("primer_sentido" if args.primer_sentido else "todos_los_sentidos") + "_" + args.formato

PALABRA = re.compile(r"^[a-záéíóúüñ]+$")
TOKEN = re.compile(r"[a-záéíóúüñ]+")
FUNCIONALES = set("""el la los las lo un una unos unas al del
de a en con por para sin sobre entre hacia hasta desde contra según durante mediante tras ante bajo
y e o u ni pero sino que si como cuando donde cual cuales quien quienes cuyo cuya cuyos cuyas
se le les me te nos os mi mis tu tus su sus mío mía tuyo tuya suyo suya nuestro nuestra vuestro vuestra
este esta estos estas ese esa esos esas aquel aquella aquellos aquellas esto eso aquello
él ella ellos ellas yo tú vos usted ustedes nosotros nosotras vosotros vosotras ello
ser estar haber
etc""".split())
# Quedan como nodos posibles, si el diccionario los trae: no, sí, aquí, acá, ahora, hoy, quizás,
# uno, alguno, todo, mismo, otro, poder, deber.
FORMA = re.compile(r"^(forma|plural|femenino|masculino|singular|participio|gerundio|infinitivo|variante|grafía)\b", re.I)


def leer_hf(ruta):
    """palabra -> lista de (categoría, definición), en el orden del archivo."""
    ent = collections.defaultdict(list)
    conj = formas = 0
    with open(ruta, encoding="utf-8") as f:
        for line in f:
            d = json.loads(line)
            cl = d.get("classification", "")
            if cl == "conjugación":
                conj += 1
                continue
            if cl.startswith("nombre propio"):
                continue
            w = d["word"].strip().lower()
            if not PALABRA.match(w) or len(w) < 2:
                continue
            de = d["definition"].strip()
            if FORMA.match(de):
                formas += 1
                continue
            ent[w].append((cl.split()[0] if cl else "", de))
    print(f"hf: {conj:,} conjugaciones y {formas:,} formas flexivas descartadas", file=sys.stderr)
    return ent


def leer_kaikki(ruta):
    ent = collections.defaultdict(list)
    with open(ruta, encoding="utf-8") as f:
        for line in f:
            try:
                d = json.loads(line)
            except json.JSONDecodeError:
                continue
            if d.get("lang_code") not in (None, "es"):
                continue
            pos = d.get("pos", "")
            if pos in ("name", "proverb", "phrase", "symbol", "character", "abbrev", "prefix", "suffix", "affix"):
                continue
            w = d.get("word", "").strip().lower()
            if not PALABRA.match(w) or len(w) < 2:
                continue
            for s in d.get("senses", []):
                tags = set(s.get("tags", []))
                if "form-of" in tags or s.get("form_of") or s.get("alt_of"):
                    continue
                for g in s.get("glosses", []) or []:
                    g = g.strip()
                    if g and not FORMA.match(g):
                        ent[w].append((pos, g))
    return ent


ent = leer_hf(args.ruta) if args.formato == "hf" else leer_kaikki(args.ruta)
# 1. Palabras (nodos) y sus definiciones.
glosas = {}
for w, lst in ent.items():
    if w in FUNCIONALES:
        continue
    if args.primer_sentido:
        vistas = set()
        sel = []
        for pos, de in lst:
            if pos not in vistas:
                vistas.add(pos)
                sel.append(de)
    else:
        sel = [de for _, de in lst]
    if sel:
        glosas[w] = sel
palabras = set(glosas)
ndef = sum(len(v) for v in glosas.values())
print(f"[{variante}] palabras (nodos): {len(palabras):,}; definiciones: {ndef:,}  ({time.time()-t0:.0f} s)", file=sys.stderr)

# 2. Lematizar las definiciones con spaCy.
import spacy  # noqa: E402
nlp = spacy.load("es_core_news_sm", disable=["parser", "ner"])
textos = []
indice = []
for w in sorted(glosas):
    for de in glosas[w]:
        textos.append(de)
        indice.append(w)
G = nx.DiGraph()
G.add_nodes_from(sorted(palabras))
definidores = collections.defaultdict(set)
for w, doc in zip(indice, nlp.pipe(textos, batch_size=512)):
    for tok in doc:
        if not tok.is_alpha:
            continue
        txt = tok.text.lower()
        lem = tok.lemma_.lower()
        if lem in FUNCIONALES or txt in FUNCIONALES:
            continue
        # la forma más corta que sea nodo (spaCy lematiza "muy" como "mucho" y
        # "cosquillas" como "cosquilla": gana la más corta; en empate, el lema)
        cands = [c for c in (lem, txt) if c in palabras]
        m = min(cands, key=lambda c: (len(c), c != lem)) if cands else None
        if m and m != w:
            definidores[w].add(m)
for w, ds in definidores.items():
    for m in ds:
        G.add_edge(m, w)
fuentes = {n for n in G.nodes if G.in_degree(n) == 0}
print(f"aristas: {G.number_of_edges():,}; palabras sin ningún definidor en el grafo: {len(fuentes):,}  ({time.time()-t0:.0f} s)", file=sys.stderr)

# 3. Poda, núcleo, core, satélites.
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
sccs = sorted(nx.strongly_connected_components(H), key=lambda s: (-len(s), sorted(s)[0]))
core = set(sccs[0])
satelites = kernel - core
print(f"rondas: {ronda}; núcleo: {len(kernel):,} ({100*len(kernel)/len(palabras):.1f} %); core: {len(core):,}; satélites: {len(satelites):,}; islas: {sum(1 for s in sccs[1:] if len(s) > 1)}", file=sys.stderr)

# 4. Cota voraz del MinSet.
K = H.copy()
minset = set()
while True:
    cambio = True
    while cambio:
        cambio = False
        quitar = [n for n in K.nodes if K.in_degree(n) == 0 or K.out_degree(n) == 0]
        if quitar:
            K.remove_nodes_from(quitar)
            cambio = True
    if K.number_of_nodes() == 0:
        break
    n = max(sorted(K.nodes), key=lambda x: K.in_degree(x) * K.out_degree(x))
    minset.add(n)
    K.remove_node(n)
print(f"cota voraz del MinSet: {len(minset):,}  ({time.time()-t0:.0f} s)", file=sys.stderr)

# 5. Frecuencia (wordfreq, castellano) si está.
freq = None
try:
    from wordfreq import zipf_frequency

    def zmed(ws):
        vals = sorted(zipf_frequency(w, "es") for w in ws)
        return vals[len(vals) // 2] if vals else None
    freq = {"core": zmed(core), "satelites": zmed(satelites), "resto": zmed(palabras - kernel), "minset_voraz": zmed(minset)}
except ImportError:
    pass

# 6. Salidas.
por_ronda = collections.Counter(capa.values())
res = {
    "variante": variante,
    "fuente": os.path.basename(args.ruta),
    "palabras": len(palabras),
    "definiciones": ndef,
    "aristas": G.number_of_edges(),
    "sin_definidor_en_el_grafo": len(fuentes),
    "rondas_de_poda": ronda,
    "palabras_por_ronda": {str(k): v for k, v in sorted(por_ronda.items())},
    "kernel": len(kernel),
    "core": len(core),
    "satelites": len(satelites),
    "minset_cota_voraz": len(minset),
    "zipf_mediana": freq,
    "core_mas_usadas": [(w, G.out_degree(w)) for w in sorted(core, key=lambda x: (-G.out_degree(x), x))[:80]],
    "minset_voraz": sorted(minset),
    "componentes_por_tamanio": {str(k): v for k, v in sorted(collections.Counter(len(s) for s in sccs).items())},
    "islas": [sorted(s) for s in sccs[1:] if len(s) > 1],
    "fuentes": sorted(fuentes),
    "ultima_ronda": sorted(w for w, r in capa.items() if r == ronda),
}
os.makedirs(args.salida, exist_ok=True)
with open(os.path.join(args.salida, f"nucleo_es_{variante}.json"), "w", encoding="utf-8") as f:
    json.dump(res, f, ensure_ascii=False, indent=1)
with open(os.path.join(args.salida, f"capas_es_{variante}.csv"), "w", newline="", encoding="utf-8") as f:
    wtr = csv.writer(f)
    wtr.writerow(["palabra", "ronda", "categoria", "define_a", "definida_por"])
    for w in sorted(palabras):
        cat = "core" if w in core else ("satelite" if w in satelites else "resto")
        wtr.writerow([w, capa.get(w, "kernel"), cat, G.out_degree(w), G.in_degree(w)])
if args.aristas:
    with open(os.path.join(args.salida, f"aristas_es_{variante}.csv"), "w", newline="", encoding="utf-8") as f:
        wtr = csv.writer(f)
        wtr.writerow(["definidor", "definida"])
        for a, b in sorted(G.edges()):
            wtr.writerow([a, b])
print(f"listo en {time.time()-t0:.0f} s", file=sys.stderr)
