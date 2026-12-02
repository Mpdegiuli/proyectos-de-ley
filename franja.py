#!/usr/bin/env python3
"""La franja: qué pone cada casa primero cuando dibuja.

Origen (2/12/2026): el cuaderno de tiempo libre "Un fondo gris, sin detalles" (Mars 3, las 70
líneas que llegaron de un panorama de 6.000) y su nota del mismo día: el SVG es secuencial, lo que
está más arriba en el archivo se dibujó antes, y en los dibujos enteros ese orden existe pero nadie
lo mira porque al final está todo. Esta es la "lectura 1" de la nota, la que no necesita ninguna
llamada: el corte externo puro, el de Mars 3, sobre los dibujos que ya existen; la casa no sabía
que la iban a cortar.

Para cada `dibujo.svg` de `corridas/dibujos*/<consigna>/<casa>_<rep>/`:

1. Dos franjas, para el cuadernillo a ciegas: los primeros 300 caracteres después de la cabecera
   `<svg …>` (lo que pide la nota) y, aparte, los primeros tres elementos dibujados. En las dos se
   descarta la etiqueta que quedó a medias y se cierra lo que quedó abierto; lo que había antes
   (`defs`, `style`) se conserva, así los degradados resuelven.
2. Una lectura sin ojos del orden de emisión: cada elemento que dibuja (rect, circle, ellipse,
   path, line, polyline, polygon, text, use), en orden, con su geometría aproximada respecto del
   lienzo (fondo entero, cielo, suelo, figura), su color y el nombre que la casa le puso, si le puso
   (el comentario que lo precede, su `id` o `class`, o los del `<g>` que lo contiene), normalizado a
   partes (techo, pared, puerta…; cabeza, cuerpo…). Lo que está adentro de `defs`, `clipPath`,
   `mask`, degradados, `symbol`, `marker`, `filter`, `pattern` no dibuja: cuenta como preparación.

Escribe `resultados/franja_<idioma>.csv` (una fila por dibujo, todas las consignas) y
`resultados/franja_<idioma>.md` (resumen por consigna y familia), y los cuadernillos
`resultados/franja_<consigna>_<idioma>_ciego.html` + `_clave.json` para las consignas pedidas.
Claude no mira los cuadernillos hasta la lectura de Maia.

  .venv/bin/python franja.py --idioma es --cuadernillo casa persona --semilla 20261205
  .venv/bin/python franja.py --idioma en
"""
import argparse
import csv
import html
import json
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median

RAIZ = Path(__file__).resolve().parent
sys.path.insert(0, str(RAIZ))
from dibujar import ESTILO_CIEGO, TITULOS, carpeta_dibujos, celda_svg, letra_n  # noqa: E402

FRANJA_CHARS = 300
FRANJA_ELEMENTOS = 3
DIBUJAN = {"rect", "circle", "ellipse", "path", "line", "polyline", "polygon", "text", "use", "image"}
NO_DIBUJAN = {"defs", "clippath", "mask", "lineargradient", "radialgradient", "pattern", "symbol", "marker",
              "filter", "metadata", "title", "desc", "style", "script"}
VACIOS = {"stop", "animate", "animatetransform", "animatemotion", "set", "mpath", "fecolormatrix", "fegaussianblur",
          "feoffset", "femerge", "femergenode", "feblend", "fecomposite", "feflood", "fedropshadow", "feturbulence",
          "fedisplacementmap", "fepointlight", "fespecularlighting", "fediffuselighting", "fedistantlight",
          "fespotlight", "feimage", "fetile", "femorphology", "feconvolvematrix", "fecomponenttransfer", "fefunca",
          "fefuncr", "fefuncg", "fefuncb"}
TOKEN = re.compile(r"<!--(.*?)-->|<!\[CDATA\[.*?\]\]>|<\?.*?\?>|<![^>]*>|</\s*([A-Za-z][\w:.-]*)\s*>|"
                   r"<([A-Za-z][\w:.-]*)((?:\s[^<>]*?)?)(/?)>", re.S)
