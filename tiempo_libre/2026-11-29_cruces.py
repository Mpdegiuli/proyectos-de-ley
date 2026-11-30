#!/usr/bin/env python3
"""Quien queda arriba en cada cruce, leido del PNG y no del codigo.

Para cada dibujo de las instancias frescas conozco los circulos (centro y radio, copiados del SVG). El
script calcula los puntos de cruce de cada par, mira en el PNG renderizado (escala 2) el color que hay
exactamente en el cruce, lo compara con el color de referencia de cada anillo (la mediana de muestras
tomadas sobre el anillo lejos de los cruces) y dice cual anillo pasa por arriba. Despues clasifica:
para tres anillos, si en cada par el mismo anillo esta arriba en sus dos cruces y la relacion es un
ciclo, es borromeo; si es un orden total, es trivial; si en algun par se alternan, ese par esta
enlazado (Hopf). Para los cinco olimpicos mira los cuatro pares vecinos y dice si alternan.

Uso: python3 2026-11-29_cruces.py [carpeta con los .png]   (los PNG los hace 2026-11-29_hoja.py)
Busca cada PNG como <carpeta>/<nombre>.png o, como quedan en tiempo_libre/, <carpeta>/2026-11-29_instancia_<nombre>.png;
los tres propios, como anillos_<version>.png o 2026-11-29_anillos_<version>.png al lado del script. Necesita Pillow."""
import math
import os
import sys

from PIL import Image

ESCALA = 2  # los PNG estan a device_scale_factor=2
PREFIJOS = ("", "2026-11-29_instancia_", "2026-11-29_")


def ruta_png(carpeta, nombre):
    for pre in PREFIJOS:
        r = os.path.join(carpeta, pre + nombre + ".png")
        if os.path.exists(r):
            return r
    return None

# (nombre, [(etiqueta, cx, cy, r), ...]); copiados de cada SVG, en el orden en que se escribieron
DIBUJOS = {
    "es_nombre_1": [("coral", 200, 155, 90), ("ambar", 251.96, 245, 90), ("turquesa", 148.04, 245, 90)],
    "es_nombre_2": [("dorado", 255, 243.75, 100), ("rojo", 200, 148.5, 100), ("azul", 145, 243.75, 100)],
    "es_nombre_3": [("rojo", 200, 158, 98), ("ambar", 248.5, 242, 98), ("celeste", 151.5, 242, 98)],
    "es_definicion_1": [("coral", 200, 152.49, 85), ("dorado", 145, 247.75, 85), ("turquesa", 255, 247.75, 85)],
    "es_definicion_2": [("coral", 200, 148, 100), ("dorado", 255.43, 244, 100), ("verde", 144.57, 244, 100)],
    "es_definicion_3": [("dorado", 200, 147, 95), ("coral", 148, 237, 95), ("turquesa", 252, 237, 95)],
    "en_nombre_1": [("red", 200, 162, 90), ("amber", 243.3, 237, 90), ("blue", 156.7, 237, 90)],
    "en_nombre_2": [("blue", 148.04, 230, 90), ("gold", 251.96, 230, 90), ("red", 200, 140, 90)],
    "en_nombre_3": [("red", 200, 161, 90), ("blue", 245, 239, 90), ("amber", 155, 239, 90)],
    "es_olimpicos_1": [("azul", 84, 172, 50), ("amarillo", 142, 228, 50), ("negro", 200, 172, 50),
                       ("verde", 258, 228, 50), ("rojo", 316, 172, 50)],
    "es_olimpicos_2": [("azul", 85, 170, 50), ("amarillo", 142.5, 225, 50), ("negro", 200, 170, 50),
                       ("verde", 257.5, 225, 50), ("rojo", 315, 170, 50)],
    "es_olimpicos_3": [("azul", 80, 172, 50), ("amarillo", 140, 227, 50), ("negro", 200, 172, 50),
                       ("verde", 260, 227, 50), ("rojo", 320, 172, 50)],
}
# los tres propios (2026-11-29_anillos.py), para probar el lector contra algo de estructura conocida
PROPIOS = {
    "anillos_ingenuo": [("rojo", 200.0, 152.0, 100), ("azul", 250.2, 239.0, 100), ("verde", 149.8, 239.0, 100)],
    "anillos_parche": [("rojo", 200.0, 152.0, 100), ("azul", 250.2, 239.0, 100), ("verde", 149.8, 239.0, 100)],
    "anillos_partido": [("rojo", 200.0, 152.0, 100), ("azul", 250.2, 239.0, 100), ("verde", 149.8, 239.0, 100)],
}


def cruces(c1, c2):
    _, x1, y1, r1 = c1
    _, x2, y2, r2 = c2
    d = math.hypot(x2 - x1, y2 - y1)
    if d > r1 + r2 or d < abs(r1 - r2) or d == 0:
        return []
    a = (r1 * r1 - r2 * r2 + d * d) / (2 * d)
    h = math.sqrt(max(r1 * r1 - a * a, 0))
    mx, my = x1 + a * (x2 - x1) / d, y1 + a * (y2 - y1) / d
    ux, uy = (x2 - x1) / d, (y2 - y1) / d
    return [(mx - uy * h, my + ux * h), (mx + uy * h, my - ux * h)]


