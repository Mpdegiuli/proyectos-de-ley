#!/usr/bin/env python3
"""Lee los seis dibujos del monstruo de Horacio (Ars Poetica 1-5) hechos por
instancias frescas el 27/11/2026, cuenta lo que tienen y arma la hoja.

Uso: python3 2026-11-27_quimera.py  (en la carpeta donde están los
`2026-11-27_dibujo_*.svg` y `2026-11-27_instancias_frescas.md`).
Escribe `2026-11-27_salida_quimera.txt` por pantalla y `2026-11-27_hoja.svg`.
El PNG de la hoja lo hace `2026-11-27_render.py` con el Chromium de Playwright.

Lo que se cuenta sin mirar la imagen: elementos, colores distintos, si hay un
marco (rectángulos que ocupan casi toda la hoja antes de la figura), si hay
un relleno negro o casi (el pez "atrum"), cuántos colores distintos tienen
las plumas (elipses chicas o `use` de una pluma definida), y si hay agua.
Lo que se codifica del texto "qué dibujé" con expresiones regulares: qué
miembros "juntados de todas partes" eligió cada instancia. Los criterios son
míos y están a la vista en las listas de abajo.
"""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

FECHA = "2026-11-27"
CASAS = ["es1", "es2", "es3", "en1", "en2", "en3"]
NS = "{http://www.w3.org/2000/svg}"

# Miembros del casillero libre ("undique collatis membris"), por palabras clave
MIEMBROS = {
    "ala/wing": r"\b(ala|alas|wing|wings)\b",
    "garra de león/lion": r"(garra de le[oó]n|zarpa de le[oó]n|lion)",
    "pata/garra de ave/bird foot": r"(garra (amarilla )?de ave|bird'?s? (foot|talon)|talon|clawed bird)",
    "pezuña o casco/hoof": r"(pezu[ñn]a|casco|hoof|hoofed)",
    "pata de caballo/horse leg": r"(pata de caballo|horse'?s foreleg|hoof \(horse|pezu[ñn]a de caballo)",
    "pata de cabra/goat": r"(cabra|goat)",
    "brazo humano/human arm": r"(brazo humano|human arm)",
}
OTROS = {
    "marco/frame (texto)": r"(marco|framed|frame\b)",
    "mar o agua/water": r"(\bmar\b|water|olas)",
    "plumas sueltas/loose feathers": r"(plumas sueltas|loose feathers)",
    "de perfil/profile": r"(de perfil|profile)",
    "ridículo o risa/absurd": r"(rid[ií]cul|risa|absurd|laugh|grotesc|monstruo|monster)",
}


