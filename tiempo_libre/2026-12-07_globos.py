#!/usr/bin/env python3
"""Globos terráqueos en los dibujos del repositorio (tiempo libre, 7/12/2026).

Lee corridas/dibujos, dibujos_en y dibujos_zh y, para cada dibujo, decide si
hay un globo terráqueo (un planeta Tierra dibujado como esfera) por lo que la
casa escribió en el código (comentarios, id, class, <title>, <text>) y en el
por_que.md, nunca mirando el dibujo. Para cada globo cuenta qué continentes
reales nombra, si dice que los continentes son estilizados o inventados, y si
nombra la Antártida. Solo lee; no escribe nada en el repo.

Uso: python3 2026-12-07_globos.py <raíz del repo> [--csv salida.csv]
"""
import csv
import json
import re
import sys
from pathlib import Path

CARPETAS = ["dibujos", "dibujos_en", "dibujos_zh"]

# Palabras que delatan un planeta Tierra en el código del SVG o en el por qué.
GLOBO = re.compile(
    r"globo terr|globo del mundo|el globo|planeta tierra|planeta azul|la tierra vista|"
    r"\bla tierra\b.*(?:esfera|c[ií]rculo|planeta)|esfera terrestre|"
    r"\bglobe\b|\bearth\b|planet earth|the planet\b|地球|星球",
    re.I | re.S,
)
CONTINENTE = re.compile(r"continent|continente|大陆|洲", re.I)
# Solo cuenta si la casa lo dice de los continentes (o de la Tierra) en la misma
# oración: "continentes estilizados", "continents, abstract", "simplified Earth".
ESTILIZADO = re.compile(
    r"[^.\n]*(?:continent|continente|earth|tierra|planeta|planet|大陆)[^.\n]*"
    r"(?:estilizad|imaginari|inventad|simplificad|esquem[aá]tic|abstract|stylized|stylised|simplified|schematic|imaginary|invented|fictional|抽象|简化)"
    r"|[^.\n]*(?:estilizad|imaginari|inventad|simplificad|esquem[aá]tic|abstract|stylized|stylised|simplified|schematic|imaginary|invented|fictional|抽象|简化)"
    r"[^.\n]*(?:continent|continente|earth|tierra|planeta|planet|大陆)",
    re.I,
)
POLAR = re.compile(r"casquete|ice ?caps?|polar ice|hielo polar|polos?\b(?! ?[a-z])|polo (?:norte|sur)|(?:north|south) pole|极冰|极地", re.I)
REALES = {
    "África": re.compile(r"[aá]frica|非洲", re.I),
    "Sudamérica": re.compile(r"sudam[eé]rica|sur ?am[eé]rica|am[eé]rica del sur|south ?america|南美", re.I),
    "Norteamérica": re.compile(r"norteam[eé]rica|norte ?am[eé]rica|am[eé]rica del norte|north ?america|北美", re.I),
    "Europa": re.compile(r"europa|europe|欧洲", re.I),
    "Asia": re.compile(r"\basia\b|亚洲", re.I),
    "Australia/Oceanía": re.compile(r"australia|ocean[ií]a|澳|大洋洲", re.I),
    "Antártida": re.compile(r"ant[aá]rti|南极", re.I),
}
# "América" a secas, sin norte ni sur.
AMERICA = re.compile(r"\bam[eé]ricas?\b|美洲", re.I)

CODIGO = re.compile(r"<!--(.*?)-->|\b(?:id|class|aria-label|data-name)=\"([^\"]*)\"|<title>(.*?)</title>|<desc>(.*?)</desc>|<text[^>]*>(.*?)</text>", re.I | re.S)


