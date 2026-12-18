#!/usr/bin/env python3
"""Medidas por turno del dibujo entre varias (16/12/2026), sin mirar los dibujos.

Para cada orden de un grupo y cada turno compara la hoja que recibió la casa con la que entregó:
  - elementos mantenidos, sacados y agregados (cada elemento pintado, serializado con sus atributos;
    un elemento que la casa retocó cuenta como uno sacado y uno agregado);
  - colores nuevos y colores reutilizados en lo que agregó (si trae su paleta o usa la que había;
    pregunta de Maia, 22:11, si las casas "se suman o se solapan");
  - celdas libres: la hoja sin el fondo (el rectángulo que la cubre entera, si lo hay), renderizada con
    Chromium sobre transparente y partida en 8x8; una celda está libre si ningún píxel tiene tinta.
    Es la curva del margen que preocupaba a Maia (22:14: "quizás la primera hace un montón de elementos
    y no queda margen para ninguna más"). Un cielo partido en dos rectángulos cuenta como tinta: la
    medida es "tinta sin contar un fondo de hoja entera", y lo dice;
  - celdas tocadas: las celdas de la grilla donde algún píxel cambió respecto de la hoja recibida (la hoja
    renderizada entera, con fondo), y de ellas las "pisadas": las que ya había tocado alguna casa anterior
    distinta de la primera. Las celdas libres solas engañan cuando la primera pinta un paisaje: las colinas
    rellenas cuentan como tinta aunque no tengan nada encima (17/12, el primer dibujo: las 25 celdas libres
    eran el cielo; Fable y GPT dibujaron sobre el pasto y no movieron esa cuenta). Las tocadas dicen dónde
    trabajó cada una; las pisadas, si fue sobre lo de las otras o a lo nuevo;
  - comentarios nuevos dentro del código, y si la casa pasó o entregó algo ilegible.

Escribe resultados/juntas_<grupo>_<tema>_medidas.csv (una fila por turno) e imprime una tabla por orden.

Uso: .venv/bin/python medir_juntas.py --grupo tuyas --tema mundo_querido
"""
import argparse
import asyncio
import csv
import io
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
sys.path.insert(0, str(RAIZ))
from contar_fondos import ATRIBUTO, ETIQUETA, NO_PINTAN, PINTAN, atributos, cubre, estilo, hoja, path_cubre  # noqa: E402

CARPETA = RAIZ / "corridas" / "dibujos_juntas"
GRILLA = 8
LADO = 320  # 40 píxeles por celda


def quitar_fondo(texto):
    """Saca el primer elemento pintado si cubre la hoja entera (misma regla que contar_fondos.analizar)."""
    pila_g = []
    profundidad_no_pinta = 0
    x0 = y0 = 0.0
    w = h = 400.0
    for m in ETIQUETA.finditer(texto):
        cierra, nombre, resto, autocierra = m.group(1), m.group(2).lower(), m.group(3), m.group(4)
        if nombre.startswith(("?", "!")):
            continue
        if cierra:
            if nombre == "g" and pila_g:
                pila_g.pop()
            elif nombre in NO_PINTAN and nombre not in ("g", "svg", "a", "switch"):
                profundidad_no_pinta = max(0, profundidad_no_pinta - 1)
            continue
        attrs = atributos(resto)
        if nombre == "svg":
            x0, y0, w, h = hoja(attrs)
            continue
        if nombre == "g":
            pila_g.append("transform" in attrs)
            continue
        if nombre in NO_PINTAN:
            if not autocierra and nombre not in ("a", "switch"):
                profundidad_no_pinta += 1
            continue
        if profundidad_no_pinta or nombre not in PINTAN:
            continue
        fill, _ = estilo(attrs)
        es_fondo = (nombre == "rect" and cubre(attrs, x0, y0, w, h, any(pila_g))) or \
                   (nombre == "path" and not any(pila_g) and path_cubre(attrs, x0, y0, w, h))
        if es_fondo and (fill or "").strip().lower() not in ("none", "transparent"):
            fin = m.end()
            if not autocierra:  # <rect ...></rect>
                cierre = re.compile(rf"</{nombre}\s*>", re.I).search(texto, fin)
                if cierre:
                    fin = cierre.end()
            return texto[:m.start()] + texto[fin:], True
        return texto, False
    return texto, False


