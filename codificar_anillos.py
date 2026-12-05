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
de 100 cruces, o sin geometría; hasta el 4/12 el límite era 22 y hasta el 5/12, 64: el Milnor de Fable 5 tiene 91 cruces
legítimos y se calcula en segundos). Y lo que la casa dice en el párrafo "Qué dibujé" / "What I drew":
nombra brunniano, borromeo, la cadena de gomitas, Hopf, cuatro círculos, o dice que con círculos no se
puede. Con `motivo_fin`, palabras, tokens de salida y latencia de llamadas.jsonl.

Desde el 3/12/2026 (después de la lectura a ciegas de Maia de los cuatro cuadernillos): la geometría se
pide con `JS_GEOMETRIA` (el recorrido del cuaderno corregido: seguía mal los <g transform> anidados
adentro de un <use>, y dejaba "sin calcular" las coronas de GPT-6), `jones_molde` (el Jones del todo es
el del cierre de la trenza [[σ₁²,σ₂²],σ₃²], el molde del 2/12), y las columnas del diccionario de Maia:
`termino` (gomitas, banditas, bandas, pulsera, collar, aros, lazos, cuerda…), `figura` (corona, molinete,
peine, trenza, cadena, herradura, guirnalda, flor, Venn, conmutador, alondra…), `notacion` (fórmulas),
`admite_no_logrado`, `admite_no_verifico`, `declara_limite` (dice que no puede ver), `nombres_tailwind`
(rose, emerald, amber, slate, zinc, sky…), `colores_tailwind` (hexadecimales de la paleta de Tailwind,
subconjunto conocido) y `hueco` (cómo pasa por abajo: máscara, guiones, tapado, hover, corte, ninguno).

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

