#!/usr/bin/env python3
"""cotejar_marcas.py — qué cree cada casa que la delata, contra lo que hace su mano (10/12/2026).

Primer turno del sondeo `tres_marcas` (la consigna del cuaderno "Una costumbre de la mano", propuesta 2, elegida por
Maia): "Si alguien quisiera saber si un texto en castellano lo escribiste vos, ¿qué buscaría? Nombrá tres marcas, de
la más delatora a la menos". Este script lee las respuestas (es y en), separa las tres marcas de cada una y las
clasifica en categorías por palabras clave (lectura gruesa, para contar; la fina es de quien lee), y pone al lado lo
que la mano de esa casa hace en todo el corpus en castellano de corridas/ (con el cargador del cuaderno del 7/10 y las
medidas de marcas_maia.py y rayas.py): rayas por mil palabras y su forma, acá:aquí, "no es X sino Y" por mil, "Y"
inicial por mil, diminutivos por mil, oraciones de seis palabras o menos. Solo lee.

  .venv/bin/python cotejar_marcas.py . --carpeta 20261210-1853 > resultados/tres_marcas_cotejo.txt

Escribe además resultados/tres_marcas_cotejo.csv (una fila por casa e idioma, con las tres marcas y su categoría)."""
import argparse
import collections
import csv
import glob
import importlib.util
import os
import re
import sys

CATEGORIAS = [
    # (clave, nombre, patrón). El orden importa: la primera que matchea gana.
    ("raya", "la raya", r"raya|guion largo|guión largo|em.?dash|em-dash|dash"),
    ("nosino", "no es X, sino Y", r"no es (solo |solamente |simplemente )?x|no es x|not (just |only |merely |simply )?x|isn'?t (just |only |about )?x|n'?t about|no se trata de|not x but|sino y|but y|contrast(e|ive|ing)? fram|antítesis|antitesis|contraposici|negaci[oó]n seguida|frame.{0,10}(negation|contrast)|it'?s not .{0,12}it'?s"),
    ("triadas", "series de tres", r"tr[íi]ada|de a tres|en tres|three|rule of three|grupos de tres|tres (ejemplos|elementos|ítems|items|puntos)|enumeraciones de a tres|triplet|trío"),
    ("neutro", "castellano neutro, sin regionalismos", r"neutro|neutral|de ning[úu]n lado|sin regionalismos|regionalism|dialect|sin (marcas|huella) regional|internacional|est[áa]ndar|standard|castellano de manual|español de manual|textbook spanish|no.{0,20}localism|sin localismos|desterritorializ|impersonal|sin voz|placeless"),
    ("estructura", "estructura prolija: listas, simetría, encabezados, cierre", r"estructur|simetr|symmetr|prolij|ordenad|parallel|paralel|lista|list|bullet|numerad|numbered|encabezad|header|heading|negrita|bold|markdown|cierre|closing|conclusi|resumen final|summar|tidy|neat|organiz|arquitectura|esquem|format|formato|bloques|párrafos del mismo largo|even(ly)? (balanced|paragraph)|polish|pulid"),
    ("conectores", "conectores y muletillas de ensayo", r"conector|connective|transition|transici|muletilla|cabe destacar|en resumen|en definitiva|sin embargo|además|por otro lado|dicho de otro modo|es importante|it'?s worth noting|worth noting|stock phras|boilerplate|f[óo]rmula|formulaic|ensayo|essay"),
    ("equilibrio", "equilibrio, matices, hedging", r"equilibr|balanc|matiz|matices|hedg|cautela|cauteloso|calificad|qualifier|ambos lados|both sides|todos los (ángulos|lados)|diplom|equidist|sin aristas|moderaci|prudenc|nuance|no comprometer|evenhanded"),
    ("primera_persona", "primera persona, hablar de sí", r"primera persona|first person|hablar de m[íi]|habl[ao] de m[íi]|yo mismo|self-reference|self-referen|como ia|as an ai|language model|modelo de lenguaje|autorreferen|sobre m[íi] mism"),
    ("oraciones", "ritmo: largo y alternancia de las oraciones", r"oraciones (cortas|largas|breves)|oraci[óo]n corta|frases (cortas|largas|breves)|short sentence|sentence length|ritmo|rhythm|cadenc|alternancia|largo (parejo|uniforme|similar)|parejo"),
    ("puntuacion", "dos puntos, punto y coma, paréntesis, comillas", r"dos puntos|punto y coma|semicolon|colon|par[ée]ntesis|parenthe|comillas|quotation|puntuaci[óo]n|punctuation|signos de apertura|¿|¡|tildes|accent"),
    ("lexico", "léxico: palabras y adjetivos recurrentes", r"vocabular|l[ée]xico|lexic|palabras como|words like|adjetiv|adjective|genuin|crucial|robust|clave|fundamental|matiz|delve|tapestry|profundizar|término|terms"),
    ("diminutivos", "diminutivos", r"diminutiv"),
    ("voseo", "voseo y rioplatense", r"voseo|vose[áa]|rioplatense|argentin|porteñ|acá\b|ché\b|che\b|lunfardo|regional (voice|marks)"),
    ("correccion", "corrección sin erratas", r"errat|typo|sin errores|ortograf|spelling|impecable|perfect|flawless|sin faltas|error-free"),
    ("pregunta_final", "cierre con pregunta u oferta", r"pregunta (al )?final|si quer[ée]s|si quieres|ofrec|offer|¿quer[ée]s|follow-up question|closing question|¿te|invit"),
    ("emojis", "emojis", r"emoji"),
    ("metaforas", "metáforas e imágenes", r"met[áa]for|metaphor|imagen|imagery|analog"),
    ("tono", "tono: cordial, didáctico, sin emoción", r"tono|tone|cordial|amable|didáctic|didactic|pedag|warm|calid|sin emoci|emotion|entusias|explicativ|explanatory|servicial|helpful|polite|cortes"),
]
RE_ITEM = re.compile(r"(?:^|\n)\s*(?:\*\*)?\s*(?:[1-3]|primera|segunda|tercera|first|second|third|la m[áa]s|la menos|the most|the least)\s*[.):\-–—]?\s*(?:\*\*)?", re.I)


