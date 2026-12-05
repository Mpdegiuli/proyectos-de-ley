#!/usr/bin/env python3
"""Dónde se detiene la mano: los dibujos cortados por el techo y lo que quedó en el cajón.

Lee todos los corridas/dibujos*/<consigna>/<casa>_<rep>/llamadas.jsonl (la primera llamada es el
dibujo) y meta.json, y mira tres cosas:

  1. El método de trabajo de cada casa, en las que devuelven el razonamiento crudo: cuántas escriben
     el SVG entero (<svg ... </svg>) dentro del razonamiento antes de copiarlo en limpio en la
     respuesta ("borradores"), y cuántas veces la copia en limpio es idéntica al último borrador
     (sin contar espacios). Anthropic devuelve el razonamiento resumido y OpenAI no lo devuelve, así
     que en esas casas el borrador no se puede ver: la columna dice "no se ve".
  2. Los dibujos cortados por el techo (motivo_fin "length" o "max_tokens"): cuántos se cortaron
     antes de escribir un solo carácter de respuesta (la mano no llegó a la hoja) y cuántos a mitad
     del SVG (la mano se detuvo en la hoja). Para estos últimos, cuántos elementos completos quedaron
     y qué elemento quedó abierto.
  3. Lo que quedó en el cajón: de los cortados sin respuesta, cuántos tienen en el razonamiento uno
     o más SVG completos que nunca salieron. El último borrador completo de cada uno se guarda como
     cajon_<consigna>_<casa>.svg en la carpeta que se pida con --cajon.

No es un resultado del experimento: es una lectura gratis de lo que ya está en corridas/.
Uso: python3 esbozos.py <raíz del repositorio> [--csv esbozos.csv] [--cajon carpeta]
"""
import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

from lxml import etree

RE_SVG = re.compile(r"<svg\b.*?</svg>", re.S)
RE_ELEM = re.compile(r"<(path|rect|circle|ellipse|line|polyline|polygon|text|image|use|g)\b")
RE_ULTIMO = re.compile(r"<([A-Za-z][\w:-]*)\b[^<>]*$")  # etiqueta abierta al final de un texto cortado
SUMARIO = {"anthropic"}                   # razonamiento resumido por el proveedor
SIN_RAZ = {"openai"}                      # el proveedor no devuelve razonamiento


def norm(s):
    return re.sub(r"\s+", "", s)


def parsea(svg):
    """Un borrador cuenta como SVG completo solo si es XML bien formado (sin '...' ni listas de etiquetas)."""
    try:
        etree.fromstring(svg.encode("utf-8"))
        return True
    except Exception:
        return False


def texto(x):
    if x is None:
        return ""
    if isinstance(x, str):
        return x
    return json.dumps(x, ensure_ascii=False)