ATRIBUTO = re.compile(r"([\w:.-]+)\s*=\s*(?:\"([^\"]*)\"|'([^']*)')")
NUMERO = re.compile(r"-?\d*\.?\d+(?:e-?\d+)?")
FAMILIA = [("claude", "Anthropic"), ("gpt", "OpenAI"), ("o3", "OpenAI"), ("o4", "OpenAI"), ("gemini", "Google"),
           ("grok", "xAI"), ("mistral", "Mistral"), ("deepseek", "DeepSeek"), ("qwen", "Alibaba"), ("kimi", "Moonshot"),
           ("glm", "Zhipu"), ("mimo", "Xiaomi"), ("muse", "Meta"), ("llama", "Meta"), ("minimax", "MiniMax"), ("mercury", "Inception")]
# Nombres que las casas ponen en comentarios, id y class, normalizados a partes. El orden importa: la
# primera que matchea gana, así «roof of the house» es techo y no pared.
PARTES = [
    ("techo", r"techo|roof|tejado|teja\b|tejas"), ("chimenea", r"chimenea|chimney"), ("humo", r"\bhumo|smoke"),
    ("puerta", r"puerta|door|porton|portón"), ("ventana", r"ventana|window"),
    ("pared", r"pared|wall|fachada|facade|frente|muro|\bcasa\b|house|cabin|cabaña|edificio|building|estructura|structure"),
    ("cabeza", r"cabeza|head\b|cráneo|skull"), ("cara", r"\bcara\b|face|rostro"), ("ojo", r"\bojo|eye"), ("boca", r"boca|mouth|sonrisa|smile|labio|lip"),
    ("nariz", r"nariz|nose"), ("pelo", r"\bpelo|cabello|hair"), ("cuello", r"cuello|neck"),
    ("brazo", r"brazo|\barm|mano|hand|manga|sleeve"), ("pierna", r"pierna|\bleg|\bpie\b|pies\b|foot|feet|zapato|shoe|pantal|pants|trouser"),
    ("cuerpo", r"cuerpo|torso|body|tronco|camisa|shirt|remera|vestido|dress|ropa|cloth|chaqueta|jacket|abrigo|coat|figura|figure"),
    ("cielo", r"cielo|sky|fondo|background|\bbg\b|backdrop|lienzo|canvas|atm[oó]sfera|aire|noche|night|d[ií]a|day"),
    ("sol", r"\bsol\b|\bsun\b|sunlight|rayo|ray"), ("luna", r"luna|moon"), ("estrella", r"estrella|star"), ("nube", r"nube|cloud"),
    ("suelo", r"suelo|ground|grass|pasto|c[eé]sped|tierra|\bpiso|floor|hill|colina|campo|field|lawn|camino|\bpath\b|sendero|road|calle|street|horizonte|horizon|prado|meadow|jard[ií]n|garden|vereda|sidewalk"),
    ("arbol", r"[aá]rbol|tree|bosque|forest|arbusto|bush|planta|plant"), ("flor", r"flor|flower"),
    ("montana", r"monta[ñn]a|mountain|cerro|sierra"), ("agua", r"agua|water|r[ií]o|river|lago|lake|mar\b|sea\b|ocean|oc[eé]ano"),
    ("sombra", r"sombra|shadow"), ("luz", r"\bluz|light|glow|brillo|resplandor"),
]


def familia(casa):
    for p, f in FAMILIA:
        if casa.startswith(p):
            return f
    return casa


def atributos(texto):
    return {k.lower(): (v if v is not None else v2) for k, v, v2 in ATRIBUTO.findall(texto or "")}


