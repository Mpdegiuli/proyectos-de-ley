#!/usr/bin/env python3
"""Cuántas veces, entre 1684 y 1872, el año lunisolar japonés tuvo la forma del año gregoriano.

Lee `daisho_1684_1872.csv`, transcripción de la tabla "大小対照表（年順）" de la exposición
"日本の暦" de la Biblioteca Nacional de la Dieta (https://www.ndl.go.jp/koyomi/chapter2/s1.html):
para cada año, qué meses fueron grandes (大, 30 días) y cuáles chicos (小, 29 días), con los
intercalares marcados con 閏. Los meses del calendario lunisolar no son los meses gregorianos:
el "mes 1" de 1837 empezó el 5 de febrero de 1837 del calendario occidental; acá solo importa
la forma (qué números son grandes y cuáles chicos).

El patrón gregoriano: grandes (31 días) 1 3 5 7 8 10 12; chicos (30 o 28) 2 4 6 9 11.

Uso: python3 daisho.py [daisho_1684_1872.csv]
"""
import csv
import sys
from collections import Counter

GREG_DAI = {1, 3, 5, 7, 8, 10, 12}
GREG_SHO = {2, 4, 6, 9, 11}


def parse(cell):
    """'1 3 閏4 5' -> (meses comunes, intercalares)"""
    comunes, interc = [], []
    for tok in cell.split():
        if tok.startswith("閏"):
            interc.append(int(tok[1:]))
        else:
            comunes.append(int(tok))
    return comunes, interc


def main(path):
    anios = []
    with open(path, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if not row["dai"]:  # fila de cambio de era, sin datos
                continue
            dai, dai_i = parse(row["dai"])
            sho, sho_i = parse(row["sho"])
            n = len(dai) + len(dai_i) + len(sho) + len(sho_i)
            interc = dai_i + sho_i
            assert n in (12, 13), (row["seireki"], n)
            assert (n == 13) == (len(interc) == 1), (row["seireki"], n, interc)
            assert sorted(dai + sho) == list(range(1, 13)), row["seireki"]
            dias = 30 * (len(dai) + len(dai_i)) + 29 * (len(sho) + len(sho_i))
            anios.append(dict(anio=int(row["seireki"]), kanshi=row["kanshi"],
                              dai=set(dai), sho=set(sho), interc=interc,
                              interc_dai=bool(dai_i), n=n, dias=dias))

    print(f"Años leídos: {len(anios)} ({anios[0]['anio']}–{anios[-1]['anio']})")
    comunes = [a for a in anios if a["n"] == 12]
    bisiestos = [a for a in anios if a["n"] == 13]
    print(f"Años de 12 meses: {len(comunes)}; de 13 (con mes intercalar): {len(bisiestos)}")
    c = Counter(a["dias"] for a in comunes)
    print("Días de los años comunes:", ", ".join(f"{d}: {k} años" for d, k in sorted(c.items())))
    print("Grandes por año común:", ", ".join(f"{g}: {k}" for g, k in sorted(Counter(len(a['dai']) for a in comunes).items())))

    patrones = Counter(frozenset(a["dai"]) for a in comunes)
    print(f"Patrones distintos entre los {len(comunes)} años comunes: {len(patrones)}")
    print("Patrones que se repiten:")
    for p, k in sorted(patrones.items(), key=lambda kv: -kv[1]):
        if k > 1:
            print(f"  grandes {' '.join(map(str, sorted(p)))}: {k} años "
                  f"({', '.join(str(a['anio']) for a in comunes if a['dai'] == set(p))})")

    print()
    print("Años con la forma exacta del año gregoriano (grandes 1 3 5 7 8 10 12, sin intercalar):")
    iguales = [a for a in comunes if a["dai"] == GREG_DAI]
    for a in iguales:
        print(f"  {a['anio']} ({a['kanshi']}): {a['dias']} días")
    if not iguales:
        print("  ninguno")

    print()
    print("Distancia al patrón gregoriano (meses que cambian de clase), años comunes:")
    dist = Counter(len(a["dai"] ^ GREG_DAI) for a in comunes)
    for d, k in sorted(dist.items()):
        print(f"  {d:2d} meses distintos: {k} años")

    print()
    print("Años de 13 meses cuyos doce meses numerados tienen la forma gregoriana:")
    for a in bisiestos:
        if a["dai"] == GREG_DAI:
            print(f"  {a['anio']} ({a['kanshi']}): intercalar 閏{a['interc'][0]}"
                  f" ({'grande' if a['interc_dai'] else 'chico'})")

    print()
    print("Los tres años de las adivinanzas de la Wikipedia japonesa (大小暦):")
    for y in (1697, 1801, 1837):
        a = next(x for x in anios if x["anio"] == y)
        interc = ""
        if a["interc"]:
            interc = f" (más el intercalar 閏{a['interc'][0]}, {'grande' if a['interc_dai'] else 'chico'})"
        print(f"  {y}: grandes {' '.join(map(str, sorted(a['dai'])))};"
              f" chicos {' '.join(map(str, sorted(a['sho'])))}{interc}; {a['n']} meses, {a['dias']} días")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "daisho_1684_1872.csv")