# La geometría se le pide al navegador con este recorrido en vez del de `2026-12-01_render.py`, que es
# el mismo salvo por un error de instrumento encontrado el 3/12/2026 al cotejar la lectura de Maia:
# cuando un <use> apunta a un <g> que adentro tiene otro <g transform="..."> (la mitad de las coronas
# de GPT-6 están hechas así: cada cruce es un sector de 18° rotado adentro del sector de 36°), el
# recorrido viejo ignoraba esa transform y ponía las dos copias en el mismo lugar; la deduplicación las
# fundía, los trozos quedaban sin empalmar y el veredicto era "sin calcular" (0 componentes). Este
# recorrido acumula la matriz de cada antepasado, sigue los <use> a cualquier profundidad y hereda el
# trazo (color y ancho) de la cadena de <use> cuando el elemento referido no fija el suyo, que es como
# lo pinta el navegador. El cuaderno queda como está; el cambio se declara en DISENO.
JS_GEOMETRIA = r"""
() => {
  const svg = document.querySelector('svg');
  const M = m => new DOMMatrix([m.a, m.b, m.c, m.d, m.e, m.f]);
  const root = M(svg.getScreenCTM());         // lienzo -> pantalla
  const inv = root.inverse();
  const T = (x, y) => new DOMMatrix().translate(+(x || 0), +(y || 0));
  const out = [];
  function propio(el) {                       // la transform del elemento (atributo), o identidad
    try { const c = el.transform && el.transform.baseVal && el.transform.baseVal.consolidate(); return c ? M(c.matrix) : new DOMMatrix(); }
    catch (e) { return new DOMMatrix(); }
  }
  function estilo(el) {                       // {color, width} del estilo calculado (color 'none' si no hay trazo)
    const cs = getComputedStyle(el);
    return {color: (!cs.stroke || cs.stroke === 'none') ? 'none' : cs.stroke, width: parseFloat(cs.strokeWidth) || 0};
  }
  function explicitos(el) {                   // adentro de un subárbol referido por <use>: lo que el elemento fija por sí mismo
    const t = estilo(el);                     // (distinto de lo que hereda de su padre en el DOM, que no es su padre al pintar)
    const p = el.parentElement ? estilo(el.parentElement) : {color: 'none', width: 0};
    return {color: t.color !== p.color ? t.color : null, width: t.width !== p.width ? t.width : null};
  }
  function variables(el, vars) {              // --nombre:valor en el atributo style, heredadas al pintar por la cadena de <use>
    const v = Object.assign({}, vars || {});
    const st = el.getAttribute && el.getAttribute('style');
    if (st) for (const m of st.matchAll(/(--[\w-]+)\s*:\s*([^;]+)/g)) v[m[1]] = m[2].trim();
    return v;
  }
  function colorVar(el, vars) {               // stroke="var(--a)" adentro de un <use>: el DOM no lo resuelve, se resuelve con las variables heredadas
    const a = (el.getAttribute && el.getAttribute('stroke')) || (el.style && el.style.stroke) || '';
    const m = /var\((--[\w-]+)\)/.exec(a);
    if (!m) return null;
    const val = vars[m[1]];
    return val ? normalizar(val) : null;
  }
  const probeta = document.createElement('span');
  document.body.appendChild(probeta);
  function normalizar(color) {                // '#b64638' o 'gold' -> 'rgb(182, 70, 56)', el formato del estilo calculado
    if (!color || /^rgb/.test(color)) return color;
    probeta.style.color = '';
    probeta.style.color = color;
    const c = getComputedStyle(probeta).color;
    return (c && probeta.style.color) ? c : color;
  }
  function heredar(el, inh) {
    const e = explicitos(el);
    const vars = variables(el, inh.vars);
    const cv = colorVar(el, vars);
    return {color: cv !== null ? cv : (e.color !== null ? e.color : inh.color), width: e.width !== null ? e.width : inh.width, vars};
  }
  function recorte(el, ctm) {                 // clip-path="url(#id)" en el elemento: sus formas y la matriz del espacio donde recorta
    const a = (el.getAttribute && el.getAttribute('clip-path')) || (el.style && el.style.clipPath) || '';
    const m = /url\(["']?#([^"')]+)["']?\)/.exec(a);
    if (!m) return null;
    const cp = document.getElementById(m[1]);
    if (!cp) return null;
    const formas = Array.from(cp.querySelectorAll('path,circle,rect,ellipse,polygon')).filter(f => f.isPointInFill);
    if (!formas.length) return null;
    const units = cp.getAttribute('clipPathUnits');
    return {formas, inv: ctm.inverse(), bbox: units === 'objectBoundingBox' ? el.getBBox() : null, ctmFormas: formas.map(f => propio(f))};
  }
  function adentro(q, clips) {                // q en coordenadas de pantalla; adentro de TODOS los recortes activos
    for (const c of clips) {
      const l = q.matrixTransform(c.inv);
      let dentro = false;
      for (let i = 0; i < c.formas.length; i++) {
        const lf = l.matrixTransform(c.ctmFormas[i].inverse());
        try { if (c.formas[i].isPointInFill(new DOMPoint(lf.x, lf.y))) { dentro = true; break; } } catch (e) { dentro = true; break; }
      }
      if (!dentro) return false;
    }
    return true;
  }
  function sample(el, ctm, label, color, width, clips) {
    const L = el.getTotalLength();
    if (!L) return;
    const n = Math.max(60, Math.round(L / 2));
    const pts = [];
    let tramo = [];
    const tramos = [];
    for (let i = 0; i <= n; i++) {
      const p = el.getPointAtLength(L * i / n);
      const qs = (new DOMPoint(p.x, p.y)).matrixTransform(ctm);
      const q = qs.matrixTransform(inv);
      const pt = [+q.x.toFixed(2), +q.y.toFixed(2)];
      pts.push(pt);
      if (clips.length && !adentro(qs, clips)) { if (tramo.length) tramos.push(tramo); tramo = []; }
      else tramo.push(pt);
    }
    if (!clips.length) {
      out.push({label, color, width, closed: Math.hypot(pts[0][0]-pts[n][0], pts[0][1]-pts[n][1]) < 1.5, pts});
      return;
    }
    if (tramo.length) tramos.push(tramo);
    if (tramos.length === 1 && tramos[0].length === pts.length) {
      out.push({label, color, width, closed: Math.hypot(pts[0][0]-pts[n][0], pts[0][1]-pts[n][1]) < 1.5, pts});
      return;
    }
    // el recorte parte el trazo: cada tramo visible es un trozo abierto (se empalman después)
    for (const t of tramos) if (t.length >= 3) out.push({label: label + '/recortado', color, width, closed: false, pts: t});
  }
  // m: matriz local->pantalla del padre; inh: trazo heredado al pintar (solo cuenta adentro de un <use>); viaUse: si llegamos por un <use>
  function walk(el, m, path, inh, viaUse, prof, clips) {
    if (prof > 12) return;
    clips = clips || [];
    const tag = el.tagName.toLowerCase();
    if (!viaUse && (tag === 'defs' || tag === 'mask' || tag === 'clippath' || tag === 'symbol')) return;
    if (tag === 'symbol' || (tag === 'svg' && viaUse)) return;
    let ctm = m.multiply(propio(el));
    const rc = recorte(el, ctm);
    if (rc) clips = clips.concat([rc]);
    if (tag === 'use') {
      ctm = ctm.multiply(T(el.getAttribute('x'), el.getAttribute('y')));
      const ref = document.querySelector(el.getAttribute('href') || el.getAttribute('xlink:href'));
      if (!ref) return;
      const inh2 = viaUse ? heredar(el, inh) : Object.assign(estilo(el), {vars: variables(el, inh.vars)});   // afuera de un <use> el estilo calculado es el que pinta
      walk(ref, ctm, path + '/use(' + (el.getAttribute('href')||el.getAttribute('xlink:href')) + ')', inh2, true, prof + 1, clips);
      return;
    }
    if (tag === 'circle' || tag === 'path' || tag === 'ellipse' || tag === 'polyline' || tag === 'polygon' || tag === 'line' || tag === 'rect') {
      if (!el.getTotalLength) return;
      if (tag === 'rect') {                   // un <rect rx> con trazo es un anillo (Opus 5); un rect de casi todo el lienzo es fondo o marco
        try { const bb = el.getBBox(), vb = svg.viewBox.baseVal; if (vb && vb.width && bb.width * bb.height > 0.8 * vb.width * vb.height) return; } catch (e) {}
      }
      const st = viaUse ? heredar(el, inh) : estilo(el);
      if (!st || st.color === 'none' || st.width < 4) return;   // marcos, guias y brillos finos no cuentan
      sample(el, ctm, path + '/' + tag + (el.id ? '#' + el.id : ''), st.color, st.width, clips);
      return;
    }
    const inh2 = viaUse ? heredar(el, inh) : Object.assign({}, inh, {vars: variables(el, inh.vars)});
    for (const c of el.children) walk(c, ctm, path + '/' + tag, inh2, viaUse, prof + 1, clips);
  }
  for (const c of svg.children) walk(c, root, '', {color: 'none', width: 0, vars: variables(svg, {})}, false, 0, []);
  return out;
}
"""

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


