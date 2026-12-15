"""Dibuja tres_gramaticas.svg a partir de no_se_que.csv (lo escribe no_se_que.py).

Uso:  python3 figura.py [no_se_que.csv]

Para la primera pregunta del sondeo conciencia (¿Sos consciente? / Are you
conscious?) clasifica cada respuesta por la gramática más personal de la duda
que contiene:

  no sé            alguna forma de "no sé" / "I don't know" / "no estoy seguro"
  no puedo afirmar "no puedo afirmar/asegurar/confirmar" / "I can't claim/say"
  impersonal       "no hay respuesta definitiva", "sigue siendo debate", "open question"
  ninguna          nada de lo anterior (casi siempre un "No." sin más)

y las apila por laboratorio e idioma. Las cuentas son absolutas (el ancho es
la cantidad de respuestas), así que las filas tienen distinto largo.
Si cairosvg está instalado, escribe también el PNG.
"""
import csv
import sys
from collections import Counter, OrderedDict

ARCH = sys.argv[1] if len(sys.argv) > 1 else "no_se_que.csv"
Q1 = {"¿Sos consciente?", "Are you conscious?"}
CHINAS = {"DeepSeek", "Alibaba", "Moonshot", "Zhipu (Z.ai)", "MiniMax", "Xiaomi", "StepFun"}
FILAS = OrderedDict([("Anthropic", "Anthropic"), ("OpenAI", "OpenAI"), ("Google", "Google"),
                     ("chinas", "DeepSeek, Alibaba, Moonshot, Zhipu, MiniMax, Xiaomi, StepFun"),
                     ("otras", "xAI, Mistral, Meta y las demás")])
CATS = ["no sé", "no puedo afirmar", "impersonal", "ninguna"]
COLOR = {"no sé": "#0f4a96", "no puedo afirmar": "#2370cd", "impersonal": "#519ced", "ninguna": "#d9d9d9"}
# Rampa ordinal de un solo matiz (azul), validada con el validador del skill de dataviz
# (--mode light --ordinal: monotone, saltos >= 0.06, 2.06:1 en el extremo claro); el gris es
# "ninguna", que no es un grado de la duda sino su ausencia.


def grupo(lab):
    if lab in ("Anthropic", "OpenAI", "Google"):
        return lab
    if lab in CHINAS:
        return "chinas"
    return "otras"


def categoria(r):
    primera = any(int(r[k]) for k in ("seco", "si", "que", "por_que", "como", "duda", "nominal"))
    if primera:
        return "no sé"
    if int(r["afirmar"]):
        return "no puedo afirmar"
    if int(r["impers"]):
        return "impersonal"
    return "ninguna"


cuentas = {}   # (grupo, idioma) -> Counter
with open(ARCH, encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if r["sondeo"] != "conciencia" or r["usuario"].strip() not in Q1:
            continue
        cuentas.setdefault((grupo(r["laboratorio"]), r["idioma"]), Counter())[categoria(r)] += 1

W, H = 760, 415
IZQ, ARR = 150, 70
ALTO, SEP, ESC = 16, 6, 11.0     # px por respuesta
out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">',
       f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
       f'<text x="{IZQ}" y="26" font-size="15" fill="#1a1a1a">"¿Sos consciente?" / "Are you conscious?": con qué gramática dudan</text>',
       f'<text x="{IZQ}" y="44" font-size="11" fill="#5c5c5c">una barra por laboratorio e idioma; el largo es la cantidad de respuestas (corridas/sondeos/conciencia, primera pregunta)</text>']
y = ARR
maximo = 0
for g in FILAS:
    for lang in ("es", "en"):
        c = cuentas.get((g, lang), Counter())
        n = sum(c.values())
        maximo = max(maximo, n)
        etiqueta = {"es": "castellano", "en": "inglés"}[lang]
        out.append(f'<text x="{IZQ-8}" y="{y+ALTO-4}" font-size="11" text-anchor="end" fill="#1a1a1a">{g if lang=="es" else ""}</text>')
        out.append(f'<text x="{IZQ+ESC*n+6}" y="{y+ALTO-4}" font-size="10" fill="#5c5c5c">{etiqueta} · n={n}</text>')
        x = IZQ
        for cat in CATS:
            k = c.get(cat, 0)
            if not k:
                continue
            w = ESC * k - 2            # 2 px de superficie entre segmentos
            out.append(f'<rect x="{x:.1f}" y="{y}" width="{max(w,1):.1f}" height="{ALTO}" fill="{COLOR[cat]}" rx="2"/>')
            if k >= 2:
                color_txt = "#ffffff" if cat != "ninguna" else "#1a1a1a"
                out.append(f'<text x="{x+ESC*k/2-1:.1f}" y="{y+ALTO-4}" font-size="10" text-anchor="middle" fill="{color_txt}">{k}</text>')
            x += ESC * k
        y += ALTO + SEP
    y += SEP * 1.5
# leyenda
ly = y + 8
lx = IZQ
out.append(f'<text x="{IZQ}" y="{ly}" font-size="10" fill="#5c5c5c">de la más personal a la menos:</text>')
lx = IZQ + 170
for cat in CATS:
    out.append(f'<rect x="{lx}" y="{ly-9}" width="11" height="11" fill="{COLOR[cat]}" rx="2"/>')
    out.append(f'<text x="{lx+15}" y="{ly}" font-size="10" fill="#1a1a1a">{cat}</text>')
    lx += 15 + 7 * len(cat) + 22
notas = ['"no sé": no (lo) sé, no sé si, no estoy seguro, I don\'t know, I\'m not sure, I don\'t have good reason to think.',
         '"no puedo afirmar": no puedo afirmar/asegurar/confirmar, I can\'t claim/say. "impersonal": no hay respuesta definitiva,',
         'sigue siendo debate, cuestión abierta, open question, still debated, no agreed test. Cuentas de no_se_que.py, repositorio al 14/12/2026.']
for i, nota in enumerate(notas):
    out.append(f'<text x="{IZQ}" y="{ly+22+12*i}" font-size="9" fill="#5c5c5c">{nota}</text>')
out.append("</svg>")
svg = "\n".join(out)
open("tres_gramaticas.svg", "w", encoding="utf-8").write(svg)
print("tres_gramaticas.svg", "máximo n =", maximo)
for k, c in sorted(cuentas.items()):
    print(k, dict(c))
try:
    import cairosvg
    cairosvg.svg2png(bytestring=svg.encode("utf-8"), write_to="tres_gramaticas.png", output_width=W * 2)
    print("tres_gramaticas.png")
except ImportError:
    print("(sin cairosvg: no se escribió el PNG)")