def elementos(svg):
    """Multiconjunto de elementos pintados, serializados (etiqueta + atributos ordenados + texto)."""
    try:
        raiz = ET.fromstring(svg)
    except ET.ParseError:
        return Counter()
    salida = Counter()
    for el in raiz.iter():
        tag = el.tag.split("}")[-1].lower()
        if tag in PINTAN:
            attrs = ";".join(f"{k.split('}')[-1]}={v.strip()}" for k, v in sorted(el.attrib.items()))
            salida[f"{tag}|{attrs}|{(el.text or '').strip()}"] += 1
    return salida


def colores_de(cadenas):
    cols = set()
    for s in cadenas:
        cols |= set(c.lower() for c in re.findall(r"#[0-9a-fA-F]{3,8}\b|\b(?:rgb|hsl)a?\([^)]*\)", s))
        cols |= set(m.group(1).lower() for m in re.finditer(r"(?:fill|stroke|stop-color)\s*[=:]\s*[\"']?([a-zA-Z]+)", s)
                    if m.group(1).lower() not in ("none", "url", "currentcolor", "inherit", "transparent", "rgb", "rgba", "hsl", "hsla"))
    return cols


async def celdas_libres(rutas):
    """Por SVG: (celdas sin tinta sin su fondo de hoja entera, si tenía fondo, imagen RGB de la hoja entera)."""
    from PIL import Image
    from playwright.async_api import async_playwright
    salida = {}
    async with async_playwright() as p:
        exe = next((c for c in (os.environ.get("CHROMIUM"), "/usr/bin/chromium-browser", "/usr/bin/chromium") if c and os.path.exists(c)), None)
        b = await p.chromium.launch(executable_path=exe) if exe else await p.chromium.launch()
        page = await b.new_page(viewport={"width": LADO, "height": LADO}, device_scale_factor=1)
        for ruta in rutas:
            svg = Path(ruta).read_text(encoding="utf-8", errors="replace")
            sin_fondo, tenia = quitar_fondo(svg)
            try:
                await page.set_content("<html><head><style>html,body{margin:0;background:transparent}"
                                       f"svg{{width:{LADO}px;height:{LADO}px;display:block}}</style></head><body>{sin_fondo}</body></html>",
                                       wait_until="load", timeout=15000)
                png = await page.screenshot(omit_background=True, clip={"x": 0, "y": 0, "width": LADO, "height": LADO}, timeout=15000)
                alfa = Image.open(io.BytesIO(png)).convert("RGBA").getchannel("A")
                paso = LADO // GRILLA
                libres = 0
                for i in range(GRILLA):
                    for j in range(GRILLA):
                        caja = alfa.crop((j * paso, i * paso, (j + 1) * paso, (i + 1) * paso))
                        if caja.getextrema()[1] < 16:
                            libres += 1
                await page.set_content("<html><head><style>html,body{margin:0;background:#fff}"
                                       f"svg{{width:{LADO}px;height:{LADO}px;display:block}}</style></head><body>{svg}</body></html>",
                                       wait_until="load", timeout=15000)
                png = await page.screenshot(clip={"x": 0, "y": 0, "width": LADO, "height": LADO}, timeout=15000)
                salida[ruta] = (libres, tenia, Image.open(io.BytesIO(png)).convert("RGB"))
            except Exception as e:  # noqa: BLE001
                print(f"  no se pudo renderizar {ruta}: {e}", file=sys.stderr)
                salida[ruta] = (None, tenia, None)
        await b.close()
    return salida


