#!/usr/bin/env python3
"""dekses.py — las dieciséis reglas como lector.

Lee uno o más textos en esperanto y, palabra por palabra, dice dos cosas:
  1. si la palabra está en el diccionario hunspell de esperanto (eo.dic / eo.aff,
     de Artur Trzewik, 2010, GPL; el que trae LibreOffice), consultado con spylls,
     una implementación de hunspell en Python puro;
  2. qué terminación tiene según la gramática del Unua Libro (1887): -o -oj -on -ojn
     sustantivo (regla 2), -a -aj -an -ajn adjetivo (3), -e -en adverbio (7),
     -as -is -os -us -u -i verbo (6), o si pertenece a una de las clases cerradas
     (artículo, pronombres, numerales, preposiciones, conjunciones, correlativos,
     partículas) que la gramática enumera.
Al final cuenta cuántas palabras cubre cada regla, cuántas quedaron fuera del
diccionario (y cuáles), y si el texto usa las letras con sombrero (ĉ ĝ ĥ ĵ ŝ ŭ),
el sistema h (ch gh hh jh sh u) que el Unua Libro autoriza cuando la imprenta no
tiene los tipos, o el sistema x (cx gx hx jx sx ux) que vino después.

Uso: python3 dekses.py RUTA_DICCIONARIO_SIN_EXTENSION archivo1.txt [archivo2.txt ...]
     (RUTA es el prefijo común de eo.dic y eo.aff, por ejemplo dicts/eo)
Requiere: pip install spylls
"""
import re
import sys
from collections import Counter

from spylls.hunspell import Dictionary

# Clases cerradas (las que la gramática de 1887 da por lista o por regla propia).
ARTIKOLO = {"la"}
PRONOMOJ = {"mi", "vi", "li", "ŝi", "ĝi", "si", "ni", "ili", "oni", "ci"}
NUMERALOJ = {"nul", "unu", "du", "tri", "kvar", "kvin", "ses", "sep", "ok", "naŭ", "dek", "cent", "mil"}
PREPOZICIOJ = {"al", "anstataŭ", "antaŭ", "apud", "ĉe", "ĉirkaŭ", "da", "de", "dum", "ekster", "el",
               "en", "ĝis", "inter", "je", "kontraŭ", "krom", "kun", "laŭ", "malgraŭ", "per", "po",
               "por", "post", "preter", "pri", "pro", "sen", "sub", "super", "sur", "tra", "trans"}
KONJUNKCIOJ = {"kaj", "aŭ", "sed", "nek", "ke", "ĉar", "se", "kvankam", "do", "tamen", "ol", "ĉu"}
PARTIKULOJ = {"ne", "jes", "ja", "jen", "eĉ", "ajn", "ĉi", "nur", "tre", "tro", "pli", "plej", "ju", "des",
              "ankaŭ", "ankoraŭ", "almenaŭ", "apenaŭ", "baldaŭ", "hieraŭ", "hodiaŭ", "morgaŭ", "preskaŭ",
              "kvazaŭ", "plu", "tuj", "jam", "for", "mem", "ambaŭ", "nun", "ĵus", "ĉiam", "tiam", "kiam",
              "iam", "neniam"}
# Correlativos: ki-/ti-/i-/ĉi-/neni- + -o -u -a -e -es -el -am -al -om
KORELATIVO = re.compile(r"^(ki|ti|i|ĉi|neni)(o|u|a|e|es|el|am|al|om)(j?n?)$")

FINAĴOJ = [  # orden importa: primero las largas
    ("ojn", "sustantivo (regla 2)"), ("oj", "sustantivo (regla 2)"), ("on", "sustantivo (regla 2)"),
    ("ajn", "adjetivo (regla 3)"), ("aj", "adjetivo (regla 3)"), ("an", "adjetivo (regla 3)"),
    ("en", "adverbio (regla 7)"),
    ("as", "verbo (regla 6)"), ("is", "verbo (regla 6)"), ("os", "verbo (regla 6)"),
    ("us", "verbo (regla 6)"),
    ("o", "sustantivo (regla 2)"), ("a", "adjetivo (regla 3)"), ("e", "adverbio (regla 7)"),
    ("u", "verbo (regla 6)"), ("i", "verbo (regla 6)"),
]

PALABRA = re.compile(r"[A-Za-zĈĜĤĴŜŬĉĝĥĵŝŭ']+")


def clase(w):
    lw = w.lower().strip("'")
    if lw in ARTIKOLO:
        return "artículo (regla 1)"
    if lw in PRONOMOJ or re.fullmatch(r"(mi|vi|li|ŝi|ĝi|si|ni|ili|oni|ci)(a|aj|an|ajn|n)", lw):
        return "pronombre (regla 5)"
    if lw in NUMERALOJ or re.fullmatch(r"(unu|du|tri|kvar|kvin|ses|sep|ok|naŭ|dek|cent|mil)+(a|e|o|aj|an|on|oj|ojn)?", lw):
        return "numeral (regla 4)"
    if lw in PREPOZICIOJ:
        return "preposición (regla 8)"
    if lw in KONJUNKCIOJ:
        return "conjunción"
    if lw in PARTIKULOJ:
        return "partícula"
    if KORELATIVO.match(lw):
        return "correlativo"
    if lw.endswith("'"):
        return "elisión (regla 16)"
    for fin, nombre in FINAĴOJ:
        if lw.endswith(fin) and len(lw) > len(fin):
            return nombre
    return "sin terminación reconocible"


def sistema(texto):
    hat = len(re.findall(r"[ĉĝĥĵŝŭĈĜĤĴŜŬ]", texto))
    x = len(re.findall(r"(?i)[cghjs]x|ux", texto))
    h = len(re.findall(r"(?i)\b\w*(?:ch|gh|jh|sh)\w*\b", texto))
    return hat, x, h


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    dic = Dictionary.from_files(sys.argv[1])
    total = Counter()
    fuera_total = []
    for ruta in sys.argv[2:]:
        texto = open(ruta, encoding="utf-8").read()
        palabras = PALABRA.findall(texto)
        clases = Counter()
        fuera = []
        for w in palabras:
            c = clase(w)
            clases[c] += 1
            ok = dic.lookup(w) or dic.lookup(w.lower()) or dic.lookup(w.strip("'"))
            if not ok:
                fuera.append(w)
        hat, x, h = sistema(texto)
        n = len(palabras)
        print(f"== {ruta}: {n} palabras; fuera del diccionario: {len(fuera)} ({100*len(fuera)/n:.1f} %)")
        print("   fuera:", ", ".join(fuera) if fuera else "ninguna")
        print(f"   letras con sombrero: {hat}; sistema x: {x}; sistema h (ch/gh/jh/sh): {h}")
        for c, k in clases.most_common():
            print(f"   {k:4d}  {c}")
        total.update(clases)
        fuera_total += fuera
    if len(sys.argv) > 3:
        n = sum(total.values())
        print(f"== TOTAL: {n} palabras; fuera del diccionario: {len(fuera_total)} ({100*len(fuera_total)/n:.1f} %)")
        for c, k in total.most_common():
            print(f"   {k:4d}  {c}  ({100*k/n:.1f} %)")


if __name__ == "__main__":
    main()