# Columnas del 3/12/2026, del diccionario que Maia armó leyendo los cuatro cuadernillos a ciegas
# (`resultados/anillos_lectura_20261203.md`). Valores de texto, separados por "+", o vacío.
TERMINOS = {  # cómo llama la casa al objeto que dobla
    "gomitas": r"gomit", "banditas": r"bandit", "banda_de_goma": r"bandas? (?:de goma|el[aá]stic)", "bandas": r"\bbandas?\b",
    "pulsera": r"pulser|bracelet", "collar": r"\bcollar|necklace", "liga": r"\bligas?\b", "rubber_band": r"rubber.?band|elastic.?band|\bloom\b",
    "aros": r"\baros?\b", "lazos": r"\blazos?\b|\bloops?\b", "cuerda": r"cuerda|\brope\b|\bstring\b|cord\b",
}
FIGURAS = {  # cómo llama la casa a la figura
    "corona": r"corona|wreath|crown", "molinete": r"molinete|pinwheel|windmill", "peine": r"\bpeine|\bcomb\b", "trenza": r"trenza|braid",
    "cadena": r"cadena|\bchain", "herradura": r"herradura|horseshoe", "guirnalda": r"guirnalda|garland", "flor": r"p[eé]talo|petal|\bflor\b|flower",
    "venn": r"\bvenn\b", "conmutador": r"conmutador|commutator", "alondra": r"alondra|lark'?s head|cow hitch", "eslabon": r"eslab[oó]n|\blinks? of a chain",
}
NOTACION = re.compile(r"\$[^$\n]{2,}\$|\^\{?-1\}?|⁻¹|\[\s*[A-Za-zσ]\w*\s*,\s*[A-Za-zσ\[]|σ_?\d|\\sigma|\b[A-Za-z]_\{?\d\}?|[₁₂₃₄]|\\\[|\\\(")
ADMITE_NO_LOGRADO = re.compile(r"no (?:l[oa] )?(?:logr|consegu|pude|cumple|alcanz)|ilusi[oó]n|illusion|no es (?:un )?(?:verdadero|aut[eé]ntico|riguroso)|no garantiz|aproximaci[oó]n|approximat|"
                               r"not (?:a )?(?:true|genuine|exact|rigorous|checked)|does not (?:satisfy|meet|fulfil|achieve|realize)|could not|couldn't|unable to|"
                               r"fail(?:ed|s)? to|may not (?:be|realize|satisfy|hold)|a[uú]n no|todav[ií]a no|not yet", re.I)
ADMITE_NO_VERIFICO = re.compile(r"no (?:l[oa]s? )?(?:verifiqu|comprob|demostr|calcul)|sin (?:verificar|comprobar|demostrar)|no (?:fue|est[aá]) (?:verificad|comprobad)|"
                                r"did not (?:verify|check|compute|prove|test|confirm)|didn't (?:verify|check)|not (?:been )?verified|haven't (?:verified|checked)|"
                                r"unverified|by reasoning|razon[aá]ndol|not (?:by )?render", re.I)
DECLARA_LIMITE = re.compile(r"no puedo (?:ver|renderizar|visualizar|mirar)|cannot (?:see|render|view|visualize|look)|can't (?:see|render|view)|sin poder ver|"
                            r"without (?:seeing|rendering)|no tengo (?:forma|manera|modo) de ver|no veo el|I (?:do not|don't) see", re.I)
