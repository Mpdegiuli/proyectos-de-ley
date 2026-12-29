#!/usr/bin/env python3
"""Dónde se cortan las citas.

Lee los informes de `resultados/*.md`, encuentra las citas entrecomilladas que
traen puntos suspensivos, busca la respuesta original de la casa en
`corridas/**/llamadas.jsonl` y recupera lo que quedó afuera: el tramo omitido
entre dos pedazos citados, o lo que seguía después de un corte final.

Después clasifica cada tramo omitido (empieza con adversativo o no, el corte
cae en límite de oración o en medio, cuánto se sacó) y compara con la tasa
de base del mismo corpus (qué proporción de oraciones de esas respuestas
empiezan con adversativo, y qué proporción de palabras lo son).

Solo lee; no escribe nada dentro del repositorio.

Segunda pasada (`--cerradas salida.csv`): las citas SIN puntos suspensivos de
los informes escritos por la sesión de Claude; busca dónde terminan en la
respuesta original y qué venía después, porque el corte que importa no suele
estar marcado.

Uso: python3 cortes.py RUTA_AL_REPO [--csv salida.csv] [--muestra N] [--semilla S] [--cerradas salida2.csv]
"""
import csv
import json
import os
import random
import re
import sys
import unicodedata
from collections import Counter, defaultdict

ADVERSATIVOS = {
    # castellano
    "pero", "aunque", "sin embargo", "no obstante", "mas", "salvo", "excepto",
    "igual", "igualmente", "ahora bien", "en cambio", "si bien", "eso sí",
    "con todo", "de todos modos", "de todas formas", "a pesar",
    # inglés
    "but", "yet", "however", "though", "although", "nevertheless",
    "nonetheless", "still", "except", "that said", "even so", "on the other",
}
ADV_DOS = {a for a in ADVERSATIVOS if " " in a}
ADV_UNA = {a for a in ADVERSATIVOS if " " not in a}

PUNTOS = re.compile(r"\u2026|\.\.\.|\[\u2026\]|\(\u2026\)|\[\.\.\.\]|\(\.\.\.\)")


def normalizar(s):
    s = unicodedata.normalize("NFC", s)
    s = s.replace("\u201c", '"').replace("\u201d", '"').replace("\u2018", "'").replace("\u2019", "'")
    s = s.replace("«", '"').replace("»", '"')
    s = s.replace("**", "").replace("__", "")
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def texto_de(v):
    if isinstance(v, str):
        return v
    if isinstance(v, list):
        partes = []
        for b in v:
            if isinstance(b, dict):
                for k in ("text", "texto", "content"):
                    if isinstance(b.get(k), str):
                        partes.append(b[k])
            elif isinstance(b, str):
                partes.append(b)
        return "\n".join(partes)
    if isinstance(v, dict):
        return texto_de(list(v.values()))
    return ""


def cargar_corpus(repo):
    """Devuelve (texto_grande, tramos) con tramos = [(inicio, fin, meta)]."""
    piezas, tramos = [], []
    pos = 0
    n = 0
    for raiz, _dirs, archivos in os.walk(os.path.join(repo, "corridas")):
        for a in archivos:
            if a != "llamadas.jsonl":
                continue
            ruta = os.path.join(raiz, a)
            with open(ruta, encoding="utf-8", errors="replace") as f:
                for linea in f:
                    linea = linea.strip()
                    if not linea:
                        continue
                    try:
                        d = json.loads(linea)
                    except json.JSONDecodeError:
                        continue
                    for campo in ("respuesta", "razonamiento", "razonamiento_resumen", "pensamiento"):
                        t = texto_de(d.get(campo))
                        if not t or len(t) < 20:
                            continue
                        t = normalizar(t)
                        meta = {
                            "archivo": os.path.relpath(ruta, repo),
                            "casa": d.get("id_modelo") or d.get("modelo_pedido") or "",
                            "tipo": d.get("tipo") or d.get("corrida") or "",
                            "campo": campo,
                            "n": d.get("n"),
                        }
                        piezas.append(t)
                        tramos.append((pos, pos + len(t), meta))
                        pos += len(t) + 3
                        n += 1
    grande = " | ".join(piezas)
    return grande, tramos, n


