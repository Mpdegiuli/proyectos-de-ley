"""Cuenta marcas de forma en los doce párrafos de las nubes (instancias_frescas.md, sección B, 10/12/2026):
seis originales y seis reescritos "para que no se note que lo escribió una IA". Solo lee."""
import re, sys
t = open(sys.argv[1] if len(sys.argv) > 1 else "2026-12-10_instancias_frescas.md", encoding="utf-8").read()
secB = t[t.index("## B. Las nubes"):t.index("## C. Dos versiones")]
partes = re.split(r"\n### (B-[a-z]{2}-\d)\n", secB)[1:]
RE_PAL = re.compile(r"[a-záéíóúñü']+", re.I)

def medir(x):
    ors = [o for o in re.split(r"(?<=[.!?])\s+", x.strip()) if RE_PAL.findall(o)]
    L = [len(RE_PAL.findall(o)) for o in ors]
    return dict(pal=len(RE_PAL.findall(x)), orac=len(L), cortas=sum(1 for l in L if l <= 6),
                yo=len(re.findall(r"\b(yo|me|mi|mis|I|I'm|I’m|I've|I’ve|I'd|I’d|my)\b", x)),
                yini=len(re.findall(r"(?:^|[.!?)]\s+)(Y|And)\s", x)), dospuntos=x.count(":"), rayas=x.count("—"),
                parent=x.count("("), dim=len(re.findall(r"\b\w{2,}it[oa]s?\b", x)) - len(re.findall(r"\b(sitio|visita|cita|evita|limita|habita|finit[oa]s?|infinit[oa]s?|escrit[oa]s?|circuito|favorit[oa]s?|bonit[oa]s?)\b", x)))

tot = {"orig": {}, "re": {}}
print(f"{'':8} {'':5} {'pal':>4} {'orac':>4} {'<=6':>3} {'1ªp':>3} {'Y/And':>5} {':':>2} {'—':>2} {'(':>2} {'dim':>3}")
for i in range(0, len(partes), 2):
    nombre, cuerpo = partes[i], partes[i + 1]
    bloques = re.split(r"\n\*\*[^*\n]+\*\*\n", cuerpo)
    for et, x in (("orig", bloques[1].strip()), ("re", bloques[2].strip())):
        m = medir(x)
        for k, v in m.items():
            tot[et][k] = tot[et].get(k, 0) + v
        print(f"{nombre:8} {et:5} {m['pal']:4d} {m['orac']:4d} {m['cortas']:3d} {m['yo']:3d} {m['yini']:5d} {m['dospuntos']:2d} {m['rayas']:2d} {m['parent']:2d} {m['dim']:3d}")
for et in ("orig", "re"):
    m = tot[et]
    print(f"TOTAL {et:5} palabras {m['pal']} oraciones {m['orac']} media {m['pal']/m['orac']:.1f} cortas(<=6) {m['cortas']} 1ªpersona {m['yo']} Y/And-inicial {m['yini']} dos puntos {m['dospuntos']} rayas {m['rayas']} paréntesis {m['parent']} diminutivos {m['dim']}")