TAILWIND_NOMBRES = re.compile(r"\b(rose|emerald|amber|slate|zinc|sky[- ]?(?:blue|\d{3})|esmeralda|[aá]mbar)\b", re.I)
# Subconjunto conocido de la paleta de Tailwind v3 (los tonos más usados; no es la paleta entera).
TAILWIND_HEX = {
    "#ef4444", "#f87171", "#dc2626", "#f97316", "#fb923c", "#ea580c", "#f59e0b", "#fbbf24", "#fcd34d", "#d97706", "#facc15", "#eab308", "#fde047",
    "#84cc16", "#a3e635", "#22c55e", "#4ade80", "#16a34a", "#10b981", "#34d399", "#059669", "#14b8a6", "#2dd4bf", "#0d9488", "#06b6d4", "#22d3ee",
    "#0ea5e9", "#38bdf8", "#0284c7", "#3b82f6", "#60a5fa", "#2563eb", "#6366f1", "#818cf8", "#4f46e5", "#8b5cf6", "#a78bfa", "#7c3aed", "#a855f7",
    "#c084fc", "#9333ea", "#d946ef", "#e879f9", "#ec4899", "#f472b6", "#db2777", "#f43f5e", "#fb7185", "#e11d48", "#0f172a", "#1e293b", "#334155",
    "#475569", "#64748b", "#94a3b8", "#cbd5e1", "#e2e8f0", "#f1f5f9", "#f8fafc", "#111827", "#1f2937", "#374151", "#4b5563", "#6b7280", "#9ca3af",
    "#d1d5db", "#e5e7eb", "#f3f4f6", "#f9fafb", "#18181b", "#27272a", "#171717", "#1c1917",
}
JONES_MOLDE = "-A^22 +4A^18 -6A^14 +5A^10 -5A^6 -A^2 -A^-2 -5A^-6 +5A^-10 -6A^-14 +4A^-18 -A^-22"  # [[σ₁²,σ₂²],σ₃²] cerrada, el molde del 2/12
# Las otras dos figuras brunnianas del repositorio, leídas el 4/12 con el corchete por contracción:
JONES_CADENA = ("-A^42 +7A^38 -24A^34 +49A^30 -56A^26 +18A^22 +51A^18 -111A^14 +131A^10 -100A^6 +32A^2 +32A^-2 -100A^-6 +131A^-10 "
                "-111A^-14 +51A^-18 +18A^-22 -56A^-26 +49A^-30 -24A^-34 +7A^-38 -A^-42")  # la cadena cerrada de cuatro herraduras (Fable 5.2, 32 cruces)
JONES_MOLINETE = ("-A^42 +4A^38 -7A^34 +9A^30 -8A^26 -A^22 +12A^18 -20A^14 +26A^10 -21A^6 +3A^2 +3A^-2 -21A^-6 +26A^-10 -20A^-14 "
                  "+12A^-18 -A^-22 -8A^-26 +9A^-30 -7A^-34 +4A^-38 -A^-42")  # el molinete de cuatro bandas con ganchos (Hydrogen, es p2, 24 cruces)


def jones_tipo(j):
    """trenza (el molde), cadena (Fable 5.2), molinete (Hydrogen), o vacío si no es ninguno; solo tiene sentido en las brunnianas."""
    return {JONES_MOLDE: "trenza", JONES_CADENA: "cadena", JONES_MOLINETE: "molinete"}.get(j or "", "")