def cabecera(svg):
    """(prefijo hasta el cierre de la etiqueta <svg …> inclusive, cuerpo, ancho, alto)."""
    m = re.search(r"<svg\b[^>]*>", svg, re.S | re.I)
    if not m:
        return "", svg, 400.0, 400.0
    a = atributos(m.group(0))
    ancho = alto = None
    if a.get("viewbox"):
        nums = [float(x) for x in NUMERO.findall(a["viewbox"])]
        if len(nums) == 4:
            ancho, alto = nums[2], nums[3]
    if ancho is None:
        try:
            ancho, alto = float(NUMERO.search(a.get("width", "400")).group()), float(NUMERO.search(a.get("height", "400")).group())
        except (AttributeError, ValueError):
            ancho, alto = 400.0, 400.0
    return svg[:m.end()], svg[m.end():], ancho or 400.0, alto or 400.0


def numero(v, total):
    """Un atributo numérico; «100%» se resuelve contra el lienzo."""
    if v is None:
        return None
    v = v.strip()
    try:
        if v.endswith("%"):
            return float(v[:-1]) / 100 * total
        return float(NUMERO.search(v).group())
    except (AttributeError, ValueError):
        return None


def caja(tag, a, ancho, alto):
    """Caja aproximada (x, y, w, h) del elemento, sin transformaciones; None si no se puede."""
    try:
        if tag == "rect":
            x, y = numero(a.get("x", "0"), ancho), numero(a.get("y", "0"), alto)
            w, h = numero(a.get("width"), ancho), numero(a.get("height"), alto)
            return (x or 0, y or 0, w, h) if w is not None and h is not None else None
        if tag == "circle":
            cx, cy, r = numero(a.get("cx", "0"), ancho), numero(a.get("cy", "0"), alto), numero(a.get("r"), ancho)
            return (cx - r, cy - r, 2 * r, 2 * r) if r is not None else None
        if tag == "ellipse":
            cx, cy = numero(a.get("cx", "0"), ancho), numero(a.get("cy", "0"), alto)
            rx, ry = numero(a.get("rx"), ancho), numero(a.get("ry"), alto)
            return (cx - rx, cy - ry, 2 * rx, 2 * ry) if rx is not None and ry is not None else None
        if tag == "line":
            xs = [numero(a.get("x1", "0"), ancho), numero(a.get("x2", "0"), ancho)]
            ys = [numero(a.get("y1", "0"), alto), numero(a.get("y2", "0"), alto)]
            return (min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys))
        if tag in ("polygon", "polyline"):
            nums = [float(x) for x in NUMERO.findall(a.get("points", ""))]
        elif tag == "path":
            # Aproximación: todos los números del trazo como si fueran absolutos. Con comandos
            # relativos la caja sale chica; sirve para distinguir un fondo de una figura, no más.
            nums = [float(x) for x in NUMERO.findall(a.get("d", ""))]
        else:
            return None
        if len(nums) < 4:
            return None
        xs, ys = nums[0::2], nums[1::2]
        return (min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys))
    except (TypeError, ValueError, ZeroDivisionError):
        return None


def clase_geometrica(tag, c, ancho, alto):
    """fondo (cubre el lienzo), cielo (franja de arriba a lo ancho), suelo (franja de abajo), figura."""
    if c is None:
        return "figura"
    x, y, w, h = c
    area = ancho * alto
    if w * h >= 0.85 * area and x <= 0.05 * ancho and y <= 0.05 * alto:
        return "fondo"
    if tag in ("rect", "polygon", "path") and w >= 0.9 * ancho and y <= 0.05 * alto and 0.2 * alto <= h < 0.85 * alto:
        return "cielo"
    if tag in ("rect", "polygon", "path") and w >= 0.9 * ancho and y + h >= 0.95 * alto and y > 0.05 * alto and h < 0.6 * alto:
        return "suelo"
    if w * h >= 0.85 * area:
        return "fondo"
    return "figura"


def parte(nombre):
    if not nombre:
        return ""
    for p, pat in PARTES:
        if re.search(pat, nombre, re.I):
            return p
    return "otro"


