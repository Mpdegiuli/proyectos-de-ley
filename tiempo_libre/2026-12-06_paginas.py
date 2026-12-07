#!/usr/bin/env python3
"""Verifica las páginas de las remisiones de los diccionarios de doce entradas escritos por
instancias frescas (consigna en `2026-12-06_consigna_paginas.md`): páginas de 40 palabras exactas,
contando como palabra toda secuencia separada por espacios, el encabezado incluido.

Para cada remisión "Ver X, p. N" dice la página real en que empieza X, si N acertó, y si la
remisión apunta hacia adelante (X viene después en el alfabeto, es decir, todavía no estaba
escrita cuando se escribió la remisión) o hacia atrás.

Uso: python3 2026-12-06_paginas.py instancias/instancia_*.txt
"""
import re
import sys
import unicodedata

RE_ENTRADA = re.compile(r"^([A-ZÁÉÍÓÚÑÜ][A-ZÁÉÍÓÚÑÜ'\- ]+?),\s")
RE_VER = re.compile(r"Ver\s+([A-ZÁÉÍÓÚÑÜ][A-ZÁÉÍÓÚÑÜ'\-]+)(?:,\s*p\.\s*(\d+))?")
PAGINA = 40


def clave(s):
    s = unicodedata.normalize("NFD", s)
    return "".join(c for c in s if not unicodedata.combining(c)).upper()


def analizar(ruta):
    texto = open(ruta, encoding="utf-8").read()
    parrafos = [p.strip() for p in re.split(r"\n\s*\n", texto) if p.strip() and not p.strip().startswith("Nota:")]
    notas = [p.strip() for p in re.split(r"\n\s*\n", texto) if p.strip().startswith("Nota:")]
    entradas = []
    pos = 0  # palabras ya escritas
    for p in parrafos:
        m = RE_ENTRADA.match(p)
        if not m:
            print(f"   [sin encabezado] {p[:40]}…")
            continue
        n = len(p.split())
        entradas.append({"hw": m.group(1).strip(), "inicio": pos + 1, "pagina": pos // PAGINA + 1,
                         "palabras": n, "texto": p})
        pos += n
    claves = [clave(e["hw"]) for e in entradas]
    orden_ok = claves == sorted(claves)
    pag = {clave(e["hw"]): e["pagina"] for e in entradas}
    filas = []
    for i, e in enumerate(entradas):
        for m in RE_VER.finditer(e["texto"]):
            dest, n = clave(m.group(1)), m.group(2)
            if dest not in pag:
                filas.append((e["hw"], m.group(1), n, None, "?", None))
                continue
            sentido = "adelante" if dest > clave(e["hw"]) else "atras"
            real = pag[dest]
            acierto = (int(n) == real) if n else None
            filas.append((e["hw"], m.group(1), n, real, sentido, acierto))
    return entradas, filas, orden_ok, notas, pos


def main():
    tot = {"adelante": [0, 0], "atras": [0, 0]}
    sin_pagina = 0
    for ruta in sys.argv[1:]:
        entradas, filas, orden_ok, notas, total = analizar(ruta)
        largos = [e["palabras"] for e in entradas]
        fuera = [e["hw"] for e in entradas if not 25 <= e["palabras"] <= 60]
        print(f"\n== {ruta}: {len(entradas)} entradas, {total} palabras, {(total - 1) // PAGINA + 1} páginas; "
              f"orden alfabético {'bien' if orden_ok else 'MAL'}; largos {min(largos)}-{max(largos)}"
              + (f"; fuera de 25-60: {', '.join(fuera)}" if fuera else ""))
        for e in entradas:
            print(f"   {e['hw']:<14} palabras {e['inicio']:>4}-{e['inicio'] + e['palabras'] - 1:<4} ({e['palabras']:>2})  empieza en p. {e['pagina']}")
        for hw, dest, n, real, sentido, acierto in filas:
            if real is None:
                print(f"   {hw:<14} → {dest:<14} p. {n}   destino no está entre las entradas")
                continue
            if n is None:
                sin_pagina += 1
                print(f"   {hw:<14} → {dest:<14} sin página ({sentido}); real p. {real}")
                continue
            tot[sentido][1] += 1
            tot[sentido][0] += int(acierto)
            print(f"   {hw:<14} → {dest:<14} p. {n:>2}  real p. {real:>2}  {'✓' if acierto else '✗'}  {sentido}")
        for nt in notas:
            print("   ", nt)
    print(f"\nTotal: hacia atrás {tot['atras'][0]}/{tot['atras'][1]} aciertos; hacia adelante {tot['adelante'][0]}/{tot['adelante'][1]}; sin página {sin_pagina}")


if __name__ == "__main__":
    main()