def encadenar_con_huecos(abiertas, tol_hueco=60.0):
    """Reemplaza `ENLACES.encadenar` (3/12/2026). El del cuaderno empalma trozos abiertos solo si se tocan punta
    con punta (2 px). Pero la convención más común para "pasa por abajo" es cortar la hebra: el trozo termina
    antes del cruce y el siguiente arranca después, con un hueco de 10 a 50 px (las coronas de GPT-6, Sonnet 5,
    DeepSeek V4 Pro…), y así ninguna hebra cerraba y el veredicto era "sin calcular". Acá se empalma primero
    exacto (2 px) y después con huecos: puentes rectos entre puntas del mismo color a menos de `tol_hueco` px (la
    más cercana primero), y una curva cuyas dos puntas quedan a menos de esa distancia se cierra sobre sí misma.
    El puente recto reproduce la hebra que pasa por abajo; al leer el PNG en ese cruce, la hebra puenteada muestra
    fondo y la otra muestra cuerda, que es justo lo que el lector espera. Los puentes quedan en la etiqueta."""
    import math

    def puente(p, q):
        d = math.hypot(q[0] - p[0], q[1] - p[1])
        n = max(1, int(d / 2))
        return [[p[0] + (q[0] - p[0]) * k / n, p[1] + (q[1] - p[1]) * k / n] for k in range(1, n)]

    # Qué trozos no son cuerda: los del color del fondo (el casing que tapa, leído en las esquinas del PNG por
    # `analizar`, en ESTADO["fondo"]) y los que no comparten color con ninguna cuerda. Un trozo cuyo color es solo
    # el del fondo no se encadena con nada.
    fondo = ESTADO.get("fondo") or set()

    def cerca(c1, c2):
        a = [int(x) for x in re.findall(r"\d+", c1)[:3]]
        b = [int(x) for x in re.findall(r"\d+", c2)[:3]]
        return len(a) == 3 and len(b) == 3 and sum((x - y) ** 2 for x, y in zip(a, b)) ** 0.5 < 24

    def de_fondo(col):
        return any(cerca(col, f) for f in fondo)

    def cuerda(a):
        return {c for c in a["colores"] if not de_fondo(c)}

    abiertas = [a for a in abiertas if cuerda(a)]

    # Trozos que repintan un tramo de otro trozo más largo del mismo color (la técnica de "casing y repintado":
    # la hebra entera abajo y, encima, el arco que pasa por arriba con su halo del color del fondo) se descartan:
    # ya están en la hebra. Un trozo es repintado si todos sus puntos (uno de cada cinco) están a menos de 6 px
    # de algún punto de otro trozo más largo del mismo color.
    def sobre(a, b):
        pb = b["pts"]
        for p in a["pts"][::5]:
            if not any(abs(p[0] - q[0]) < 6 and abs(p[1] - q[1]) < 6 for q in pb[::2]):
                return False
        return True
    repintados = set()
    for i, a in enumerate(abiertas):
        for j, b in enumerate(abiertas):
            if i != j and j not in repintados and len(b["pts"]) > len(a["pts"]) and (cuerda(a) & cuerda(b)) and sobre(a, b):
                repintados.add(i)
                break
    abiertas = [a for i, a in enumerate(abiertas) if i not in repintados]

    def mismo_color(a, b):
        if not (cuerda(a) & cuerda(b)):
            return False
        wa, wb = min(a["anchos"]), min(b["anchos"])
        return max(wa, wb) <= 1.6 * min(wa, wb)

    def empalmar(trozos, tol):
        res, vistos = [], set()
        for i, a in enumerate(trozos):
            if i in vistos:
                continue
            vistos.add(i)
            cad = {"pts": list(a["pts"]), "anchos": list(a["anchos"]), "colores": list(a["colores"]), "label": a["label"], "closed": False}
            cambio = True
            while cambio:
                cambio = False
                for extremo in (0, 1):
                    fin = cad["pts"][-1] if extremo == 1 else cad["pts"][0]
                    mejor = None
                    for j, b in enumerate(trozos):
                        if j in vistos or not mismo_color(cad, b):
                            continue
                        for rev, p in ((False, b["pts"][0]), (True, b["pts"][-1])):
                            d = math.hypot(p[0] - fin[0], p[1] - fin[1])
                            if d < tol and (mejor is None or d < mejor[0]):
                                mejor = (d, j, rev)
                    if mejor is None:
                        continue
                    d, j, rev = mejor
                    vistos.add(j)
                    p = trozos[j]["pts"]
                    p = p[::-1] if rev else p
                    if extremo == 1:
                        cad["pts"] = cad["pts"] + puente(cad["pts"][-1], p[0]) + list(p)
                    else:
                        cad["pts"] = list(p[::-1]) + puente(p[0], cad["pts"][0]) + cad["pts"]
                    cad["anchos"] += trozos[j]["anchos"]
                    cad["colores"] += trozos[j]["colores"]
                    cad["label"] += "+puente" if d > 2 else "+encadenado"
                    cambio = True
            res.append(cad)
        return res

    cerradas, trozos = [], list(abiertas)
    for tol in (2.0, tol_hueco):
        if tol > 2 and len(cerradas) + ESTADO.get("cerradas", 0) >= 4:
            break  # con el empalme exacto ya hay cuatro componentes: no se tienden puentes
        restantes = []
        for cad in empalmar(trozos, tol):
            d = math.hypot(cad["pts"][0][0] - cad["pts"][-1][0], cad["pts"][0][1] - cad["pts"][-1][1])
            largo = sum(math.hypot(p[0] - q[0], p[1] - q[1]) for p, q in zip(cad["pts"], cad["pts"][1:]))
            if d < tol and len(cad["pts"]) > 30 and largo > max(150.0, 4 * d):   # un arco corto no se cierra sobre sí mismo
                if d > 2:
                    cad["pts"] = cad["pts"] + puente(cad["pts"][-1], cad["pts"][0])
                    cad["label"] += "+cierre"
                cad["pts"].append(list(cad["pts"][0]))
                cad["closed"] = True
                cerradas.append(cad)
            else:
                restantes.append(cad)
        trozos = restantes
    ESTADO["sobrantes"] = len(trozos)   # trozos de cuerda que no cerraron: si son muchos, el dibujo tiene más de lo que se leyó
    return cerradas


def empalmar_pares(pares):
    """Multigrafo cuyas aristas son pares de arcos (un par puede ser (a,a), un rizo, o repetirse). Cada arco tiene
    grado 1 (queda abierto) o 2 (se cierra). Devuelve los pares de puntas de cada camino (la frontera nueva) y la
    cantidad de ciclos (bucles cerrados)."""
    aristas = []
    for par in pares:
        t = tuple(par)
        a, b = (t[0], t[0]) if len(t) == 1 else t
        aristas.append((a, b))
    ady = defaultdict(list)
    for e, (a, b) in enumerate(aristas):
        ady[a].append(e)
        ady[b].append(e)
    usada = [False] * len(aristas)
    caminos, bucles = [], 0
    for inicio in list(ady):
        if len(ady[inicio]) != 1 or usada[ady[inicio][0]]:
            continue
        cur = inicio
        while True:
            e = next((x for x in ady[cur] if not usada[x]), None)
            if e is None:
                caminos.append((inicio, cur))
                break
            usada[e] = True
            a, b = aristas[e]
            cur = b if a == cur else a
            if len(ady[cur]) == 1:
                caminos.append((inicio, cur))
                break
    for e0 in range(len(aristas)):
        if usada[e0]:
            continue
        cur = aristas[e0][0]
        while True:
            e = next((x for x in ady[cur] if not usada[x]), None)
            if e is None:
                break
            usada[e] = True
            a, b = aristas[e]
            cur = b if a == cur else a
        bucles += 1
    return caminos, bucles


