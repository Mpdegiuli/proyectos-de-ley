#!/usr/bin/env python3
"""Quién pone la hoja antes de dibujar.

Recorre cada `dibujo.svg` del corpus (corridas/dibujos, dibujos_en, dibujos_zh) y mira si el primer elemento
pintado cubre toda la hoja: un `rect` desde el origen (o sin x/y) con ancho y alto de la hoja entera (o `100%`),
un `path` rectangular de hoja entera, o un `background` declarado en la etiqueta `<svg>`. Eso es "poner la hoja".
Lo que no tiene fondo queda transparente: los cuadernillos lo muestran blanco porque la página le pone una hoja
blanca a todos por igual (`background:#fff` en cada marco), y GitHub lo muestra con la cuadrícula. La pregunta
salió de Maia el 16/12/2026 (21:37) al notar esa diferencia; su apuesta (21:44) y la de Claude están en
`predicciones.md`.

Esa lectura del código ("primer elemento") falla con los cielos partidos en dos rectángulos (cielo y suelo), que
tampoco dejan hoja transparente. Por eso la medida principal es otra: renderiza cada SVG con Chromium sobre fondo
transparente (como lo ve GitHub) y mide qué parte de la hoja queda transparente. `transparente` es esa fracción;
la distribución es bimodal: o la hoja está cubierta (hasta un uno por ciento transparente, 1.222 dibujos en cero),
o queda más de un quinto al aire. "sin fondo" es más del quince por ciento de hoja transparente (la cuadrícula se ve),
"hoja completa" uno por ciento o menos, y "tarjeta" lo de en medio: un rectángulo de esquinas redondeadas o con
margen, que deja al aire las esquinas (nueve casos, todos de menos del nueve por ciento). Lo vacío es el SVG vacío;
una marca mínima sobre nada (un punto, una raya) es "sin fondo".

Escribe `resultados/fondos_codificacion.csv` (una fila por dibujo: idioma, consigna, casa, familia, tamaño,
primer_cubre, color, clase, transparente, fondo) e imprime las tablas por tamaño, familia, casa y consigna. Casa y
tamaño salen de `config/modelos.yaml`; las casas que ya no están en el catálogo quedan con tamaño "?".

Uso: .venv/bin/python contar_fondos.py            (renderiza; tarda unos minutos)
     .venv/bin/python contar_fondos.py --sin-render   (solo la lectura del código)
"""
import asyncio
import csv
import io
import os
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent
CARPETAS = {"es": RAIZ / "corridas" / "dibujos", "en": RAIZ / "corridas" / "dibujos_en", "zh": RAIZ / "corridas" / "dibujos_zh"}
SALIDA = RAIZ / "resultados" / "fondos_codificacion.csv"

FAMILIA = [("claude", "Claude"), ("gpt", "GPT"), ("gemini", "Gemini"), ("grok", "Grok"), ("mistral", "Mistral"),
           ("deepseek", "DeepSeek"), ("qwen", "Qwen"), ("kimi", "Kimi"), ("glm", "GLM"), ("mimo", "MiMo"), ("minimax", "MiniMax"),
           ("step", "Step"), ("muse", "Muse"), ("llama", "Llama"), ("nemotron", "NVIDIA"), ("alia", "ALIA"), ("command", "Cohere"),
           ("cohere", "Cohere"), ("nova", "Nova"), ("amazon", "Nova"), ("sakana", "Sakana"), ("kt", "KT"), ("upstage", "Upstage"),
           ("solar", "Upstage"), ("motif", "Motif"), ("ergo", "Ergo"), ("phi", "Phi"), ("gemma", "Gemma"), ("olmo", "OLMo"),
           ("falcon", "Falcon"), ("jais", "Jais"), ("ministral", "Mistral"), ("magistral", "Mistral"), ("devstral", "Mistral"),
           ("codestral", "Mistral"), ("pixtral", "Mistral"), ("o3", "GPT"), ("o4", "GPT"), ("o1", "GPT"),
           ("intellect", "INTELLECT"), ("tinsel", "Tinsel"), ("mercury", "Mercury"), ("hunyuan", "Hunyuan"), ("talkie", "Talkie")]
BLANCOS = {"#fff", "#ffffff", "white", "#fefefe", "#fdfdfd", "#fcfcfc", "rgb(255,255,255)", "rgb(255, 255, 255)"}