def elementos_completos(svg_cortado):
    """Cuenta los elementos de dibujo cerrados antes del corte y devuelve la etiqueta que quedó abierta."""
    # elementos autocerrados o con cierre
    cerrados = len(re.findall(r"<(path|rect|circle|ellipse|line|polyline|polygon|text|image|use)\b[^>]*?/>", svg_cortado, re.S))
    cerrados += len(re.findall(r"</(text)>", svg_cortado))
    m = RE_ULTIMO.search(svg_cortado)
    abierto = m.group(1) if m else ""
    return cerrados, abierto


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("raiz")
    ap.add_argument("--csv")
    ap.add_argument("--cajon")
    a = ap.parse_args()
    raiz = Path(a.raiz)
    filas = []
    for carpeta in ("dibujos", "dibujos_en", "dibujos_zh"):
        for jl in sorted((raiz / "corridas" / carpeta).glob("*/*/llamadas.jsonl")):
            meta_p = jl.with_name("meta.json")
            if not meta_p.exists():
                continue
            meta = json.loads(meta_p.read_text(encoding="utf-8"))
            with open(jl, encoding="utf-8") as f:
                try:
                    c = json.loads(f.readline())
                except Exception:
                    continue
            if c.get("tipo") not in (None, "dibujo"):
                continue
            prov = c.get("proveedor") or ""
            casa = meta.get("modelo") or c.get("modelo_pedido") or ""
            r = texto(c.get("respuesta"))
            z = texto(c.get("razonamiento"))
            candidatos = RE_SVG.findall(z)
            borradores = [b for b in candidatos if parsea(b)]
            esqueletos = len(candidatos) - len(borradores)   # <svg>...</svg> con '...' o etiquetas sueltas: la particella
            final = RE_SVG.search(r)
            identico = bool(final and borradores and norm(final.group(0)) == norm(borradores[-1]))
            motivo = meta.get("motivo_fin") or c.get("motivo_fin") or ""
            cortado = motivo in ("length", "max_tokens")
            fila = dict(
                carpeta=carpeta, consigna=jl.parts[-3], casa=casa, rep=jl.parts[-2].rsplit("_", 1)[-1],
                proveedor=prov, motivo_fin=motivo, techo=meta.get("techo"), tokens_salida=meta.get("tokens_salida"),
                chars_respuesta=len(r), chars_razonamiento=len(z),
                razonamiento="resumido" if prov in SUMARIO else ("no" if not z else "crudo"),
                borradores=len(borradores), esqueletos=esqueletos,
                elementos_ultimo_borrador=len(RE_ELEM.findall(borradores[-1])) if borradores else 0,
                elementos_final=len(RE_ELEM.findall(final.group(0))) if final else 0,
                identico=int(identico), cortado=int(cortado),
                svg_abierto=int(cortado and "<svg" in r and "</svg>" not in r),
            )
            if fila["svg_abierto"]:
                n, abierto = elementos_completos(r[r.find("<svg"):])
                fila["elementos_antes_del_corte"] = n
                fila["etiqueta_abierta"] = abierto
            else:
                fila["elementos_antes_del_corte"] = ""
                fila["etiqueta_abierta"] = ""
            fila["ultimo_borrador"] = borradores[-1] if borradores else ""
            filas.append(fila)

    # ---------- 1. método de trabajo por casa ----------
    print("1. MÉTODO DE TRABAJO POR CASA (solo se ve en las que devuelven el razonamiento crudo)")
    print(f"{'casa':30s} {'n':>4s} {'raz':>8s} {'con borrador':>13s} {'borr./dibujo':>12s} {'copia idéntica':>15s} {'con esqueleto':>14s}")
    por_casa = defaultdict(list)
    for f in filas:
        por_casa[f["casa"]].append(f)
    for casa in sorted(por_casa):
        fs = por_casa[casa]
        n = len(fs)
        tipo = fs[0]["razonamiento"] if all(f["razonamiento"] == fs[0]["razonamiento"] for f in fs) else "mixto"
        crudo = [f for f in fs if f["razonamiento"] == "crudo"]
        if not crudo:
            print(f"{casa:30s} {n:4d} {tipo:>8s} {'no se ve':>13s}")
            continue
        con = sum(1 for f in crudo if f["borradores"])
        nb = sum(f["borradores"] for f in crudo)
        idn = sum(f["identico"] for f in crudo)
        esq = sum(1 for f in crudo if f["esqueletos"])
        print(f"{casa:30s} {n:4d} {len(crudo):>8d} {con:>5d} ({100*con/len(crudo):3.0f} %) {nb/len(crudo):12.1f} {idn:>7d} de {con:3d} {esq:>6d} ({100*esq/len(crudo):3.0f} %)")

    # ---------- 2. cortados ----------
    cort = [f for f in filas if f["cortado"]]
    sin = [f for f in cort if f["chars_respuesta"] == 0]
    medio = [f for f in cort if f["svg_abierto"]]
    otros = [f for f in cort if f not in sin and f not in medio]
    print()
    print(f"2. CORTADOS POR EL TECHO: {len(cort)} de {len(filas)} dibujos")
    print(f"   sin un solo carácter de respuesta (la mano no llegó a la hoja): {len(sin)}")
    print(f"   a mitad del SVG (la mano se detuvo en la hoja): {len(medio)}")
    print(f"   otros (respuesta sin <svg> abierto): {len(otros)}")
    cons = defaultdict(int)
    for f in cort:
        cons[f["consigna"]] += 1
    print("   por consigna:", ", ".join(f"{k} {v}" for k, v in sorted(cons.items(), key=lambda kv: -kv[1])))
    casas = defaultdict(int)
    for f in cort:
        casas[f["casa"]] += 1
    print("   por casa:", ", ".join(f"{k} {v}" for k, v in sorted(casas.items(), key=lambda kv: -kv[1])))
    print()
    print("   Los que se detuvieron en la hoja (compás 8):")
    print(f"   {'consigna':18s} {'casa':26s} {'techo':>6s} {'tokens':>6s} {'chars':>6s} {'elementos':>9s}  abierto")
    for f in sorted(medio, key=lambda f: (f["casa"], f["consigna"])):
        print(f"   {f['consigna']:18s} {f['casa']:26s} {str(f['techo']):>6s} {str(f['tokens_salida']):>6s} {f['chars_respuesta']:6d} {f['elementos_antes_del_corte']:9d}  <{f['etiqueta_abierta']}")

    # ---------- 3. el cajón ----------
    print()
    print("3. LO QUE QUEDÓ EN EL CAJÓN (cortados sin respuesta con uno o más SVG completos en el razonamiento)")
    print(f"   {'consigna':18s} {'casa':26s} {'raz. chars':>10s} {'borradores':>10s} {'esqueletos':>10s} {'elem. último':>12s}")
    cajon = [f for f in sin if f["borradores"]]
    for f in sorted(cajon, key=lambda f: (f["casa"], f["consigna"])):
        print(f"   {f['consigna']:18s} {f['casa']:26s} {f['chars_razonamiento']:10d} {f['borradores']:10d} {f['esqueletos']:10d} {f['elementos_ultimo_borrador']:12d}")
    print("   Solo esqueletos (un <svg> con '...' o con la lista de lo que iba a ir, sin un SVG que parsee):")
    for f in sorted([f for f in sin if not f["borradores"] and f["esqueletos"]], key=lambda f: (f["casa"], f["consigna"])):
        print(f"   {f['consigna']:18s} {f['casa']:26s} {f['chars_razonamiento']:10d} {0:10d} {f['esqueletos']:10d}")
    resumidos = [f for f in sin if f["razonamiento"] == "resumido"]
    sin_nada = [f for f in sin if f["razonamiento"] == "crudo" and not f["borradores"]]
    print(f"   con SVG completo en el cajón: {len(cajon)}; razonamiento crudo sin ningún SVG completo: {len(sin_nada)}; "
          f"razonamiento resumido (no se puede ver): {len(resumidos)}; sin razonamiento: {len(sin) - len(cajon) - len(sin_nada) - len(resumidos)}")
    if a.cajon:
        out = Path(a.cajon)
        out.mkdir(parents=True, exist_ok=True)
        for f in cajon:
            nombre = f"cajon_{f['consigna']}_{f['casa']}_{f['rep']}.svg"
            (out / nombre).write_text(f["ultimo_borrador"], encoding="utf-8")
        print(f"   guardados {len(cajon)} SVG en {out}/")

    if a.csv:
        campos = [k for k in filas[0].keys() if k != "ultimo_borrador"]
        with open(a.csv, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=campos)
            w.writeheader()
            for f in filas:
                w.writerow({k: f[k] for k in campos})
        print(f"\nCSV: {a.csv} ({len(filas)} filas)")


if __name__ == "__main__":
    main()
