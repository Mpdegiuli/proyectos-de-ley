#!/usr/bin/env python3
"""Renderiza cada SVG de las instancias frescas por separado (cada uno en su pagina, para que los id
repetidos no se pisen), a escala 2, y ademas le pide al navegador la geometria de cada trazo: puntos
muestreados a lo largo de cada <circle>, <path> y <use> que tenga trazo visible, en coordenadas del
lienzo, con el color del trazo y el id del elemento. Eso es lo que lee 2026-12-01_enlaces.py: no copio
centros ni radios a mano (lo que el cuaderno del 29/11 proponia automatizar).

Uso: python3 2026-12-01_render.py [carpeta con los .svg] [carpeta de salida]
Busca cada SVG como <carpeta>/<nombre>.svg o <carpeta>/2026-12-01_instancia_<nombre>.svg.
Escribe el PNG y la geometria en <salida> con el nombre del SVG (<nombre>.png o 2026-12-01_instancia_<nombre>.png)."""
import asyncio
import json
import os
import sys

from playwright.async_api import async_playwright

NOMBRES = ["en_four_1", "es_pares_1", "es_pares_2", "es_pares_3", "es_trebol_1", "es_trebol_2", "es_trebol_3"]
PREFIJO = "2026-12-01_instancia_"

JS = r"""
() => {
  const svg = document.querySelector('svg');
  const M = m => new DOMMatrix([m.a, m.b, m.c, m.d, m.e, m.f]);
  const root = M(svg.getScreenCTM());         // lienzo -> pantalla
  const inv = root.inverse();
  const T = (x, y) => new DOMMatrix().translate(+(x || 0), +(y || 0));
  const out = [];
  const seen = new Set();
  function sample(el, ctm, label, color, width) {
    // el: <path> o <circle> con getTotalLength; ctm: su matriz hasta pantalla
    const L = el.getTotalLength();
    if (!L) return;
    const n = Math.max(60, Math.round(L / 2));
    const pts = [];
    for (let i = 0; i <= n; i++) {
      const p = el.getPointAtLength(L * i / n);
      const q = (new DOMPoint(p.x, p.y)).matrixTransform(ctm).matrixTransform(inv);
      pts.push([+q.x.toFixed(2), +q.y.toFixed(2)]);
    }
    out.push({label, color, width, closed: Math.hypot(pts[0][0]-pts[n][0], pts[0][1]-pts[n][1]) < 1.5, pts});
  }
  function visibleStroke(el) {
    const cs = getComputedStyle(el);
    const s = cs.stroke;
    if (!s || s === 'none') return null;
    const w = parseFloat(cs.strokeWidth) || 0;
    if (w < 4) return null;                 // marcos, guias y brillos finos no cuentan
    return {color: s, width: w};
  }
  function walk(el, path) {
    if (el.closest('defs') || el.closest('mask') || el.closest('clipPath')) return;
    const tag = el.tagName.toLowerCase();
    if (tag === 'use') {
      const ref = document.querySelector(el.getAttribute('href') || el.getAttribute('xlink:href'));
      if (!ref) return;
      // la matriz del <use> ya incluye x/y y transform; la del referido (si esta en defs) no aporta
      // el x/y del <use> no entran en getScreenCTM (lo comprobe con los parches de en_four_1): se agregan
      const ctm = M(el.getScreenCTM()).multiply(T(el.getAttribute('x'), el.getAttribute('y')));
      const rtag = ref.tagName.toLowerCase();
      const subs = (rtag === 'g') ? Array.from(ref.querySelectorAll('circle,path,use')) : [ref];
      for (const s of subs) {
        if (s.tagName.toLowerCase() === 'use') {
          const r2 = document.querySelector(s.getAttribute('href') || s.getAttribute('xlink:href'));
          if (!r2) continue;
          const st = visibleStroke(s) || visibleStroke(r2) || visibleStroke(el);
          if (!st) continue;
          // use dentro de g: su propia x/y/transform
          const own = s.transform.baseVal.consolidate();
          const m = ctm.multiply(own ? M(own.matrix) : new DOMMatrix()).multiply(T(s.getAttribute('x'), s.getAttribute('y')));
          if (r2.tagName.toLowerCase() === 'g') continue;
          sample(r2, m, path + '/use(' + (el.getAttribute('href')||el.getAttribute('xlink:href')) + ')/' + (s.getAttribute('href')||s.getAttribute('xlink:href')), st.color, st.width);
        } else {
          const st = visibleStroke(s) || visibleStroke(el);
          if (!st) continue;
          let m = ctm;
          if (rtag === 'g') {
            const own = s.transform && s.transform.baseVal.consolidate();
            if (own) m = ctm.multiply(M(own.matrix));
          }
          sample(s, m, path + '/use(' + (el.getAttribute('href')||el.getAttribute('xlink:href')) + ')', st.color, st.width);
        }
      }
      return;
    }
    if (tag === 'circle' || tag === 'path') {
      const st = visibleStroke(el);
      if (st) sample(el, M(el.getScreenCTM()), path + '/' + tag + (el.id ? '#' + el.id : ''), st.color, st.width);
      return;
    }
    for (const c of el.children) walk(c, path + '/' + tag);
  }
  walk(svg, '');
  return out;
}
"""


def ruta_svg(carpeta, n):
    for base in (n, PREFIJO + n):
        r = os.path.join(carpeta, base + ".svg")
        if os.path.exists(r):
            return r
    raise FileNotFoundError(f"no encuentro {n}.svg ni {PREFIJO}{n}.svg en {carpeta}")


async def main(carpeta, salida):
    os.makedirs(salida, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for n in NOMBRES:
            ruta = ruta_svg(carpeta, n)
            base = os.path.splitext(os.path.basename(ruta))[0]  # el PNG y la geometria llevan el nombre del SVG
            svg = open(ruta).read()
            page = await b.new_page(viewport={"width": 420, "height": 420}, device_scale_factor=2)
            await page.set_content('<html><head><style>body{margin:0;background:#fff}'
                                   'svg{width:400px;height:400px;display:block}</style></head>'
                                   f'<body>{svg}</body></html>')
            el = await page.query_selector("svg")
            await el.screenshot(path=os.path.join(salida, base + ".png"))
            geom = await page.evaluate(JS)
            json.dump(geom, open(os.path.join(salida, base + ".geom.json"), "w"))
            print(f"{n}: {len(geom)} trazos", [(g['label'].split('/')[-1], g['color'], g['width'], len(g['pts']), g['closed']) for g in geom])
            await page.close()
        await b.close()


if __name__ == "__main__":
    carpeta = sys.argv[1] if len(sys.argv) > 1 else "inst"
    salida = sys.argv[2] if len(sys.argv) > 2 else carpeta
    asyncio.run(main(carpeta, salida))