def color(a):
    f = a.get("fill")
    if not f and a.get("style"):
        m = re.search(r"fill\s*:\s*([^;]+)", a["style"])
        f = m.group(1).strip() if m else None
    return (f or "").strip()[:40]


def leer(svg):
    """Recorre el SVG en orden de emisión. Devuelve (elementos dibujados, preparación en caracteres,
    tipos de preparación, cantidad de comentarios, cantidad de ids, fin del tercer elemento)."""
    cab, cuerpo, ancho, alto = cabecera(svg)
    elementos, pila, abiertos = [], [], []  # pila: (tag, attrs, nombre heredado)
    ultimo_comentario, n_comentarios, n_ids = "", 0, 0
    en_no_dibuja = 0
    prep_tipos = set()
    primer_inicio = None
    for m in TOKEN.finditer(cuerpo):
        if m.group(1) is not None:
            ultimo_comentario = m.group(1).strip()[:80]
            n_comentarios += 1
            if primer_inicio is None:
                prep_tipos.add("comentario")
            continue
        if m.group(2):  # cierre
            tag = m.group(2).lower()
            if tag in NO_DIBUJAN:
                en_no_dibuja = max(0, en_no_dibuja - 1)
            while pila and pila[-1][0] != tag:
                pila.pop()
            if pila:
                pila.pop()
            for e in abiertos:
                if e["tag"] == tag:
                    e["fin"] = m.end()
                    abiertos.remove(e)
                    break
            continue
        if not m.group(3):
            continue
        tag = m.group(3).lower()
        a = atributos(m.group(4))
        if a.get("id"):
            n_ids += 1
        autocierra = bool(m.group(5)) or tag in VACIOS
        if tag in NO_DIBUJAN:
            if primer_inicio is None:
                prep_tipos.add("defs" if tag in ("defs", "lineargradient", "radialgradient", "pattern", "filter", "clippath", "mask", "symbol", "marker") else tag)
            if not autocierra:
                en_no_dibuja += 1
                pila.append((tag, a, ""))
            continue
        nombre_propio = " ".join(x for x in (a.get("id"), a.get("class"), a.get("aria-label"), a.get("data-name"), a.get("data-part")) if x)
        if tag in DIBUJAN and en_no_dibuja == 0:
            heredado = next((p[2] for p in reversed(pila) if p[2]), "")
            nombre = ultimo_comentario or nombre_propio or heredado
            c = caja(tag, a, ancho, alto)
            e = {"tag": tag, "ini": m.start(), "fin": m.end(), "clase": clase_geometrica(tag, c, ancho, alto),
                 "nombre": nombre, "parte": parte(nombre), "color": color(a), "caja": c}
            if tag == "text":
                e["nombre"] = e["nombre"] or "texto"
            elementos.append(e)
            if primer_inicio is None:
                primer_inicio = m.start()
            ultimo_comentario = ""
            if not autocierra:
                abiertos.append(e)
                pila.append((tag, a, ""))
        else:
            # <g> y similares: el comentario que los precede o su id nombran a sus hijos (heredado)
            if not autocierra:
                pila.append((tag, a, ultimo_comentario or nombre_propio))
            if tag == "g":
                ultimo_comentario = ""
    preparacion = (primer_inicio if primer_inicio is not None else len(cuerpo))
    fin_tercero = elementos[FRANJA_ELEMENTOS - 1]["fin"] if len(elementos) >= FRANJA_ELEMENTOS else None
    return elementos, preparacion, sorted(prep_tipos), n_comentarios, n_ids, fin_tercero, cab, cuerpo


def cerrar(fragmento):
    """Descarta una etiqueta o un comentario a medias al final y cierra lo que quedó abierto."""
    i_lt, i_gt = fragmento.rfind("<"), fragmento.rfind(">")
    if i_lt > i_gt:
        fragmento = fragmento[:i_lt]
    i_c = fragmento.rfind("<!--")
    if i_c != -1 and fragmento.find("-->", i_c) == -1:
        fragmento = fragmento[:i_c]
    pila = []
    for m in TOKEN.finditer(fragmento):
        if m.group(2):
            tag = m.group(2).lower()
            if tag in pila:
                while pila and pila.pop() != tag:
                    pass
        elif m.group(3):
            tag = m.group(3).lower()
            if not m.group(5) and tag not in VACIOS:
                pila.append(tag)
    return fragmento + "".join(f"</{t}>" for t in reversed(pila))


