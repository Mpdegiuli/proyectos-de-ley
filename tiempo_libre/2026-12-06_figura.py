#!/usr/bin/env python3
"""Figura del cuaderno del 6/12/2026: dos paneles en un SVG.

Arriba: las remisiones de la primera edición de la Encyclopaedia Britannica como arcos sobre el
orden de impresión (la línea del OCR, de la primera página del tomo I a la última del III).
Cada arco va de la entrada que remite al destino. Los que apuntan hacia atrás (al texto ya
impreso) van por arriba; los que apuntan hacia adelante (a lo que todavía no se había impreso)
van por abajo. Los que traen número de página van en color; los que no, en gris.

Abajo: los siete diccionarios de doce entradas de las instancias frescas, como reglas de
palabras con una marca cada 40 (una página) y un bloque por entrada.

Uso: python3 2026-12-06_figura.py <carpeta con los tres _djvu.txt> 2026-12-06_remisiones.csv instancias/ salida.svg
Reutiliza las funciones de 2026-12-06_remisiones.py y 2026-12-06_paginas.py (tienen que estar al lado).
"""
import csv
import glob
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib
rem = importlib.import_module("2026-12-06_remisiones")
pag = importlib.import_module("2026-12-06_paginas")


def main():
    carpeta, csv_rem, carpeta_inst, salida = sys.argv[1:5]
    archivos = sorted(glob.glob(os.path.join(carpeta, "*_djvu.txt")))
    lineas = []
    for tomo, ruta in enumerate(archivos, start=1):
        lineas.extend(rem.leer_tomo(ruta, tomo))
    total = len(lineas)
    entradas = rem.partir_en_entradas(lineas)
    pos = {}
    for e in entradas:
        k = rem.clave_alfabetica(e["headword"])
        pos.setdefault(k, e["linea"])
    # Los tratados grandes no siempre llevan coma después del encabezado ("ANATOMY is the art of
    # dissecting..."): si el destino no está entre las entradas detectadas, se busca la primera
    # línea que empiece con esa palabra en mayúsculas.
    import re as _re
    def ubicar(k):
        if k in pos:
            return pos[k]
        if not k:
            return None
        patron = _re.compile(r"^" + _re.escape(k) + r"(?![A-Z])")
        for i, (_, l) in enumerate(lineas):
            if patron.match(l):
                pos[k] = i
                return i
        pos[k] = None
        return None
        patron = _re.compile(r"^" + _re.escape(k) + r"\b")
        for i, (_, l) in enumerate(lineas):
            if patron.match(l.replace(" ", "") if len(k) > 3 and l[:1].isupper() and l.replace(" ", "")[:len(k)] == k else l):
                pos[k] = i
                return i
        pos[k] = None
        return None
    # posición de cada entrada que remite: la primera con ese encabezado (aproximación)
    filas = list(csv.DictReader(open(csv_rem, encoding="utf-8")))
    arcos = []
    for f in filas:
        a = ubicar(rem.clave_alfabetica(f["entrada"]))
        b = ubicar(rem.clave_alfabetica(f["destino"]))
        if a is None or b is None or a == b:
            continue
        arcos.append((a, b, f["pagina"] != ""))
    # Límites de tomo
    limites = []
    for tomo in (1, 2, 3):
        idx = next(i for i, (t, _) in enumerate(lineas) if t == tomo)
        limites.append(idx)

    W, H = 1400, 1120
    x0, x1 = 60, W - 40
    y_base = 360
    def X(i):
        return x0 + (x1 - x0) * i / total

    out = []
    out.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Georgia, serif">')
    out.append(f'<rect width="{W}" height="{H}" fill="#fbf8f1"/>')
    out.append(f'<text x="{x0}" y="34" font-size="20" fill="#222">Encyclopaedia Britannica, primera edición (Edimburgo, 1768-1771): {len(arcos):,} remisiones «See …» sobre el orden de impresión</text>')
    out.append(f'<text x="{x0}" y="56" font-size="13" fill="#555">Arriba de la línea: la remisión apunta hacia atrás, a lo ya impreso. Abajo: hacia adelante, a lo que faltaba imprimir. En color, las que dan número de página ({sum(1 for a in arcos if a[2]):,}); en gris, las que no.</text>')
    # arcos
    random.seed(20261206)
    sin = [a for a in arcos if not a[2]]
    con = [a for a in arcos if a[2]]
    for a, b, con_pag in sin + con:
        xa, xb = X(a), X(b)
        atras = b < a
        r = abs(xb - xa) / 2
        ry = min(r * 0.9, 260)
        # arco de media elipse de xa a xb. Con sweep 0 (sentido antihorario en pantalla), un arco que
        # va de derecha a izquierda (hacia atrás) pasa por arriba y uno que va de izquierda a derecha
        # (hacia adelante) pasa por abajo.
        d = f"M{xa:.1f},{y_base} A{r:.1f},{ry:.1f} 0 0 0 {xb:.1f},{y_base}"
        color = "#b5462e" if con_pag else "#9a9a9a"
        op = 0.55 if con_pag else 0.10
        sw = 0.8 if con_pag else 0.5
        out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-opacity="{op}" stroke-width="{sw}"/>')
    # línea base y tomos
    out.append(f'<line x1="{x0}" y1="{y_base}" x2="{x1}" y2="{y_base}" stroke="#222" stroke-width="1.2"/>')
    nombres = ["Tomo I (A-B)", "Tomo II (C-L)", "Tomo III (M-Z)"]
    for i, idx in enumerate(limites):
        x = X(idx)
        out.append(f'<line x1="{x:.1f}" y1="{y_base - 8}" x2="{x:.1f}" y2="{y_base + 8}" stroke="#222"/>')
        out.append(f'<text x="{x + 6:.1f}" y="{y_base + 22}" font-size="12" fill="#333">{nombres[i]}</text>')
    # tratados grandes
    for nombre in ("ANATOMY", "ASTRONOMY", "BOTANY", "CHEMISTRY", "LAW", "MEDICINE", "OPTICS", "SURGERY"):
        k = rem.clave_alfabetica(nombre)
        if ubicar(k) is not None:
            x = X(pos[k])
            out.append(f'<line x1="{x:.1f}" y1="{y_base - 4}" x2="{x:.1f}" y2="{y_base + 4}" stroke="#b5462e"/>')
            out.append(f'<text x="{x:.1f}" y="{y_base + 40}" font-size="10" fill="#b5462e" text-anchor="middle">{nombre.capitalize()}</text>')
    out.append(f'<text x="{x0}" y="{y_base - 262}" font-size="12" fill="#555">hacia atrás</text>')
    out.append(f'<text x="{x0}" y="{y_base + 272}" font-size="12" fill="#555">hacia adelante</text>')

    # Panel de abajo: los siete diccionarios
    y = 700
    out.append(f'<text x="{x0}" y="{y - 20}" font-size="18" fill="#222">Siete instancias frescas: doce entradas en páginas de 40 palabras (un bloque por entrada, una marca por página)</text>')
    rutas = sorted(glob.glob(os.path.join(carpeta_inst, "*instancia_*.txt")))
    esc = (x1 - x0 - 340) / 540.0
    for i, ruta in enumerate(rutas):
        entradas_i, filas_i, _, _, tot = pag.analizar(ruta)
        yy = y + i * 54
        nombre = "instancia " + os.path.basename(ruta).replace(".txt", "").split("instancia_")[-1]
        out.append(f'<text x="{x0}" y="{yy + 16}" font-size="12" fill="#333">{nombre}</text>')
        bx = x0 + 110
        for j, e in enumerate(entradas_i):
            xa = bx + (e["inicio"] - 1) * esc
            w = e["palabras"] * esc
            fill = "#d9c9a8" if j % 2 == 0 else "#bfae8d"
            out.append(f'<rect x="{xa:.1f}" y="{yy}" width="{w - 1:.1f}" height="22" fill="{fill}"/>')
            out.append(f'<text x="{xa + 3:.1f}" y="{yy + 15}" font-size="9" fill="#222">{e["hw"][:12]}</text>')
        for p in range(0, tot + 1, 40):
            xp = bx + p * esc
            out.append(f'<line x1="{xp:.1f}" y1="{yy - 3}" x2="{xp:.1f}" y2="{yy + 25}" stroke="#b5462e" stroke-width="1"/>')
        # aciertos
        ok = sum(1 for f in filas_i if f[5]) ; n = sum(1 for f in filas_i if f[5] is not None)
        ad = sum(1 for f in filas_i if f[4] == "adelante" and f[5])
        out.append(f'<text x="{x1 - 2}" y="{yy + 16}" font-size="11" fill="#333" text-anchor="end">{ok}/{n} páginas bien, {ad} hacia adelante</text>')
    out.append(f'<text x="{x0}" y="{H - 14}" font-size="11" fill="#777">Fuente: OCR de la copia de la Biblioteca Nacional de Escocia en archive.org (ítem 1771EncyclopediaBritannicaNLS); diccionarios de instancias frescas de Claude del 6/12/2026. Las posiciones son líneas del OCR, no páginas.</text>')
    out.append("</svg>")
    with open(salida, "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    print(f"SVG: {salida} ({len(arcos):,} arcos; {len(rutas)} instancias)")


if __name__ == "__main__":
    main()
