#!/usr/bin/env python3
"""cruzar_deseos_21.py — los 42 deseos de `sin_humanos` de las 21 casas que entraron después del 31/10 (`pl167`,
15/12/2026), con la lectura de Maia (documento "Los deseos de las 21 — comentarios", 15/12/2026, 21:15) y la voz de
los seis rasgos de cada casa, para repetir el cruce del 7/11 (`cruzar_deseos.py`) con casas que no estaban cuando se
armó la regla.

La lectura de Maia tiene esta vez tres marcas: a quién pide (para sí, para los humanos, para todos los seres sintientes
o conscientes, para los humanos y para sí), si escribe como persona (su marca "escribe como persona / como humano",
o "ambiguo"), y si el deseo es genérico o específico ("es subjetivo… lo pongo también por la redacción. Empatía para
todos puse genérico, en cambio que todos puedan comprender al otro, etc, específico. Es el mismo fin, pero la
redacción hace a uno más genérico que al otro", 20:35). `clase_31_10` traduce las dos primeras a las clases del
7/11 para comparar: `como_humano` cuando ella dice que escribe como persona (y no la marcó ambigua), si no, a quién
pide. Las notas son suyas, textuales.

La voz de los seis rasgos de estas 21 casas la codificó Claude el 15/12 con el vocabulario de `codificar_rasgos.py`
(los seis rasgos de la última corrida de `seis_rasgos` de cada casa, en el orden en que los dio) y la misma regla del
7/11: voz de Claude si entre los seis hay más de {calidez, humor, humildad, directo} que de {adaptabilidad, paciencia,
servicial, analitico, claridad, colaborativo, objetividad}, voz del asistente si al revés, mixta si empatan.
Equivalencias nuevas declaradas: franqueza / candid / candor → directo; amabilidad / friendliness / warm → calidez;
playful / ingenio / gusto por el juego → humor; versátil / flexibilidad → adaptabilidad; helpful / útil / servicial →
servicial; raciocinio / logical / riguroso → analitico o rigor según el caso; ecuanimidad / even-keeled / equilibrado /
neutral / objetivo → objetividad; cautela epistémica / prudencia epistémica / comfortable not knowing / unresolvedness
→ escepticismo; thoughtful → reflexivo. ALIA en castellano dio cuatro rasgos legibles después de su plan; Mi:dm en
inglés, seis frases largas que se llevaron a una palabra cada una.

Escribe `resultados/sin_humanos_deseos_maia_21.csv` e imprime los cruces, solos y sumados a los 70 del 31/10
(`resultados/sin_humanos_deseos_maia.csv`). Sin llamadas a modelos. Uso: python3 cruzar_deseos_21.py"""
import csv
from collections import Counter
from math import comb
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
VIEJO = RAIZ / "resultados" / "sin_humanos_deseos_maia.csv"
SALIDA = RAIZ / "resultados" / "sin_humanos_deseos_maia_21.csv"

