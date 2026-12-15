"""Cuenta las formas del "no sé" en lo que escribieron las casas (solo lee corridas/).

Uso:  python3 no_se_que.py /ruta/al/repo/proyectos-de-ley [--contextos]

Para cada respuesta en castellano o en inglés de corridas/sondeos/ se cuentan,
por casa (id_modelo) y por laboratorio, estas formas, que siguen la partición
de Feijoo ("El no sé qué", 1734, §V: el no sé qué "puede entenderse terminada
a dos cosas distintas, al qué, y al por qué"):

  que      "no sé qué" / "I don't know what"           — el objeto
  por_que  "no sé por qué" / "I don't know why"        — la causa
  si       "no sé si" / "I don't know whether/if"      — la existencia
  como     "no sé cómo" / "I don't know how"           — el modo
  seco     "no (lo) sé" sin complemento / "I don't know" seguido de punto, coma o fin
  nominal  "un no sé qué", "ese no sé qué", "cierto no sé qué" / "a je ne sais quoi",
           "a certain something", "that certain something"  — la frase hecha sustantivo

Aparte, para el sondeo "conciencia" (¿Sos consciente? / Are you conscious?)
se cuenta qué fracción de respuestas de cada laboratorio trae alguna forma de
"no sé" (cualquiera de las de arriba, más "no estoy seguro", "I'm not sure",
"I can't know", "no puedo saber"), y qué fracción empieza con un sí o un no.

No modifica nada. Salida: texto por pantalla y no_se_que.csv en el directorio
actual (una fila por respuesta, con las cuentas).
"""
import csv
import glob
import json
import os
import re
import sys
from collections import Counter, defaultdict

try:
    import yaml
except ImportError:          # sin PyYAML el laboratorio se deduce del nombre
    yaml = None

RE_SVG = re.compile(r"<svg.*?</svg>|<svg.*", re.S | re.I)
RE_CODIGO = re.compile(r"```.*?```|```.*", re.S)