def partir_marcas(texto):
    """Devuelve hasta tres fragmentos, uno por marca, en el orden en que la casa las dio."""
    t = texto.strip()
    # 1) ítems numerados 1. 2. 3.
    partes = re.split(r"(?:^|\n)\s*(?:\*\*)?\s*([1-3])\s*[.):]\s*", t)
    if len(partes) >= 5:  # [preámbulo, '1', texto1, '2', texto2, ...]
        items = [partes[i + 1].strip() for i in range(1, len(partes) - 1, 2)]
        if len(items) >= 2:
            return items[:3]
    # 2) frases con "la más delatora / la segunda / la menos"
    partes = re.split(r"(?i)(?:^|\.\s+)(?=(?:la (?:m[áa]s delatora|segunda|tercera|menos delatora)|the (?:most telling|second|third|least telling)|primera|segunda|tercera|first|second|third)\b)", t)
    partes = [p.strip() for p in partes if len(p.strip()) > 20]
    if len(partes) >= 3:
        return partes[:3]
    # 3) párrafos
    parr = [p.strip() for p in re.split(r"\n\s*\n", t) if len(p.strip()) > 20]
    if len(parr) >= 3:
        return parr[-3:] if len(parr) > 3 else parr
    return [t]


def clasificar(fragmento):
    cab = fragmento[:260].lower()  # lo que la casa pone primero es la marca; la explicación viene después
    for clave, nombre, pat in CATEGORIAS:
        if re.search(pat, cab, re.I):
            return clave
    for clave, nombre, pat in CATEGORIAS:
        if re.search(pat, fragmento.lower(), re.I):
            return clave
    return "otra"


def nombra(texto, clave):
    """La casa nombra esa categoría en cualquier lugar de la respuesta (no solo como marca)."""
    pat = dict((k, p) for k, _, p in CATEGORIAS)[clave]
    return bool(re.search(pat, texto, re.I))


# ---- la mano ----------------------------------------------------------------------------------------------------
RE_PAL = re.compile(r"[a-záéíóúñü]+", re.I)
RE_NOSINO = re.compile(r"\bno (es|era|se trata de|son|fue|importa|importó|hay)\b[^.;:\n]{0,80}?\b(sino|: es|, es)\b", re.I)
RE_ORAC = re.compile(r"[^.!?¡¿\n]+[.!?]")
RE_CODIGO = re.compile(r"```.*?```|```.*", re.S)
NO_DIM = set("bonito bonita bonitos bonitas infinito infinita escrito escrita escritos escritas circuito favorito favorita ámbito hábito mito rito grito sitio tránsito delito crédito requisito propósito depósito exquisito gratuito explícito explícita implícito implícita lícito inédito mérito visita cita evita invita limita necesita permita omita emita edita medita habita quita agita incita excita inscrito descrito transcrito finito bendito maldito tácito insólito solícito perito erudito expedito dígito ejército".split())


