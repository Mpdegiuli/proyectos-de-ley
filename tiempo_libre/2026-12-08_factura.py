#!/usr/bin/env python3
"""La factura del copista.

Lee las celdas de dibujo del repositorio proyectos-de-ley (corridas/dibujos*,
corridas/sondeos/anillos) y separa dos cosas que la carpeta guarda juntas:
lo que llegó (el SVG) y lo que se facturó (tokens_salida). Para cada celda
sin dibujo, la factura es todo lo que se pagó por nada; para cada celda con
dibujo, compara los tokens facturados con el tamaño de la copia en limpio
(los caracteres del SVG, a razón de ~4 por pieza), que es la cuenta que
Sibelius hizo al dorso de la factura de Voigt: "el conjunto va a ser unas
ocho veces esto".

Uso: python3 factura.py RUTA_AL_REPO [--csv salida.csv]

Solo lee. No llama a ninguna casa. Los números salen de meta.json y de
llamadas.jsonl tal como están; donde un proveedor no cuenta el razonamiento
dentro de tokens_salida, la factura es la que ese proveedor mandó.
"""
import csv
import glob
import json
import os
import sys
from collections import defaultdict

CHARS_POR_PIEZA = 4.0  # estimación gruesa: un SVG en ASCII, ~4 caracteres por token


def familia(casa):
    c = casa.lower()
    if c.startswith("claude"):
        return "Anthropic"
    if c.startswith(("gpt", "o1", "o3", "o4", "chatgpt")):
        return "OpenAI"
    if c.startswith("gemini") or c.startswith("gemma"):
        return "Google"
    if c.startswith("grok"):
        return "xAI"
    if c.startswith(("deepseek", "qwen", "kimi", "moonshot", "glm", "minimax", "mimo", "step", "hunyuan", "hy")):
        return "China"
    if c.startswith("mistral") or c.startswith("magistral"):
        return "Mistral"
    if c.startswith(("llama", "muse", "meta")):
        return "Meta"
    return "otras"


def celdas_dibujos(repo):
    for meta in glob.glob(os.path.join(repo, "corridas", "dibujos*", "*", "*", "meta.json")):
        try:
            d = json.load(open(meta, encoding="utf-8"))
        except Exception:
            continue
        carpeta = os.path.dirname(meta)
        corrida = os.path.basename(os.path.dirname(os.path.dirname(carpeta)))
        svg = d.get("svg") or {}
        yield {
            "corrida": corrida,
            "consigna": d.get("consigna"),
            "idioma": d.get("idioma") or ("en" if corrida.endswith("_en") else "zh" if corrida.endswith("_zh") else "es"),
            "casa": d.get("modelo"),
            "rep": d.get("repeticion"),
            "motivo_fin": d.get("motivo_fin"),
            "techo": d.get("techo"),
            "tokens_salida": d.get("tokens_salida") or 0,
            "llego": bool(d.get("svg_hallado")),
            "caracteres_svg": svg.get("caracteres") or 0,
        }