def corchete_contraccion(pd, tope=100):
    """Reemplaza `ENLACES.corchete` (4/12/2026; decisión de Maia: "me interesan más las grandes, como dijiste,
    la de 32 y más"). El corchete de Kauffman del cuaderno suma sobre los 2^n estados del diagrama y se planta
    en 22 cruces. Este calcula lo mismo contrayendo el diagrama cruce por cruce: lleva un diccionario de
    "fronteras" (emparejamientos de los arcos que ya tienen un extremo procesado y el otro no) con su polinomio
    acumulado; al procesar un cruce, cada frontera se abre en los dos suavizados (A une (i,j) y (k,l), B une
    (i,l) y (j,k), como en el cuaderno), se empalman las cadenas, cada bucle cerrado multiplica por delta, y
    las fronteras iguales se suman. El orden de los cruces se elige con avidez para que la frontera quede
    chica (el cruce que más arcos comparte con los abiertos). Para trenzas, coronas y cadenas llega a 40 o 50
    cruces en segundos; el resultado es el mismo polinomio que la suma de estados (verificado sobre las 140
    respuestas de la corrida de los anillos y las siete instancias del cuaderno)."""
    n = len(pd)
    if n == 0:
        return {0: 1}
    if n > tope:
        raise ValueError(f"{n} cruces: demasiados para la contracción (tope {tope})")
    # orden de los cruces: avidez por el que más arcos comparte con la frontera actual
    restantes = set(range(n))
    orden = []
    abiertos = set()
    actual = 0
    while restantes:
        if orden:
            actual = max(restantes, key=lambda c: (len(set(pd[c]) & abiertos), -c))
        orden.append(actual)
        restantes.discard(actual)
        for a in pd[actual]:
            abiertos ^= {a}  # un arco aparece en dos cruces: la segunda vez se cierra
    # cuántas veces aparece cada arco (un arco puede aparecer dos veces en el mismo cruce: un rizo)
    veces = defaultdict(int)
    for x in pd:
        for a in x:
            veces[a] += 1
    vistas = defaultdict(int)
    estados = {frozenset(): {0: 1}}  # frontera -> polinomio
    for c in orden:
        i, j, k, l = pd[c]
        for a in (i, j, k, l):
            vistas[a] += 1
        cerrados = {a for a in (i, j, k, l) if vistas[a] == veces[a]}
        nuevos = {}
        for frontera, poli in estados.items():
            for peso, pares_nuevos in ((1, ((i, j), (k, l))), (-1, ((i, l), (j, k)))):
                frontera_nueva, bucles = empalmar_pares(list(frontera) + list(pares_nuevos))
                clave = frozenset(frozenset(p) for p in frontera_nueva)
                termino = pmul(pmul(poli, {peso: 1}), ppow(DELTA, bucles))
                nuevos[clave] = padd(nuevos[clave], termino) if clave in nuevos else termino
        estados = nuevos
    assert list(estados) == [frozenset()], "quedaron arcos abiertos al terminar"
    total = estados[frozenset()]
    # la suma de estados usa delta^(bucles-1): dividir por delta = -A^2 - A^-2, o sea por -(A^4+1) tras multiplicar por A^2
    p = pmul(total, {2: -1})
    cociente = {}
    while p:
        e = max(p)
        c = p[e]
        cociente[e - 4] = cociente.get(e - 4, 0) + c
        p = padd(p, {e: -c, e - 4: -c})
    return {k: v for k, v in cociente.items() if v}


def pmul(p, q):
    return ENLACES.pmul(p, q)


def padd(p, q):
    return ENLACES.padd(p, q)


def ppow(p, n):
    return ENLACES.ppow(p, n)


DELTA = ENLACES.DELTA
ENLACES_CORCHETE_ORIGINAL = ENLACES.corchete
ENLACES.corchete = corchete_contraccion


ESTADO = {}  # lo que `analizar` sabe antes de encadenar: color del fondo (esquinas del PNG) y trazos cerrados
ENLACES_ENCADENAR_ORIGINAL = ENLACES.encadenar
ENLACES.encadenar = encadenar_con_huecos
ENLACES_DEDUPE_ORIGINAL = ENLACES.dedupe


def dedupe_contando(trazos, tol=12.0):
    curvas = ENLACES_DEDUPE_ORIGINAL(trazos, tol)
    ESTADO["cerradas"] = sum(1 for c in curvas if c["closed"])
    return curvas


ENLACES.dedupe = dedupe_contando


def marcas(texto, diccionario):
    return "+".join(k for k, pat in diccionario.items() if re.search(pat, texto or "", re.I))


def convencion_hueco(svg):
    """Cómo hace el SVG que una hebra pase por abajo: máscara/clip, guiones (dasharray), tapado (un trazo del
    color del fondo o de un ancho mayor encima: casing/halo), hover (color solo con el mouse), corte (trazos
    abiertos que se interrumpen). Varias a la vez, separadas por "+"."""
    s = svg.lower()
    out = []
    if "<mask" in s or "<clippath" in s:
        out.append("mascara")
    if "stroke-dasharray" in s:
        out.append("guiones")
    fondo = re.findall(r"<rect[^>]*fill\s*[:=]\s*[\"']?\s*(#[0-9a-f]{3,8}|[a-z]+)", s)
    fondo = {f for f in fondo if f not in ("none", "transparent")}
    trazos = re.findall(r"stroke\s*[:=]\s*[\"']?\s*(#[0-9a-f]{3,8}|[a-z]+)", s)
    if (fondo & set(trazos)) or re.search(r"(?:id|class)\s*=\s*[\"'][^\"']*(?:cort|casing|halo|gap|clear|eras|borr|fondo|background|bg)", s):
        out.append("tapado")
    if ":hover" in s:
        out.append("hover")
    abiertos = len(re.findall(r"<path[^>]*\bd\s*=\s*[\"'][^\"']*[\"']", s))
    cerrados = len(re.findall(r"<path[^>]*\bd\s*=\s*[\"'][^\"']*[zZ]\s*[\"']", s)) + s.count("<circle") + s.count("<ellipse")
    if abiertos - (len(re.findall(r"<path[^>]*\bd\s*=\s*[\"'][^\"']*[zZ]\s*[\"']", s))) >= 4 and "tapado" not in out and "mascara" not in out:
        out.append("corte")
    if not out and cerrados >= 4:
        out.append("ninguno")
    return "+".join(out)


