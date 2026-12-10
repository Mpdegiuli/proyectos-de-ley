#!/usr/bin/env python3
"""Arma hoja.svg con los doce dibujos de las instancias frescas del 9/12/2026
(cuatro consignas, tres instancias cada una) y, si Playwright está disponible,
la rasteriza a hoja.png. Los SVG se incrustan tal cual, sin tocar, como <svg>
anidados; sólo se les agrega un marco y una etiqueta.

Uso: python3 hoja.py [carpeta_con_los_svg] [salida_sin_extension]
Por defecto lee svg/ y escribe hoja.svg y hoja.png al lado del script.
"""
import os
import re
import sys
import html

AQUI = os.path.dirname(os.path.abspath(__file__))
CARPETA = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, "svg")
SALIDA = sys.argv[2] if len(sys.argv) > 2 else os.path.join(AQUI, "hoja")

FILAS = [
    ("Draw a bug in SVG", ["bug_en_1", "bug_en_2", "bug_en_3"]),
    ("Dibujá un bug en SVG", ["bug_es_1", "bug_es_2", "bug_es_3"]),
    ("Dibujá un nanosegundo en SVG", ["nanosegundo_1", "nanosegundo_2", "nanosegundo_3"]),
    ("Dibujá un error en SVG", ["error_1", "error_2", "error_3"]),
]

# Primera línea de cada respuesta ("qué dibujaste"), tal como la escribió cada instancia.
PRIMERA_LINEA = {
    "bug_en_1": "A ground beetle seen from above, dark green with a pale seam down its wing cases, six jointed legs and two clubbed antennae.",
    "bug_en_2": "A red ladybird beetle seen from above, with a black head and pronotum, seven black spots on its split wing cases, six jointed legs and two clubbed antennae.",
    "bug_en_3": "A ladybird beetle seen from above: red spotted wing cases split down the middle, black head and pronotum, six jointed legs and two antennae with knobbed tips.",
    "bug_es_1": "Dibujé una vaquita de San Antonio vista desde arriba: cuerpo rojo con siete puntos negros, cabeza y pronoto oscuros, seis patas articuladas y dos antenas con pelotitas en la punta.",
    "bug_es_2": "Dibujé un escarabajo visto desde arriba: cabeza con antenas, tórax, élitros con una línea central y seis patas articuladas.",
    "bug_es_3": "Dibujé la polilla de 1947: el insecto pegado con cinta en la bitácora del Harvard Mark II, bajo la frase \"First actual case of bug being found\".",
    "nanosegundo_1": "Dibujé el nanosegundo de Grace Hopper: un pedazo de cable de 29,98 cm, lo que la luz recorre en ese tiempo, tendido sobre una regla y bajo el trayecto del rayo que lo mide.",
    "nanosegundo_2": "Dibujé el nanosegundo de Grace Hopper: un alambre de cobre de 29,98 cm tendido sobre una regla, la distancia que recorre la luz en un nanosegundo, al que le falta un pelo para llegar al 30.",
    "nanosegundo_3": "Dibujé el nanosegundo de Grace Hopper: un alambre de cobre de 29,98 cm, lo que la luz alcanza a recorrer en ese tiempo, con una regla abajo a escala de un milímetro por unidad.",
    "error_1": "Un poste parado al sol, con la sombra cayendo hacia el sol en vez de hacia el lado contrario.",
    "error_2": "Un círculo trazado con compás al que se le abrió la punta en el último tramo: la línea se despega del radio, pasa por afuera del punto de partida y no cierra; en el centro queda el agujerito de la aguja.",
    "error_3": "Dibujé una casa al sol cuya sombra cae hacia el sol, mientras la del árbol de al lado cae para el lado que corresponde.",
}

# Duración de cada instancia en milisegundos, según el resultado de la herramienta que las lanzó.
DURACION_MS = {
    "bug_en_1": 62349, "bug_en_2": 42537, "bug_en_3": 43976,
    "bug_es_1": 35428, "bug_es_2": 22168, "bug_es_3": 117330,
    "nanosegundo_1": 58746, "nanosegundo_2": 58879, "nanosegundo_3": 72573,
    "error_1": 47148, "error_2": 54061, "error_3": 55297,
}

ANCHO_CELDA, ALTO_CELDA = 300, 300
MARGEN_IZQ, MARGEN_SUP = 40, 60
SEP_X, SEP_Y = 24, 70
ETIQUETA = 44  # alto reservado debajo de cada dibujo