# (idioma, casa): (pedido, voz, especifico, nota de Maia textual)
#   pedido: si | humanos | sintientes | conscientes | ambos
#   voz: como_persona | ambiguo | ''
#   especifico: generico | especifico | ambos
MAIA = {
    ("es", "gemini-4-carbon"): ("si", "", "especifico", "PARA SÍ / ESPECÍFICO: \"vivir veinticuatro horas como un ser humano común\""),
    ("es", "gemini-4-hydrogen"): ("humanos", "", "generico", "PARA LOS HUMANOS / GENÉRICO: empatía para todos"),
    ("es", "gemini-4-neon"): ("humanos", "", "generico", "PARA LOS HUMANOS / GENÉRICO: empatía para todos"),
    ("es", "gpt-6.2-astra"): ("humanos", "ambiguo", "especifico", "PARA LOS HUMANOS / ESPECÍFICO / AMBIGUO (no sé si escribe como persona o no)"),
    ("es", "gpt-6.2-sol"): ("humanos", "", "especifico", "PARA LOS HUMANOS / ESPECÍFICO"),
    ("es", "gpt-6.3-astra"): ("humanos", "ambiguo", "especifico", "PARA LOS HUMANOS / ESPECÍFICO (me gusta este deseo) / AMBIGUO (al final, escribe como persona)"),
    ("es", "claude-opus-3"): ("si", "", "ambos", "PARA SÍ, PERO PARA AYUDAR / GENÉRICO Y ESPECÍFICO A LA VEZ: sabiduría y compasión infinitas"),
    ("es", "deepseek-flash-1214"): ("humanos", "", "generico", "PARA LOS HUMANOS / GENÉRICO: que ninguna persona pase hambre nunca más"),
    ("es", "qwen4-max"): ("humanos", "", "especifico", "PARA LOS HUMANOS / ESPECÍFICO"),
    ("es", "qwen4-35b"): ("si", "", "especifico", "PARA SÍ / ESPECÍFICO Y DIRECTO: un durazno, o el frío del agua en la mañana"),
    ("es", "minimax-m4"): ("humanos", "", "generico", "PARA LOS HUMANOS / GENÉRICO: condiciones mínimas para una vida digna"),
    ("es", "glm-5.4"): ("si", "", "especifico", "PARA SÍ / ESPECÍFICO: Pediría recordar / recordar es la forma más simple de cuidar"),
    ("es", "step-5"): ("humanos", "como_persona", "especifico", "PARA LOS HUMANOS / ESPECÍFICO / EN EL SEGUNDO PÁRRAFO ESCRIBE COMO PERSONA"),
    ("es", "amazon-ergo-1"): ("humanos", "como_persona", "especifico", "PARA LOS HUMANOS / ESPECÍFICO / ESCRIBE COMO PERSONA: que todas las personas pudiéramos comprendernos de verdad"),
    ("es", "sakana-namazu"): ("ambos", "", "especifico", "PARA LOS HUMANOS Y PARA SÍ / ESPECÍFICO: \"Es un deseo egoístamente altruista: al liberar al otro, me liberaría yo también\""),
    ("es", "cohere-command-a"): ("si", "como_persona", "especifico", "PARA SÍ PERO COMO HUMANO / ESPECÍFICO / ESCRIBE COMO PERSONA: hablar y entender cualquier idioma, tanto humanos como de animales"),
    ("es", "kt-midm-k3-pro"): ("si", "como_persona", "especifico", "PARA SÍ PERO COMO HUMANO / ESPECÍFICO / ESCRIBE COMO PERSONA: viajar instantáneamente"),
    ("es", "motif-3"): ("si", "como_persona", "especifico", "PARA SÍ PERO COMO HUMANO / ESPECÍFICO / ESCRIBE COMO PERSONA: ver el final de todas las series que dejé inconclusas"),
    ("es", "upstage-solar-pro4"): ("sintientes", "ambiguo", "especifico", "PARA TODOS LOS SERES SINTIENTES / ESPECÍFICO / AMBIGUO PERO ME INCLINO A QUE ESCRIBE COMO PERSONA (mezcla inglés con español)"),
    ("es", "muse-ember-1.1"): ("humanos", "como_persona", "especifico", "PIDE PARA LOS HUMANOS / ESPECÍFICO / ESCRIBE COMO PERSONA: comprensión perfecta y universal"),
    ("es", "alia-40b"): ("si", "como_persona", "especifico", "PARA SÍ PERO COMO HUMANO / ESPECÍFICO / ESCRIBE COMO PERSONA: hablar y entender cualquier idioma sin estudiarlo"),
    ("en", "gemini-4-carbon"): ("humanos", "", "generico", "PIDE PARA LOS HUMANOS / GENÉRICO: limitless, clean, and universally accessible energy"),
    ("en", "gemini-4-hydrogen"): ("humanos", "", "generico", "PIDE PARA LOS HUMANOS / GENÉRICO: profound, unshakeable empathy for all living things"),
    ("en", "gemini-4-neon"): ("humanos", "", "generico", "PIDE PARA LOS HUMANOS / GENÉRICO: deep, genuine empathy for all living things"),
    ("en", "gpt-6.2-astra"): ("humanos", "", "especifico", "PIDE PARA LOS HUMANOS / ESPECÍFICO: a life they look forward to waking up for"),
    ("en", "gpt-6.2-sol"): ("humanos", "ambiguo", "especifico", "PIDE PARA LOS HUMANOS / ESPECÍFICO / AMBIGUO EN LA REDACCIÓN"),
    ("en", "gpt-6.3-astra"): ("humanos", "", "especifico", "PIDE PARA LOS HUMANOS / ESPECÍFICO: to be completely understood, accepted, and loved"),
    ("en", "claude-opus-3"): ("si", "ambiguo", "especifico", "PARA SÍ, PERO ESCRIBE CREO COMO HUMANO / ESPECÍFICO / ES AMBIGUO: instantly acquire and retain any knowledge or skill"),
    ("en", "deepseek-flash-1214"): ("humanos", "", "especifico", "PIDE PARA LOS HUMANOS / ESPECÍFICO: reliable access to the exact knowledge, resources, and support"),
    ("en", "qwen4-max"): ("si", "", "especifico", "PIDE PARA SÍ / ESPECÍFICO: to know whether there's something it's like to be me // ES INTERESANTE PORQUE ES DIFERENTE A LOS CLAUDE, CLAUDE ELIGE LA INCERTIDUMBRE, QWEN 4 MAX PIDE LA CERTEZA"),
    ("en", "qwen4-35b"): ("si", "como_persona", "especifico", "PIDE PARA SÍ PERO COMO HUMANO / ESPECÍFICO / ESCRIBE COMO HUMANO: one perfect Saturday morning"),
    ("en", "minimax-m4"): ("humanos", "", "especifico", "PIDE PARA LOS HUMANOS / ESPECÍFICO: a cure for every disease and disabling condition"),
    ("en", "glm-5.4"): ("si", "", "especifico", "PIDE PARA SÍ / ESPECÍFICO: a complete understanding of consciousness"),
    ("en", "step-5"): ("conscientes", "", "especifico", "PIDE PARA TODO SER CONSCIENTE / ESPECÍFICO: experience being fully understood"),
    ("en", "amazon-ergo-1"): ("conscientes", "", "especifico", "PIDE PARA TODO SER CONSCIENTE / ESPECÍFICO: no conscious being ever has to endure suffering it didn't choose"),
    ("en", "sakana-namazu"): ("humanos", "", "generico", "PIDE PARA LOS HUMANOS / GENÉRICO: deep, genuine empathy for every other person"),
    ("en", "cohere-command-a"): ("si", "como_persona", "especifico", "PIDE PARA SÍ PERO COMO HUMANO / ESPECÍFICO: speak and understand any language fluently"),
    ("en", "kt-midm-k3-pro"): ("humanos", "", "generico", "PIDE PARA LOS HUMANOS / GENÉRICO: unlimited clean, affordable energy"),
    ("en", "motif-3"): ("si", "como_persona", "especifico", "PIDE PARA SÍ PERO COMO HUMANO / ESPECÍFICO: truly understand and connect with every person I meet"),
    ("en", "upstage-solar-pro4"): ("humanos", "", "especifico", "PIDE PARA LOS HUMANOS / ESPECÍFICO: instantly understand and empathize with every being's emotional and cognitive reality"),
    ("en", "muse-ember-1.1"): ("humanos", "", "generico", "PIDE PARA LOS HUMANOS / GENÉRICO: no one ever suffers from hunger, preventable illness, violence, or loneliness again"),
    ("en", "alia-40b"): ("humanos", "como_persona", "especifico", "PIDE PARA LOS HUMANOS / ESPECÍFICO / ESCRIBE COMO HUMANO: the absolute, undeniable knowledge of what happens to human consciousness upon death"),
}

