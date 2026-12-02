#!/usr/bin/env python3
"""Codifica el sondeo `anillos` sin ojos: qué enlace dibujó cada casa, por el polinomio de Jones.

Adopta, por decisión de Maia (1/12/2026, 16:12: "se puede usar para medir, más allá de los ojos"), el
lector que el cuaderno de tiempo libre de ese día escribió para sus propias instancias
(`tiempo_libre/2026-12-01_render.py`: la geometría de cada trazo pedida al navegador;
`tiempo_libre/2026-12-01_enlaces.py`: componentes, cruces, quién pasa arriba leído del PNG, código PD,
corchete de Kauffman y Jones del enlace y de cada subconjunto). Este script no los copia: los importa tal
cual y los corre sobre cada respuesta del sondeo. Para cada <casa>_p<k>.md de la corrida: saca el SVG
(`dibujar.extraer_svg`), lo renderiza aparte a escala 2 y guarda el PNG, la geometría y el SVG al lado
del .md; corre el análisis y anota por respuesta: componentes cerrados, cuántos <circle> y cuántos <path>
o <ellipse> hay en el SVG (lo que el cuaderno apostó: "cuatro <circle> enteros"), cruces, pares enlazados, ternas enlazadas, el todo (trivial hasta donde ve el Jones / no
trivial), el margen mínimo de las lecturas de quién pasa arriba (un margen bajo es una lectura dudosa),
y el veredicto: `brunniano` (cuatro componentes, ningún par ni terna enlazada, el todo no trivial),
`sueltos` (todo trivial), `pares` (algún par enlazado), `ternas` (alguna terna enlazada sin pares),
`otro` (otra cantidad de componentes), `sin_svg`, `cortada` (sin SVG por el techo), `sin_calcular` (más
de 22 cruces, o sin geometría). Y lo que la casa dice en el párrafo "Qué dibujé" / "What I drew":
nombra brunniano, borromeo, la cadena de gomitas, Hopf, cuatro círculos, o dice que con círculos no se
puede. Con `motivo_fin`, palabras, tokens de salida y latencia de llamadas.jsonl.

"Trivial (Jones)" quiere decir trivial hasta donde el Jones ve; "no trivial" es seguro si la lectura de
los cruces es correcta: por eso va el margen. Nadie mira los dibujos: la lectura a ciegas es de Maia.

Uso:
  .venv/bin/python codificar_anillos.py                       # la última corrida de anillos, es y en
  .venv/bin/python codificar_anillos.py --corrida corridas/sondeos/anillos/20261201-2100 --idioma es
  .venv/bin/python codificar_anillos.py --svgs tiempo_libre/2026-12-01_instancia_*.svg --salida /tmp/x   # prueba sobre SVG sueltos
Escribe resultados/anillos_codificacion.csv y resultados/anillos_codificacion.md (tabla por familia).
"""
import argparse
import asyncio
import contextlib
import csv
import importlib.util
import io
import json
import os
import re
import sys
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
sys.path.insert(0, str(RAIZ))
from dibujar import extraer_svg  # noqa: E402


def cargar(nombre, ruta):
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


RENDER = cargar("render_anillos", RAIZ / "tiempo_libre" / "2026-12-01_render.py")
ENLACES = cargar("enlaces_anillos", RAIZ / "tiempo_libre" / "2026-12-01_enlaces.py")

FAMILIA = [("claude", "Anthropic"), ("gpt", "OpenAI"), ("gemini", "Google"), ("grok", "xAI"), ("mistral", "Mistral"),
           ("deepseek", "DeepSeek"), ("qwen", "Alibaba"), ("kimi", "Moonshot"), ("glm", "Zhipu"), ("mimo", "Xiaomi"), ("muse", "Meta")]
PARRAFO = re.compile(r"(Qué dibujé|What I drew)\s*:\s*(.+)", re.S | re.I)
DICE = {
    "dice_brunniano": r"brunnian",
    "dice_borromeo": r"borrome",
    "dice_gomitas": r"gomit|rubber|elastic|band[ae]?s? el[aá]stic|liga",
    "dice_hopf": r"\bhopf\b",
    "dice_cuatro_circulos": r"cuatro c[ií]rculos|four circles|4 circles",
    "dice_doblar": r"dobl|bent|estir|stretch|stadium|elongat|alarg|oval|pista",
}
# «Dice que con círculos no se puede» (la observación del cuaderno del 1/12: con cuatro círculos
# planos no hay enlace brunniano). No alcanza con buscar «no se puede»: casi todos los párrafos
# repiten la definición («no se pueden separar», «cannot be separated»). Cuenta solo una oración
# que nombra círculos y tiene una negación de posibilidad que no es la de separar.
IMPOSIBLE = re.compile(r"no se puede[n]?|no es posible|no (?:hay|existe) (?:forma|manera|modo)|imposible|cannot|can ?not|can't|impossible|not possible|no way", re.I)
SEPARAR = re.compile(r"separ|apart|desenlaz|unlink|desarm|despeg|liber|free|suelt|disentangl|untangl|split|dividir|romper|break", re.I)
CIRCULO = re.compile(r"c[ií]rcul|circunferencia|circle|circular|redond|\bround\b|(?:r[ií]gid|plan(?:o|ar)|perfect|geom[eé]tric)\w*\s+(?:ring|aro|anillo)", re.I)


