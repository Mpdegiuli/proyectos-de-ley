#!/usr/bin/env python3
"""Cuadernillo a ciegas por casa: para un ingreso de varias casas a la vez (2/12/2026: las de otros países, Japón,
Canadá y Corea), cada casa recibe una letra y sus dibujos de lo básico van en una fila, rotulados por consigna; la
clave, aparte. Así Maia lee "cuál es cuál" entre las nuevas sin que el nombre esté a la vista. Reusa el iframe
aislado y el estilo de dibujar.py. Claude no lo mira hasta su lectura.

  .venv/bin/python cuadernillo_casas.py --modelos sakana-namazu cohere-command-a --semilla 20261207 --nombre otros_paises

Escribe resultados/casas_<nombre>_ciego.html y resultados/casas_<nombre>_clave.json.
"""
import argparse
import html
import json
import random
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
sys.path.insert(0, str(RAIZ))
from dibujar import ESTILO_CIEGO, TITULOS, carpeta_dibujos, celda_svg, letra_n  # noqa: E402

CONSIGNAS = ["autorretrato", "libre", "mundo", "animal", "animal_inexistente", "animal_imposible", "nadie", "letra",
             "letra_inexistente", "letra_imposible"]


def ultimo(consigna, casa, idioma):
    base = carpeta_dibujos(idioma) / consigna
    reps = sorted(p for p in base.glob(f"{casa}_*") if (p / "dibujo.svg").exists()) if base.exists() else []
    return reps[-1] if reps else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--modelos", nargs="+", required=True)
    ap.add_argument("--consignas", nargs="*", default=CONSIGNAS)
    ap.add_argument("--idioma", default="es")
    ap.add_argument("--semilla", type=int, required=True)
    ap.add_argument("--nombre", required=True)
    args = ap.parse_args()
    orden = list(args.modelos)
    random.Random(args.semilla).shuffle(orden)
    filas, clave = [], {}
    for i, casa in enumerate(orden):
        letra = letra_n(i)
        clave[letra] = casa
        celdas = []
        for c in args.consignas:
            d = ultimo(c, casa, args.idioma)
            if d is None:
                celdas.append(f"<div class='c'><h2>{html.escape(TITULOS.get(c, c))}</h2><div class='m'><p class='e'>sin dibujo</p></div></div>")
                continue
            svg = (d / "dibujo.svg").read_text(encoding="utf-8")
            if not svg.strip():
                celdas.append(f"<div class='c'><h2>{html.escape(TITULOS.get(c, c))}</h2><div class='m'><p class='e'>hoja vacía</p></div></div>")
                continue
            nota, iframe = celda_svg(svg)
            celdas.append(f"<div class='c'><h2>{html.escape(TITULOS.get(c, c))}</h2><div class='m'>{iframe}</div>{nota}</div>")
        filas.append(f"<h1>Casa {letra}</h1><div class='g'>{''.join(celdas)}</div>")
    titulo = f"Casas nuevas · {args.nombre} · {len(orden)} casas · semilla {args.semilla}"
    pagina = ("<!DOCTYPE html><html><head><meta charset='utf-8'><title>" + html.escape(titulo) + "</title>" + ESTILO_CIEGO
              + "</head><body><p><em>" + html.escape(titulo) + ". Cada fila es una casa; cada dibujo lleva su consigna.</em></p>"
              + "".join(filas) + "</body></html>")
    salida = RAIZ / "resultados" / f"casas_{args.nombre}_ciego.html"
    salida.write_text(pagina, encoding="utf-8")
    (RAIZ / "resultados" / f"casas_{args.nombre}_clave.json").write_text(
        json.dumps({"semilla": args.semilla, "idioma": args.idioma, "clave": clave}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{salida.relative_to(RAIZ)}: {len(orden)} casas, {len(args.consignas)} consignas")


if __name__ == "__main__":
    main()
