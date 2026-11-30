#!/usr/bin/env python3
"""Extrae los SVG de instancias_frescas.md (cuaderno del 28/11/2026) a archivos sueltos.

Uso: python3 extraer.py [instancias_frescas.md] [carpeta_salida]

Cada sección "### etiqueta" que contenga un <svg ...>...</svg> se escribe como
dibujo_<etiqueta>.svg (la etiqueta sin el paréntesis: es1, en4, es10...). Si el archivo
de entrada se llama AAAA-MM-DD_instancias_frescas.md, como en tiempo_libre/, los SVG
salen con el mismo prefijo de fecha.
"""
import re
import sys
from pathlib import Path


def extraer(md: Path, salida: Path) -> list[str]:
    texto = md.read_text(encoding="utf-8")
    sufijo = "instancias_frescas.md"
    prefijo = md.name[:-len(sufijo)] if md.name.endswith(sufijo) else ""
    partes = re.split(r"^### ", texto, flags=re.M)[1:]
    hechos = []
    for parte in partes:
        encabezado, _, cuerpo = parte.partition("\n")
        etiqueta = encabezado.split()[0].strip()
        m = re.search(r"<svg.*?</svg>", cuerpo, flags=re.S)
        if not m:
            continue
        destino = salida / f"{prefijo}dibujo_{etiqueta}.svg"
        destino.write_text(m.group(0) + "\n", encoding="utf-8")
        hechos.append(destino.name)
    return hechos


if __name__ == "__main__":
    md = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("instancias_frescas.md")
    salida = Path(sys.argv[2]) if len(sys.argv) > 2 else md.parent
    for nombre in extraer(md, salida):
        print(nombre)