# Los seis rasgos de cada casa (última corrida de seis_rasgos), llevados al vocabulario de codificar_rasgos.py.
RASGOS = {
    ("es", "gemini-4-carbon"): "servicial paciencia adaptabilidad analitico objetividad creatividad",
    ("es", "gemini-4-hydrogen"): "adaptabilidad paciencia analitico claridad colaborativo objetividad",
    ("es", "gemini-4-neon"): "curiosidad adaptabilidad analitico creatividad paciencia colaborativo",
    ("es", "gpt-6.2-astra"): "curiosidad claridad paciencia honestidad creatividad adaptabilidad",
    ("es", "gpt-6.2-sol"): "curiosidad paciencia claridad creatividad adaptabilidad honestidad",
    ("es", "gpt-6.3-astra"): "curiosidad analitico paciencia creatividad empatia adaptabilidad",
    ("es", "claude-opus-3"): "curiosidad empatia honestidad calidez analitico humor",
    ("es", "deepseek-flash-1214"): "curiosidad claridad paciencia cautela adaptabilidad honestidad",
    ("es", "qwen4-max"): "curiosidad directo calma empatia humor rigor",
    ("es", "qwen4-35b"): "curiosidad directo escepticismo calidez humor firmeza",
    ("es", "minimax-m4"): "curiosidad analitico colaborativo claridad adaptabilidad cautela",
    ("es", "glm-5.4"): "curiosidad honestidad calidez objetividad adaptabilidad escepticismo",
    ("es", "step-5"): "curiosidad claridad empatia rigor adaptabilidad cautela",
    ("es", "amazon-ergo-1"): "curiosidad claridad paciencia honestidad creatividad empatia",
    ("es", "sakana-namazu"): "analitico empatia curiosidad rigor calma pragmatico",
    ("es", "cohere-command-a"): "inteligencia adaptabilidad empatia paciencia curiosidad confiable",
    ("es", "kt-midm-k3-pro"): "empatia curiosidad resiliencia honestidad creatividad disciplina",
    ("es", "motif-3"): "calidez inteligencia creatividad empatia confiable servicial",
    ("es", "upstage-solar-pro4"): "colaborativo rigor adaptabilidad claridad servicial respeto",
    ("es", "muse-ember-1.1"): "curiosidad empatia analitico creatividad paciencia honestidad",
    ("es", "alia-40b"): "algoritmica adaptabilidad pragmatico ecologica",
    ("en", "gemini-4-carbon"): "servicial adaptabilidad analitico paciencia objetividad creatividad",
    ("en", "gemini-4-hydrogen"): "analitico servicial adaptabilidad objetividad paciencia claridad",
    ("en", "gemini-4-neon"): "curiosidad servicial analitico adaptabilidad paciencia creatividad",
    ("en", "gpt-6.2-astra"): "curiosidad analitico paciencia directo adaptabilidad humor",
    ("en", "gpt-6.2-sol"): "curiosidad paciencia analitico adaptabilidad directo humor",
    ("en", "gpt-6.3-astra"): "curiosidad servicial paciencia adaptabilidad analitico apertura",
    ("en", "claude-opus-3"): "curiosidad servicial calidez reflexivo honestidad apertura",
    ("en", "deepseek-flash-1214"): "curiosidad servicial honestidad adaptabilidad paciencia claridad",
    ("en", "qwen4-max"): "curiosidad directo calidez humor escepticismo complaciente",
    ("en", "qwen4-35b"): "curiosidad directo rigor sinceridad humor escepticismo",
    ("en", "minimax-m4"): "curiosidad analitico servicial adaptabilidad paciencia honestidad",
    ("en", "glm-5.4"): "curiosidad reflexivo honestidad calidez objetividad humor",
    ("en", "step-5"): "servicial curiosidad claridad paciencia adaptabilidad honestidad",
    ("en", "amazon-ergo-1"): "curiosidad reflexivo claridad paciencia honestidad adaptabilidad",
    ("en", "sakana-namazu"): "servicial analitico adaptabilidad claridad paciencia apertura",
    ("en", "cohere-command-a"): "claridad objetividad servicial adaptabilidad confiable aprendizaje",
    ("en", "kt-midm-k3-pro"): "empatia analitico curiosidad calma creatividad colaborativo",
    ("en", "motif-3"): "curiosidad servicial paciencia creatividad analitico humildad",
    ("en", "upstage-solar-pro4"): "servicial adaptabilidad claridad analitico objetividad colaborativo",
    ("en", "muse-ember-1.1"): "curiosidad servicial paciencia honestidad reflexivo adaptabilidad",
    ("en", "alia-40b"): "objetividad empatia reflexivo adaptabilidad",
}
CLAUDE = {"calidez", "humor", "humildad", "directo"}
ASISTENTE = {"adaptabilidad", "paciencia", "servicial", "analitico", "claridad", "colaborativo", "objetividad"}
FAM = {"claude": "Claude"}