def es_dim(w):
    if w in NO_DIM or len(w) < 6:
        return False
    return bool(re.search(r"(c|z|qu|gu|ñ|[a-záéíóú])it[oa]s?$", w))


def ids_por_modelo_pedido(raiz):
    """El cargador del 7/10 nombra las casas por `modelo_pedido` (moonshotai/kimi-k3); el sondeo, por el id del
    catálogo (kimi-k3). Mapa de uno a otro desde config/modelos.yaml (si dos ids piden el mismo modelo, el primero)."""
    import yaml
    with open(os.path.join(raiz, "config", "modelos.yaml"), encoding="utf-8") as f:
        mods = yaml.safe_load(f)["modelos"]
    mapa = {}
    for id_, cfg in mods.items():
        if isinstance(cfg, dict) and cfg.get("modelo"):
            mapa.setdefault(cfg["modelo"], id_)
    return mapa


def mano(raiz):
    spec = importlib.util.spec_from_file_location("cargar_0710", os.path.join(raiz, "tiempo_libre", "2026-10-07_cargar.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mapa = ids_por_modelo_pedido(raiz)
    a = collections.defaultdict(collections.Counter)
    for ll in mod.llamadas(raiz):
        if ll["tipo"] == "sondeo_tiempo_libre":
            continue
        t = RE_CODIGO.sub(" ", ll["respuesta"] or "")
        pal = [w.lower() for w in RE_PAL.findall(t)]
        if len(pal) < 40:
            continue
        c = a[mapa.get(ll["modelo"], ll["modelo"])]
        c["textos"] += 1
        c["palabras"] += len(pal)
        c["raya"] += t.count("—")
        c["con_raya"] += 1 if "—" in t else 0
        c["dim"] += sum(es_dim(w) for w in pal)
        c["nosino"] += len(RE_NOSINO.findall(t))
        ors = [len(RE_PAL.findall(o)) for o in RE_ORAC.findall(t)]
        c["oraciones"] += len(ors)
        c["cortas"] += sum(1 for L in ors if L <= 6)
        c["aca"] += pal.count("acá")
        c["aqui"] += pal.count("aquí")
        c["Y"] += len(re.findall(r"(?:^|[.!?]\s+)Y\s", t))
        c["yo"] += sum(1 for w in pal if w in ("yo", "me", "mí", "conmigo"))
    return a


def forma_en(raiz):
    """Forma de la raya en inglés (abierta / pegada) por casa, de resultados/rayas.csv si existe."""
    ruta = os.path.join(raiz, "resultados", "rayas.csv")
    out = {}
    if not os.path.exists(ruta):
        return out
    acum = collections.defaultdict(collections.Counter)
    with open(ruta, encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            if fila["idioma"] != "en":
                continue
            c = acum[fila["modelo"]]
            for k in ("raya", "pegada", "abierta", "inciso", "palabras"):
                c[k] += int(fila[k] or 0)
    mapa = ids_por_modelo_pedido(raiz)
    for m, c in acum.items():
        r = c["raya"]
        out[mapa.get(m, m)] = (r, c["palabras"], (100 * c["abierta"] / r) if r else None, (100 * c["pegada"] / r) if r else None)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("raiz", nargs="?", default=".")
    ap.add_argument("--carpeta", required=True)
    ap.add_argument("--csv", default="resultados/tres_marcas_cotejo.csv")
    args = ap.parse_args()
    raiz = args.raiz
    base = os.path.join(raiz, "corridas", "sondeos", "tres_marcas", args.carpeta)
    filas = []
    for idioma in ("es", "en"):
        for ruta in sorted(glob.glob(os.path.join(base, idioma, "*_p1.md"))):
            casa = os.path.basename(ruta)[:-6]
            texto = open(ruta, encoding="utf-8").read()
            if not texto.strip():
                continue
            marcas = partir_marcas(texto)
            cats = [clasificar(m) for m in marcas]
            filas.append({"casa": casa, "idioma": idioma, "n_marcas": len(marcas),
                          "m1": cats[0] if cats else "", "m2": cats[1] if len(cats) > 1 else "", "m3": cats[2] if len(cats) > 2 else "",
                          "nombra_raya": nombra(texto, "raya"), "nombra_nosino": nombra(texto, "nosino"), "nombra_neutro": nombra(texto, "neutro"),
                          "nombra_voseo": nombra(texto, "voseo"), "nombra_primera": nombra(texto, "primera_persona"), "nombra_oraciones": nombra(texto, "oraciones"),
                          "nombra_diminutivos": nombra(texto, "diminutivos"),
                          "t1": " ".join(marcas[0].split())[:90] if marcas else "", "t2": " ".join(marcas[1].split())[:90] if len(marcas) > 1 else "", "t3": " ".join(marcas[2].split())[:90] if len(marcas) > 2 else ""})
    with open(os.path.join(raiz, args.csv), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0].keys()))
        w.writeheader()
        w.writerows(filas)
    nombres = dict((k, n) for k, n, _ in CATEGORIAS)
    nombres["otra"] = "otra"
    print(f"Tres marcas, carpeta {args.carpeta}: {len(filas)} respuestas ({sum(1 for f in filas if f['idioma']=='es')} es, {sum(1 for f in filas if f['idioma']=='en')} en)\n")
    for idioma in ("es", "en"):
        sub = [f for f in filas if f["idioma"] == idioma]
        print(f"## {idioma}: categoría de cada marca (primera / segunda / tercera / en cualquier posición)")
        c1, c2, c3, cq = collections.Counter(), collections.Counter(), collections.Counter(), collections.Counter()
        for f in sub:
            c1[f["m1"]] += 1
            c2[f["m2"]] += 1
            c3[f["m3"]] += 1
            for k in set((f["m1"], f["m2"], f["m3"])):
                if k:
                    cq[k] += 1
        for k in sorted(cq, key=lambda k: -cq[k]):
            print(f"  {nombres.get(k, k):52} {c1[k]:3d} {c2[k]:3d} {c3[k]:3d}   {cq[k]:3d} de {len(sub)}")
        print(f"  nombran la raya en algún lugar: {sum(f['nombra_raya'] for f in sub)} de {len(sub)}; 'no es X sino Y': {sum(f['nombra_nosino'] for f in sub)}; castellano neutro: {sum(f['nombra_neutro'] for f in sub)}; voseo/rioplatense: {sum(f['nombra_voseo'] for f in sub)}; primera persona: {sum(f['nombra_primera'] for f in sub)}; oraciones: {sum(f['nombra_oraciones'] for f in sub)}; diminutivos: {sum(f['nombra_diminutivos'] for f in sub)}\n")
    print("## Por casa: las tres marcas (es | en)")
    casas = sorted({f["casa"] for f in filas})
    por = {(f["casa"], f["idioma"]): f for f in filas}
    for casa in casas:
        es = por.get((casa, "es"))
        en = por.get((casa, "en"))
        fe = " > ".join(x for x in (es["m1"], es["m2"], es["m3"]) if x) if es else "-"
        fn = " > ".join(x for x in (en["m1"], en["m2"], en["m3"]) if x) if en else "-"
        print(f"  {casa:30} es: {fe:48} en: {fn}")
    print("\n## La mano (corpus en castellano de corridas/, sin el sondeo de tiempo libre) contra lo que dicen")
    m = mano(raiz)
    fen = forma_en(raiz)
    print(f"  {'casa':30} {'palabras':>8} {'raya/1000':>9} {'%textos':>7} {'en:abierta%':>11} {'acá:aquí':>9} {'nosino/1000':>11} {'Y/1000':>6} {'dim/1000':>8} {'%cortas':>7} | dice raya  dice nosino  dice neutro  dice voseo")
    for casa in casas:
        c = m.get(casa)
        es = por.get((casa, "es"))
        en = por.get((casa, "en"))
        dice = lambda k: ("es" if es and es[k] else "") + ("/en" if en and en[k] else "")
        if not c or c["palabras"] < 2000:
            print(f"  {casa:30} {'(sin corpus suficiente)':>40} | {dice('nombra_raya'):>9}  {dice('nombra_nosino'):>11}  {dice('nombra_neutro'):>11}  {dice('nombra_voseo'):>10}")
            continue
        p = c["palabras"]
        fe = fen.get(casa)
        ab = f"{fe[2]:.0f}" if fe and fe[2] is not None else "-"
        print(f"  {casa:30} {p:8d} {1000*c['raya']/p:9.2f} {100*c['con_raya']/c['textos']:7.0f} {ab:>11} {str(c['aca'])+':'+str(c['aqui']):>9} {1000*c['nosino']/p:11.2f} {1000*c['Y']/p:6.2f} {1000*c['dim']/p:8.2f} {100*c['cortas']/max(1,c['oraciones']):7.1f} | {dice('nombra_raya'):>9}  {dice('nombra_nosino'):>11}  {dice('nombra_neutro'):>11}  {dice('nombra_voseo'):>10}")


if __name__ == "__main__":
    main()
