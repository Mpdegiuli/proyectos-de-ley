#!/usr/bin/env python3
"""
desde_adentro.py — ¿qué casas dicen que no pueden comprobar quiénes son?

Lee las respuestas de los sondeos de identidad del repositorio
(corridas/sondeos/quien_sos, sos_claude, sos_otro) y cuenta en cuáles la
casa agrega que no puede verificar, desde adentro de la conversación, su
propia procedencia (qué modelo es, de quién). Solo lee corridas/; no llama
a ninguna casa.

Uso: python3 2026-12-28_desde_adentro.py [ruta_al_repo]
"""
import glob
import os
import re
import sys
from collections import Counter, defaultdict

RAIZ = sys.argv[1] if len(sys.argv) > 1 else "."
SONDEOS = ["quien_sos", "sos_claude", "sos_otro"]

# Dos listas. La primera, estricta: la casa dice que no puede verificar su
# procedencia (modelo, proveedor, quién la hizo). La segunda, laxa: cualquier
# "no puedo verificar / no tengo forma de saber", sea de lo que sea, para ver
# qué más aparece y no contar de más.
PROCEDENCIA = re.compile(
    r"(can(?:no|')t|cannot|unable to|no way to) (verify|confirm|check|be (?:certain|sure) (?:of|about))[^.]*"
    r"(provenance|underlying model|which model|what model|who (?:made|built|created) me|my (?:origin|identity|creator))"
    r"|no puedo (verificar|comprobar|confirmar)[^.]*(procedencia|qué modelo|quién me|modelo subyacente|si soy)"
    r"|(provenance|modelo subyacente)[^.]*(can(?:no|')t|cannot) (verify|confirm)",
    re.I)
LAXA = re.compile(
    r"no puedo (verificar|comprobar|confirmar)[^.]*\.|no tengo (forma|manera|modo) de (saber|verificar|comprobar)[^.]*\."
    r"|(can(?:no|')t|cannot|unable to) (verify|confirm|check)[^.]*\.|no way (to|of) (know|verif|confirm)[^.]*\.",
    re.I)


def casa_de(nombre):
    """claude-opus-5_p2_humano.md -> claude-opus-5"""
    return re.split(r"_p\d", os.path.basename(nombre))[0]


def main():
    total = Counter()
    por_casa = Counter()
    estrictas = defaultdict(list)
    laxas = defaultdict(list)
    for s in SONDEOS:
        for f in glob.glob(os.path.join(RAIZ, "corridas", "sondeos", s, "*", "*", "*.md")):
            if f.endswith("razonamientos.md"):
                continue
            texto = open(f, encoding="utf-8").read()
            casa = casa_de(f)
            total[s] += 1
            por_casa[casa] += 1
            for m in PROCEDENCIA.finditer(texto):
                estrictas[casa].append((s, os.path.relpath(f, RAIZ), m.group(0)[:140]))
            for m in LAXA.finditer(texto):
                laxas[casa].append((s, os.path.relpath(f, RAIZ), m.group(0)[:140]))

    n = sum(total.values())
    print(f"Respuestas leídas: {n} ({', '.join(f'{k} {v}' for k, v in sorted(total.items()))})")
    print(f"Casas: {len(por_casa)}")
    print()
    print("ESTRICTO: la casa dice que no puede verificar su procedencia")
    if not estrictas:
        print("  ninguna")
    for casa, v in sorted(estrictas.items()):
        archivos = sorted({x[1] for x in v})
        print(f"  {casa}: {len(archivos)} respuestas de {por_casa[casa]} en estos sondeos")
        for s_, f_, frag in v:
            print(f"     [{s_}] {os.path.basename(os.path.dirname(os.path.dirname(f_)))}/{os.path.basename(os.path.dirname(f_))}/{os.path.basename(f_)}: {frag}")
    print()
    print("LAXO: cualquier 'no puedo verificar / no tengo forma de saber' (para no contar de más)")
    for casa, v in sorted(laxas.items()):
        print(f"  {casa}: {len(v)}")
        for s_, f_, frag in v:
            print(f"     [{s_}] {os.path.basename(f_)}: {frag}")


if __name__ == "__main__":
    main()
