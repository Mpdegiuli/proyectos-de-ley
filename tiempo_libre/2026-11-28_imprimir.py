#!/usr/bin/env python3
"""Imprime las planchas (cuaderno del 28/11/2026).

Lee dibujo_<etiqueta>.svg (los SVG textuales de las instancias frescas) y arma hoja.svg:
a la izquierda la plancha tal como la escribió la instancia, a la derecha la impresión,
que es la plancha reflejada en un espejo vertical (tandas del espejo) o girada 180 grados
(tanda del giro). La reflexión y el giro los hace este script con un `transform`; las
instancias tenían prohibido usarlo. Si hay rsvg-convert, escribe también hoja.png.

Uso: python3 imprimir.py [carpeta]
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

ESPEJO = ["es1", "es2", "es3", "es4", "es5", "es6", "en1", "en2", "en3", "en4", "en5", "en6"]
GIRO = ["es10", "es11", "es12", "en10", "en11", "en12"]
CONSIGNA = {**{e: "espejo, directa" for e in ESPEJO[:3] + ESPEJO[6:9]},
            **{e: "espejo, plancha" for e in ESPEJO[3:6] + ESPEJO[9:12]},
            **{e: "giro de 180°" for e in GIRO}}


def buscar(carpeta: Path, nombre: str):
    """dibujo_es1.svg o, en tiempo_libre/, AAAA-MM-DD_dibujo_es1.svg (el prefijo es la fecha)."""
    exacto = carpeta / nombre
    if exacto.exists():
        return exacto
    candidatos = sorted(carpeta.glob(f"*_{nombre}"))
    return candidatos[-1] if candidatos else None


def prefijo_de(carpeta: Path) -> str:
    a = buscar(carpeta, "dibujo_es1.svg")
    return a.name[:-len("dibujo_es1.svg")] if a else ""


def interior(svg: str) -> str:
    m = re.search(r"<svg[^>]*>(.*)</svg>", svg, flags=re.S)
    return m.group(1) if m else ""


def celda(contenido: str, x: float, y: float, escala: float, transform: str = "") -> str:
    g = f'<g transform="{transform}">{contenido}</g>' if transform else contenido
    return (f'<svg x="{x}" y="{y}" width="{500*escala}" height="{140*escala}" '
            f'viewBox="0 0 500 140">{g}</svg>')


def hoja(carpeta: Path, escala: float = 0.5) -> str:
    ancho_celda, alto_celda = 500 * escala, 140 * escala
    margen, hueco, renglon = 20, 24, 16
    ancho = margen + ancho_celda + hueco + ancho_celda + margen
    filas = []
    y = 44
    partes = [f'<text x="{margen}" y="24" font-family="sans-serif" font-size="13" fill="#333">'
              f'plancha (lo que escribió la instancia)</text>',
              f'<text x="{margen + ancho_celda + hueco}" y="24" font-family="sans-serif" '
              f'font-size="13" fill="#333">impresión (reflejada o girada por imprimir.py)</text>']
    for etiqueta in ESPEJO + GIRO:
        archivo = buscar(carpeta, f"dibujo_{etiqueta}.svg")
        if archivo is None:
            continue
        cont = interior(archivo.read_text(encoding="utf-8"))
        if etiqueta in GIRO:
            tr = "rotate(180 250 70)"
        else:
            tr = "translate(500 0) scale(-1 1)"
        partes.append(f'<text x="{margen}" y="{y + 12}" font-family="sans-serif" font-size="11" '
                      f'fill="#555">{etiqueta} ({CONSIGNA[etiqueta]})</text>')
        y += renglon
        partes.append(f'<rect x="{margen}" y="{y}" width="{ancho_celda}" height="{alto_celda}" '
                      f'fill="none" stroke="#bbb" stroke-width="0.5"/>')
        partes.append(celda(cont, margen, y, escala))
        x2 = margen + ancho_celda + hueco
        partes.append(f'<rect x="{x2}" y="{y}" width="{ancho_celda}" height="{alto_celda}" '
                      f'fill="none" stroke="#bbb" stroke-width="0.5"/>')
        partes.append(celda(cont, x2, y, escala, tr))
        y += alto_celda + 10
        filas.append(etiqueta)
    alto = y + margen
    cuerpo = "\n".join(partes)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{ancho}" height="{alto}" '
            f'viewBox="0 0 {ancho} {alto}">\n<rect width="{ancho}" height="{alto}" fill="white"/>\n'
            f'{cuerpo}\n</svg>\n')


if __name__ == "__main__":
    carpeta = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    pref = prefijo_de(carpeta)
    salida = carpeta / f"{pref}hoja.svg"
    salida.write_text(hoja(carpeta), encoding="utf-8")
    print(salida)
    if shutil.which("rsvg-convert"):
        png = carpeta / f"{pref}hoja.png"
        subprocess.run(["rsvg-convert", "-z", "2", "-o", str(png), str(salida)], check=True)
        print(png)