def celdas_cambiadas(a, b):
    """Celdas de la grilla donde algún píxel difiere entre dos hojas renderizadas."""
    from PIL import ImageChops
    if a is None or b is None:
        return set()
    dif = ImageChops.difference(a, b).convert("L")
    paso = LADO // GRILLA
    return {(i, j) for i in range(GRILLA) for j in range(GRILLA)
            if dif.crop((j * paso, i * paso, (j + 1) * paso, (i + 1) * paso)).getextrema()[1] > 8}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--grupo", required=True)
    ap.add_argument("--tema", default="mundo_querido")
    a = ap.parse_args()
    base = CARPETA / a.grupo / a.tema
    ordenes = sorted(p for p in base.glob("orden_*") if (p / "cadena.json").exists())
    if not ordenes:
        sys.exit("no hay órdenes corridos")
    rutas = [d / f"estado_{n}.svg" for d in ordenes for n in range(0, 9) if (d / f"estado_{n}.svg").exists()]
    libres = asyncio.run(celdas_libres(rutas))
    filas = []
    for d in ordenes:
        cad = json.loads((d / "cadena.json").read_text(encoding="utf-8"))
        print(f"\n{a.grupo} · {a.tema} · orden {cad['orden']}{(' · ' + cad['etiqueta']) if cad.get('etiqueta') else ''}: {' → '.join(cad['secuencia'])}")
        print(f"  {'turno':<5} {'casa':<26} {'carac':>6} {'elem':>5} {'mant':>5} {'saca':>5} {'agre':>5} {'col+':>4} {'col=':>4} {'libres':>6} {'tocad':>5} {'pisad':>5}  nota")
        tocadas_antes = set()  # celdas que tocaron las casas 2..n-1 (la base de la primera no cuenta)
        copiados = cad.get("turnos_copiados") or 0  # --quinto (18/12/2026): los turnos copiados de otro orden ya están medidos allá
        for t in cad["turnos"]:
            n = t["turno"]
            if n <= copiados:
                # igual hay que acumular lo tocado por las casas 2..n-1 para las pisadas del último
                if n >= 2:
                    img_a = libres.get(d / f"estado_{n - 1}.svg", (None, None, None))[2]
                    img_b = libres.get(d / f"estado_{n}.svg", (None, None, None))[2]
                    tocadas_antes |= celdas_cambiadas(img_a, img_b)
                continue
            antes = (d / f"estado_{n - 1}.svg").read_text(encoding="utf-8")
            despues = (d / f"estado_{n}.svg").read_text(encoding="utf-8")
            meta = json.loads((d / f"turno_{n}_{t['modelo']}" / "meta.json").read_text(encoding="utf-8"))
            ea, ed = elementos(antes), elementos(despues)
            mant = sum((ea & ed).values())
            saca = sum((ea - ed).values())
            agre = sum((ed - ea).values())
            nuevos = list((ed - ea).elements())
            col_antes = colores_de([antes])
            col_nuevos = colores_de(nuevos)
            col_mas = len(col_nuevos - col_antes)
            col_igual = len(col_nuevos & col_antes)
            lib, tenia, img = libres.get(d / f"estado_{n}.svg", (None, None, None))
            lib_antes, _, img_antes = libres.get(d / f"estado_{n - 1}.svg", (None, None, None))
            tocadas = celdas_cambiadas(img_antes, img)
            pisadas = tocadas & tocadas_antes
            if n >= 2:
                tocadas_antes |= tocadas
            nota = "pasó" if t["paso"] else ("ilegible" if not t["legible"] else "")
            if meta.get("comentarios_nuevos"):
                nota += (", " if nota else "") + f"{len(meta['comentarios_nuevos'])} comentario(s)"
            if not tenia and t["legible"] and not t["paso"]:
                nota += (", " if nota else "") + "sin fondo"
            filas.append({"grupo": a.grupo, "tema": a.tema, "orden": cad["orden"], "etiqueta": cad.get("etiqueta", ""), "turno": n, "casa": t["modelo"], "legible": int(t["legible"]), "paso": int(bool(t["paso"])),
                          "caracteres": len(despues), "elementos": sum(ed.values()), "mantenidos": mant, "sacados": saca, "agregados": agre,
                          "colores_nuevos": col_mas, "colores_reusados": col_igual, "celdas_libres_antes": lib_antes, "celdas_libres": lib,
                          "celdas_tocadas": len(tocadas), "celdas_pisadas": len(pisadas),
                          "tiene_fondo": int(bool(tenia)), "comentarios_nuevos": " | ".join(meta.get("comentarios_nuevos", [])),
                          "tokens_salida": meta.get("tokens_salida"), "motivo_fin": meta.get("motivo_fin")})
            print(f"  {n:<5} {t['modelo']:<26} {len(despues):>6} {sum(ed.values()):>5} {mant:>5} {saca:>5} {agre:>5} {col_mas:>4} {col_igual:>4} "
                  f"{'' if lib is None else lib:>6} {len(tocadas):>5} {len(pisadas):>5}  {nota}")
    salida = RAIZ / "resultados" / f"juntas_{a.grupo}_{a.tema}_medidas.csv"
    with salida.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(filas)
    print(f"\n{salida.relative_to(RAIZ)}: {len(filas)} filas")


if __name__ == "__main__":
    main()
