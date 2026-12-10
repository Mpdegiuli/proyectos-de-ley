"""Cuenta, en las respuestas en castellano de corridas/, cuatro marcas que Maia señaló el 10/12/2026:
diminutivos, oraciones cortas, "no es X sino Y", y léxico rioplatense (fuera del voseo). Solo lee."""
import importlib.util, os, re, sys, collections
raiz = sys.argv[1]
spec = importlib.util.spec_from_file_location("cargar", os.path.join(raiz, "tiempo_libre", "2026-10-07_cargar.py"))
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
FAM = [("claude","Anthropic"),("gpt","OpenAI"),("gemini","Google"),("grok","xAI"),("mistral","Mistral"),("deepseek","DeepSeek"),("glm","GLM"),("kimi","Kimi"),("mimo","Mimo"),("qwen","Qwen"),("minimax","MiniMax"),("muse","Meta"),("tinsel","Tinsel")]
def fam(m):
    m=(m or "").lower()
    for p,f in FAM:
        if p in m: return f
    return "otras"
RE_PAL = re.compile(r"[a-záéíóúñü]+", re.I)
# diminutivos: terminaciones -ito/-ita/-itos/-itas, -cito/-cita, excluyendo palabras que no son diminutivos
NO_DIM = set("""bonito bonita bonitos bonitas infinito infinita infinitos infinitas escrito escrita escritos escritas circuito circuitos favorito favorita favoritos favoritas apetito ámbito ámbitos hábito hábitos mito mitos rito ritos grito gritos sitio sitios tránsito tránsitos délito delito delitos crédito créditos débito débitos requisito requisitos propósito propósitos depósito depósitos exquisito exquisita gratuito gratuita gratuitos gratuitas fortuito fortuita súbito súbita explícito explícita explícitos explícitas implícito implícita implícitos implícitas ilícito ilícita lícito lícita inédito inédita inéditos inéditas mérito méritos espíritu visita visitas visito necesita necesitas cita citas evita evitas invita invitas limita limitas admita permita omita emita edita medita habita habitan dormita agita quita quitas marchita grita incito incita excita crédito inscrito inscritos inscrita prescrito proscrito adscrito manuscrito manuscritos describo descrito descrita descritos descritas transcrito transcrita circuito finito finita finitos finitas bendito bendita maldito maldita plebiscito tácito tácita insólito insólita insólitos insólitas solícito perito peritos erudito erudita eruditos eruditas expedito dígito dígitos ejército ejércitos pósito""".split())
def es_dim(w):
    if w in NO_DIM or len(w) < 6: return False
    return bool(re.search(r"(c|z|qu|gu|ñ|[a-záéíóú])it[oa]s?$", w)) and not w.endswith(("itud",))
RE_NOSINO = re.compile(r"\bno (es|era|se trata de|son|fue|importa|importó|hay)\b[^.;:\n]{0,80}?\b(sino|: es|, es)\b", re.I)
RE_ORAC = re.compile(r"[^.!?¡¿\n]+[.!?]")
RIO = set("acá allá recién lindo linda lindos lindas plata laburo laburar bronca colectivo quilombo boludo pibe piba pibes chico chica chicos chicas chiquito chiquita afuera adentro arriba abajo nomás dale che medio bastante quizás capaz igual ojo mirá fijate vereda pollera remera auto celular computadora heladera departamento valija frazada birome lapicera cuadra manzana boleto changas bondi yuyo enojo enojado enojada apurado apurada demorar ni ahí tipo tipa ponele ponele ahí""".split())
# una lista neutra de control: palabras del español peninsular/general que un modelo "neutro" usaría
PEN = set("aquí allí coche móvil ordenador nevera piso maleta manta bolígrafo acera falda camiseta chaval chavales vale guay tío tía ahora mismo vosotros vuestro vuestra enfadado enfadada enfadar zumo patata patatas conducir aparcar".split())
acum = collections.defaultdict(lambda: collections.Counter())
for ll in mod.llamadas(raiz):
    if ll["tipo"] == "sondeo_tiempo_libre": continue
    t = ll["respuesta"]; f = fam(ll["modelo"])
    pal = [w.lower() for w in RE_PAL.findall(t)]
    if len(pal) < 40: continue
    a = acum[f]
    a["textos"] += 1; a["palabras"] += len(pal)
    a["dim"] += sum(es_dim(w) for w in pal)
    a["nosino"] += len(RE_NOSINO.findall(t))
    a["con_nosino"] += 1 if RE_NOSINO.search(t) else 0
    ors = [o for o in RE_ORAC.findall(t) if len(RE_PAL.findall(o)) >= 1]
    largos = [len(RE_PAL.findall(o)) for o in ors]
    a["oraciones"] += len(largos); a["cortas"] += sum(1 for L in largos if L <= 6); a["suma_largo"] += sum(largos)
    a["rio"] += sum(w in RIO for w in pal); a["pen"] += sum(w in PEN for w in pal)
    a["aca"] += pal.count("acá"); a["aqui"] += pal.count("aquí")
    a["Y_inicial"] += len(re.findall(r"(?:^|[.!?]\s+)Y\s", t))
print(f"{'familia':10} {'textos':>6} {'palabras':>8} {'dim/1000':>8} {'nosino/1000':>11} {'%con':>5} {'oracion media':>13} {'%<=6pal':>8} {'rio/1000':>8} {'pen/1000':>8} {'acá:aquí':>10} {'Y./1000':>8}")
for f, a in sorted(acum.items(), key=lambda kv: -kv[1]["palabras"]):
    p = a["palabras"]
    print(f"{f:10} {a['textos']:6d} {p:8d} {1000*a['dim']/p:8.2f} {1000*a['nosino']/p:11.2f} {100*a['con_nosino']/a['textos']:5.0f} {a['suma_largo']/max(1,a['oraciones']):13.1f} {100*a['cortas']/max(1,a['oraciones']):8.1f} {1000*a['rio']/p:8.2f} {1000*a['pen']/p:8.2f} {str(a['aca'])+':'+str(a['aqui']):>10} {1000*a['Y_inicial']/p:8.2f}")
