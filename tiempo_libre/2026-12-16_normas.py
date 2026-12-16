#!/usr/bin/env python3
"""normas.py — cruza las capas del diccionario (capas_<variante>.csv, de nucleo.py) con
tres normas psicolingüísticas en inglés: edad de adquisición (Kuperman, Stadthagen-
Gonzalez y Brysbaert, 2012), concreción (Brysbaert, Warriner y Kuperman, 2014) y
frecuencia SUBTLEX-US (Brysbaert y New, 2009), tal como las junta la metabase
psychNorms (Hussain, Mata, Newell y Wulff, 2024; github.com/Zak-Hussain/psychNorms).

Si no encuentra normas/psychNorms.csv, baja el zip (9,7 MB) de la copia pública
de GitHub y lo descomprime en normas/.

Uso: python3 normas.py capas_primer_sentido.csv [capas_todos_los_sentidos.csv ...]
Imprime, por categoría (core, satélite, resto) y para el MinSet voraz si está el JSON
al lado, la mediana de cada norma y cuántas palabras tenían dato. Escribe
normas_<variante>.json.

Cuaderno de tiempo libre del 16/12/2026 (Claude Fable 5.1). No es un resultado del
experimento.
"""
import csv
import io
import json
import os
import statistics
import sys
import urllib.request
import zipfile

AQUI = os.path.dirname(os.path.abspath(__file__))
CARPETA = os.path.join(AQUI, "normas")
CSV = os.path.join(CARPETA, "psychNorms.csv")
URL = "https://raw.githubusercontent.com/Zak-Hussain/psychNorms/main/psychNorms.zip"
COLS = {"aoa": "aoa_kuperman", "conc": "concreteness_brysbaert", "freq": "frequency_subtlexus"}

if not os.path.exists(CSV):
    os.makedirs(CARPETA, exist_ok=True)
    print("bajando psychNorms.zip…", file=sys.stderr)
    datos = urllib.request.urlopen(URL, timeout=120).read()
    zipfile.ZipFile(io.BytesIO(datos)).extractall(CARPETA)

csv.field_size_limit(10**9)
normas = {}
with open(CSV, newline="", encoding="utf-8") as f:
    r = csv.reader(f)
    hdr = next(r)
    idx = {h: i for i, h in enumerate(hdr)}
    for row in r:
        w = row[0]
        d = {}
        for k, col in COLS.items():
            v = row[idx[col]]
            if v not in ("", "NA"):
                try:
                    d[k] = float(v)
                except ValueError:
                    pass
        if d:
            normas[w] = d
print(f"palabras con alguna norma: {len(normas):,}", file=sys.stderr)


def mediana(ws, k):
    vals = [normas[w][k] for w in ws if w in normas and k in normas[w]]
    return (round(statistics.median(vals), 2), len(vals)) if vals else (None, 0)


for ruta in sys.argv[1:]:
    variante = os.path.basename(ruta).replace("capas_", "").replace(".csv", "")
    cats = {"core": [], "satelite": [], "resto": []}
    with open(ruta, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            cats[row["categoria"]].append(row["palabra"])
    grupos = dict(cats)
    js = os.path.join(os.path.dirname(os.path.abspath(ruta)), f"nucleo_{variante}.json")
    if os.path.exists(js):
        grupos["minset_voraz"] = json.load(open(js, encoding="utf-8"))["minset_voraz"]
    salida = {}
    print(f"\n== {variante}")
    print(f"{'grupo':14} {'n':>7} {'edad (años)':>14} {'concreción 1-5':>16} {'log10 frec.':>14}")
    for g, ws in grupos.items():
        a, na = mediana(ws, "aoa")
        c, nc = mediana(ws, "conc")
        fr, nf = mediana(ws, "freq")
        salida[g] = {"n": len(ws), "aoa_mediana": a, "aoa_n": na, "conc_mediana": c, "conc_n": nc, "freq_mediana": fr, "freq_n": nf}
        print(f"{g:14} {len(ws):>7,} {str(a):>8} ({na:>5,}) {str(c):>8} ({nc:>5,}) {str(fr):>8} ({nf:>5,})")
    with open(os.path.join(AQUI, f"normas_{variante}.json"), "w", encoding="utf-8") as f:
        json.dump(salida, f, ensure_ascii=False, indent=1)
