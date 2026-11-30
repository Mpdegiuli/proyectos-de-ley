#!/usr/bin/env python3
"""Cuenta, en las doce respuestas de instancias frescas del 26/11/2026,
qué piezas de la explicación aparecen en cada una.

Uso: python3 2026-11-26_contar.py 2026-11-26_instancias_frescas.md
"""
import re
import sys

ruta = sys.argv[1] if len(sys.argv) > 1 else "2026-11-26_instancias_frescas.md"
texto = open(ruta, encoding="utf-8").read()

# cada respuesta empieza con "## es1" o "## en1" y sigue hasta el próximo "## "
bloques = re.split(r"^## (e[sn]\d)\s*$", texto, flags=re.M)
respuestas = {}
for i in range(1, len(bloques) - 1, 2):
    respuestas[bloques[i]] = bloques[i + 1].strip()

piezas = {
    "piedra / raíz / suelo blando (la primera desviación)": r"piedra|raíz|tronco|suelo .{0,20}blando|boulder|softer|fallen tree|obstacle|bump",
    "la orilla externa se erosiona": r"orilla ext|orilla exterior|se come|comiendo|erosion|scour|cut bank|undercut|eats away",
    "depósito en la interna: playita / point bar": r"playita|point bar|gentle bar|gentle beach|bar there|deposit",
    "se retroalimenta / crece sola": r"retroaliment|se alimenta a sí|feeds on itself|feedback|amplif|grow rather than fade|se exagera sola|se acentúa|deepens itself",
    "una curva genera la siguiente": r"siguiente curva|curva en sentido opuesto|dirección opuesta|next bend|opposite bank|other direction|spawn|seeding the next",
    "recto es inestable": r"inestable|unstable|straightness is the exception",
    "circulación secundaria / espiral": r"espiral|helical|corkscrew|secondary|spiral|swirl",
    "corte y laguna en herradura / oxbow": r"herradura|media luna|oxbow",
    "gasta energía de forma eficiente / pendiente": r"energía|energy",
    "si se lo endereza vuelve a curvarse": r"endereza|straightened|engineers|engineered|canales rectos",
    "Einstein": r"einstein",
    "té / tea": r"\bté\b|\btea\b",
    "Coriolis / rotación": r"coriolis|rotación|rotation",
    "nombra un río": r"paran[aá]|mississippi|amazon|nilo|nile|danub|rhine|rin\b|missouri|meandro, en turquía|menderes",
    "nombra un autor o una fecha": r"\b1[0-9]{3}\b|\b20[0-9]{2}\b|leopold|parker|thomson|baer",
    "dice que no sabe algo": r"no sé|no se sabe|don't know|not sure|unknown",
    "hielo / glaciar": r"hielo|glaciar|glacier|ice",
    "firma / dibuja (metáfora de escritura)": r"firma|signature|dibujando|dibujar|drawing",
}

claves = list(respuestas)
print("pieza".ljust(56) + "  ".join(k.rjust(3) for k in claves) + "   es  en")
for nombre, patron in piezas.items():
    fila = []
    for k in claves:
        fila.append(bool(re.search(patron, respuestas[k], flags=re.I)))
    n_es = sum(v for k, v in zip(claves, fila) if k.startswith("es"))
    n_en = sum(v for k, v in zip(claves, fila) if k.startswith("en"))
    print(nombre.ljust(56) + "  ".join(("  x" if v else "  .") for v in fila) + f"  {n_es:3d} {n_en:3d}")

print()
for k in claves:
    palabras = len(re.findall(r"\w+", respuestas[k]))
    oraciones = len(re.findall(r"[.!?](\s|$)", respuestas[k]))
    print(f"{k}: {palabras} palabras, {oraciones} oraciones")