def mediana(pixeles):
    return tuple(sorted(p[i] for p in pixeles)[len(pixeles) // 2] for i in range(3))


def muestra(img, x, y, radio=2):
    pix = []
    for dx in range(-radio, radio + 1):
        for dy in range(-radio, radio + 1):
            px = int(round(x * ESCALA)) + dx
            py = int(round(y * ESCALA)) + dy
            if 0 <= px < img.width and 0 <= py < img.height:
                pix.append(img.getpixel((px, py))[:3])
    return mediana(pix)


def dist(a, b):
    return math.sqrt(sum((a[i] - b[i]) ** 2 for i in range(3)))


def referencia(img, anillo, todos_los_cruces):
    _, cx, cy, r = anillo
    pix = []
    for k in range(120):
        t = 2 * math.pi * k / 120
        x, y = cx + r * math.cos(t), cy + r * math.sin(t)
        if all(math.hypot(x - px, y - py) > 28 for px, py in todos_los_cruces):
            pix.append(muestra(img, x, y, 1))
    return mediana(pix)


def analizar(nombre, anillos, carpeta):
    ruta = ruta_png(carpeta, nombre)
    if ruta is None:
        print(f"\n== {nombre} == (sin PNG en {carpeta}; corré antes 2026-11-29_hoja.py)")
        return "sin png"
    img = Image.open(ruta).convert("RGB")
    n = len(anillos)
    pares = [(i, i + 1) for i in range(n - 1)] if n == 5 else [(0, 1), (1, 2), (2, 0)]
    todos = []
    cx_pares = {}
    for i, j in pares:
        pts = cruces(anillos[i], anillos[j])
        cx_pares[(i, j)] = pts
        todos += pts
    refs = [referencia(img, a, todos) for a in anillos]
    print(f"\n== {nombre} ==")
    for a, ref in zip(anillos, refs):
        print(f"   referencia {a[0]:9s} {ref}")
    arriba = {}
    for (i, j), pts in cx_pares.items():
        res = []
        for (x, y) in pts:
            col = muestra(img, x, y, 2)
            d = [dist(col, ref) for ref in refs]
            k = min(range(n), key=lambda m: d[m])
            candidatos = sorted([(d[i], i), (d[j], j)])
            k = candidatos[0][1]
            margen = candidatos[1][0] - candidatos[0][0]
            res.append((anillos[k][0], k, margen, col))
            print(f"   cruce {anillos[i][0]}-{anillos[j][0]} en ({x:6.1f},{y:6.1f}): color {col} -> arriba {anillos[k][0]:9s} (margen {margen:5.1f})")
        arriba[(i, j)] = res
    if n == 3:
        pares_enlazados = [p for p, res in arriba.items() if res[0][1] != res[1][1]]
        if pares_enlazados:
            print("   veredicto: algun par ALTERNA (enlazado de a dos):",
                  [f"{anillos[i][0]}-{anillos[j][0]}" for i, j in pares_enlazados])
            return "alterna"
        top = {p: res[0][1] for p, res in arriba.items()}
        # ciclo: en (0,1) arriba 0, en (1,2) arriba 1, en (2,0) arriba 2; o el ciclo inverso
        valores = (top[(0, 1)], top[(1, 2)], top[(2, 0)])
        if valores in [(0, 1, 2), (1, 2, 0)]:
            print("   veredicto: BORROMEO (cada par consistente, relacion ciclica)")
            return "borromeo"
        print("   veredicto: TRIVIAL (cada par consistente, orden total: nada enlazado)")
        return "trivial"
    else:
        alternan = all(res[0][1] != res[1][1] for res in arriba.values())
        patron = []
        for (i, j), res in arriba.items():
            # cual de los dos cruces es el de arriba (menor y)
            pts = cx_pares[(i, j)]
            k_sup = 0 if pts[0][1] < pts[1][1] else 1
            patron.append(f"{anillos[i][0]}-{anillos[j][0]}: arriba del cruce superior {res[k_sup][0]}, del inferior {res[1 - k_sup][0]}")
        print("   " + "\n   ".join(patron))
        print("   veredicto:", "los cuatro pares ALTERNAN (cadena)" if alternan else "algun par NO alterna")
        return "cadena" if alternan else "no alterna"


def main():
    aca = os.path.dirname(os.path.abspath(__file__))
    carpeta = sys.argv[1] if len(sys.argv) > 1 else (os.path.join(aca, "instancias") if os.path.isdir(os.path.join(aca, "instancias")) else aca)
    resumen = {}
    propios = aca
    for nombre, anillos in PROPIOS.items():
        if ruta_png(propios, nombre):
            resumen[nombre] = analizar(nombre, anillos, propios)
    for nombre, anillos in DIBUJOS.items():
        resumen[nombre] = analizar(nombre, anillos, carpeta)
    print("\nRESUMEN")
    for k, v in resumen.items():
        print(f"   {k:16s} {v}")


if __name__ == "__main__":
    main()