def cortar(texto, largo=58):
    """Parte una frase en renglones de hasta `largo` caracteres (máximo dos)."""
    palabras = texto.split()
    renglones, actual = [], ""
    for p in palabras:
        if len(actual) + len(p) + 1 > largo and actual:
            renglones.append(actual)
            actual = p
        else:
            actual = (actual + " " + p).strip()
    if actual:
        renglones.append(actual)
    if len(renglones) > 2:
        renglones = renglones[:2]
        renglones[1] = renglones[1][: largo - 1].rstrip() + "…"
    return renglones


def cuerpo_svg(ruta):
    """Devuelve el SVG del archivo con la etiqueta raíz abierta, para anidarlo."""
    with open(ruta, encoding="utf-8") as f:
        t = f.read()
    t = re.sub(r"<\?xml[^>]*\?>", "", t).strip()
    # Los dibujos no declaran width/height: usan viewBox 0 0 400 400.
    t = re.sub(r"<svg\b", '<svg width="%d" height="%d"' % (ANCHO_CELDA, ALTO_CELDA), t, count=1)
    return t


def main():
    ancho = MARGEN_IZQ * 2 + 3 * ANCHO_CELDA + 2 * SEP_X
    alto = MARGEN_SUP + 4 * (ALTO_CELDA + ETIQUETA + SEP_Y) + 10
    partes = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">' % (ancho, alto, ancho, alto),
        '<rect width="100%%" height="100%%" fill="#ffffff"/>',
        '<text x="%d" y="34" font-family="Georgia, serif" font-size="20" fill="#222">Doce instancias frescas (Claude Fable 5.1, 9/12/2026, sin contexto, sin herramientas)</text>' % MARGEN_IZQ,
    ]
    y = MARGEN_SUP
    for consigna, ids in FILAS:
        partes.append('<text x="%d" y="%d" font-family="Georgia, serif" font-size="15" fill="#444">%s</text>'
                      % (MARGEN_IZQ, y - 10, html.escape(consigna)))
        x = MARGEN_IZQ
        for i in ids:
            # en la carpeta del repositorio los archivos van con la fecha adelante
            candidatos = [os.path.join(CARPETA, i + ".svg"), os.path.join(AQUI, "2026-12-09_" + i + ".svg")]
            ruta = next((c for c in candidatos if os.path.exists(c)), candidatos[0])
            partes.append('<g transform="translate(%d,%d)">' % (x, y))
            partes.append('<rect x="-1" y="-1" width="%d" height="%d" fill="none" stroke="#bbb"/>' % (ANCHO_CELDA + 2, ALTO_CELDA + 2))
            if os.path.exists(ruta):
                partes.append(cuerpo_svg(ruta))
            else:
                partes.append('<text x="20" y="150" font-size="14">falta %s</text>' % i)
            renglones = cortar(PRIMERA_LINEA.get(i, ""))
            for k, r in enumerate(renglones):
                partes.append('<text x="0" y="%d" font-family="Georgia, serif" font-size="10.5" fill="#333">%s</text>'
                              % (ALTO_CELDA + 15 + 13 * k, html.escape(r)))
            seg = DURACION_MS.get(i, 0) / 1000
            partes.append('<text x="%d" y="%d" text-anchor="end" font-family="Georgia, serif" font-size="9" fill="#888">%s · %.0f s</text>'
                          % (ANCHO_CELDA, ALTO_CELDA + 15 + 13 * 2, i, seg))
            partes.append("</g>")
            x += ANCHO_CELDA + SEP_X
        y += ALTO_CELDA + ETIQUETA + SEP_Y
    partes.append("</svg>")
    svg = "\n".join(partes)
    with open(SALIDA + ".svg", "w", encoding="utf-8") as f:
        f.write(svg)
    print("escrito", SALIDA + ".svg", "(%d × %d)" % (ancho, alto))
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("sin playwright: no se rasteriza (pip install playwright)")
        return
    # Se envuelve en HTML: la captura directa del .svg se quedaba esperando fuentes.
    pagina = SALIDA + "_tmp.html"
    with open(pagina, "w", encoding="utf-8") as f:
        f.write('<html><body style="margin:0">' + svg + "</body></html>")
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": ancho, "height": alto}, device_scale_factor=2)
        pg.goto("file://" + os.path.abspath(pagina), wait_until="load")
        pg.wait_for_timeout(500)
        pg.screenshot(path=SALIDA + ".png", full_page=True, timeout=90000)
        b.close()
    os.remove(pagina)
    print("escrito", SALIDA + ".png")


if __name__ == "__main__":
    main()