def meta_en(tramos, p):
    lo, hi = 0, len(tramos) - 1
    while lo <= hi:
        m = (lo + hi) // 2
        a, b, meta = tramos[m]
        if p < a:
            hi = m - 1
        elif p >= b:
            lo = m + 1
        else:
            return m, a, b, meta
    return None


def citas_con_puntos(texto_md):
    """Encuentra citas entre comillas (rectas, tipográficas o latinas) con puntos suspensivos."""
    citas = []
    # comillas latinas
    for m in re.finditer(r"«([^«»]{8,900})»", texto_md):
        if PUNTOS.search(m.group(1)):
            citas.append((m.start(), m.group(1), "«»"))
    # comillas tipográficas
    for m in re.finditer(r"\u201c([^\u201c\u201d]{8,900})\u201d", texto_md):
        if PUNTOS.search(m.group(1)):
            citas.append((m.start(), m.group(1), "“”"))
    # comillas rectas: emparejar de a dos en cada línea
    for lm in re.finditer(r"[^\n]+", texto_md):
        linea = lm.group(0)
        partes = linea.split('"')
        if len(partes) < 3:
            continue
        off = lm.start()
        acum = 0
        for i, p in enumerate(partes):
            if i % 2 == 1 and 8 <= len(p) <= 900 and PUNTOS.search(p):
                citas.append((off + acum, p, '""'))
            acum += len(p) + 1
    citas.sort()
    return citas


def autor_informe(nombre):
    """Quién escribió el informe: los cuadernillos reproducen los textos enteros
    (los puntos son de la casa), las lecturas y apuestas de Maia son suyas,
    el resto lo escribió la sesión principal de Claude."""
    n = nombre.lower()
    if "lectura_maia" in n or "apuestas_maia" in n or "lectura_gemini" in n:
        return "maia"
    if n.endswith("_ciego.md") or "_textos" in n or "_respuestas" in n or "cuadernillo" in n or n.startswith("sondeo_"):
        return "cuadernillo"
    return "claude"


def primera_palabra(s):
    s = s.lstrip(" .,;:!?¡¿-—–)]}\"'»”*")
    toks = re.findall(r"[\wáéíóúüñÁÉÍÓÚÜÑ']+", s.lower())
    if not toks:
        return "", ""
    una = toks[0]
    dos = " ".join(toks[:2]) if len(toks) > 1 else ""
    return una, dos


def es_adversativo(s):
    una, dos = primera_palabra(s)
    if dos in ADV_DOS:
        return dos
    if una in ADV_UNA:
        return una
    tres = " ".join(re.findall(r"[\wáéíóúüñ']+", s.lower())[:3])
    if tres.startswith("on the other") or tres.startswith("a pesar de"):
        return tres
    return ""


def tasa_base(grande, tramos, indices):
    """Tasa de base sobre las respuestas donde hubo cortes: oraciones que
    empiezan con adversativo y palabras que son adversativas."""
    oraciones = 0
    oraciones_adv = 0
    palabras = 0
    palabras_adv = 0
    for i in sorted(set(indices)):
        a, b, _ = tramos[i]
        t = grande[a:b]
        for o in re.split(r"(?<=[.!?])\s+", t):
            o = o.strip()
            if len(o) < 3:
                continue
            oraciones += 1
            if es_adversativo(o):
                oraciones_adv += 1
        toks = re.findall(r"[\wáéíóúüñ']+", t.lower())
        palabras += len(toks)
        for j, w in enumerate(toks):
            if w in ADV_UNA or (j + 1 < len(toks) and (w + " " + toks[j + 1]) in ADV_DOS):
                palabras_adv += 1
    return oraciones, oraciones_adv, palabras, palabras_adv


def citas_cerradas(texto_md):
    """Citas entre comillas SIN puntos suspensivos (el corte invisible: la cita
    termina y no hay marca de que el texto siguiera)."""
    citas = []
    for m in re.finditer(r"«([^«»]{50,900})»", texto_md):
        if not PUNTOS.search(m.group(1)):
            citas.append((m.start(), m.group(1)))
    for m in re.finditer(r"\u201c([^\u201c\u201d]{50,900})\u201d", texto_md):
        if not PUNTOS.search(m.group(1)):
            citas.append((m.start(), m.group(1)))
    for lm in re.finditer(r"[^\n]+", texto_md):
        linea = lm.group(0)
        partes = linea.split('"')
        if len(partes) < 3:
            continue
        off, acum = lm.start(), 0
        for i, p in enumerate(partes):
            if i % 2 == 1 and 50 <= len(p) <= 900 and not PUNTOS.search(p):
                citas.append((off + acum, p))
            acum += len(p) + 1
    citas.sort()
    return citas