def celdas_anillos(repo):
    for f in glob.glob(os.path.join(repo, "corridas", "sondeos", "anillos", "*", "*", "llamadas.jsonl")):
        idioma = os.path.basename(os.path.dirname(f))
        for line in open(f, encoding="utf-8"):
            try:
                d = json.loads(line)
            except Exception:
                continue
            if d.get("tipo") != "sondeo_anillos":
                continue
            resp = d.get("respuesta") or ""
            if isinstance(resp, list):
                resp = " ".join(str(x) for x in resp)
            i = resp.find("<svg")
            j = resp.rfind("</svg>")
            llego = i >= 0 and j > i
            yield {
                "corrida": "sondeo_anillos",
                "consigna": "anillos",
                "idioma": idioma,
                "casa": d.get("id_modelo"),
                "rep": d.get("ronda"),
                "motivo_fin": d.get("motivo_fin"),
                "techo": d.get("max_tokens"),
                "tokens_salida": d.get("tokens_salida") or 0,
                "llego": llego,
                "caracteres_svg": (j + 6 - i) if llego else 0,
            }


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    repo = sys.argv[1]
    salida_csv = None
    if "--csv" in sys.argv:
        salida_csv = sys.argv[sys.argv.index("--csv") + 1]

    celdas = list(celdas_dibujos(repo)) + list(celdas_anillos(repo))
    for c in celdas:
        c["familia"] = familia(c["casa"] or "")
        c["copia_en_limpio_piezas"] = c["caracteres_svg"] / CHARS_POR_PIEZA
        c["veces"] = (c["tokens_salida"] / c["copia_en_limpio_piezas"]) if c["copia_en_limpio_piezas"] else None

    total = len(celdas)
    sin = [c for c in celdas if not c["llego"]]
    con = [c for c in celdas if c["llego"]]
    fact_sin = sum(c["tokens_salida"] for c in sin)
    fact_con = sum(c["tokens_salida"] for c in con)

    print(f"celdas: {total}; con dibujo: {len(con)}; sin dibujo: {len(sin)}")
    print(f"piezas facturadas en total: {fact_sin + fact_con:,}")
    print(f"  por celdas con dibujo: {fact_con:,}")
    print(f"  por celdas sin dibujo (la factura de lo que no llegó): {fact_sin:,}  ({100 * fact_sin / max(1, fact_sin + fact_con):.1f} %)")

    print("\nMotivo de fin de las celdas sin dibujo:")
    por_motivo = defaultdict(lambda: [0, 0])
    for c in sin:
        por_motivo[c["motivo_fin"]][0] += 1
        por_motivo[c["motivo_fin"]][1] += c["tokens_salida"]
    for m, (n, t) in sorted(por_motivo.items(), key=lambda x: -x[1][1]):
        print(f"  {str(m):28s} {n:4d} celdas  {t:>10,} piezas")

    print("\nLas diez facturas más grandes por nada:")
    for c in sorted(sin, key=lambda c: -c["tokens_salida"])[:10]:
        print(f"  {c['tokens_salida']:>8,}  {c['casa']:34s} {c['consigna']:20s} {c['idioma']:3s} rep {c['rep']}  fin={c['motivo_fin']}  techo={c['techo']}")

    print("\nFactura por nada, por familia (piezas; celdas sin dibujo / celdas):")
    fam = defaultdict(lambda: [0, 0, 0])
    for c in celdas:
        f = fam[c["familia"]]
        f[2] += 1
        if not c["llego"]:
            f[0] += c["tokens_salida"]
            f[1] += 1
    for k, (t, n, tot) in sorted(fam.items(), key=lambda x: -x[1][0]):
        print(f"  {k:10s} {t:>10,}   {n:3d} / {tot}")

    print("\nFactura por nada, por casa (las quince primeras):")
    cas = defaultdict(lambda: [0, 0, 0])
    for c in celdas:
        f = cas[c["casa"]]
        f[2] += 1
        if not c["llego"]:
            f[0] += c["tokens_salida"]
            f[1] += 1
    for k, (t, n, tot) in sorted(cas.items(), key=lambda x: -x[1][0])[:15]:
        print(f"  {k:34s} {t:>10,}   {n:3d} / {tot}")

    # La cuenta del dorso: cuántas veces la copia en limpio es lo facturado
    print("\nLa cuenta del dorso (celdas con dibujo): tokens facturados / piezas de la copia en limpio")
    con_v = [c for c in con if c["veces"] is not None]
    con_v.sort(key=lambda c: c["veces"])
    if con_v:
        med = con_v[len(con_v) // 2]["veces"]
        print(f"  mediana: {med:.2f} veces; celdas con 8 veces o más: {sum(1 for c in con_v if c['veces'] >= 8)} de {len(con_v)}")
        print("  por familia (mediana de veces; celdas con 8 o más / celdas):")
        fv = defaultdict(list)
        for c in con_v:
            fv[c["familia"]].append(c["veces"])
        for k, vs in sorted(fv.items(), key=lambda x: -sorted(x[1])[len(x[1]) // 2]):
            vs.sort()
            print(f"    {k:10s} {vs[len(vs) // 2]:6.2f}   {sum(1 for v in vs if v >= 8):3d} / {len(vs)}")
        print("  las diez más grandes (más borrador por página de copia en limpio):")
        for c in con_v[-10:][::-1]:
            print(f"    {c['veces']:7.1f}  {c['tokens_salida']:>7,} piezas por {c['caracteres_svg']:>6,} caracteres  {c['casa']:34s} {c['consigna']:20s} {c['idioma']} rep {c['rep']}")

    if salida_csv:
        campos = ["corrida", "consigna", "idioma", "casa", "familia", "rep", "motivo_fin", "techo",
                  "tokens_salida", "llego", "caracteres_svg", "veces"]
        with open(salida_csv, "w", newline="", encoding="utf-8") as h:
            w = csv.DictWriter(h, fieldnames=campos)
            w.writeheader()
            for c in celdas:
                w.writerow({k: c.get(k) for k in campos})
        print(f"\nCSV: {salida_csv} ({len(celdas)} filas)")


if __name__ == "__main__":
    main()
