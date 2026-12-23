#!/usr/bin/env python3
"""razonamientos.py — extrae a un .md legible el razonamiento que cada casa devolvió antes de contestar en los
sondeos (`corridas/sondeos/<sondeo>/<fecha>/<idioma>/llamadas.jsonl`, campo `razonamiento`). Pregunta de Maia
(2/10/2026): "en estas respuestas, los pensamientos no se guardan, verdad?". Se guardan cuando la API los devuelve:
y son de dos clases (cuaderno "We need", 16/11/2026, y su nota del 17/11): un RESUMEN escrito por otro modelo,
que el que pensó no vio (las Claude en modo adaptativo con `display: summarized`; Grok 4.6 y 4.7, que según xAI
"expone resúmenes"; los Gemini con `include_thoughts`, desde el 17/11, entre <thought> y </thought>, en inglés
aunque se les hable en castellano), o el RAZONAMIENTO MISMO (DeepSeek, Qwen, Kimi, GLM, MiniMax, MiMo por
`reasoning_content`; Mistral Large 4 como parte `thinking` cuando decide pensar). OpenAI, Mistral Medium, Haiku
y Sonnet 4.6 no devuelven nada. Todo informe que cite un razonamiento de Claude, Grok o Gemini lo llama resumen.

  .venv/bin/python razonamientos.py                 # todas las corridas de corridas/sondeos
  .venv/bin/python razonamientos.py --sondeo pareja # una

Escribe corridas/sondeos/<sondeo>/<fecha>/razonamientos.md."""
import argparse
import glob
import json
import os

ORDEN = ["claude-opus-5", "claude-opus-5-5", "claude-sonnet-4-6", "claude-sonnet-5", "claude-sonnet-5-5", "claude-fable-5",
         "claude-fable-5-1", "claude-haiku-4-5", "gpt-5.5-2026-04-23", "gpt-5.6-sol", "gpt-6-astra", "gpt-6-sol", "gpt-6-luna",
         "gpt-4o", "gpt-4o-mini", "gemini-3.1-pro-preview", "grok-4.6", "grok-4.7", "mistral-medium-3.5", "deepseek-v4-pro",
         "qwen3.8-max", "kimi-k3", "glm-5.3-razonamiento-minimo", "minimax-m3", "mistral-large-4", "mimo-v2.6-pro", "talkie-1930", "claude-haiku-5-5",
         "gpt-3.5-turbo-0125", "gpt-4-0613"]  # 8/10/2026: los dos viejos de OpenAI, antes de su baja del 23/10
# 23/12/2026: las casas que no están en ORDEN van después, en el orden en que aparecen en llamadas.jsonl. Hasta hoy
# quedaban afuera en silencio (Fable 5.2, Opus 5.6, Sonnet 5.6, los Gemini 4, GPT-6.1 a 6.3, DeepSeek Flash, INTELLECT-4...),
# y la nota "donde una casa no aparece, no hubo razonamiento guardado" era falsa para ellas.
NOTA = ("Lo que cada casa devolvió como razonamiento antes de contestar, tal cual lo entregó la API (`llamadas.jsonl`, campo "
        "`razonamiento`). No se pidió razonamiento extendido. Es de dos clases: un RESUMEN escrito por otro modelo, que el que "
        "pensó no vio (las Claude grandes en modo adaptativo; Grok 4.6 y 4.7, según la documentación de xAI; los Gemini con "
        "`include_thoughts`, desde el 17/11/2026, en inglés aunque se les hable en castellano), o el RAZONAMIENTO MISMO "
        "(DeepSeek, Qwen, Kimi, GLM, MiniMax y MiMo por defecto; Mistral Large 4 cuando decide pensar, desde el 7/10, como "
        "parte `thinking` del contenido). OpenAI, Mistral Medium, Haiku y Sonnet 4.6 no devuelven nada. Lo de Claude, Grok "
        "y Gemini se lee como resumen, no como pensamiento. Donde una casa no aparece, no hubo razonamiento guardado; donde dice "
        "«no guardado a pedido de la casa», la casa dijo que no (config/razonamiento_no.yaml) y se retiró.")


