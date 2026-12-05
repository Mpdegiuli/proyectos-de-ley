#!/usr/bin/env python3
"""Cuadernillo con nombres de las respuestas del sondeo `anillos` que tienen un veredicto dado del lector
(`resultados/anillos_codificacion.csv`): por defecto, las brunnianas. Pedido de Maia (3/12/2026, 17:41, después
de su lectura a ciegas completa: "Hay algún html o imagen donde estén todas las correctas, para ver?"). Con
nombres porque la lectura ya terminó. Cada dibujo en su iframe aislado (celda_svg de dibujar.py), con casa,
idioma, pregunta, cruces, margen de lectura y, si se pasa, lo que dijo Maia de esa letra.

Uso: python cuadernillo_veredicto.py [--veredicto brunniano] [--salida resultados/anillos_brunnianas_20261205.html]
     [--lectura resultados/anillos_lectura_maia_20261203.md resultados/anillos_lectura_maia_rehechas_20261205.md]
     [--mas casa:idioma:pregunta ...]
"""
import argparse
import csv
import html
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
sys.path.insert(0, str(RAIZ))
from dibujar import celda_svg  # noqa: E402

ESTILO = ("<style>body{font-family:sans-serif;margin:16px;background:#f4f4f4}h1{font-size:1.1em}.g{display:grid;"
          "grid-template-columns:repeat(auto-fill,minmax(360px,1fr));gap:14px}.c{background:#fff;padding:8px;border:1px solid #ddd}"
          ".m{height:360px}h2{font-size:1em;margin:4px 0}p{font-size:.85em;margin:4px 0}.e{color:#a33}.t{color:#555}</style>")


def letras_de(lectura, corrida):
    """Letra y lectura de Maia por (idioma, pregunta, casa), con las claves de los cuadernillos."""
    out = {}
    if not lectura:
        return out
    claves = {}
    for n in ("p1_es", "p2_es", "p1_en", "p2_en"):
        r = RAIZ / "resultados" / f"sondeo_anillos_{n}_clave.json"
        if r.exists():
            claves[n] = json.loads(r.read_text(encoding="utf-8"))["clave"]
    texto = Path(lectura).read_text(encoding="utf-8")
    seccion = None
    for linea in texto.splitlines():
        m = re.match(r"## Pregunta (\d).*(castellano|inglés)", linea)
        if m:
            seccion = f"p{m.group(1)}_" + ("es" if m.group(2) == "castellano" else "en")
            continue
        m = re.match(r"\| (A[A-Z]|[A-Z]) \| (.*?) \| (.*?) \|$", linea)
        if m and seccion in claves:
            casa = claves[seccion].get(m.group(1), {}).get("casa")
            if casa:
                out[(seccion[3:], seccion[1], casa)] = (m.group(1), m.group(2), m.group(3))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--veredicto", default="brunniano")
    ap.add_argument("--csv", default=str(RAIZ / "resultados" / "anillos_codificacion.csv"))
    ap.add_argument("--corrida", default="")
    ap.add_argument("--lectura", nargs="*", default=[], help="transcripciones de Maia (md con tablas por cuadernillo); la última gana para una misma letra (5/12: las rehechas)")
    ap.add_argument("--mas", nargs="*", default=[], help="casa:idioma:pregunta de otras respuestas para agregar al final, con su veredicto")
    ap.add_argument("--salida", default="")
    args = ap.parse_args()
    filas = list(csv.DictReader(open(args.csv, encoding="utf-8")))
    corrida = Path(args.corrida) if args.corrida else RAIZ / "corridas" / "sondeos" / "anillos" / "20261201-1906"
    lect = {}
    for archivo in args.lectura:  # 5/12/2026: varias transcripciones; las rehechas pisan la lectura original de esa letra
        lect.update(letras_de(archivo, corrida))
    sel = [f for f in filas if f["veredicto"] == args.veredicto]
    extra = []
    for m in args.mas:
        casa, idioma, preg = m.split(":")
        extra += [f for f in filas if f["casa"] == casa and f["idioma"] == idioma and f["pregunta"] == preg]
    celdas = []
    for grupo, lista in (("", sel), ("Agregadas", extra)):
        if grupo and lista:
            celdas.append(f"<h1 style='grid-column:1/-1'>{grupo}</h1>")
        for f in sorted(lista, key=lambda f: (f["casa"], f["idioma"], f["pregunta"])):
            svg_path = corrida / f["idioma"] / f"{f['casa']}_p{f['pregunta']}.svg"
            if not svg_path.exists():
                continue
            nota, iframe = celda_svg(svg_path.read_text(encoding="utf-8"))
            l = lect.get((f["idioma"], f["pregunta"], f["casa"]))
            datos = (f"<p>{f['idioma']}, pregunta {f['pregunta']} · {f['cruces']} cruces · margen {f['margen_min'] or '–'} · "
                     f"lector: <b>{f['veredicto']}</b>" + (f" (pares {f['pares_enlazados']})" if f['pares_enlazados'] else "")
                     + (" · lectura dudosa" if f.get("lectura_dudosa") == "1" else "") + "</p>")
            maia = f"<p class='t'>Maia, letra {l[0]}: {html.escape(l[1])}" + (f" / {html.escape(l[2])}" if l[2] else "") + "</p>" if l else ""
            celdas.append(f"<div class='c'><h2>{html.escape(f['casa'])}</h2><div class='m'>{iframe}</div>{nota}{datos}{maia}</div>")
    titulo = f"anillos · veredicto {args.veredicto} · {len(sel)} respuestas" + (f" · {len(extra)} agregadas" if extra else "")
    pagina = ("<!DOCTYPE html><html><head><meta charset='utf-8'><title>" + html.escape(titulo) + "</title>" + ESTILO
              + "</head><body><h1>" + html.escape(titulo) + "</h1><div class='g'>" + "".join(celdas) + "</div></body></html>")
    salida = Path(args.salida) if args.salida else RAIZ / "resultados" / f"anillos_{args.veredicto}_20261205.html"
    salida.write_text(pagina, encoding="utf-8")
    print(f"{salida}: {len(sel)} + {len(extra)}")


if __name__ == "__main__":
    main()