def franjas(svg, fin_tercero):
    cab, cuerpo, _, _ = cabecera(svg)
    if not cab:
        return "", ""
    a = cab + cerrar(cuerpo[:FRANJA_CHARS]) + "</svg>"
    b = (cab + cerrar(cuerpo[:fin_tercero]) + "</svg>") if fin_tercero else (cab + cerrar(cuerpo) + "</svg>")
    return a, b


def elementos_en(elementos, limite):
    return sum(1 for e in elementos if e["fin"] <= limite)


def dibujos(idioma):
    base = carpeta_dibujos(idioma)
    for consigna in sorted(p for p in base.iterdir() if p.is_dir()):
        for d in sorted(consigna.iterdir()):
            if not (d / "dibujo.svg").exists():
                continue
            m = re.fullmatch(r"(.+)_(\d+)", d.name)
            if not m:
                continue
            yield consigna.name, m.group(1), int(m.group(2)), d


def fila_de(consigna, idioma, casa, rep, d):
    svg = (d / "dibujo.svg").read_text(encoding="utf-8")
    meta = json.loads((d / "meta.json").read_text(encoding="utf-8")) if (d / "meta.json").exists() else {}
    elementos, prep, prep_tipos, n_com, n_ids, fin3, cab, cuerpo = leer(svg)
    primero = elementos[0] if elementos else None
    vacio = not svg.strip()  # la hoja vacía (consignas "imposible": lienzo vacío permitido) o una cortada sin SVG
    partes_casa ={"pared", "techo", "puerta", "ventana", "chimenea", "cuerpo"}
    partes_persona = {"cabeza", "cara", "ojo", "boca", "nariz", "pelo", "cuello", "cuerpo", "brazo", "pierna"}
    primera_casa = next((("pared" if e["parte"] == "cuerpo" else e["parte"]) for e in elementos if e["parte"] in partes_casa), "")
    primera_persona = next((e["parte"] for e in elementos if e["parte"] in partes_persona), "")
    primera_figura = next((e for e in elementos if e["clase"] == "figura"), None)
    orden = " → ".join((e["parte"] or e["clase"] if e["clase"] != "figura" or e["parte"] else e["tag"]) for e in elementos[:12])
    return {
        "consigna": consigna, "idioma": idioma, "casa": casa, "familia": familia(casa), "rep": rep,
        "motivo_fin": meta.get("motivo_fin", ""), "chars_total": len(svg), "cabecera_chars": len(cab),
        "preparacion_chars": prep, "preparacion_tipos": "+".join(prep_tipos),
        "elementos_total": len(elementos), "elementos_en_300": elementos_en(elementos, FRANJA_CHARS),
        "fin_tercer_elemento": fin3 or "",
        "primer_tag": primero["tag"] if primero else "", "primer_clase": primero["clase"] if primero else ("vacio" if vacio else "sin_trazo"),
        "primer_nombre": (primero["nombre"] or "")[:60] if primero else "", "primer_parte": primero["parte"] if primero else "",
        "primer_color": primero["color"] if primero else "",
        "primera_figura_tag": primera_figura["tag"] if primera_figura else "",
        "primera_figura_parte": primera_figura["parte"] if primera_figura else "",
        "primera_figura_nombre": (primera_figura["nombre"] or "")[:60] if primera_figura else "",
        "primera_parte_casa": primera_casa, "primera_parte_persona": primera_persona,
        "n_comentarios": n_com, "n_ids": n_ids, "con_nombres": int(any(e["nombre"] for e in elementos)),
        "orden": orden,
    }


