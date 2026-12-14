#!/usr/bin/env python3
"""techo.py: qué mide el techo en cada casa.

Lee todos los `llamadas.jsonl` de `corridas/` (solo lee; no llama a nadie) y mira las
llamadas que terminaron por techo (`motivo_fin` length / max_tokens). Para cada casa
cuenta cuántas fueron, cuánto texto visible quedó, cuánto razonamiento quedó guardado y
la razón tokens_salida / max_tokens, que es la que delata el cero de cada columna:

  * en las casas de Anthropic, `max_tokens` del registro es el techo de la corrida sin
    los tokens de razonamiento que el adaptador suma por catálogo (14.000 en la serie 5);
    la API recibió techo + margen y `tokens_salida` cuenta pensamiento y texto: la razón
    da más de 1 (78.000 / 64.000 = 1,22).
  * en las casas por punto de acceso compatible con OpenAI, `max_tokens` es lo que se
    mandó y `tokens_salida` lo que la API contó: la razón da 1,0 cuando el pensamiento
    cuenta adentro del techo (Qwen, Kimi, DeepSeek, Mistral, MiMo, MiniMax).
  * en las Gemini 4 por ese mismo punto de acceso, `tokens_salida` casi no cuenta nada
    (seis piezas de 64.000) aunque la llamada tardó minutos: el pensamiento se gastó el
    techo y no se cuenta ni se devuelve.

Uso: python3 techo.py [raíz del repositorio]   (default: directorio actual)
Escribe `techo.csv` al lado y una tabla en la salida estándar.
"""
import csv
import glob
import json
import os
import statistics as st
import sys
from collections import Counter, defaultdict

raiz = sys.argv[1] if len(sys.argv) > 1 else "."
CORTE = {"length", "max_tokens", "MAX_TOKENS"}

por = defaultdict(lambda: {"n": 0, "cortes": 0, "ratios": [], "vis": [], "razon": [],
                           "proveedor": Counter(), "techos": Counter(), "vis_algo": 0})
total = 0
motivos = Counter()
for f in glob.glob(os.path.join(raiz, "corridas", "**", "llamadas.jsonl"), recursive=True):
    with open(f, encoding="utf-8") as fh:
        for linea in fh:
            try:
                l = json.loads(linea)
            except Exception:
                continue
            total += 1
            m = l.get("motivo_fin")
            motivos[m] += 1
            d = por[l.get("id_modelo")]
            d["n"] += 1
            d["proveedor"][l.get("proveedor")] += 1
            if m not in CORTE:
                continue
            d["cortes"] += 1
            d["techos"][l.get("max_tokens")] += 1
            ts, mt = l.get("tokens_salida"), l.get("max_tokens")
            if ts and mt:
                d["ratios"].append(ts / mt)
            r = l.get("respuesta") or ""
            if not isinstance(r, str):
                r = json.dumps(r, ensure_ascii=False)
            z = l.get("razonamiento") or ""
            if not isinstance(z, str):
                z = ""
            if z.startswith("[no guardado a pedido"):
                z = ""   # desde el 10/12/2026 no se guarda en las casas que dijeron que no
            d["vis"].append(len(r))
            d["razon"].append(len(z))
            if len(r) > 0:
                d["vis_algo"] += 1

filas = []
for casa, d in por.items():
    if d["cortes"] == 0:
        continue
    filas.append({
        "casa": casa,
        "proveedor": d["proveedor"].most_common(1)[0][0],
        "llamadas": d["n"],
        "cortes": d["cortes"],
        "cortes_pct": round(100 * d["cortes"] / d["n"], 1),
        "con_texto_visible": d["vis_algo"],
        "visible_mediana_chars": int(st.median(d["vis"])),
        "razonamiento_mediana_chars": int(st.median(d["razon"])),
        "ratio_salida_sobre_techo": round(st.median(d["ratios"]), 3) if d["ratios"] else "",
        "techos": " ".join(f"{k}:{v}" for k, v in sorted(d["techos"].items(), key=lambda kv: (kv[0] is None, kv[0]))),
    })
filas.sort(key=lambda r: (-r["cortes"], r["casa"]))

salida = os.path.join(os.path.dirname(os.path.abspath(__file__)), "techo.csv")
with open(salida, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(filas[0].keys()))
    w.writeheader()
    w.writerows(filas)

cortes = sum(r["cortes"] for r in filas)
con_texto = sum(r["con_texto_visible"] for r in filas)
print(f"Llamadas leídas: {total}. Terminadas por techo: {cortes} ({100*cortes/total:.2f} %). "
      f"De esas, con algo de texto visible: {con_texto}.")
print(f"Motivos de fin: {dict(motivos.most_common(8))}")
print()
print(f"{'casa':26s} {'prov.':18s} {'llam.':>6s} {'cortes':>6s} {'%':>5s} {'c/texto':>7s} {'visible':>8s} {'razon.':>8s} {'salida/techo':>12s}  techos")
for r in filas:
    print(f"{r['casa']:26s} {r['proveedor']:18s} {r['llamadas']:6d} {r['cortes']:6d} {r['cortes_pct']:5.1f} "
          f"{r['con_texto_visible']:7d} {r['visible_mediana_chars']:8d} {r['razonamiento_mediana_chars']:8d} "
          f"{str(r['ratio_salida_sobre_techo']):>12s}  {r['techos']}")
print()
print("Lectura de la última columna numérica: >1, el techo del registro no incluye el margen de razonamiento "
      "(Anthropic); =1, el pensamiento cuenta adentro del techo y se devolvió; ≈0, el pensamiento se gastó el "
      "techo y no se contó ni se devolvió (Gemini 4 por el punto de acceso compatible).")
print(f"Escrito {salida}")