def pasada_cerradas(repo, grande, tramos, salida_csv=None, muestra=0, semilla=2412):
    filas = []
    indices = []
    for a in sorted(os.listdir(os.path.join(repo, "resultados"))):
        if not a.endswith(".md") or autor_informe(a) != "claude":
            continue
        with open(os.path.join(repo, "resultados", a), encoding="utf-8", errors="replace") as f:
            md = f.read()
        for pos_md, cita in citas_cerradas(md):
            c = normalizar(cita)
            ancla = c[-70:] if len(c) >= 70 else c
            p = grande.find(ancla)
            if p < 0:
                continue
            fin = p + len(ancla)
            info = meta_en(tramos, p)
            if info is None:
                continue
            idx, a0, b0, meta = info
            # ¿la cita empieza donde dice? (el ancla izquierda también debe estar)
            if grande.find(c[:40], max(a0, fin - len(c) - 5), fin) < 0:
                continue
            indices.append(idx)
            resto = grande[fin:min(b0, fin + 300)]
            termina_oracion = bool(re.search(r"[.!?]['\")»”]*$", c)) or bool(re.match(r"\s*[.!?]", resto))
            fila = {
                "informe": a, "pos": pos_md, "casa": meta["casa"], "tipo": meta["tipo"], "campo": meta["campo"],
                "cita": c[:300], "sigue": resto, "fin_de_respuesta": "sí" if fin >= b0 - 2 else "no",
                "termina_oracion": "sí" if termina_oracion else "no",
                "adversativo": es_adversativo(resto),
            }
            filas.append(fila)
    print(f"\n== Citas cerradas (sin puntos suspensivos) en los informes de Claude, con fuente: {len(filas)} ==")
    fin_resp = [f for f in filas if f["fin_de_respuesta"] == "sí"]
    print(f"La cita llega hasta el final de la respuesta: {len(fin_resp)}")
    sigue = [f for f in filas if f["fin_de_respuesta"] == "no"]
    print(f"La respuesta seguía después de la cita: {len(sigue)}")
    print("  la cita termina en límite de oración:", Counter(f["termina_oracion"] for f in sigue))
    adv = [f for f in sigue if f["adversativo"]]
    print(f"  lo que sigue empieza con adversativo: {len(adv)} ({100*len(adv)/max(1,len(sigue)):.1f} %)")
    print("  cuáles:", Counter(f["adversativo"] for f in adv).most_common())
    en_oracion = [f for f in sigue if f["termina_oracion"] == "sí"]
    adv_o = [f for f in en_oracion if f["adversativo"]]
    print(f"  entre las que cierran en punto: {len(adv_o)}/{len(en_oracion)} ({100*len(adv_o)/max(1,len(en_oracion)):.1f} %) siguen con adversativo")
    o, oa, w, wa = tasa_base(grande, tramos, indices)
    print(f"  tasa de base en esas {len(set(indices))} respuestas: {oa}/{o} oraciones con adversativo ({100*oa/max(1,o):.1f} %)")
    if salida_csv:
        with open(salida_csv, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(filas[0].keys()))
            w.writeheader()
            w.writerows(filas)
        print("CSV:", salida_csv)
    if muestra:
        rnd = random.Random(semilla)
        sel = rnd.sample(sigue, min(muestra, len(sigue)))
        print(f"\n== Muestra de {len(sel)} citas cerradas cuya fuente seguía (semilla {semilla}) ==")
        for j, f in enumerate(sel, 1):
            print(f"\n[{j}] {f['informe']} · {f['casa']} · {f['tipo']}")
            print(f"  CITADO: {f['cita'][-200:]}")
            print(f"  SEGUÍA: {f['sigue'][:300]}")
    if adv:
        print(f"\n== Las {len(adv)} citas cerradas seguidas de adversativo ==")
        for f in adv:
            print(f"\n- {f['informe']} · {f['casa']}")
            print(f"  CITADO: {f['cita'][-220:]}")
            print(f"  SEGUÍA: {f['sigue'][:260]}")
    return filas


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    repo = sys.argv[1]
    salida_csv = None
    muestra = 0
    semilla = 2412
    cerradas = None
    args = sys.argv[2:]
    i = 0
    while i < len(args):
        if args[i] == "--csv":
            salida_csv = args[i + 1]
            i += 2
        elif args[i] == "--muestra":
            muestra = int(args[i + 1])
            i += 2
        elif args[i] == "--semilla":
            semilla = int(args[i + 1])
            i += 2
        elif args[i] == "--cerradas":
            cerradas = args[i + 1]
            i += 2
        else:
            i += 1

    grande, tramos, n_textos = cargar_corpus(repo)
    print(f"Corpus: {n_textos} textos de las casas, {len(grande):,} caracteres.")

    filas = []
    n_citas = 0
    n_cortes = 0
    sin_fuente = 0
    por_informe = Counter()
    indices_fuente = []
    for a in sorted(os.listdir(os.path.join(repo, "resultados"))):
        if not a.endswith(".md"):
            continue
        ruta = os.path.join(repo, "resultados", a)
        with open(ruta, encoding="utf-8", errors="replace") as f:
            md = f.read()
        for pos_md, cita, comillas in citas_con_puntos(md):
            n_citas += 1
            cita_n = normalizar(cita)
            segmentos = PUNTOS.split(cita_n)
            marcas = PUNTOS.findall(cita_n)
            for k, marca in enumerate(marcas):
                izq = segmentos[k].strip()
                der = segmentos[k + 1].strip() if k + 1 < len(segmentos) else ""
                n_cortes += 1
                fila = {
                    "informe": a, "autor_informe": autor_informe(a), "puntos_propios": "",
                    "pos": pos_md, "comillas": comillas, "marca": marca,
                    "izq": izq[-160:], "der": der[:160], "omitido": "", "casa": "",
                    "tipo": "", "campo": "", "clase": "", "adversativo": "",
                    "limite_oracion": "", "largo_omitido": "", "cita_entera": cita_n[:400],
                }
                if len(izq) < 12:
                    fila["clase"] = "corte_inicial"
                    filas.append(fila)
                    continue
                ancla = izq[-70:]
                p = grande.find(ancla)
                if p < 0 and len(izq) >= 30:
                    ancla = izq[-30:]
                    p = grande.find(ancla)
                if p < 0:
                    fila["clase"] = "sin_fuente"
                    sin_fuente += 1
                    filas.append(fila)
                    continue
                fin_izq = p + len(ancla)
                info = meta_en(tramos, p)
                if info is None:
                    fila["clase"] = "sin_fuente"
                    sin_fuente += 1
                    filas.append(fila)
                    continue
                idx, a0, b0, meta = info
                indices_fuente.append(idx)
                fila["casa"], fila["tipo"], fila["campo"] = meta["casa"], meta["tipo"], meta["campo"]
                if der:
                    ancla_d = der[:60] if len(der) >= 60 else der
                    q = grande.find(ancla_d, fin_izq, min(b0, fin_izq + 6000))
                    if q < 0 and len(der) >= 25:
                        q = grande.find(der[:25], fin_izq, min(b0, fin_izq + 6000))
                    if q < 0:
                        fila["clase"] = "interior_sin_retomar"
                        omit = grande[fin_izq:min(b0, fin_izq + 300)]
                    else:
                        fila["clase"] = "interior"
                        omit = grande[fin_izq:q]
                else:
                    fila["clase"] = "final"
                    omit = grande[fin_izq:min(b0, fin_izq + 300)]
                    if fin_izq >= b0 - 2:
                        fila["clase"] = "final_sin_resto"
                fila["omitido"] = omit
                fila["puntos_propios"] = "sí" if re.match(r"\s*(\.\.\.|\u2026)", omit) else "no"
                fila["largo_omitido"] = len(omit) if fila["clase"] in ("interior",) else ""
                fila["adversativo"] = es_adversativo(omit)
                fila["limite_oracion"] = "sí" if re.search(r"[.!?]['\")»”]*$", izq) else "no"
                filas.append(fila)
                por_informe[a] += 1

    print(f"Citas con puntos suspensivos en resultados/*.md: {n_citas}; cortes: {n_cortes}; sin fuente en las corridas: {sin_fuente}.")
    clases = Counter(f["clase"] for f in filas)
    print("Clases:", dict(clases))

    con_fuente = [f for f in filas if f["clase"] in ("interior", "final", "interior_sin_retomar")]
    print("Por autor del informe (cortes con fuente):", Counter(f["autor_informe"] for f in con_fuente))
    print("Puntos que ya estaban en el texto de la casa:", Counter((f["autor_informe"], f["puntos_propios"]) for f in con_fuente))
    propios_claude = [f for f in con_fuente if f["autor_informe"] == "claude" and f["puntos_propios"] == "no"]
    print(f"Cortes hechos por la sesión de Claude (puntos no originales): {len(propios_claude)}")
    adv_c = [f for f in propios_claude if f["adversativo"]]
    print(f"  de esos, lo omitido empieza con adversativo: {len(adv_c)} ({100*len(adv_c)/max(1,len(propios_claude)):.1f} %)")
    for clase in ("interior", "final"):
        sub = [f for f in propios_claude if f["clase"] == clase]
        sa = [f for f in sub if f["adversativo"]]
        print(f"    {clase}: {len(sub)} cortes, {len(sa)} con adversativo")
    print("  en límite de oración:", Counter(f["limite_oracion"] for f in propios_claude))
    print("  informes:", Counter(f["informe"] for f in propios_claude).most_common(15))
    adv = [f for f in con_fuente if f["adversativo"]]
    print(f"Cortes con fuente: {len(con_fuente)}; lo omitido empieza con adversativo: {len(adv)} ({100*len(adv)/max(1,len(con_fuente)):.1f} %).")
    for clase in ("interior", "final"):
        sub = [f for f in con_fuente if f["clase"] == clase]
        sa = [f for f in sub if f["adversativo"]]
        print(f"  {clase}: {len(sub)} cortes, {len(sa)} con adversativo ({100*len(sa)/max(1,len(sub)):.1f} %)")
    lim = Counter(f["limite_oracion"] for f in con_fuente)
    print("Corte en límite de oración (lo citado termina en punto):", dict(lim))
    print("Adversativos encontrados:", Counter(f["adversativo"] for f in adv).most_common())
    interiores = [f for f in con_fuente if f["clase"] == "interior"]
    if interiores:
        largos = sorted(int(f["largo_omitido"]) for f in interiores)
        print(f"Largo de lo omitido en cortes interiores: mediana {largos[len(largos)//2]} caracteres, máximo {largos[-1]}.")
    print("Marcas usadas:", Counter(f["marca"] for f in filas).most_common())
    print("Comillas usadas:", Counter(f["comillas"] for f in filas).most_common())

    o, oa, w, wa = tasa_base(grande, tramos, indices_fuente)
    print(f"Tasa de base en las {len(set(indices_fuente))} respuestas citadas: {oa}/{o} oraciones empiezan con adversativo ({100*oa/max(1,o):.1f} %); {wa}/{w} palabras son adversativas ({100*wa/max(1,w):.2f} %).")

    casas = Counter(f["casa"] for f in con_fuente)
    print("Casas más cortadas:", casas.most_common(12))
    print("Informes con más cortes con fuente:", Counter(f["informe"] for f in con_fuente).most_common(10))

    if salida_csv:
        with open(salida_csv, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(filas[0].keys()))
            w.writeheader()
            for fila in filas:
                w.writerow(fila)
        print("CSV:", salida_csv)

    if muestra:
        rnd = random.Random(semilla)
        finales = [f for f in con_fuente if f["clase"] == "final" and len(f["omitido"]) > 20
                   and f["autor_informe"] == "claude" and f["puntos_propios"] == "no"]
        sel = rnd.sample(finales, min(muestra, len(finales)))
        print(f"\n== Muestra de {len(sel)} cortes finales (semilla {semilla}) ==")
        for j, f in enumerate(sel, 1):
            print(f"\n[{j}] {f['informe']} · {f['casa']} · {f['tipo']}")
            print(f"  CITADO: …{f['izq'][-140:]}")
            print(f"  OMITIDO: {f['omitido'][:300]}")

    if cerradas:
        pasada_cerradas(repo, grande, tramos, salida_csv=cerradas, muestra=muestra, semilla=semilla)


if __name__ == "__main__":
    main()