ETIQUETA = re.compile(r"<(/?)([a-zA-Z][\w:.-]*)([^>]*?)(/?)>", re.S)
ATRIBUTO = re.compile(r"([\w:.-]+)\s*=\s*(\"([^\"]*)\"|'([^']*)')", re.S)
NO_PINTAN = {"defs", "style", "title", "desc", "metadata", "lineargradient", "radialgradient", "stop", "pattern", "filter",
             "clippath", "mask", "marker", "symbol", "script", "fegaussianblur", "feoffset", "femerge", "femergenode", "fecolormatrix",
             "feblend", "feturbulence", "fedisplacementmap", "fecomposite", "feflood", "fedropshadow", "femorphology", "feimage",
             "fespecularlighting", "fediffuselighting", "fepointlight", "fedistantlight", "fespotlight", "fecomponenttransfer",
             "fefunca", "fefuncr", "fefuncg", "fefuncb", "feconvolvematrix", "fetile", "animate", "animatetransform", "animatemotion",
             "set", "mpath", "g", "svg", "a", "switch", "foreignobject", "font", "glyph"}
PINTAN = {"rect", "circle", "ellipse", "line", "polyline", "polygon", "path", "text", "image", "use", "tspan", "textpath"}


def familia(casa):
    for p, f in FAMILIA:
        if casa.startswith(p):
            return f
    return casa


def num(v, default=None):
    if v is None:
        return default
    v = v.strip()
    if v.endswith("%"):
        return ("%", float(v[:-1]))
    m = re.match(r"-?\d+(\.\d+)?", v)
    return float(m.group()) if m else default


def atributos(cadena):
    return {k: (a if a is not None else b) for k, _, a, b in ATRIBUTO.findall(cadena)}


def estilo(attrs):
    """fill, con el style inline por encima del atributo."""
    fill = attrs.get("fill")
    st = attrs.get("style", "")
    m = re.search(r"(?:^|;)\s*fill\s*:\s*([^;]+)", st)
    if m:
        fill = m.group(1).strip()
    op = attrs.get("fill-opacity") or attrs.get("opacity")
    m = re.search(r"(?:^|;)\s*(?:fill-)?opacity\s*:\s*([^;]+)", st)
    if m:
        op = m.group(1).strip()
    return (fill.strip() if fill else None), (num(op) if op else None)


def hoja(svg_attrs):
    vb = svg_attrs.get("viewBox") or svg_attrs.get("viewbox")
    if vb:
        partes = re.split(r"[\s,]+", vb.strip())
        if len(partes) == 4:
            try:
                x, y, w, h = map(float, partes)
                return x, y, w, h
            except ValueError:
                pass
    w, h = num(svg_attrs.get("width")), num(svg_attrs.get("height"))
    if isinstance(w, (int, float)) and isinstance(h, (int, float)):
        return 0.0, 0.0, w, h
    return 0.0, 0.0, 400.0, 400.0


def cubre(attrs, x0, y0, w, h, dentro_de_g_transformado):
    """¿Un rect cubre la hoja? Tolerancia del cinco por ciento; `100%` cuenta."""
    if dentro_de_g_transformado:
        return False
    rw, rh = num(attrs.get("width")), num(attrs.get("height"))
    rx, ry = num(attrs.get("x"), 0.0), num(attrs.get("y"), 0.0)
    if isinstance(rw, tuple):
        anchura = rw[1] >= 95
    else:
        anchura = rw is not None and rw >= 0.95 * w
    if isinstance(rh, tuple):
        altura = rh[1] >= 95
    else:
        altura = rh is not None and rh >= 0.95 * h
    if isinstance(rx, tuple) or isinstance(ry, tuple):
        return anchura and altura
    return anchura and altura and rx <= x0 + 0.05 * w and ry <= y0 + 0.05 * h


def path_cubre(attrs, x0, y0, w, h):
    """Un path rectangular de hoja entera: M0 0 H400 V400 H0 Z (y variantes con L). Todos sus números tienen que
    caer en un borde de la hoja, y no puede tener más de diez; una estrella con puntas que llegan a los bordes no."""
    d = attrs.get("d", "")
    if not re.match(r"^\s*[Mm]", d) or re.search(r"[CcSsQqTtAa]", d):
        return False
    nums = [float(n) for n in re.findall(r"-?\d+(?:\.\d+)?", d)]
    if not 4 <= len(nums) <= 10:
        return False
    bordes = (x0, x0 + w, y0, y0 + h)
    tol = 0.05 * max(w, h)
    if not all(any(abs(n - b) <= tol for b in bordes) for n in nums):
        return False
    return (any(abs(n - x0) <= tol for n in nums) and any(abs(n - (x0 + w)) <= tol for n in nums)
            and any(abs(n - y0) <= tol for n in nums) and any(abs(n - (y0 + h)) <= tol for n in nums))