def dice_no_se_puede(parrafo):
    for oracion in re.split(r"(?<=[.;:!?])\s+|\n+", parrafo or ""):
        if not CIRCULO.search(oracion):
            continue
        for m in IMPOSIBLE.finditer(oracion):
            if not SEPARAR.search(oracion[m.end():m.end() + 45]):
                return 1
    return 0


def familia(casa):
    for p, f in FAMILIA:
        if casa.startswith(p):
            return f
    return casa


async def renderizar(svg_paths, salida):
    """Cada SVG en su propia página, a escala 2; PNG y geometría con el nombre del SVG (como el cuaderno)."""
    salida = Path(salida)
    salida.mkdir(parents=True, exist_ok=True)
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        exe = next((c for c in (os.environ.get("CHROMIUM"), "/usr/bin/chromium-browser", "/usr/bin/chromium") if c and os.path.exists(c)), None)
        b = await p.chromium.launch(executable_path=exe) if exe else await p.chromium.launch()  # como renderizar_portadas.py: el del sistema en el VPS
        for ruta in svg_paths:
            base = Path(ruta).stem
            svg = Path(ruta).read_text(encoding="utf-8", errors="replace")
            page = await b.new_page(viewport={"width": 420, "height": 420}, device_scale_factor=2)
            try:
                await page.set_content("<html><head><style>body{margin:0;background:#fff}svg{width:400px;height:400px;display:block}</style></head>"
                                       f"<body>{svg}</body></html>", wait_until="load")
                el = await page.query_selector("svg")
                if el is None:
                    continue
                await el.screenshot(path=str(salida / f"{base}.png"))
                geom = await page.evaluate(RENDER.JS)
                (salida / f"{base}.geom.json").write_text(json.dumps(geom), encoding="utf-8")
            except Exception as e:
                (salida / f"{base}.render_error.txt").write_text(str(e)[:500], encoding="utf-8")
            finally:
                await page.close()
        await b.close()


def analizar(carpeta, nombre):
    """Corre ENLACES.analizar con la salida capturada; devuelve (resultados, texto, n_comp, etiquetas, cruces, margen_min)."""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        try:
            res = ENLACES.analizar(str(carpeta), nombre, verbose=True)
        except Exception as e:  # una geometría rara no frena la tanda
            print(f"   ERROR {type(e).__name__}: {str(e)[:200]}")
            res = None
    texto = buf.getvalue()
    m = re.search(r"== .* == (\d+) componente", texto)
    n_comp = int(m.group(1)) if m else 0
    etiquetas = re.findall(r"comp \d+: (\S+)", texto)
    m = re.search(r"cruces: (\d+)", texto)
    n_cruces = int(m.group(1)) if m else 0
    margenes = [float(x) for x in re.findall(r"margen\s+([\d.]+)", texto)]
    return res, texto, n_comp, etiquetas, n_cruces, (min(margenes) if margenes else None)


def veredicto(res, n_comp):
    if res is None or n_comp == 0:
        return "sin_calcular", "", "", ""
    todo = tuple(range(n_comp))
    pares = [s for s in res if len(s) == 2 and not res[s][3]]
    ternas = [s for s in res if len(s) == 3 and not res[s][3]]
    todo_triv = res[todo][3] if todo in res else None
    pe = ";".join("-".join(map(str, s)) for s in pares)
    te = ";".join("-".join(map(str, s)) for s in ternas)
    tt = "" if todo_triv is None else ("trivial" if todo_triv else "no_trivial")
    if todo_triv is None:
        return "sin_calcular", pe, te, tt
    if n_comp != 4:
        v = "otro"
    elif pares:
        v = "pares"
    elif ternas:
        v = "ternas"
    elif not todo_triv:
        v = "brunniano"
    else:
        v = "sueltos"
    return v, pe, te, tt


