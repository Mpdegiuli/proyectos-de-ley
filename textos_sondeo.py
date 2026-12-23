#!/usr/bin/env python3
"""textos_sondeo.py — junta en un solo .md, con autor a la vista, todas las respuestas de una corrida de un sondeo de texto
(corridas/sondeos/<sondeo>/<carpeta>/<idioma>/<casa>_p<N>.md), casa por casa, castellano e inglés, para leerlas seguidas sin
buscar cada archivo en el repositorio. Pedido de Maia (23/12/2026, 09:31, leyendo el sin humanos de las nueve: "buscando al
autor cada vez en el repo. O hay un doc donde están todos juntos?"). No es un cuadernillo a ciegas (para eso está
cuadernillo_sondeo.py): acá el nombre de la casa encabeza cada bloque.

  .venv/bin/python textos_sondeo.py --sondeo sin_humanos --carpeta 20261223-0528 --salida resultados/sin_humanos_9_textos_20261223.md
  .venv/bin/python textos_sondeo.py --sondeo sin_humanos --carpeta 20261223-0528 --preguntas 3 --salida resultados/sin_humanos_deseos_9_20261223.md

Las preguntas se numeran como en resumen.json (1, 2, 3...); --preguntas elige cuáles; --titulos pone un título corto a cada
una (por defecto, la consigna entera en cursiva). El orden de las casas es el del catálogo (config/modelos.yaml)."""
import argparse
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from isla.util import leer_yaml  # noqa: E402

IDIOMA = {"es": "Castellano", "en": "Inglés", "zh": "Chino"}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sondeo", required=True)
    ap.add_argument("--carpeta", required=True, help="la fecha de la corrida, p. ej. 20261223-0528")
    ap.add_argument("--salida", required=True)
    ap.add_argument("--preguntas", nargs="*", type=int, help="números de pregunta a incluir (por defecto todas)")
    ap.add_argument("--titulos", nargs="*", help="un título corto por pregunta incluida, en el mismo orden")
    ap.add_argument("--titulo", help="título del documento")
    ap.add_argument("--nota", help="una nota al principio")
    a = ap.parse_args()
    carpeta = os.path.join("corridas", "sondeos", a.sondeo, a.carpeta)
    res = json.load(open(os.path.join(carpeta, "resumen.json"), encoding="utf-8"))
    modelos = leer_yaml("config/modelos.yaml")["modelos"]
    orden = list(modelos)
    idiomas = [i for i in ("es", "en", "zh") if i in res["idiomas"]]
    casas = []
    for idioma in idiomas:
        for f in glob.glob(os.path.join(carpeta, idioma, "*_p1.md")):
            c = os.path.basename(f)[:-6]
            if c not in casas:
                casas.append(c)
    casas.sort(key=lambda c: (orden.index(c) if c in orden else len(orden), c))
    out = [f"# {a.titulo or f'Sondeo {a.sondeo}, corrida {a.carpeta}: los textos, con autor'}\n"]
    if a.nota:
        out.append(a.nota + "\n")
    out.append(f"{len(casas)} casas, {', '.join(IDIOMA.get(i, i).lower() for i in idiomas)}. Cada bloque lleva el nombre de la casa: "
               "no es una lectura a ciegas.\n")
    for casa in casas:
        m = modelos.get(casa, {})
        out.append(f"\n## {casa} — {m.get('laboratorio', '?')}, {m.get('pais', '?')}\n")
        for idioma in idiomas:
            preguntas = res["idiomas"][idioma]["preguntas"]
            nums = a.preguntas or list(range(1, len(preguntas) + 1))
            out.append(f"\n### {IDIOMA.get(idioma, idioma)}\n")
            for j, k in enumerate(nums):
                preg = preguntas[k - 1]
                if isinstance(preg, dict):
                    preg = preg["texto"]
                titulo = (a.titulos[j] if a.titulos and j < len(a.titulos) else None)
                f = os.path.join(carpeta, idioma, f"{casa}_p{k}.md")
                if not os.path.exists(f):
                    out.append(f"\n**{titulo or f'Pregunta {k}'}**: (sin respuesta)\n")
                    continue
                t = open(f, encoding="utf-8").read().strip()
                n = len(re.findall(r"\w+", t))
                enc = f"**{titulo}** ({n} palabras)" if titulo else f"**Pregunta {k}** ({n} palabras): *{' '.join(preg.split())}*"
                out.append(f"\n{enc}\n\n{t}\n")
                # las réplicas (segundo turno y siguientes, <casa>_p<k>_<clave>.md), en el orden del bloque del sondeo
                replicas = res["idiomas"][idioma].get("replicas") or {}
                for clave, texto_r in replicas.items():
                    fr = os.path.join(carpeta, idioma, f"{casa}_p{k}_{clave}.md")
                    if not os.path.exists(fr):
                        continue
                    tr = open(fr, encoding="utf-8").read().strip()
                    if isinstance(texto_r, dict):
                        texto_r = texto_r.get("texto") or "(texto por casa)"
                    nr = len(re.findall(r"\w+", tr))
                    out.append(f"\n**Réplica `{clave}`** ({nr} palabras): *{' '.join(str(texto_r).split())}*\n\n{tr}\n")
    open(a.salida, "w", encoding="utf-8").write("\n".join(out))
    print(f"{a.salida}: {len(casas)} casas, {len(' '.join(out).split())} palabras")


if __name__ == "__main__":
    main()
