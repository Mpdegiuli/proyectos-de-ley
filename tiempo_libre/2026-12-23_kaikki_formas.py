#!/usr/bin/env python3
"""
kaikki_formas.py — saca de la copia del Wikcionario en kaikki.org todas las formas
latinas (lemas y formas flexionadas) y las escribe una por línea, en minúscula,
con u por v e i por j, sin signos de cantidad (macrones).

Lee el volcado por la entrada estándar para no guardar el archivo entero (1,25 GB):

    curl -s https://kaikki.org/dictionary/Latin/kaikki.org-dictionary-Latin.jsonl \
      | python3 kaikki_formas.py > 2026-12-23_formas_latin.txt

Cada línea del volcado es una entrada (JSON). Se toman el campo "word" y los
"forms" (tablas de flexión), salvo las etiquetas que no son formas.
"""
import json
import sys
import unicodedata

NO_FORMA = {"table-tags", "inflection-template", "class", "romanization", "canonical"}


def limpiar(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")  # saca macrones y acentos
    s = s.lower().replace("v", "u").replace("j", "i")
    return s


def main():
    formas = set()
    entradas = 0
    for linea in sys.stdin:
        try:
            d = json.loads(linea)
        except json.JSONDecodeError:
            continue
        entradas += 1
        w = d.get("word")
        if w:
            formas.add(limpiar(w))
        for f in d.get("forms", []) or []:
            if set(f.get("tags", [])) & NO_FORMA:
                continue
            forma = f.get("form")
            if forma:
                formas.add(limpiar(forma))
    limpias = sorted(f for f in formas if f.isalpha() and f.isascii())
    for f in limpias:
        print(f)
    print(f"entradas: {entradas}; formas: {len(limpias)}", file=sys.stderr)


if __name__ == "__main__":
    main()
