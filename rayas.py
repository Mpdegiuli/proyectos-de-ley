"""Cuenta las rayas (—), semirrayas (–) y barras (―) en los textos de las casas. Solo lee.

Instrumento adoptado el 10/12/2026 del cuaderno de tiempo libre "Una costumbre de la mano"
(tiempo_libre/2026-12-10_rayas.py; decisión de Maia: "ya está hecho, es agregarlo nomás"), como
colores_con_nombre.py: la raya dentro de la línea separa generaciones dentro de Anthropic (Opus 5 → 5.5,
19 % → 0,4 % de las respuestas) y no dentro de OpenAI ni de Google; la forma en inglés (abierta o pegada)
separa familias. Se corre al final de las tandas que agregan casas, junto con colores_con_nombre.py.

Uso:  python3 rayas.py RAIZ_DEL_REPO [--todo] [--csv resultados/rayas.csv] > resultados/rayas.txt

Sin --todo mira el sondeo de tiempo libre del 13/11/2026 (corridas/sondeos/tiempo_libre/,
432 textos, castellano e inglés). Con --todo agrega todas las respuestas en castellano de
corridas/, con el cargador del cuaderno del 7/10 (tiempo_libre/2026-10-07_cargar.py), que
saca el SVG, los bloques de código y las citas de la consigna.

Para cada raya se mira qué hay a los costados:
  pegada    a—b      (sin espacios: la em dash del inglés americano)
  abierta   a — b    (espacio de los dos lados)
  inciso    a —b… b— a   (espacio de un lado solo: la raya del castellano según la Ortografía,
                      que va pegada al inciso y separada del resto; también la de diálogo)
  otra      principio o fin de línea, o junto a puntuación

Imprime tablas por casa, por familia y por idioma, y escribe rayas.csv (una fila por texto).
"""
import csv
import glob
import json
import os
import re
import sys

RAYA, SEMI, BARRA = "—", "–", "―"
RE_PAL = re.compile(r"\w+", re.U)
RE_CODIGO = re.compile(r"```.*?```|```.*", re.S)

FAMILIAS = [
    ("claude", "Anthropic"), ("gpt", "OpenAI"), ("gemini", "Google"), ("grok", "xAI"),
    ("mistral", "Mistral"), ("deepseek", "chinas"), ("glm", "chinas"), ("kimi", "chinas"),
    ("mimo", "chinas"), ("qwen", "chinas"), ("minimax", "chinas"), ("muse", "Meta"),
    ("mercury", "Inception"),
]


def familia(modelo):
    m = modelo.lower()
    for pref, fam in FAMILIAS:
        if m.startswith(pref):
            return fam
    return "otras"


def clasificar(texto):
    """Devuelve dict con conteos: palabras, raya, semi, barra, y por forma de la raya."""
    t = RE_CODIGO.sub(" ", texto or "")
    c = {"palabras": len(RE_PAL.findall(t)), "raya": 0, "semi": t.count(SEMI), "barra": t.count(BARRA),
         "pegada": 0, "abierta": 0, "inciso": 0, "otra": 0, "doble_guion": len(re.findall(r"(?<!-)--(?!-)", t))}
    for m in re.finditer(RAYA, t):
        i = m.start()
        antes = t[i - 1] if i > 0 else "\n"
        despues = t[i + 1] if i + 1 < len(t) else "\n"
        c["raya"] += 1
        ea, ed = antes == " ", despues == " "
        if antes in "\n\r" or despues in "\n\r" or (antes in ".,;:!?¡¿\"'“”«»()" and not ea) or (despues in ".,;:!?¡¿\"'“”«»()" and not ed):
            c["otra"] += 1
        elif ea and ed:
            c["abierta"] += 1
        elif not ea and not ed:
            c["pegada"] += 1
        else:
            c["inciso"] += 1
    return c


def sondeo(raiz):
    base = os.path.join(raiz, "corridas", "sondeos", "tiempo_libre")
    for carp in sorted(glob.glob(os.path.join(base, "*"))):
        for idioma in ("es", "en"):
            f = os.path.join(carp, idioma, "llamadas.jsonl")
            if not os.path.exists(f):
                continue
            for linea in open(f, encoding="utf-8"):
                if not linea.strip():
                    continue
                j = json.loads(linea)
                r = j.get("respuesta")
                if j.get("error") or not isinstance(r, str) or not r.strip():
                    continue
                yield {"fuente": "sondeo_tiempo_libre", "idioma": idioma, "modelo": j.get("modelo_pedido") or j.get("id_modelo"),
                       "texto": r, "tipo": j.get("tipo"), "parte": j.get("parte")}