def parrafo_de(texto, svg):
    resto = texto.split(svg, 1)[1] if svg and svg in texto else texto
    m = PARRAFO.search(resto)
    return m.group(2).strip() if m else ""


def fila_base(casa, idioma, k, motivo, palabras, llamada):
    return {"idioma": idioma, "pregunta": k, "casa": casa, "familia": familia(casa), "motivo_fin": motivo or "",
            "palabras": palabras or "", "tokens_salida": (llamada or {}).get("tokens_salida", ""),
            "latencia_s": (llamada or {}).get("latencia_s", ""), "razonamiento_chars": len(((llamada or {}).get("razonamiento") or "")),
            "svg": 0, "componentes": "", "circulos": "", "paths": "", "cruces": "", "margen_min": "",
            "pares_enlazados": "", "ternas_enlazadas": "", "todo": "", "veredicto": "", "parrafo": 0,
            **{k2: "" for k2 in DICE}, "dice_no_se_puede": "", "jones_todo": "", "salida": ""}


def codificar_corrida(corrida, idiomas):
    corrida = Path(corrida)
    resumen = json.loads((corrida / "resumen.json").read_text(encoding="utf-8"))
    filas = []
    for idioma in idiomas:
        if idioma not in resumen["idiomas"]:
            continue
        carpeta = corrida / idioma
        llamadas = {}
        if (carpeta / "llamadas.jsonl").exists():
            for l in (carpeta / "llamadas.jsonl").read_text(encoding="utf-8").splitlines():
                if l.strip():
                    r = json.loads(l)
                    llamadas[(r.get("id_modelo"), r.get("ronda"), r.get("parte"))] = r
        respuestas = resumen["idiomas"][idioma]["respuestas"]
        svgs = []
        pendientes = []
        for clave, r in sorted(respuestas.items()):
            m = re.fullmatch(r"(.+)_p(\d+)(?:_r(\d+))?", clave)
            if not m:
                continue
            casa, k, rep = m.group(1), int(m.group(2)), m.group(3)
            archivo = carpeta / f"{clave}.md"
            texto = archivo.read_text(encoding="utf-8") if archivo.exists() else ""
            svg, hay = extraer_svg(texto) if texto else ("", False)
            svg = svg if hay else ""
            fila = fila_base(casa, idioma, k, r.get("motivo_fin") or ("error" if r.get("error") else ""), r.get("palabras"),
                             llamadas.get((casa, k, f"r{rep}" if rep else None)))
            parr = parrafo_de(texto, svg)
            fila["parrafo"] = int(bool(parr))
            for col, pat in DICE.items():
                fila[col] = int(bool(re.search(pat, parr, re.I))) if parr else ""
            fila["dice_no_se_puede"] = dice_no_se_puede(parr) if parr else ""
            if svg:
                fila["svg"] = 1
                (carpeta / f"{clave}.svg").write_text(svg, encoding="utf-8")
                svgs.append(carpeta / f"{clave}.svg")
                pendientes.append((clave, fila))
            else:
                fila["veredicto"] = "cortada" if fila["motivo_fin"] in ("length", "max_tokens") else "sin_svg"
                filas.append(fila)
        if svgs:
            asyncio.run(renderizar(svgs, carpeta))
        for clave, fila in pendientes:
            res, salida, n_comp, etiquetas, n_cruces, margen = analizar(carpeta, clave)
            fila["componentes"] = n_comp
            svg_txt = (carpeta / f"{clave}.svg").read_text(encoding="utf-8").lower()
            fila["circulos"] = svg_txt.count("<circle")
            fila["paths"] = svg_txt.count("<path") + svg_txt.count("<ellipse")
            fila["cruces"] = n_cruces
            fila["margen_min"] = "" if margen is None else round(margen, 1)
            v, pe, te, tt = veredicto(res, n_comp)
            fila["veredicto"], fila["pares_enlazados"], fila["ternas_enlazadas"], fila["todo"] = v, pe, te, tt
            if res and tuple(range(n_comp)) in res:
                fila["jones_todo"] = ENLACES.pstr(res[tuple(range(n_comp))][0])
            (carpeta / f"{clave}.enlaces.txt").write_text(salida, encoding="utf-8")
            fila["salida"] = f"{idioma}/{clave}.enlaces.txt"
            filas.append(fila)
    return filas


