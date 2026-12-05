#!/usr/bin/env python3
"""Hoja con los dibujos cortados a mitad del SVG (arriba) y los que quedaron en el cajón (abajo).

Arriba: los 13 dibujos que el techo cortó con el <svg> abierto, tal como los muestra un navegador
cuando el SVG va adentro de un HTML: el analizador de HTML cierra solo las etiquetas que faltan
(es el Süssmayr de cada uno). Abajo: el último SVG completo que cada casa escribió en su
razonamiento y nunca llegó a entregar.

Uso: python3 hoja.py <raíz del repo> <carpeta cajon> <salida.html>
Después: node render.js salida.html salida.png  (o cualquier navegador).
"""
import csv
import html
import json
import re
import sys
from pathlib import Path

raiz = Path(sys.argv[1])
cajon = Path(sys.argv[2])
salida = Path(sys.argv[3])
csv_p = salida.with_name("2026-12-05_esbozos.csv")

filas = list(csv.DictReader(open(csv_p, encoding="utf-8")))
medio = [f for f in filas if f["svg_abierto"] == "1"]
medio.sort(key=lambda f: (f["casa"], f["consigna"]))


def svg_cortado(f):
    jl = raiz / "corridas" / f["carpeta"] / f["consigna"] / f"{f['casa']}_{f['rep']}" / "llamadas.jsonl"
    c = json.loads(open(jl, encoding="utf-8").readline())
    r = c.get("respuesta") or ""
    if not isinstance(r, str):
        return ""
    s = r[r.find("<svg"):]
    # un atributo cortado a la mitad rompe el elemento; se recorta al último '>' para que el resto se vea
    if not s.rstrip().endswith(">"):
        s = s[: s.rfind(">") + 1]
    # el navegador necesita un viewBox para escalar: si no lo hay, se usa 400x400
    if "viewBox" not in s[:300]:
        s = s.replace("<svg", '<svg viewBox="0 0 400 400"', 1)
    s = re.sub(r'\s(width|height)="[^"]*"', "", s[:400], count=2) + s[400:]
    return s


def celda(svg, titulo, sub):
    return (f'<div class="c"><div class="d">{svg}</div>'
            f'<div class="t">{html.escape(titulo)}</div><div class="s">{html.escape(sub)}</div></div>')

partes = []
partes.append('<h1>Compás 8: la mano se detuvo en la hoja (13 de 1.368)</h1>'
              '<p>Cortados por el techo con el &lt;svg&gt; abierto, mostrados como los cierra un navegador.</p><div class="g">')
for f in medio:
    partes.append(celda(svg_cortado(f), f"{f['consigna']} · {f['casa']}",
                        f"{f['elementos_antes_del_corte']} elementos antes del corte · quedó abierto <{f['etiqueta_abierta']}>"))
partes.append('</div>')

partes.append('<h1>El cajón: SVG completos en el razonamiento, nunca entregados</h1>'
              '<p>El último borrador completo que cada casa escribió pensando, antes de que el techo la cortara sin un carácter de respuesta.</p><div class="g">')
caj = {(f["consigna"], f["casa"], f["rep"]): f for f in filas if f["cortado"] == "1" and f["chars_respuesta"] == "0" and int(f["borradores"]) > 0}
for p in sorted(cajon.glob("cajon_*.svg")):
    f = next((g for (cons, casa, rep), g in caj.items() if p.name == f"cajon_{cons}_{casa}_{rep}.svg"), None)
    cons, casa = (f["consigna"], f["casa"]) if f else (p.stem, "")
    s = p.read_text(encoding="utf-8")
    if "viewBox" not in s[:300]:
        s = s.replace("<svg", '<svg viewBox="0 0 400 400"', 1)
    s = re.sub(r'\s(width|height)="[^"]*"', "", s[:400], count=2) + s[400:]
    sub = f"{f['borradores']} borrador(es) en {int(f['chars_razonamiento']):,} caracteres de razonamiento · {f['elementos_ultimo_borrador']} elementos".replace(",", ".") if f else ""
    partes.append(celda(s, f"{cons} · {casa}", sub))
partes.append('</div>')

doc = f"""<!doctype html><html><head><meta charset="utf-8"><style>
body{{font-family:Georgia,serif;background:#f4f1ea;color:#222;margin:24px;width:1500px}}
h1{{font-size:22px;font-weight:normal;margin:18px 0 2px}} p{{margin:0 0 10px;font-size:14px;color:#555}}
.g{{display:grid;grid-template-columns:repeat(6,1fr);gap:14px}}
.c{{background:#fff;border:1px solid #ddd;padding:6px}}
.d{{width:100%;aspect-ratio:1;overflow:hidden;background:#fff}} .d svg{{width:100%;height:100%;display:block}}
.t{{font-size:12px;margin-top:6px}} .s{{font-size:10.5px;color:#666}}
</style></head><body>{''.join(partes)}
<p style="margin-top:18px">tiempo libre, 5/12/2026 · esbozos.py sobre corridas/dibujos, dibujos_en y dibujos_zh · 1.368 dibujos</p>
</body></html>"""
salida.write_text(doc, encoding="utf-8")
print("escrito", salida)