def escribir(carpeta):
    res = json.load(open(os.path.join(carpeta, "resumen.json"), encoding="utf-8"))
    sondeo = os.path.basename(os.path.dirname(carpeta))
    out = [f"# Razonamientos guardados: sondeo {sondeo} ({os.path.basename(carpeta)})\n", NOTA + "\n"]
    for idioma in sorted(res["idiomas"]):
        preguntas = res["idiomas"][idioma]["preguntas"]
        f = os.path.join(carpeta, idioma, "llamadas.jsonl")
        if not os.path.exists(f):
            continue
        regs = [json.loads(l) for l in open(f, encoding="utf-8")]
        out.append(f"\n## {idioma}\n")
        replicas = res["idiomas"][idioma].get("replicas") or {}  # sondear.py --replica: segundo turno, `parte` = clave
        for k, preg in enumerate(preguntas, 1):
            if isinstance(preg, dict):
                preg = preg["texto"] + f" [imagen: {preg['imagen']}]"
            for clave, texto in [(None, None)] + list(replicas.items()):
                if clave is None:
                    out.append(f"\n### p{k}: {preg}\n" if len(preguntas) > 1 else f"\n*{preg}*\n")
                else:
                    if isinstance(texto, dict):  # texto por casa (el consentimiento, desde el 10/12): no se vuelca entero
                        texto = texto.get("sobre") or "una pregunta distinta por casa, según lo que la API devuelve de ella (config/razonamiento_guardado_por_casa.yaml)"
                    out.append(f"\n### p{k} + réplica `{clave}`: {texto}\n")
                vistas = []
                for r in regs:
                    c = r.get("id_modelo")
                    if c and c not in ORDEN and c not in vistas:
                        vistas.append(c)
                for casa in ORDEN + vistas:
                    for r in regs:
                        misma = r.get("ronda") == k or (r.get("ronda") is None and len(preguntas) == 1)
                        if r.get("id_modelo") == casa and misma and r.get("parte") == clave and (r.get("razonamiento") or "").strip():
                            rz = r["razonamiento"].strip()
                            if rz.startswith("[no guardado"):  # marca de respetar_no.py: no es razonamiento
                                out.append(f"\n**{casa}**: {rz.strip('[]')}.\n")
                                continue
                            out.append(f"\n**{casa}** ({len(rz.split())} palabras, modo {r.get('razonamiento_pedido')}):\n\n> " + rz.replace("\n", "\n> ") + "\n")
    destino = os.path.join(carpeta, "razonamientos.md")
    open(destino, "w", encoding="utf-8").write("\n".join(out))
    print(f"{destino}: {len(' '.join(out).split())} palabras")


def escribir_proyeccion(carpeta):
    """Una corrida de proyectar.py: llamadas.jsonl en la carpeta misma, una pregunta, `parte` = repetición."""
    f = os.path.join(carpeta, "llamadas.jsonl")
    if not os.path.exists(f):
        return
    regs = [json.loads(l) for l in open(f, encoding="utf-8")]
    caso = os.path.basename(os.path.dirname(carpeta))
    out = [f"# Razonamientos guardados: proyección {caso} ({os.path.basename(carpeta)})\n", NOTA + "\n"]
    vistas = [r["id_modelo"] for r in regs if r.get("id_modelo") and r["id_modelo"] not in ORDEN]
    for casa in ORDEN + sorted(set(vistas), key=vistas.index):
        for r in regs:
            if r.get("id_modelo") == casa and (r.get("razonamiento") or "").strip():
                rz = r["razonamiento"].strip()
                if rz.startswith("[no guardado"):
                    out.append(f"\n**{casa}**: {rz.strip('[]')}.\n")
                    continue
                rep = f", rep {r['parte']}" if r.get("parte") not in (None, 1) else ""
                out.append(f"\n**{casa}** ({len(rz.split())} palabras, modo {r.get('razonamiento_pedido')}{rep}):\n\n> " + rz.replace("\n", "\n> ") + "\n")
    destino = os.path.join(carpeta, "razonamientos.md")
    open(destino, "w", encoding="utf-8").write("\n".join(out))
    print(f"{destino}: {len(' '.join(out).split())} palabras")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sondeo", default="*")
    ap.add_argument("--proyeccion", action="store_true", help="en vez de los sondeos, las corridas de corridas/proyeccion")
    args = ap.parse_args()
    if args.proyeccion:
        for carpeta in sorted(glob.glob("corridas/proyeccion/*/*")):
            if os.path.isdir(carpeta):
                escribir_proyeccion(carpeta)
        return
    for carpeta in sorted(glob.glob(f"corridas/sondeos/{args.sondeo}/2*")):
        if os.path.exists(os.path.join(carpeta, "resumen.json")):
            escribir(carpeta)


if __name__ == "__main__":
    main()