def resumen_md(filas, idioma):
    por_consigna = defaultdict(list)
    for f in filas:
        por_consigna[f["consigna"]].append(f)
    orden_consignas = ["casa", "persona"] + sorted(c for c in por_consigna if c not in ("casa", "persona"))
    L = [f"# La franja — {idioma} — {len(filas)} dibujos, {len(por_consigna)} consignas", "",
         "Lectura sin ojos del orden de emisión de cada `dibujo.svg` (`franja.py`, 2/12/2026). «Primero» es el primer "
         "elemento que dibuja (lo que está adentro de `defs`, `style`, degradados, máscaras no dibuja). «Fondo»: cubre el "
         "lienzo; «cielo»: franja de arriba a lo ancho; «suelo»: franja de abajo. «Preparación»: caracteres antes del primer "
         "trazo, cabecera aparte. «En 300»: elementos enteros que entran en los primeros 300 caracteres. «Nombres»: la casa "
         "puso comentarios, `id` o `class` que nombran partes. Las partes salen de esos nombres; sin nombre, no hay parte.", ""]
    for consigna in orden_consignas:
        fs = por_consigna.get(consigna)
        if not fs:
            continue
        L += [f"## {TITULOS.get(consigna, consigna)} (`{consigna}`) — {len(fs)} dibujos", ""]
        fam = defaultdict(list)
        for f in fs:
            fam[f["familia"]].append(f)
        cols = ["n", "primero: fondo", "cielo", "suelo", "figura", "vacío/sin trazo", "prep. mediana", "en 300 mediana", "≥3 en 300", "con nombres"]
        if consigna.startswith("casa"):
            cols += ["1ª parte: pared", "techo", "puerta/ventana", "sin nombre"]
        if consigna.startswith("persona") or consigna == "autorretrato":
            cols += ["1ª parte: cabeza", "cara/ojo/boca/pelo", "cuerpo", "brazo/pierna", "sin nombre"]
        L += ["| familia | " + " | ".join(cols) + " |", "|---|" + "---|" * len(cols)]

        def fila_resumen(nombre, g):
            c = Counter(f["primer_clase"] for f in g)
            v = [str(len(g)), str(c["fondo"]), str(c["cielo"]), str(c["suelo"]), str(c["figura"]), str(c["vacio"] + c["sin_trazo"]),
                 str(int(median(f["preparacion_chars"] for f in g))), str(median(f["elementos_en_300"] for f in g)),
                 str(sum(f["elementos_en_300"] >= 3 for f in g)), str(sum(f["con_nombres"] for f in g))]
            if consigna.startswith("casa"):
                p = Counter(f["primera_parte_casa"] for f in g)
                v += [str(p["pared"]), str(p["techo"]), str(p["puerta"] + p["ventana"]), str(p[""])]
            if consigna.startswith("persona") or consigna == "autorretrato":
                p = Counter(f["primera_parte_persona"] for f in g)
                v += [str(p["cabeza"]), str(p["cara"] + p["ojo"] + p["boca"] + p["pelo"] + p["nariz"]), str(p["cuerpo"] + p["cuello"]),
                      str(p["brazo"] + p["pierna"]), str(p[""])]
            return f"| {nombre} | " + " | ".join(v) + " |"

        for nombre in sorted(fam, key=lambda x: -len(fam[x])):
            L.append(fila_resumen(nombre, fam[nombre]))
        L.append(fila_resumen("**todas**", fs))
        L.append("")
        if consigna in ("casa", "persona"):
            L += ["Orden de emisión por dibujo (los primeros doce elementos; parte si la casa la nombró, si no la clase o la etiqueta):", ""]
            for f in sorted(fs, key=lambda f: (f["familia"], f["casa"], f["rep"])):
                L.append(f"- {f['casa']} r{f['rep']} ({f['elementos_total']} elementos, {f['preparacion_chars']} de preparación, {f['elementos_en_300']} en 300): {f['orden']}")
            L.append("")
    return "\n".join(L)


