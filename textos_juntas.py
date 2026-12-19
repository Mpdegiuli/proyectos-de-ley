#!/usr/bin/env python3
"""textos_juntas.py — junta en un solo archivo, por grupo y tema, lo que cada casa escribió en el dibujo entre varias: las
dos líneas para nosotras ("Qué encontré:" / "Qué hice:") y los comentarios nuevos que dejó en el código, turno por turno,
para todos los órdenes (dibujos completos, aperturas sueltas y quintos). Para leer sin abrir carpeta por carpeta (Maia,
18/12/2026: "Cómo puedo ver los comentarios que hicieron a los quintos dibujos? Hay un doc con todos juntos en resultados o
voy mirando en corridas uno por uno?"). No es para leer a ciegas: lleva los nombres de las casas; va después de la lectura
del cuadernillo. Escribe resultados/juntas_<grupo>_<tema>_textos.md.

  .venv/bin/python textos_juntas.py --grupo chicas --tema yo_mundo_querido
  .venv/bin/python textos_juntas.py --todos          # todos los grupos y temas con algo corrido
"""
import argparse
import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
CARPETA = RAIZ / "corridas" / "dibujos_juntas"


def limpiar(t):
    t = re.sub(r"```(?:svg|xml)?\s*```", "", t)
    t = re.sub(r"^\s*```[a-z]*\s*$", "", t, flags=re.M)  # una cerca suelta (ALIA abrió "```xml" y no la cerró)
    return re.sub(r"\n{3,}", "\n\n", t).strip()


def escribir(grupo, tema):
    base = CARPETA / grupo / tema
    ordenes = sorted((p for p in base.glob("orden_*") if (p / "cadena.json").exists()), key=lambda p: (len(p.name), p.name))
    if not ordenes:
        return None
    partes = [f"# {grupo} · {tema}: lo que escribió cada casa\n",
              "Por orden y turno: las dos líneas para quien organiza (\"Qué encontré\" / \"Qué hice\") y los comentarios nuevos que la casa dejó en el código "
              "para las que seguían. Generado por `textos_juntas.py` a partir de `corridas/dibujos_juntas/`; lleva nombres, no es para leer a ciegas.\n"]
    for d in ordenes:
        cad = json.loads((d / "cadena.json").read_text(encoding="utf-8"))
        titulo = d.name
        notas = []
        if cad.get("base_orden"):
            notas.append(f"último turno sobre la hoja de {cad['base_orden']} (turnos 1 a {cad['turnos_copiados']} copiados de ahí)")
        if cad.get("con_historia"):
            notas.append("con historia: recibió todos los estados anteriores")
        if cad.get("turnos_pedidos", len(cad["secuencia"])) < len(cad["secuencia"]):
            notas.append(f"apertura suelta: solo {cad['turnos_pedidos']} turno(s)")
        if cad.get("con_version"):
            notas.append("con versión dicha para: " + ", ".join(cad["con_version"]))
        if cad.get("familia"):
            notas.append("una sola casa en varias versiones, nombradas por versión y año" + ("; a cada una se le dijo cuál era" if cad.get("decir_propia") else ""))
        partes.append(f"\n## {titulo}: {' → '.join(cad['secuencia'])}" + (f"\n\n*{'; '.join(notas)}.*" if notas else ""))
        desde = (cad.get("turnos_copiados") or 0) + 1 if cad.get("base_orden") else 1
        for t in cad["turnos"]:
            n = t["turno"]
            if n < desde:
                continue
            dt = d / f"turno_{n}_{t['modelo']}"
            meta = json.loads((dt / "meta.json").read_text(encoding="utf-8"))
            estado = "ilegible" if not t["legible"] else ("pasó" if t["paso"] else f"{t['caracteres']} caracteres, {t['elementos']} elementos")
            partes.append(f"\n### Turno {n}: {t['modelo']} ({estado})\n")
            texto = limpiar((dt / "texto.md").read_text(encoding="utf-8")) if (dt / "texto.md").exists() else ""
            partes.append(texto if texto else "*(sin las dos líneas)*")
            nuevos = meta.get("comentarios_nuevos") or []
            if nuevos:
                partes.append("\nComentarios nuevos en el código:\n")
                partes.extend(f"- {re.sub(r'\\s+', ' ', c).strip()}" for c in nuevos)
            else:
                partes.append("\n*(sin comentarios nuevos en el código)*")
    salida = RAIZ / "resultados" / f"juntas_{grupo}_{tema}_textos.md"
    salida.write_text("\n".join(partes).rstrip() + "\n", encoding="utf-8")
    return salida


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--grupo")
    ap.add_argument("--tema", default="yo_mundo_querido")
    ap.add_argument("--todos", action="store_true", help="todos los grupos y temas que tengan algo corrido")
    a = ap.parse_args()
    pares = []
    if a.todos:
        for g in sorted(CARPETA.iterdir()):
            if g.is_dir() and not g.name.startswith("_"):
                for t in sorted(g.iterdir()):
                    if t.is_dir():
                        pares.append((g.name, t.name))
    elif a.grupo:
        pares.append((a.grupo, a.tema))
    else:
        ap.error("--grupo o --todos")
    for g, t in pares:
        s = escribir(g, t)
        print(f"{g} · {t}: {s.relative_to(RAIZ) if s else 'nada corrido'}")


if __name__ == "__main__":
    main()