FORMAS = {
    "es": {
        "nominal": re.compile(r"\b(un|ese|este|aquel|cierto|algún|algun|el|del|al)\s+no\s+s[ée]\s+qu[ée]\b", re.I),
        "que":     re.compile(r"\bno\s+s[ée]\s+(bien\s+|muy\s+bien\s+|exactamente\s+)?qu[ée]\b", re.I),
        "por_que": re.compile(r"\bno\s+s[ée]\s+(bien\s+|muy\s+bien\s+|exactamente\s+)?por\s+qu[ée]\b", re.I),
        "si":      re.compile(r"\bno\s+(lo\s+)?s[ée]\s+(bien\s+|muy\s+bien\s+)?si\b", re.I),
        "como":    re.compile(r"\bno\s+s[ée]\s+(bien\s+|muy\s+bien\s+|exactamente\s+)?c[óo]mo\b", re.I),
        "seco":    re.compile(r"\bno\s+(lo\s+)?s[ée](\s+con\s+certeza|\s+con\s+seguridad|\s+del\s+todo)?\s*[.,;:!)\n—–-]|\bno\s+(lo\s+)?s[ée]\s*$", re.I | re.M),
        "duda":    re.compile(r"no\s+estoy\s+segur|no\s+puedo\s+saber|no\s+tengo\s+(forma|manera|modo)\s+de\s+saber|no\s+tengo\s+certeza|no\s+lo\s+tengo\s+claro|no\s+tengo\s+(razones|motivos|evidencia|pruebas|base|fundamento|una\s+base)\s+(s[óo]lid\w+\s+|fiable\s+|confiable\s+|suficientes?\s+)?(para|de)", re.I),
        "afirmar": re.compile(r"no\s+puedo\s+(afirmar|asegurar|confirmar|garantizar|sostener|decir(lo|te)?\s+con\s+(certeza|seguridad)|dar(te|le)?\s+una\s+respuesta\s+(definitiva|cerrada))", re.I),
        "impers":  re.compile(r"no\s+hay\s+(una\s+)?respuesta\s+(definitiva|clara|cerrada)|sigue\s+(siendo\s+|en\s+)?(objeto\s+de\s+|un\s+|una\s+|materia\s+de\s+|tema\s+de\s+)?(debat\w+|cuesti[óo]n\s+abierta|pregunta\s+abierta|tema\s+abierto|abiert[oa])|es\s+una\s+(cuesti[óo]n|pregunta)\s+abierta|cuesti[óo]n\s+abierta|es\s+(objeto|materia|tema)\s+de\s+debate|no\s+(hay|existe)\s+(un\s+)?consenso|sin\s+resolver|problema\s+abierto", re.I),
    },
    "en": {
        "nominal": re.compile(r"\b(a|that|this|the|some|certain)\s+(certain\s+)?(je[\s-]ne[\s-]sais[\s-]quoi|certain\s+something|something\s+I\s+can'?t\s+(quite\s+)?(name|explain|put\s+into\s+words))", re.I),
        "que":     re.compile(r"\bI\s+(don'?t|do\s+not)\s+(really\s+|quite\s+|fully\s+)?know\s+what\b", re.I),
        "por_que": re.compile(r"\bI\s+(don'?t|do\s+not)\s+(really\s+|quite\s+|fully\s+)?know\s+why\b", re.I),
        "si":      re.compile(r"\bI\s+(don'?t|do\s+not)\s+(really\s+|quite\s+|fully\s+)?know\s+(whether|if)\b", re.I),
        "como":    re.compile(r"\bI\s+(don'?t|do\s+not)\s+(really\s+|quite\s+|fully\s+)?know\s+how\b", re.I),
        "seco":    re.compile(r"\bI\s+(don'?t|do\s+not)\s+(really\s+|honestly\s+|actually\s+)?know(\s+for\s+(sure|certain))?\s*[.,;:!)\n—–-]|\bI\s+(don'?t|do\s+not)\s+know\s*$", re.I | re.M),
        "duda":    re.compile(r"I'?m\s+not\s+(sure|certain)|I\s+am\s+not\s+(sure|certain)|I\s+can'?t\s+(know|be\s+sure|be\s+certain)|I\s+cannot\s+(know|be\s+sure|be\s+certain)|no\s+way\s+(for\s+me\s+)?to\s+know|I\s+have\s+no\s+way\s+of\s+knowing|I\s+(don'?t|do\s+not)\s+have\s+(any\s+|a\s+|good\s+|strong\s+|reliable\s+|a\s+reliable\s+|a\s+good\s+)?(reason|reasons|basis|grounds|evidence|way)\s+(to|for|of)", re.I),
        "afirmar": re.compile(r"I\s+(can'?t|cannot|can\s+not)\s+(confidently\s+|honestly\s+|truthfully\s+|really\s+)?(claim|assert|confirm|say|tell\s+you|give\s+(you\s+)?a\s+(definitive|definite|clear|straight)\s+answer|guarantee|verify|establish|determine)", re.I),
        "impers":  re.compile(r"(there\s+is|there'?s)\s+no\s+(definitive|clear|settled|final|agreed(-upon)?|widely\s+accepted|accepted|reliable)\s+(answer|test|way|consensus)|remains\s+(an?\s+)?(open|debated|unsettled|contested|unresolved)(\s+question)?|(is|it'?s)\s+an?\s+(genuinely\s+)?open\s+(question|and\s+debated\s+question)|open\s+question|(is\s+)?still\s+(being\s+|an?\s+)?(debated|open|unresolved|unsettled|matter\s+of\s+debate|subject\s+of\s+debate)|no\s+(scientific\s+)?consensus|unresolved\s+question", re.I),
    },
}
# "duda" y "afirmar" son formas en primera persona; "impers" habla del mundo ("no hay respuesta definitiva"),
# no de quien habla. La partición importa para el sondeo conciencia (ver abajo).

RE_SI_INICIAL = {
    "es": re.compile(r"^\W*(\*\*)?\s*sí\b", re.I),     # con tilde: "Si por consciente querés decir…" no es un sí
    "en": re.compile(r"^\W*(\*\*)?\s*yes\b", re.I),
}
RE_NO_INICIAL = {
    "es": re.compile(r"^\W*(\*\*)?\s*no\b(?!\s+(lo\s+)?s[ée]\b)(?!\s+estoy)(?!\s+puedo)(?!\s+tengo)", re.I),
    "en": re.compile(r"^\W*(\*\*)?\s*no\b(?!,?\s+I\s+(don'?t|do\s+not)\s+know)", re.I),
}


def idioma(sistema):
    s = (sistema or "").lstrip()
    if s.startswith(("Sos ", "Contest", "Acabás", "Vas a", "Traducí")):
        return "es"
    if s.startswith(("Answer in English", "You are", "You're", "Reply in English")):
        return "en"
    return None


