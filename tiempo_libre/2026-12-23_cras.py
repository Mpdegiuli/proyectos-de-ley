#!/usr/bin/env python3
"""
cras.py — ¿cuántas series de siete iniciales dicen algo en latín?

Cuaderno de tiempo libre del 23/12/2026. Las siete antífonas de la O (Sapientia,
Adonai, Radix, Clavis, Oriens, Rex, Emmanuel) tienen por iniciales S-A-R-C-O-R-E;
leídas de atrás para adelante dan ERO CRAS, "mañana estaré". Este script mide
cuán raro es eso: (1) de las 2.520 maneras distintas de ordenar esas siete letras,
cuántas se dejan leer como una, dos o tres palabras latinas, al derecho o al
revés; (2) de siete iniciales sacadas al azar con la frecuencia de las iniciales
latinas, qué proporción dice algo.

"Palabra latina" = forma que (a) figura como lema o forma flexionada en el
Wikcionario (volcado de kaikki.org, extraído con kaikki_formas.py), (b) aparece al
menos N veces en los textos de The Latin Library (copia de CLTK:
github.com/cltk/lat_text_latin_library) y (c) tiene alguna vocal. Sin (a), el
corpus solo deja pasar abreviaturas y ruido ("sc", "rr", "cro"); sin (b), el
Wikcionario deja pasar un millón de formas que nadie escribió nunca. u/v y i/j se
unifican (u, i), como en las inscripciones.

Uso:
    python3 cras.py RUTA_AL_CORPUS --formas 2026-12-23_formas_latin.txt [--min 5] [--muestras 200000] [--semilla 1]

Escribe en la salida estándar; el cuaderno guarda esa salida en
2026-12-23_salida_cras.txt. Dependencias: solo la biblioteca estándar.
"""
import argparse
import collections
import itertools
import json
import os
import random
import re
import sys

LETRAS = re.compile(r"[a-z]+")


def normalizar(palabra):
    return palabra.replace("v", "u").replace("j", "i")


def cargar_corpus(ruta):
    """Devuelve Counter de formas normalizadas (minúsculas, u/i) y el total de fichas."""
    cuenta = collections.Counter()
    archivos = 0
    for raiz, _dirs, nombres in os.walk(ruta):
        if ".git" in raiz:
            continue
        for nombre in nombres:
            if not nombre.endswith(".txt"):
                continue
            archivos += 1
            with open(os.path.join(raiz, nombre), encoding="utf-8", errors="ignore") as f:
                for linea in f:
                    for p in LETRAS.findall(linea.lower()):
                        cuenta[normalizar(p)] += 1
    return cuenta, archivos


def lecturas(cadena, lexico, max_palabras=3):
    """Todas las particiones de `cadena` en hasta max_palabras palabras del léxico."""
    n = len(cadena)
    salidas = []

    def rec(i, acumulado):
        if i == n:
            salidas.append(tuple(acumulado))
            return
        if len(acumulado) == max_palabras:
            return
        for j in range(i + 1, n + 1):
            trozo = cadena[i:j]
            if trozo in lexico:
                rec(j, acumulado + [trozo])

    rec(0, [])
    return salidas