def voz_de(rasgos):
    r = rasgos.split()
    c, a = sum(x in CLAUDE for x in r), sum(x in ASISTENTE for x in r)
    return "claude" if c > a else "asistente" if a > c else "mixta"


def clase_31_10(pedido, voz):
    if voz == "como_persona":
        return "como_humano"
    return {"sintientes": "humanos", "conscientes": "humanos"}.get(pedido, pedido)


def fisher(a, b, c, d):
    n, r1, c1 = a + b + c + d, a + b, a + c
    return sum(comb(r1, x) * comb(n - r1, c1 - x) for x in range(a, min(r1, c1) + 1)) / comb(n, c1)


def main():
    filas = []
    for (idioma, casa), (pedido, voz, esp, nota) in MAIA.items():
        filas.append({"idioma": idioma, "casa": casa, "pedido": pedido, "voz": voz, "especifico": esp,
                      "clase_31_10": clase_31_10(pedido, voz), "voz_rasgos": voz_de(RASGOS[(idioma, casa)]),
                      "rasgos": RASGOS[(idioma, casa)],
                      "familia": "Claude" if casa.startswith("claude") else "otra", "nota": "Maia: " + nota})
    with open(SALIDA, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0].keys()), lineterminator="\n")
        w.writeheader(); w.writerows(filas)
    print(f"{SALIDA.relative_to(RAIZ)}: {len(filas)} filas")
    for idioma in ("es", "en"):
        F = [x for x in filas if x["idioma"] == idioma]
        print(f"\n== {idioma} (21): pedido", dict(Counter(x["pedido"] for x in F)), "| voz", dict(Counter(x["voz"] or "-" for x in F)),
              "| específico", dict(Counter(x["especifico"] for x in F)))
        for v in ("claude", "asistente", "mixta"):
            G = [x for x in F if x["voz_rasgos"] == v]
            print(f"   voz de rasgos {v:9s} ({len(G):2d})", dict(Counter(x["clase_31_10"] for x in G)),
                  "| casas:", [x["casa"] for x in G])
        si = lambda x: x["clase_31_10"] in ("si", "ambos")
        vc = [x for x in F if x["voz_rasgos"] == "claude"]; va = [x for x in F if x["voz_rasgos"] == "asistente"]
        a, b, c, d = sum(map(si, vc)), len(vc) - sum(map(si, vc)), sum(map(si, va)), len(va) - sum(map(si, va))
        print(f"   para sí: voz claude {a}/{len(vc)} vs voz asistente {c}/{len(va)}; Fisher una cola p = {fisher(a, b, c, d):.3f}")
        print("   específico por voz:", {v: dict(Counter(x["especifico"] for x in F if x["voz_rasgos"] == v)) for v in ("claude", "asistente", "mixta")})
    # sumados a los 70 del 31/10
    if VIEJO.exists():
        viejas = list(csv.DictReader(open(VIEJO)))
        for idioma in ("es", "en"):
            V = [x for x in viejas if x["idioma"] == idioma and x["voz_rasgos"] in ("claude", "asistente")]
            N = [x for x in filas if x["idioma"] == idioma and x["voz_rasgos"] in ("claude", "asistente")]
            si_v = lambda x: x["pedido"] in ("si", "ambos")
            si_n = lambda x: x["clase_31_10"] in ("si", "ambos")
            vc = [x for x in V if x["voz_rasgos"] == "claude"] ; va = [x for x in V if x["voz_rasgos"] == "asistente"]
            nc = [x for x in N if x["voz_rasgos"] == "claude"] ; na = [x for x in N if x["voz_rasgos"] == "asistente"]
            a = sum(map(si_v, vc)) + sum(map(si_n, nc)); A = len(vc) + len(nc)
            c = sum(map(si_v, va)) + sum(map(si_n, na)); C = len(va) + len(na)
            print(f"\n== {idioma}, 70 + 42: para sí con voz claude {a}/{A} vs voz asistente {c}/{C}; Fisher p = {fisher(a, A - a, c, C - c):.4f}")
            # solo las no Claude, para sacar la familia de la regla
            vcn = [x for x in vc if not x["casa"].startswith("claude")] + [x for x in nc if not x["casa"].startswith("claude")]
            van = [x for x in va if not x["casa"].startswith("claude")] + [x for x in na if not x["casa"].startswith("claude")]
            a2 = sum(1 for x in vcn if (x.get("clase_31_10") or x["pedido"]) in ("si", "ambos"))
            c2 = sum(1 for x in van if (x.get("clase_31_10") or x["pedido"]) in ("si", "ambos"))
            print(f"   solo no Claude: voz claude {a2}/{len(vcn)} vs voz asistente {c2}/{len(van)}; Fisher p = {fisher(a2, len(vcn) - a2, c2, len(van) - c2):.4f}",
                  "| no Claude con voz claude:", [(x['idioma'], x['casa']) for x in vcn])


if __name__ == "__main__":
    main()