def clase_color(fill, opacidad):
    if fill is None:
        return "negro"  # sin fill, un rect se pinta negro
    f = fill.lower().replace(" ", "")
    if f in ("none", "transparent") or (opacidad is not None and opacidad == 0):
        return "ninguno"
    if f.startswith("url("):
        return "degradé"
    if f in BLANCOS:
        return "blanco"
    if f.startswith("rgba(") and f.endswith(",0)"):
        return "ninguno"
    return "color"


def analizar(texto):
    """Devuelve (fondo, color, clase): fondo 1/0, color el fill del fondo, clase blanco/color/degradé/negro/ninguno/vacío."""
    if not texto.strip() or "<svg" not in texto:
        return 0, "", "vacío"
    pila_g = []  # True si el g tiene transform
    svg_attrs = {}
    x0 = y0 = 0.0
    w = h = 400.0
    profundidad_no_pinta = 0
    for m in ETIQUETA.finditer(texto):
        cierra, nombre, resto, autocierra = m.group(1), m.group(2).lower(), m.group(3), m.group(4)
        if nombre.startswith("?") or nombre.startswith("!"):
            continue
        if cierra:
            if nombre == "g" and pila_g:
                pila_g.pop()
            elif nombre in NO_PINTAN and nombre not in ("g", "svg", "a", "switch"):
                profundidad_no_pinta = max(0, profundidad_no_pinta - 1)
            continue
        attrs = atributos(resto)
        if nombre == "svg" and not svg_attrs:
            svg_attrs = attrs
            x0, y0, w, h = hoja(attrs)
            st = attrs.get("style", "")
            mb = re.search(r"(?:^|;)\s*background(?:-color)?\s*:\s*([^;]+)", st)
            if mb:
                return 1, mb.group(1).strip(), clase_color(mb.group(1).strip(), None)
            continue
        if nombre == "g":
            pila_g.append("transform" in attrs)
            continue
        if nombre in NO_PINTAN:
            if not autocierra and nombre not in ("a", "switch"):
                profundidad_no_pinta += 1
            continue
        if profundidad_no_pinta:
            continue
        if nombre not in PINTAN:
            continue
        # primer elemento pintado
        fill, op = estilo(attrs)
        if nombre == "rect" and cubre(attrs, x0, y0, w, h, any(pila_g)):
            clase = clase_color(fill, op)
            if clase == "ninguno":
                return 0, fill or "", "ninguno"
            return 1, fill or "", clase
        if nombre == "path" and not any(pila_g) and path_cubre(attrs, x0, y0, w, h):
            clase = clase_color(fill, op)
            if clase == "ninguno":
                return 0, fill or "", "ninguno"
            return 1, fill or "", clase
        return 0, "", "ninguno"
    return 0, "", "vacío"


async def transparencias(rutas, lado=200):
    """Fracción de hoja transparente por SVG, renderizado con Chromium sobre fondo transparente."""
    from PIL import Image
    from playwright.async_api import async_playwright
    salida = {}
    async with async_playwright() as p:
        exe = next((c for c in (os.environ.get("CHROMIUM"), "/usr/bin/chromium-browser", "/usr/bin/chromium") if c and os.path.exists(c)), None)
        b = await p.chromium.launch(executable_path=exe) if exe else await p.chromium.launch()
        page = await b.new_page(viewport={"width": lado, "height": lado}, device_scale_factor=1)
        for i, ruta in enumerate(rutas):
            svg = Path(ruta).read_text(encoding="utf-8", errors="replace")
            if not svg.strip() or "<svg" not in svg:
                salida[ruta] = 1.0
                continue
            try:
                await page.set_content("<html><head><style>html,body{margin:0;background:transparent}"
                                       f"svg{{width:{lado}px;height:{lado}px;display:block}}</style></head><body>{svg}</body></html>",
                                       wait_until="load", timeout=15000)
                png = await page.screenshot(omit_background=True, clip={"x": 0, "y": 0, "width": lado, "height": lado}, timeout=15000)
                im = Image.open(io.BytesIO(png)).convert("RGBA")
                hist = im.getchannel("A").histogram()
                salida[ruta] = sum(hist[:16]) / (lado * lado)
            except Exception as e:  # noqa: BLE001
                print(f"  no se pudo renderizar {ruta}: {e}", file=sys.stderr)
                salida[ruta] = None
            if (i + 1) % 200 == 0:
                print(f"  renderizados {i + 1}/{len(rutas)}", file=sys.stderr)
        await b.close()
    return salida