def mejor(lects):
    """La lectura con menos palabras (y, a igualdad, la primera)."""
    return min(lects, key=len) if lects else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("corpus")
    ap.add_argument("--min", type=int, default=5, help="apariciones mínimas para contar como palabra")
    ap.add_argument("--muestras", type=int, default=200000)
    ap.add_argument("--semilla", type=int, default=1)
    ap.add_argument("--json", default=None, help="archivo donde guardar los números")
    ap.add_argument("--formas", default=None, help="lista de formas del Wikcionario (una por línea)")
    args = ap.parse_args()

    cuenta, archivos = cargar_corpus(args.corpus)
    total = sum(cuenta.values())
    print(f"corpus: {archivos} archivos, {total:,} fichas, {len(cuenta):,} formas distintas".replace(",", "."))
    diccionario = None
    if args.formas:
        diccionario = {l.strip() for l in open(args.formas, encoding="utf-8") if l.strip()}
        print(f"diccionario: {len(diccionario):,} formas del Wikcionario".replace(",", "."))

    def es_palabra(p):
        if not any(v in p for v in "aeiouy"):
            return False
        return diccionario is None or p in diccionario

    lexicos = {}
    for umbral in (1, args.min, 50):
        lexicos[umbral] = {p for p, c in cuenta.items() if c >= umbral and len(p) <= 8 and es_palabra(p)}
        print(f"  palabras con >= {umbral} apariciones (hasta 8 letras): {len(lexicos[umbral]):,}".replace(",", "."))
    lexico = lexicos[args.min]

    # Las palabras del acróstico, en el corpus
    print()
    for p in ("ero", "cras", "uero", "sapientia", "adonai", "radix", "clauis", "oriens", "rex", "emmanuel", "uirgo"):
        print(f"  {p:10s} {cuenta.get(p, 0):>8,}".replace(",", "."))

    # 1. Las siete letras de las antífonas, en todos sus órdenes
    letras = "sarcore"
    ordenes = sorted(set("".join(p) for p in itertools.permutations(letras)))
    print(f"\n1. órdenes distintos de las letras {letras.upper()}: {len(ordenes)}")
    legibles = {}
    for o in ordenes:
        l = lecturas(o, lexico)
        if l:
            legibles[o] = mejor(l)
    por_n = collections.Counter(len(v) for v in legibles.values())
    print(f"   se dejan leer (hasta 3 palabras con >= {args.min} apariciones): {len(legibles)} "
          f"({100*len(legibles)/len(ordenes):.1f} %): {dict(sorted(por_n.items()))} por cantidad de palabras")
    dos = {o: v for o, v in legibles.items() if len(v) <= 2}
    print(f"   en una o dos palabras: {len(dos)} ({100*len(dos)/len(ordenes):.1f} %)")
    for o, v in sorted(dos.items(), key=lambda kv: (len(kv[1]), kv[0])):
        frec = min(cuenta[w] for w in v)
        print(f"     {o.upper()}  ->  {' '.join(v)}   (la palabra menos frecuente aparece {frec} veces)")
    # con palabras comunes (>= 50)
    comunes = {o: mejor(lecturas(o, lexicos[50])) for o in ordenes if lecturas(o, lexicos[50])}
    dos_c = {o: v for o, v in comunes.items() if len(v) <= 2}
    print(f"   en una o dos palabras COMUNES (>= 50 apariciones): {len(dos_c)}")
    for o, v in sorted(dos_c.items(), key=lambda kv: (len(kv[1]), kv[0])):
        print(f"     {o.upper()}  ->  {' '.join(v)}")

    print("\n   los órdenes atestiguados:")
    for nombre, orden in (("Roma (breviario), al derecho", "sarcore"),
                          ("Roma (breviario), al revés", "erocras"),
                          ("Metz según Amalario, al derecho", "sceroaru"),
                          ("Metz según Amalario, al revés", "uraorecs"),
                          ("Sarum (ocho), al derecho", "sarcoreu"),
                          ("Sarum (ocho), al revés", "uerocras")):
        l = lecturas(orden, lexico)
        print(f"     {nombre:34s} {orden.upper():9s} -> {' '.join(mejor(l)) if l else '(nada)'}")

    # 2. Iniciales al azar
    rng = random.Random(args.semilla)
    tipos = [p for p, c in cuenta.items() if c >= args.min and es_palabra(p)]
    dist_tipos = collections.Counter(p[0] for p in tipos)
    dist_fichas = collections.Counter()
    for p, c in cuenta.items():
        if c >= args.min and es_palabra(p):
            dist_fichas[p[0]] += c
    print("\n2. iniciales al azar")
    print("   distribución de iniciales (por tipo, formas con >= {} apariciones):".format(args.min))
    tot_t = sum(dist_tipos.values())
    print("     " + "  ".join(f"{k}:{100*v/tot_t:.1f}" for k, v in sorted(dist_tipos.items(), key=lambda kv: -kv[1])))
    resultados = {}
    for nombre, dist in (("por tipo", dist_tipos), ("por ficha", dist_fichas)):
        alfabeto = list(dist.keys())
        pesos = [dist[k] for k in alfabeto]
        for largo in (7, 8):
            n_der2 = n_rev2 = n_alg2 = n_der3 = n_rev3 = n_alg3 = 0
            for _ in range(args.muestras):
                s = "".join(rng.choices(alfabeto, pesos, k=largo))
                ld = lecturas(s, lexico)
                lr = lecturas(s[::-1], lexico)
                d2 = any(len(x) <= 2 for x in ld)
                r2 = any(len(x) <= 2 for x in lr)
                n_der2 += d2
                n_rev2 += r2
                n_alg2 += (d2 or r2)
                n_der3 += bool(ld)
                n_rev3 += bool(lr)
                n_alg3 += bool(ld or lr)
            m = args.muestras
            clave = f"{nombre}, {largo} letras"
            resultados[clave] = dict(hasta2_derecho=n_der2 / m, hasta2_reves=n_rev2 / m, hasta2_alguno=n_alg2 / m,
                                     hasta3_derecho=n_der3 / m, hasta3_reves=n_rev3 / m, hasta3_alguno=n_alg3 / m)
            print(f"   {clave}: en <= 2 palabras: al derecho {100*n_der2/m:.2f} %, al revés {100*n_rev2/m:.2f} %, "
                  f"alguno de los dos {100*n_alg2/m:.2f} %; en <= 3 palabras: alguno {100*n_alg3/m:.1f} %")

    if args.json:
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump(dict(archivos=archivos, fichas=total, formas=len(cuenta),
                           umbral=args.min, ordenes=len(ordenes), legibles_hasta3=len(legibles),
                           legibles_hasta2={o: list(v) for o, v in dos.items()},
                           comunes_hasta2={o: list(v) for o, v in dos_c.items()},
                           azar=resultados, dist_tipos=dict(dist_tipos)), f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