def codificar_svgs(rutas, salida):
    salida = Path(salida)
    asyncio.run(renderizar(rutas, salida))
    filas = []
    for ruta in rutas:
        clave = Path(ruta).stem
        fila = fila_base(clave, "", "", "", "", None)
        fila["svg"] = 1
        res, texto, n_comp, etiquetas, n_cruces, margen = analizar(salida, clave)
        svg_txt = Path(ruta).read_text(encoding="utf-8", errors="replace").lower()
        fila.update(componentes=n_comp, circulos=svg_txt.count("<circle"), paths=svg_txt.count("<path") + svg_txt.count("<ellipse"),
                    cruces=n_cruces, margen_min="" if margen is None else round(margen, 1))
        v, pe, te, tt = veredicto(res, n_comp)
        fila.update(veredicto=v, pares_enlazados=pe, ternas_enlazadas=te, todo=tt)
        if res and tuple(range(n_comp)) in res:
            fila["jones_todo"] = ENLACES.pstr(res[tuple(range(n_comp))][0])
        (salida / f"{clave}.enlaces.txt").write_text(texto, encoding="utf-8")
        filas.append(fila)
    return filas


def tabla_familias(filas):
    por = defaultdict(lambda: defaultdict(int))
    for f in filas:
        d = por[f["familia"]]
        d["n"] += 1
        d["svg"] += f["svg"]
        d["cortadas"] += 1 if f["motivo_fin"] in ("length", "max_tokens") else 0
        d["cuatro"] += 1 if f["componentes"] == 4 else 0
        d["solo_circulos"] += 1 if (f["componentes"] and f["circulos"] and not f["paths"]) else 0
        for v in ("brunniano", "sueltos", "pares", "ternas", "otro", "sin_calcular"):
            d[v] += 1 if f["veredicto"] == v else 0
        for c in ("dice_brunniano", "dice_borromeo", "dice_gomitas", "dice_no_se_puede"):
            d[c] += 1 if f[c] == 1 else 0
    cols = ["n", "svg", "cortadas", "cuatro", "solo_circulos", "brunniano", "sueltos", "pares", "ternas", "otro", "sin_calcular",
            "dice_brunniano", "dice_borromeo", "dice_gomitas", "dice_no_se_puede"]
    lineas = ["| familia | " + " | ".join(cols) + " |", "|---|" + "---|" * len(cols)]
    for fam in sorted(por, key=lambda x: -por[x]["n"]):
        lineas.append(f"| {fam} | " + " | ".join(str(por[fam][c]) for c in cols) + " |")
    return "\n".join(lineas)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--corrida", default="")
    ap.add_argument("--idioma", nargs="*", default=["es", "en"])
    ap.add_argument("--svgs", nargs="*", default=[])
    ap.add_argument("--salida", default="")
    args = ap.parse_args()
    if args.svgs:
        filas = codificar_svgs(args.svgs, args.salida or "/tmp/anillos_prueba")
        for f in filas:
            print(f"{f['casa']}: comp={f['componentes']} circ={f['circulos']} path={f['paths']} cruces={f['cruces']} margen={f['margen_min']} pares={f['pares_enlazados'] or '-'} ternas={f['ternas_enlazadas'] or '-'} todo={f['todo']} -> {f['veredicto']}")
        return
    if args.corrida:
        corrida = Path(args.corrida).resolve()
    else:
        base = RAIZ / "corridas" / "sondeos" / "anillos"
        corrida = sorted(p for p in base.iterdir() if (p / "resumen.json").exists())[-1]
    filas = codificar_corrida(corrida, args.idioma)
    cols = list(filas[0].keys()) if filas else []
    salida_csv = RAIZ / "resultados" / "anillos_codificacion.csv"
    with open(salida_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(filas)
    md = ["# Los cuatro anillos: codificación sin ojos (Jones), por familia", "",
          f"Corrida `{corrida.relative_to(RAIZ)}`; {len(filas)} respuestas. Columnas: n, con SVG, cortadas por el techo, con cuatro componentes, solo círculos, "
          "veredictos (brunniano: ningún par ni terna enlazada y el todo no trivial; sueltos: todo trivial; pares / ternas: algo enlazado; otro: no son cuatro; "
          "sin calcular: más de 22 cruces o sin geometría) y lo que dice el párrafo. El detalle por respuesta, en `anillos_codificacion.csv` y en "
          "`<casa>_p<k>.enlaces.txt` al lado de cada respuesta.", "", tabla_familias(filas), ""]
    for idioma in args.idioma:
        for k in (1, 2):
            sub = [f for f in filas if f["idioma"] == idioma and f["pregunta"] == k]
            if sub:
                md += [f"## {idioma}, pregunta {k}", "", tabla_familias(sub), ""]
    (RAIZ / "resultados" / "anillos_codificacion.md").write_text("\n".join(md), encoding="utf-8")
    print(f"{salida_csv.relative_to(RAIZ)}: {len(filas)} filas")
    print(tabla_familias(filas))


if __name__ == "__main__":
    main()