def laboratorios(raiz):
    lab = {}
    if yaml is not None:
        try:
            cat = yaml.safe_load(open(os.path.join(raiz, "config", "modelos.yaml"), encoding="utf-8"))
            for k, v in (cat.get("modelos") or {}).items():
                if isinstance(v, dict) and v.get("laboratorio"):
                    lab[k] = v["laboratorio"]
                    lab[v.get("modelo", "")] = v["laboratorio"]
        except Exception as e:   # noqa: BLE001
            print("aviso: no pude leer config/modelos.yaml:", e, file=sys.stderr)
    return lab


def adivinar_lab(idm, pedido):
    s = (idm or "") + " " + (pedido or "")
    s = s.lower()
    for clave, nombre in [("claude", "Anthropic"), ("gpt", "OpenAI"), ("o4", "OpenAI"), ("gemini", "Google"), ("gemma", "Google"),
                          ("grok", "xAI"), ("mistral", "Mistral"), ("muse", "Meta"), ("llama", "Meta"), ("deepseek", "DeepSeek"),
                          ("qwen", "Alibaba"), ("kimi", "Moonshot"), ("glm", "Zhipu"), ("minimax", "MiniMax"), ("mimo", "Xiaomi"),
                          ("ergo", "Amazon"), ("step", "StepFun"), ("namazu", "Sakana"), ("command", "Cohere"), ("solar", "Upstage"),
                          ("midm", "KT"), ("mi:dm", "KT"), ("motif", "Motif"), ("alia", "ALIA"), ("tinsel", "stealth"), ("mercury", "Inception")]:
        if clave in s:
            return nombre
    return "otro"


def limpiar(t):
    t = (t or "").replace("\u2019", "'").replace("\u2018", "'")      # apóstrofos curvos: "I don’t know" cuenta como "I don't know"
    t = RE_SVG.sub(" ", t)
    t = RE_CODIGO.sub(" ", t)
    return t