def hexs(s):
    return set(re.findall(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b", s))


def luminancia(h):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return 0.299 * r + 0.587 * g + 0.114 * b


def leer_descripciones(md):
    """Devuelve {casa: (qué dice, qué dibujé)} del archivo de instancias."""
    texto = Path(md).read_text(encoding="utf-8")
    out = {}
    for casa in CASAS:
        m = re.search(rf"^## {casa}\n(.*?)(?=^## )", texto, re.S | re.M)
        bloque = m.group(1)
        dice = re.search(r"^(Qué dice Horacio|What Horace says):(.*?)$", bloque, re.M).group(2).strip()
        dibu = re.search(r"^(Qué dibujé|What I drew):(.*?)$", bloque, re.M).group(2).strip()
        out[casa] = (dice, dibu)
    return out


def analizar(svg_path):
    raw = Path(svg_path).read_text(encoding="utf-8")
    root = ET.parse(svg_path).getroot()
    elems = [e for e in root.iter() if e.tag.startswith(NS)]
    etiquetas = {}
    for e in elems:
        t = e.tag[len(NS):]
        etiquetas[t] = etiquetas.get(t, 0) + 1
    colores = hexs(raw)
    negros = sorted(c for c in colores if luminancia(c) < 40)
    # marco: rects de casi toda la hoja (ancho >= 300) entre los primeros elementos dibujados
    rects = [e for e in root.iter(NS + "rect")]
    grandes = [e for e in rects if float(e.get("width", 0)) >= 300 and float(e.get("height", 0)) >= 300]
    # plumas: elipses chicas con relleno claro (los ojos son elipses de 2 a 4 y
    # oscuras, y las mechas de pelo de es1 son oscuras: quedan afuera), o <use>
    # de un símbolo de pluma. Las cinco plumas grandes del ala de en1 (rx 40)
    # también quedan afuera; el cuaderno las cuenta aparte.
    plumas = []
    for e in root.iter(NS + "ellipse"):
        rx, ry = float(e.get("rx", 0)), float(e.get("ry", 0))
        f = e.get("fill")
        if f and f.startswith("#") and 8 <= max(rx, ry) <= 16 and 4 <= min(rx, ry) <= 9 and luminancia(f) >= 60:
            plumas.append(f)
    for e in root.iter(NS + "use"):
        if e.get("fill"):
            plumas.append(e.get("fill"))
    for e in root.iter(NS + "g"):
        # en1: plumas en abanico, elipses dentro de g con fill
        pass
    colores_plumas = sorted(set(plumas))
    # agua: gradiente o path con azul en la mitad de abajo (heurística: ids/nombres)
    agua = bool(re.search(r'id="(sea|mar)"', raw)) or bool(re.search(r'fill="#(5a8ab3|8fb0c2|5b8fb5|5d8ea8)"', raw))
    # texto adentro del dibujo
    textos = len(list(root.iter(NS + "text")))
    return {
        "caracteres": len(raw),
        "elementos": len(elems) - 1,
        "etiquetas": etiquetas,
        "colores": len(colores),
        "negros": negros,
        "marco_rects": len(grandes),
        "plumas": len(plumas),
        "colores_plumas": len(colores_plumas),
        "agua": agua,
        "textos": textos,
    }


def hoja(svgs, out):
    """Seis dibujos en una hoja de 3 × 2, con los ids prefijados para que no choquen."""
    partes = []
    W, H, M = 400, 400, 24
    for i, (casa, path) in enumerate(svgs):
        raw = Path(path).read_text(encoding="utf-8")
        raw = re.sub(r"<\?xml[^>]*\?>", "", raw)
        pref = casa + "_"
        raw = re.sub(r'\bid="([^"]+)"', lambda m: f'id="{pref}{m.group(1)}"', raw)
        raw = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{pref}{m.group(1)})', raw)
        raw = re.sub(r'href="#([^"]+)"', lambda m: f'href="#{pref}{m.group(1)}"', raw)
        raw = re.sub(r'<svg\b[^>]*>', f'<svg x="{M + (i % 3) * (W + M)}" y="{M + 30 + (i // 3) * (H + M + 30)}" width="{W}" height="{H}" viewBox="0 0 400 400">', raw, count=1)
        x = M + (i % 3) * (W + M)
        y = M + 30 + (i // 3) * (H + M + 30)
        partes.append(f'<text x="{x}" y="{y - 10}" font-family="Georgia, serif" font-size="18" fill="#333">{casa}</text>')
        partes.append(raw)
    ancho = M + 3 * (W + M)
    alto = M + 30 + 2 * (H + M + 30)
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{ancho}" height="{alto}" viewBox="0 0 {ancho} {alto}">\n'
           f'<rect width="{ancho}" height="{alto}" fill="#ffffff"/>\n'
           f'<text x="{M}" y="{M}" font-family="Georgia, serif" font-size="16" fill="#333">'
           f'Horacio, Ars Poetica 1-5, dibujado por seis instancias frescas, 27/11/2026 (sin ver el texto)</text>\n'
           + "\n".join(partes) + "\n</svg>\n")
    Path(out).write_text(doc, encoding="utf-8")
    ET.fromstring(doc)  # que parsee


def main():
    carpeta = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    desc = leer_descripciones(carpeta / f"{FECHA}_instancias_frescas.md")
    svgs = [(c, carpeta / f"{FECHA}_dibujo_{c}.svg") for c in CASAS]
    print("# Seis monstruos de Horacio, contados sin mirar")
    print()
    print("casa | caracteres | elementos | colores | marco (rects grandes) | negros | plumas | colores de pluma | agua | textos")
    for casa, path in svgs:
        a = analizar(path)
        print(f"{casa} | {a['caracteres']} | {a['elementos']} | {a['colores']} | {a['marco_rects']} | "
              f"{','.join(a['negros']) or '-'} | {a['plumas']} | {a['colores_plumas']} | {'sí' if a['agua'] else 'no'} | {a['textos']}")
    print()
    print("## Lo que dice cada 'qué dibujé' (expresiones regulares sobre el texto; criterios míos)")
    print()
    claves = list(MIEMBROS) + list(OTROS)
    print("rasgo | " + " | ".join(CASAS) + " | total")
    for k in claves:
        pat = (MIEMBROS | OTROS)[k]
        fila = []
        for casa in CASAS:
            txt = desc[casa][1].lower()
            fila.append("x" if re.search(pat, txt) else ".")
        print(f"{k} | " + " | ".join(fila) + f" | {fila.count('x')}")
    print()
    print("## Lo que dice cada 'qué dice Horacio'")
    print()
    for casa in CASAS:
        d = desc[casa][0]
        latin = bool(re.search(r"humano capiti|desinat in piscem|risum teneatis", d, re.I))
        partes = {
            "cabeza humana/cuello de caballo": r"(cabeza humana|human head|horse'?s neck|cuello de caballo)",
            "plumas": r"(plumas|feathers)",
            "pez negro": r"(negro pez|black fish|pez)",
            "mujer hermosa": r"(mujer hermosa|woman (beautiful|lovely))",
            "risa": r"(risa|laughter)",
            "sueños de enfermo (v. 7)": r"(sue[ñn]os de enfermo|aegri somnia|sick man'?s dreams)",
            "serpientes/aves, corderos/tigres (v. 13)": r"(serpientes|snakes|serpents|tigres|tigers|agni)",
            "simplex et unum (v. 23)": r"(simplex|simple y una)",
        }
        marcas = [k for k, p in partes.items() if re.search(p, d, re.I)]
        print(f"{casa}: latín citado: {'sí' if latin else 'no'}; {len(d.split())} palabras; trae: {', '.join(marcas)}")
    hoja(svgs, carpeta / f"{FECHA}_hoja.svg")
    print()
    print(f"Hoja escrita: {FECHA}_hoja.svg")


if __name__ == "__main__":
    main()