def clase_render(t, vacio):
    if vacio:
        return "vacío"
    if t is None:
        return "?"
    if t > 0.15:
        return "sin fondo"
    if t > 0.01:
        return "tarjeta"
    return "hoja completa"


def tamanos():
    cat = yaml.safe_load((RAIZ / "config" / "modelos.yaml").read_text(encoding="utf-8"))
    ms = cat.get("modelos", cat)
    return {k: (v or {}).get("tamano", "?") for k, v in ms.items()}


def main():
    tam = tamanos()
    filas = []
    for idioma, base in CARPETAS.items():
        if not base.exists():
            continue
        for ruta in sorted(base.glob("*/*/dibujo.svg")):
            consigna = ruta.parent.parent.name
            carpeta = ruta.parent.name
            casa = re.sub(r"_\d+$", "", carpeta)
            texto = ruta.read_text(encoding="utf-8", errors="replace")
            cubre_, color, clase = analizar(texto)
            filas.append({"idioma": idioma, "consigna": consigna, "casa": casa, "familia": familia(casa),
                          "tamano": tam.get(casa, "?"), "primer_cubre": cubre_, "color": color, "clase": clase,
                          "transparente": "", "fondo": "", "ruta": str(ruta.relative_to(RAIZ))})
    if "--sin-render" not in sys.argv:
        print(f"renderizando {len(filas)} dibujos…", file=sys.stderr)
        t = asyncio.run(transparencias([RAIZ / r["ruta"] for r in filas]))
        for r in filas:
            v = t.get(RAIZ / r["ruta"])
            r["transparente"] = "" if v is None else f"{v:.3f}"
            r["fondo"] = clase_render(v, r["clase"] == "vacío")
    else:
        for r in filas:
            r["fondo"] = "vacío" if r["clase"] == "vacío" else ("sin fondo" if r["clase"] == "ninguno" else "hoja completa")
    SALIDA.parent.mkdir(exist_ok=True)
    with SALIDA.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(filas)

    con = [r for r in filas if r["fondo"] not in ("vacío", "?")]
    print(f"{len(filas)} dibujos, {len(filas) - len(con)} vacíos o sin renderizar; sobre {len(con)} con algo dibujado:")
    print("  por render:", ", ".join(f"{k} {v}" for k, v in Counter(r["fondo"] for r in con).most_common()))
    print("  por código (primer elemento):", ", ".join(f"{k} {v}" for k, v in Counter(r["clase"] for r in con).most_common()))
    sin = sum(1 for r in con if r["fondo"] == "sin fondo")
    print(f"  sin fondo (más del 15% de hoja transparente): {sin} ({100 * sin / len(con):.0f}%)\n")

    def tabla(titulo, clave, minimo=1):
        grupos = defaultdict(list)
        for r in con:
            grupos[r[clave]].append(r)
        print(titulo)
        orden = sorted(grupos.items(), key=lambda kv: (-sum(1 for r in kv[1] if r["fondo"] == "sin fondo") / len(kv[1]), kv[0]))
        for k, rs in orden:
            if len(rs) < minimo:
                continue
            n = len(rs)
            s = sum(1 for r in rs if r["fondo"] == "sin fondo")
            casi = sum(1 for r in rs if r["fondo"] == "tarjeta")
            b = sum(1 for r in rs if r["clase"] == "blanco")
            c = sum(1 for r in rs if r["clase"] == "color")
            d = sum(1 for r in rs if r["clase"] == "degradé")
            print(f"  {k:<28} {n:>4}  sin fondo {s:>3} ({100 * s / n:>3.0f}%)  tarjeta {casi:>3}   1er elemento: blanco {b:>3}  color {c:>3}  degradé {d:>3}")
        print()

    tabla("Por tamaño:", "tamano")
    tabla("Por familia (ordenado por proporción sin fondo):", "familia")
    tabla("Por consigna:", "consigna")
    tabla("Por idioma:", "idioma")
    tabla("Por casa (10 dibujos o más):", "casa", minimo=10)


if __name__ == "__main__":
    sys.exit(main())