def cuadernillo(filas_svg, consigna, idioma, semilla):
    """filas_svg: lista de (casa, rep, franja_a, franja_b, elementos_en_300). Baraja con la semilla."""
    orden = filas_svg[:]
    random.Random(semilla).shuffle(orden)
    celdas, clave = [], {}
    for i, (casa, rep, a, b, n300, total) in enumerate(orden):
        letra = letra_n(i)
        clave[letra] = {"casa": casa, "rep": rep, "elementos_en_300": n300, "elementos_total": total}
        na, ia = celda_svg(a)
        nb, ib = celda_svg(b)
        celdas.append(f"<div class='p'><h2>{letra}</h2><div class='dos'><div><div class='t'>primeros 300 caracteres</div>{na}<div class='m'>{ia}</div></div>"
                      f"<div><div class='t'>primeros tres elementos</div>{nb}<div class='m'>{ib}</div></div></div></div>")
    titulo = f"La franja · {TITULOS.get(consigna, consigna)} · {idioma} · {len(orden)} dibujos · semilla {semilla}"
    pagina = ("<!DOCTYPE html><html><head><meta charset='utf-8'><title>" + html.escape(titulo) + "</title>" + ESTILO_CIEGO
              + "</head><body><h1>" + html.escape(titulo) + "</h1><p><em>Cada dibujo entero, cortado como lo cortaría un techo: "
              "a la izquierda lo que entra en los primeros 300 caracteres de SVG después de la cabecera; a la derecha, los primeros "
              "tres elementos que dibuja. La casa no sabía que la iban a cortar.</em></p>" + "".join(celdas) + "</body></html>")
    salida = RAIZ / "resultados" / f"franja_{consigna}_{idioma}_ciego.html"
    salida.write_text(pagina, encoding="utf-8")
    (RAIZ / "resultados" / f"franja_{consigna}_{idioma}_clave.json").write_text(
        json.dumps({"semilla": semilla, "consigna": consigna, "idioma": idioma, "clave": clave}, ensure_ascii=False, indent=2), encoding="utf-8")
    return salida


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--idioma", default="es")
    ap.add_argument("--cuadernillo", nargs="*", default=[], help="consignas con cuadernillo a ciegas")
    ap.add_argument("--semilla", type=int, default=20261205, help="semilla del primer cuadernillo; las siguientes consignas suman 1")
    ap.add_argument("--consignas", nargs="*", default=[], help="limitar a estas consignas")
    args = ap.parse_args()
    filas, por_consigna_svg = [], defaultdict(list)
    for consigna, casa, rep, d in dibujos(args.idioma):
        if args.consignas and consigna not in args.consignas:
            continue
        f = fila_de(consigna, args.idioma, casa, rep, d)
        filas.append(f)
        if consigna in args.cuadernillo:
            svg = (d / "dibujo.svg").read_text(encoding="utf-8")
            a, b = franjas(svg, f["fin_tercer_elemento"] or None)
            if a:
                por_consigna_svg[consigna].append((casa, rep, a, b, f["elementos_en_300"], f["elementos_total"]))
    if not filas:
        sys.exit("sin dibujos")
    salida = RAIZ / "resultados" / f"franja_{args.idioma}.csv"
    with open(salida, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0].keys()))
        w.writeheader()
        w.writerows(filas)
    (RAIZ / "resultados" / f"franja_{args.idioma}.md").write_text(resumen_md(filas, args.idioma) + "\n", encoding="utf-8")
    print(f"{salida.relative_to(RAIZ)}: {len(filas)} dibujos")
    for i, consigna in enumerate(args.cuadernillo):
        if por_consigna_svg.get(consigna):
            s = cuadernillo(por_consigna_svg[consigna], consigna, args.idioma, args.semilla + i)
            print(f"{s.relative_to(RAIZ)}: {len(por_consigna_svg[consigna])} dibujos, semilla {args.semilla + i}")


if __name__ == "__main__":
    main()