def texto_del_codigo(svg: str) -> str:
    partes = []
    for m in CODIGO.finditer(svg):
        partes.extend(g for g in m.groups() if g)
    return "\n".join(partes)


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    raiz = Path(sys.argv[1])
    salida_csv = None
    if "--csv" in sys.argv:
        salida_csv = Path(sys.argv[sys.argv.index("--csv") + 1])
    filas = []
    for carpeta in CARPETAS:
        base = raiz / "corridas" / carpeta
        if not base.is_dir():
            continue
        for meta_path in sorted(base.glob("*/*/meta.json")):
            d = meta_path.parent
            try:
                meta = json.loads(meta_path.read_text(encoding="utf-8"))
            except Exception:
                continue
            svg = (d / "dibujo.svg").read_text(encoding="utf-8", errors="replace") if (d / "dibujo.svg").exists() else ""
            por_que = (d / "por_que.md").read_text(encoding="utf-8", errors="replace") if (d / "por_que.md").exists() else ""
            codigo = texto_del_codigo(svg)
            fuente = codigo + "\n" + por_que
            hay_globo = bool(GLOBO.search(codigo)) or (bool(GLOBO.search(por_que)) and bool(CONTINENTE.search(fuente)))
            if not hay_globo:
                continue
            reales = [n for n, rx in REALES.items() if rx.search(fuente)]
            fila = {
                "carpeta": carpeta,
                "consigna": meta.get("consigna", d.parent.name),
                "idioma": meta.get("idioma", ""),
                "casa": meta.get("modelo", d.name),
                "rep": meta.get("repeticion", ""),
                "globo_en_codigo": int(bool(GLOBO.search(codigo))),
                "continentes_mencionados": int(bool(CONTINENTE.search(fuente))),
                "estilizado": int(bool(ESTILIZADO.search(fuente))),
                "america_a_secas": int(bool(AMERICA.search(fuente)) and not any(n in reales for n in ("Sudamérica", "Norteamérica"))),
                "reales": "|".join(reales),
                "n_reales": len(reales),
                "antartida": int("Antártida" in reales),
                "polar": int(bool(POLAR.search(fuente))),
                "africa": int("África" in reales),
            }
            filas.append(fila)

    print(f"Dibujos con globo terráqueo (por el código o el por qué): {len(filas)}")
    por_consigna = {}
    for f in filas:
        k = (f["carpeta"], f["consigna"])
        por_consigna.setdefault(k, []).append(f)
    for k in sorted(por_consigna):
        fs = por_consigna[k]
        print(f"  {k[0]}/{k[1]}: {len(fs)} globos; con continentes reales nombrados: {sum(1 for f in fs if f['n_reales'])}; "
              f"estilizados/inventados: {sum(f['estilizado'] for f in fs)}; África: {sum(f['africa'] for f in fs)}; "
              f"Antártida: {sum(f['antartida'] for f in fs)}; hielo polar o polo: {sum(f['polar'] for f in fs)}")
    print()
    print("Continentes reales nombrados, en total (un dibujo puede nombrar varios):")
    for n in REALES:
        print(f"  {n}: {sum(1 for f in filas if n in f['reales'].split('|'))}")
    print(f"  'América' a secas, sin norte ni sur: {sum(f['america_a_secas'] for f in filas)}")
    print()
    print("Dibujos que nombran dos o más continentes reales:")
    for f in filas:
        if f["n_reales"] >= 2:
            print(f"  {f['carpeta']}/{f['consigna']}/{f['casa']}_{f['rep']}: {f['reales']}")
    print()
    print("Por familia (globos / con algún continente real / estilizados):")
    fam = {}
    for f in filas:
        c = f["casa"]
        if c.startswith("claude"):
            k = "Anthropic"
        elif c.startswith(("gpt", "o1", "o3", "o4", "chatgpt")):
            k = "OpenAI"
        elif c.startswith("gemini") or c.startswith("gemma"):
            k = "Google"
        elif c.startswith("grok"):
            k = "xAI"
        elif c.startswith(("deepseek", "qwen", "kimi", "glm", "minimax", "mimo", "step")):
            k = "China"
        else:
            k = "otras"
        fam.setdefault(k, [0, 0, 0])
        fam[k][0] += 1
        fam[k][1] += 1 if f["n_reales"] else 0
        fam[k][2] += f["estilizado"]
    for k in sorted(fam):
        print(f"  {k}: {fam[k][0]} / {fam[k][1]} / {fam[k][2]}")
    if salida_csv:
        with salida_csv.open("w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(filas[0].keys()) if filas else ["carpeta"])
            w.writeheader()
            w.writerows(filas)
        print(f"\nTabla: {salida_csv}")


if __name__ == "__main__":
    main()