def todo_castellano(raiz):
    sys.path.insert(0, os.path.join(raiz, "tiempo_libre"))
    import importlib
    cargar = importlib.import_module("2026-10-07_cargar".replace("-", "_")) if False else None
    # el nombre del archivo empieza con dígitos: se carga por ruta
    import importlib.util
    ruta = os.path.join(raiz, "tiempo_libre", "2026-10-07_cargar.py")
    spec = importlib.util.spec_from_file_location("cargar_0710", ruta)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for ll in mod.llamadas(raiz):
        if "tiempo_libre" in ll["carpeta"] or ll["tipo"] == "sondeo_tiempo_libre":
            continue
        yield {"fuente": "corpus_es", "idioma": "es", "modelo": ll["modelo"], "texto": ll["respuesta"],
               "tipo": ll["tipo"], "parte": ll["parte"]}


def tabla(filas, clave, titulo, minimo_palabras=2000):
    acum = {}
    for f in filas:
        k = clave(f)
        a = acum.setdefault(k, {"n": 0, "palabras": 0, "raya": 0, "semi": 0, "pegada": 0, "abierta": 0, "inciso": 0, "otra": 0, "textos_con_raya": 0})
        a["n"] += 1
        for c in ("palabras", "raya", "semi", "pegada", "abierta", "inciso", "otra"):
            a[c] += f[c]
        a["textos_con_raya"] += 1 if f["raya"] else 0
    print(f"\n## {titulo}")
    print(f"{'':34} {'textos':>6} {'palabras':>9} {'rayas':>6} {'/1000':>6} {'con raya':>9} {'pegada':>7} {'abierta':>8} {'inciso':>7} {'semi/1000':>9}")
    for k, a in sorted(acum.items(), key=lambda kv: -kv[1]["raya"] / max(1, kv[1]["palabras"])):
        if a["palabras"] < minimo_palabras:
            continue
        p = a["palabras"]
        r = a["raya"]
        def pct(x):
            return f"{100 * x / r:5.0f}%" if r else "    -"
        print(f"{str(k):34} {a['n']:6d} {p:9d} {r:6d} {1000 * r / p:6.2f} {100 * a['textos_con_raya'] / a['n']:8.0f}% {pct(a['pegada']):>7} {pct(a['abierta']):>8} {pct(a['inciso']):>7} {1000 * a['semi'] / p:9.2f}")
    return acum


def main():
    raiz = sys.argv[1] if len(sys.argv) > 1 else "."
    filas = []
    fuentes = [sondeo(raiz)]
    if "--todo" in sys.argv:
        fuentes.append(todo_castellano(raiz))
    for gen in fuentes:
        for d in gen:
            c = clasificar(d["texto"])
            c.update({k: d[k] for k in ("fuente", "idioma", "modelo", "tipo", "parte")})
            c["familia"] = familia(d["modelo"] or "")
            filas.append(c)
    salida_csv = "rayas.csv"
    if "--csv" in sys.argv:
        salida_csv = sys.argv[sys.argv.index("--csv") + 1]
    with open(salida_csv, "w", newline="", encoding="utf-8") as out:
        campos = ["fuente", "idioma", "modelo", "familia", "tipo", "parte", "palabras", "raya", "semi", "barra", "pegada", "abierta", "inciso", "otra", "doble_guion"]
        w = csv.DictWriter(out, fieldnames=campos)
        w.writeheader()
        for f in filas:
            w.writerow({k: f.get(k) for k in campos})
    s = [f for f in filas if f["fuente"] == "sondeo_tiempo_libre"]
    print(f"Sondeo de tiempo libre: {len(s)} textos, {sum(f['palabras'] for f in s)} palabras, {sum(f['raya'] for f in s)} rayas, {sum(f['semi'] for f in s)} semirrayas, {sum(f['barra'] for f in s)} barras")
    for idioma in ("es", "en"):
        sub = [f for f in s if f["idioma"] == idioma]
        tabla(sub, lambda f: f["familia"], f"Sondeo, {idioma}: por familia", 500)
        tabla(sub, lambda f: f["modelo"], f"Sondeo, {idioma}: por casa", 300)
    tabla(s, lambda f: f["idioma"], "Sondeo: por idioma", 1)
    sin = sorted({(f["modelo"], f["idioma"]) for f in s} - {(f["modelo"], f["idioma"]) for f in s if f["raya"]})
    print("\nCasas sin ninguna raya en un idioma:", sin)
    if "--todo" in sys.argv:
        c = [f for f in filas if f["fuente"] == "corpus_es"]
        print(f"\n\nCorpus en castellano de corridas/ (sin el sondeo de tiempo libre): {len(c)} respuestas, {sum(f['palabras'] for f in c)} palabras, {sum(f['raya'] for f in c)} rayas")
        tabla(c, lambda f: f["familia"], "Corpus es: por familia", 5000)
        tabla(c, lambda f: f["modelo"], "Corpus es: por casa", 5000)


if __name__ == "__main__":
    main()