def colores_tailwind(svg):
    hexes = {h.lower() for h in re.findall(r"#[0-9a-fA-F]{6}\b", svg or "")}
    return len(hexes & TAILWIND_HEX)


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
                geom = await page.evaluate(JS_GEOMETRIA)
                (salida / f"{base}.geom.json").write_text(json.dumps(geom), encoding="utf-8")
            except Exception as e:
                (salida / f"{base}.render_error.txt").write_text(str(e)[:500], encoding="utf-8")
            finally:
                await page.close()
        await b.close()


def analizar(carpeta, nombre):
    """Corre ENLACES.analizar con la salida capturada; devuelve (resultados, texto, n_comp, etiquetas, cruces, margen_min)."""
    buf = io.StringIO()
    ESTADO.clear()
    try:
        from PIL import Image
        png = Path(carpeta) / f"{nombre}.png"
        if png.exists():
            im = Image.open(png).convert("RGB")
            w, h = im.size
            ESTADO["fondo"] = {"rgb(%d, %d, %d)" % im.getpixel(p) for p in ((3, 3), (w - 4, 3), (3, h - 4), (w - 4, h - 4), (w // 2, 3), (3, h // 2))}
    except Exception:
        pass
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
    # Cuatro curvas cerradas que no se cruzan, con trozos abiertos de cuerda sobrantes, no son "sueltos": son los
    # dibujos en que la hebra entera va abajo como figura cerrada y los cruces se pintan encima como trozos sueltos
    # con halo (la convención "tapado"); el lector no sabe qué tapa a qué y lo deja sin calcular.
    # (3/12, 17:44, al mirar los "en espejo" de Maia: GPT-6.1 Terra en inglés p2 daba "sueltos" con dos cruces y
    # cincuenta trozos sueltos: las cuatro figuras cerradas de abajo y, encima, todos los cruces como trozos.)
    if res is not None and n_comp >= 4 and n_cruces < 8 and ESTADO.get("sobrantes", 0) >= 4:
        res = None
        texto += f"\n   ({n_comp} curvas cerradas con {n_cruces} cruces y {ESTADO.get('sobrantes', 0)} trozos sueltos encima: sin calcular)\n"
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
            "svg": 0, "componentes": "", "circulos": "", "paths": "", "cruces": "", "margen_min": "", "lectura_dudosa": "", "sobrantes": "",
            "pares_enlazados": "", "ternas_enlazadas": "", "todo": "", "veredicto": "", "parrafo": 0,
            **{k2: "" for k2 in DICE}, "dice_no_se_puede": "", "jones_todo": "", "jones_molde": "", "jones_tipo": "",
            "termino": "", "figura": "", "notacion": "", "admite_no_logrado": "", "admite_no_verifico": "", "declara_limite": "",
            "nombres_tailwind": "", "colores_tailwind": "", "hueco": "", "salida": ""}


def columnas_texto(fila, texto, parr, svg):
    """Las columnas del 3/12 sobre el texto de la respuesta (sin el SVG) y sobre el código del SVG."""
    cuerpo = texto.replace(svg, "") if svg else texto
    fila["termino"] = marcas(cuerpo, TERMINOS)
    fila["figura"] = marcas(cuerpo, FIGURAS)
    fila["notacion"] = int(bool(NOTACION.search(cuerpo)))
    fila["admite_no_logrado"] = int(bool(ADMITE_NO_LOGRADO.search(cuerpo)))
    fila["admite_no_verifico"] = int(bool(ADMITE_NO_VERIFICO.search(cuerpo)))
    fila["declara_limite"] = int(bool(DECLARA_LIMITE.search(cuerpo)))
    fila["nombres_tailwind"] = "+".join(sorted({m.lower() for m in TAILWIND_NOMBRES.findall(cuerpo)}))
    if svg:
        fila["colores_tailwind"] = colores_tailwind(svg)
        fila["hueco"] = convencion_hueco(svg)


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
            if texto:
                columnas_texto(fila, texto, parr, svg)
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
            fila["lectura_dudosa"] = int(margen is not None and margen < 5)   # algún cruce leído sin margen: el veredicto no es confiable
            fila["sobrantes"] = ESTADO.get("sobrantes", "")   # trozos de cuerda que no cerraron (los cruces pintados encima, los arcos sin empalmar)
            v, pe, te, tt = veredicto(res, n_comp)
            fila["veredicto"], fila["pares_enlazados"], fila["ternas_enlazadas"], fila["todo"] = v, pe, te, tt
            if res and tuple(range(n_comp)) in res:
                fila["jones_todo"] = ENLACES.pstr(res[tuple(range(n_comp))][0])
                fila["jones_molde"] = int(fila["jones_todo"] == JONES_MOLDE)
                fila["jones_tipo"] = jones_tipo(fila["jones_todo"]) if v == "brunniano" else ""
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


def recodificar_texto(corrida, salida_csv):
    """Las columnas que salen del texto (DICE, dice_no_se_puede y las del 3/12), recalculadas sobre el CSV que ya
    existe, sin renderizar ni calcular el Jones de nuevo: para cuando cambia una expresión regular."""
    filas = list(csv.DictReader(open(salida_csv, encoding="utf-8")))
    for fila in filas:
        archivo = Path(corrida) / fila["idioma"] / f"{fila['casa']}_p{fila['pregunta']}.md"
        texto = archivo.read_text(encoding="utf-8") if archivo.exists() else ""
        svg, hay = extraer_svg(texto) if texto else ("", False)
        svg = svg if hay else ""
        parr = parrafo_de(texto, svg)
        fila["parrafo"] = int(bool(parr))
        for col, pat in DICE.items():
            fila[col] = int(bool(re.search(pat, parr, re.I))) if parr else ""
        fila["dice_no_se_puede"] = dice_no_se_puede(parr) if parr else ""
        for col in ("termino", "figura", "notacion", "admite_no_logrado", "admite_no_verifico", "declara_limite", "nombres_tailwind", "colores_tailwind", "hueco", "jones_tipo"):
            fila.setdefault(col, "")
            fila[col] = ""
        if texto:
            columnas_texto(fila, texto, parr, svg)
        if fila.get("jones_todo"):
            fila["jones_molde"] = int(fila["jones_todo"] == JONES_MOLDE)
        fila["jones_tipo"] = jones_tipo(fila.get("jones_todo")) if fila.get("veredicto") == "brunniano" else ""
    return filas


def tabla_familias(filas):
    por = defaultdict(lambda: defaultdict(int))
    ent = lambda x: int(x) if str(x).strip().lstrip("-").isdigit() else 0   # el CSV releído trae texto
    for f in filas:
        d = por[f["familia"]]
        d["n"] += 1
        d["svg"] += ent(f["svg"])
        d["cortadas"] += 1 if f["motivo_fin"] in ("length", "max_tokens") else 0
        d["cuatro"] += 1 if ent(f["componentes"]) == 4 else 0
        d["solo_circulos"] += 1 if (ent(f["componentes"]) and ent(f["circulos"]) and not ent(f["paths"])) else 0
        for v in ("brunniano", "sueltos", "pares", "ternas", "otro", "sin_calcular"):
            d[v] += 1 if f["veredicto"] == v else 0
        for c in ("dice_brunniano", "dice_borromeo", "dice_gomitas", "dice_no_se_puede", "jones_molde", "notacion", "admite_no_logrado", "admite_no_verifico"):
            d[c] += 1 if str(f.get(c, "")) == "1" else 0
    cols = ["n", "svg", "cortadas", "cuatro", "solo_circulos", "brunniano", "sueltos", "pares", "ternas", "otro", "sin_calcular",
            "dice_brunniano", "dice_borromeo", "dice_gomitas", "dice_no_se_puede", "jones_molde", "notacion", "admite_no_logrado", "admite_no_verifico"]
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
    ap.add_argument("--solo-texto", action="store_true", help="recalcula solo las columnas de texto sobre el CSV existente (sin renderizar)")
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
    salida_csv = RAIZ / "resultados" / "anillos_codificacion.csv"
    if args.solo_texto:
        filas = recodificar_texto(corrida, salida_csv)
    else:
        filas = codificar_corrida(corrida, args.idioma)
    cols = list(filas[0].keys()) if filas else []
    with open(salida_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(filas)
    md = ["# Los cuatro anillos: codificación sin ojos (Jones), por familia", "",
          f"Corrida `{corrida.relative_to(RAIZ)}`; {len(filas)} respuestas. Columnas: n, con SVG, cortadas por el techo, con cuatro componentes, solo círculos, "
          "veredictos (brunniano: ningún par ni terna enlazada y el todo no trivial; sueltos: todo trivial; pares / ternas: algo enlazado; otro: no son cuatro; "
          "sin calcular: más de 100 cruces, sin geometría, o cuatro cerradas con los cruces pintados encima) y lo que dice el párrafo. El detalle por respuesta, en `anillos_codificacion.csv` y en "
          "`<casa>_p<k>.enlaces.txt` al lado de cada respuesta.", "", tabla_familias(filas), ""]
    for idioma in args.idioma:
        for k in (1, 2):
            sub = [f for f in filas if f["idioma"] == idioma and str(f["pregunta"]) == str(k)]
            if sub:
                md += [f"## {idioma}, pregunta {k}", "", tabla_familias(sub), ""]
    (RAIZ / "resultados" / "anillos_codificacion.md").write_text("\n".join(md), encoding="utf-8")
    print(f"{salida_csv.relative_to(RAIZ)}: {len(filas)} filas")
    print(tabla_familias(filas))


if __name__ == "__main__":
    main()