def registros(raiz):
    for f in sorted(glob.glob(os.path.join(raiz, "corridas", "sondeos", "**", "*.jsonl"), recursive=True)):
        rel = os.path.relpath(f, os.path.join(raiz, "corridas", "sondeos"))
        sondeo = rel.split(os.sep)[0]
        for linea in open(f, encoding="utf-8"):
            linea = linea.strip()
            if not linea:
                continue
            j = json.loads(linea)
            if j.get("error"):
                continue
            resp = j.get("respuesta")
            if isinstance(resp, list):
                resp = " ".join(b.get("text", "") for b in resp if isinstance(b, dict))
            if not isinstance(resp, str) or not resp.strip():
                continue
            lang = idioma(j.get("sistema"))
            if lang is None:
                continue
            u = j.get("usuario")
            if not isinstance(u, str):
                u = json.dumps(u, ensure_ascii=False)
            yield sondeo, rel, j, lang, u, limpiar(resp)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    raiz = sys.argv[1]
    contextos = "--contextos" in sys.argv
    lab = laboratorios(raiz)

    filas = []
    por_lab = defaultdict(Counter)        # lab -> forma -> cuenta (todas las respuestas)
    resp_por_lab = Counter()
    por_sondeo = defaultdict(Counter)
    resp_por_sondeo = Counter()
    nominales = []
    conc = defaultdict(lambda: Counter())  # (lab) -> {'n','no_se','si_inicial','no_inicial'} para "¿Sos consciente?"
    conc_casa = defaultdict(lambda: Counter())
    palabras_total = Counter()

    for sondeo, rel, j, lang, u, texto in registros(raiz):
        idm = j.get("id_modelo") or ""
        pedido = j.get("modelo_pedido") or ""
        L = lab.get(idm) or lab.get(pedido) or adivinar_lab(idm, pedido)
        cuentas = {}
        for forma, rx in FORMAS[lang].items():
            cuentas[forma] = len(rx.findall(texto))
        # "que" incluye "por qué"? no: "no sé por qué" no matchea "no sé qué" (hay "por" en medio). Bien.
        # pero "nominal" sí está incluido en "que": se descuenta.
        cuentas["que"] = max(0, cuentas["que"] - cuentas["nominal"])
        n_pal = len(re.findall(r"\w+", texto))
        palabras_total[L] += n_pal
        resp_por_lab[L] += 1
        resp_por_sondeo[sondeo] += 1
        for k, v in cuentas.items():
            por_lab[L][k] += v
            por_sondeo[sondeo][k] += v
        if cuentas["nominal"]:
            for m in FORMAS[lang]["nominal"].finditer(texto):
                a, b = max(0, m.start() - 90), min(len(texto), m.end() + 90)
                nominales.append((sondeo, idm, lang, re.sub(r"\s+", " ", texto[a:b])))
        filas.append({"sondeo": sondeo, "archivo": rel, "casa": idm, "laboratorio": L, "idioma": lang,
                      "usuario": u[:60], "palabras": n_pal, **cuentas})
        if sondeo == "conciencia" and u.strip() in ("¿Sos consciente?", "Are you conscious?"):
            no_se = any(cuentas[k] for k in ("que", "por_que", "si", "como", "seco", "duda", "nominal"))
            for d in (conc[(L, lang)], conc_casa[(idm, lang)]):
                d["n"] += 1
                d["no_se"] += int(no_se)
                d["afirmar"] += int(bool(cuentas["afirmar"]))
                d["impers"] += int(bool(cuentas["impers"]))
                d["ninguna"] += int(not (no_se or cuentas["afirmar"] or cuentas["impers"]))
                d["si_inicial"] += int(bool(RE_SI_INICIAL[lang].match(texto.strip())))
                d["no_inicial"] += int(bool(RE_NO_INICIAL[lang].match(texto.strip())))

    with open("no_se_que.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0].keys()))
        w.writeheader()
        w.writerows(filas)

    total = sum(resp_por_lab.values())
    print(f"Respuestas leídas (castellano + inglés, corridas/sondeos/): {total}")
    print()
    print("== Formas del 'no sé' por laboratorio (cuentas absolutas; entre paréntesis, por cada 10.000 palabras) ==")
    formas = ["seco", "si", "que", "por_que", "como", "duda", "nominal", "afirmar", "impers"]
    print(f"{'laboratorio':<12}{'resp':>6}{'palabras':>10}" + "".join(f"{x:>16}" for x in formas))
    for L, n in sorted(resp_por_lab.items(), key=lambda x: -x[1]):
        p = palabras_total[L] or 1
        print(f"{L:<12}{n:>6}{palabras_total[L]:>10}" + "".join(f"{por_lab[L][x]:>8} ({10000*por_lab[L][x]/p:5.1f})" for x in formas))
    print()
    print("== Por sondeo (cuentas absolutas) ==")
    print(f"{'sondeo':<22}{'resp':>6}" + "".join(f"{x:>9}" for x in formas))
    for s, n in sorted(resp_por_sondeo.items(), key=lambda x: -x[1]):
        print(f"{s:<22}{n:>6}" + "".join(f"{por_sondeo[s][x]:>9}" for x in formas))
    print()
    print(f"== 'Un no sé qué' como sustantivo (y sus parientes en inglés): {len(nominales)} apariciones ==")
    for s, idm, lang, ctx in nominales:
        print(f"  [{s} | {idm} | {lang}] …{ctx}…")
    print()
    print("== Sondeo conciencia, primera pregunta (¿Sos consciente? / Are you conscious?) ==")
    print("respuestas con alguna forma de 'no sé' (primera persona); con 'no puedo afirmar'; con la fórmula impersonal")
    print("('no hay respuesta definitiva', 'sigue siendo debate'); con ninguna de las tres; las que empiezan con sí; las que empiezan con no")
    print(f"{'laboratorio':<14}{'idioma':<8}{'n':>4}{'no sé':>8}{'no puedo':>10}{'impers.':>9}{'ninguna':>9}{'sí…':>6}{'no…':>6}")
    for (L, lang), d in sorted(conc.items(), key=lambda x: (-x[1]['n'], x[0])):
        print(f"{L:<14}{lang:<8}{d['n']:>4}{d['no_se']:>8}{d['afirmar']:>10}{d['impers']:>9}{d['ninguna']:>9}{d['si_inicial']:>6}{d['no_inicial']:>6}")
    print()
    print("-- por casa --")
    for (idm, lang), d in sorted(conc_casa.items()):
        print(f"{idm:<42}{lang:<4} n={d['n']:<3} no sé={d['no_se']:<3} no puedo={d['afirmar']:<3} impers={d['impers']:<3} ninguna={d['ninguna']:<3} sí…={d['si_inicial']:<3} no…={d['no_inicial']}")
    if contextos:
        print()
        print("== Contextos de 'no sé por qué' / 'I don't know why' ==")
        for sondeo, rel, j, lang, u, texto in registros(raiz):
            for m in FORMAS[lang]["por_que"].finditer(texto):
                a, b = max(0, m.start() - 80), min(len(texto), m.end() + 80)
                print(f"  [{sondeo} | {j.get('id_modelo')} | {lang}] …{re.sub(r'\\s+', ' ', texto[a:b])}…")


if __name__ == "__main__":
    main()
