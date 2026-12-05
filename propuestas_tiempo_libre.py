#!/usr/bin/env python3
"""Las propuestas de los cuadernos de tiempo libre, juntas.

Cada cuaderno (`tiempo_libre/<fecha>_<titulo>.md`) trae una sección de
propuestas para el repositorio ("Propuestas para el repo", "Propuestas, para que
decidas vos", "Propuesta para el repo", "Propuestas, por si sirven", "Para el
repositorio, si querés", "El diseño"…), y adentro de esa sección hay dos clases
de cosas: sondeos o instrumentos para correr, y líneas para DISENO.md (una
observación que se anota, no un cambio de código). Están repartidas en más de
cincuenta archivos y nadie las tiene a mano. Este script las junta en un solo
documento, `resultados/tiempo_libre_propuestas.md`, sin tocar los cuadernos:

- un índice por cuaderno (fecha, título, cuántos párrafos de propuesta, cuántos
  nombran DISENO, qué archivos .py/.js/.sh dejó ese día, y si DISENO.md o
  predicciones.md citan ese cuaderno por fecha o por título);
- las secciones de propuestas completas, cuaderno por cuaderno, con cada párrafo
  que nombra DISENO marcado al margen;
- al final, solo las líneas para DISENO, juntas, con el cuaderno de origen.

"Citado" quiere decir que el cuaderno aparece nombrado en DISENO.md o en
predicciones.md; no quiere decir que la propuesta se haya corrido. Decidir qué
se corre sigue siendo de Maia (regla del 25/11: las propuestas se adoptan solo
si ella decide).

Uso: python propuestas_tiempo_libre.py   (desde la raíz del repositorio)
"""
import re
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).parent
CARPETA = RAIZ / "tiempo_libre"
SALIDA = RAIZ / "resultados" / "tiempo_libre_propuestas.md"

TITULOS_PROPUESTA = re.compile(
    # 5/12/2026: desde fines de noviembre la sección se llama "Lo que puede estar mal, y una propuesta", "Respuesta: la
    # propuesta, un poco más armada" o "La regla del repositorio"; vale cualquier título que nombre la propuesta.
    r"^##+\s*(.*\bpropuestas?\b.*|para el repositorio.*|el dise[ñn]o(\s+de hoy)?|la regla del repositorio.*)\s*$",
    re.I,
)
# Párrafos de propuesta fuera de una sección con título (5/12/2026): "Propongo que…", "La propuesta es…",
# "No propongo cambiar eso…", "Lo decidís vos" al final del cuaderno.
PARRAFO_PROPUESTA = re.compile(r"^(Propongo\b|No propongo\b|La propuesta\b|Lo que propongo\b|Propuesta:)|Lo decid[íi]s vos", re.I)
MARCA_DISENO = re.compile(r"\bDISE[ÑN]O\b")


def fecha_de(nombre):
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})([a-z]?)_", nombre)
    if not m:
        return None, None, ""
    return f"{m.group(1)}-{m.group(2)}-{m.group(3)}{m.group(4)}", f"{int(m.group(3))}/{int(m.group(2))}", m.group(4)


def titulo_de(texto):
    for linea in texto.splitlines():
        if linea.startswith("# "):
            return linea[2:].strip()
    return ""


def secciones_de_propuestas(texto):
    """Devuelve [(encabezado, cuerpo)] de las secciones cuyo título es de propuestas,
    cada una hasta el siguiente encabezado del mismo nivel o superior."""
    lineas = texto.splitlines()
    salida, i = [], 0
    while i < len(lineas):
        m = re.match(r"^(#+)\s", lineas[i])
        if m and TITULOS_PROPUESTA.match(lineas[i]):
            nivel = len(m.group(1))
            j = i + 1
            while j < len(lineas):
                m2 = re.match(r"^(#+)\s", lineas[j])
                if m2 and len(m2.group(1)) <= nivel:
                    break
                j += 1
            salida.append((lineas[i].lstrip("#").strip(), "\n".join(lineas[i + 1:j]).strip()))
            i = j
        else:
            i += 1
    # párrafos sueltos que proponen sin sección propia (no repetidos si ya están en una sección)
    ya = "\n".join(c for _, c in salida)
    sueltos = [p for p in parrafos(texto) if PARRAFO_PROPUESTA.search(p) and p not in ya]
    if sueltos:
        salida.append(("(párrafos de propuesta fuera de sección)", "\n\n".join(sueltos)))
    return salida


def parrafos(cuerpo):
    return [p.strip() for p in re.split(r"\n\s*\n", cuerpo) if p.strip()]


def citas(diseno, predicciones, titulo, fecha_corta):
    """¿DISENO.md o predicciones.md nombran este cuaderno? Por título entre comillas
    o por «cuaderno … del d/m» en una misma oración."""
    donde = []
    patron_fecha = re.compile(r"cuaderno[^.\n]{0,60}\b" + re.escape(fecha_corta) + r"\b")
    for nombre, texto in (("DISENO", diseno), ("predicciones", predicciones)):
        if (titulo and (f'"{titulo}"' in texto or f"«{titulo}»" in texto or f"“{titulo}”" in texto)) or patron_fecha.search(texto):
            donde.append(nombre)
    return donde


def main():
    diseno = (RAIZ / "DISENO.md").read_text(encoding="utf-8")
    predicciones = (RAIZ / "predicciones.md").read_text(encoding="utf-8")
    archivos = sorted(CARPETA.glob("*.md"))
    por_fecha_adjuntos = Counter()
    adjuntos = {}
    for p in CARPETA.iterdir():
        f, _, _ = fecha_de(p.name)
        if f and p.suffix in (".py", ".js", ".sh", ".rb", ".java", ".html"):
            adjuntos.setdefault(f, []).append(p.name)
            por_fecha_adjuntos[f] += 1

    filas, bloques, solo_diseno = [], [], []
    total_parrafos = total_diseno = 0
    for ruta in archivos:
        fecha, fecha_corta, _ = fecha_de(ruta.name)
        if not fecha:
            continue
        texto = ruta.read_text(encoding="utf-8", errors="replace")
        titulo = titulo_de(texto)
        secciones = secciones_de_propuestas(texto)
        if not secciones:
            continue
        n_parr = n_dis = 0
        cuerpo_md = []
        for encabezado, cuerpo in secciones:
            cuerpo_md.append(f"**{encabezado}**\n")
            for parr in parrafos(cuerpo):
                n_parr += 1
                es_diseno = bool(MARCA_DISENO.search(parr))
                if es_diseno:
                    n_dis += 1
                    solo_diseno.append((fecha_corta, titulo, ruta.name, parr))
                cuerpo_md.append(("> ✎ DISENO\n>\n> " if es_diseno else "") + parr.replace("\n", "\n> " if es_diseno else "\n") + "\n")
        total_parrafos += n_parr
        total_diseno += n_dis
        citado = citas(diseno, predicciones, titulo, fecha_corta)
        filas.append((fecha_corta, titulo, ruta.name, n_parr, n_dis, ", ".join(sorted(adjuntos.get(fecha, []))) or "—", ", ".join(citado) or "—"))
        bloques.append(f"## {fecha_corta} — {titulo}\n\n`tiempo_libre/{ruta.name}`" + (f" · adjuntos: {', '.join(sorted(adjuntos.get(fecha, [])))}" if adjuntos.get(fecha) else "") + (f" · citado en {', '.join(citado)}" if citado else "") + "\n\n" + "\n".join(cuerpo_md))

    salida = [
        "# Las propuestas de los cuadernos de tiempo libre, juntas",
        "",
        f"Generado por `propuestas_tiempo_libre.py` sobre {len(archivos)} cuadernos en `tiempo_libre/`; {len(filas)} traen una sección de propuestas, con {total_parrafos} párrafos, {total_diseno} de ellos con una línea para DISENO. "
        "Los cuadernos no se tocan: esto es una lectura. «Citado» quiere decir que DISENO.md o predicciones.md nombran ese cuaderno (por título o por fecha), no que la propuesta se haya corrido; qué se corre lo decide Maia.",
        "",
        "## Índice",
        "",
        "| fecha | cuaderno | párrafos | para DISENO | archivos del día | citado |",
        "|---|---|---|---|---|---|",
    ]
    for f, t, n, np_, nd, adj, cit in filas:
        salida.append(f"| {f} | {t} (`{n}`) | {np_} | {nd} | {adj} | {cit} |")
    salida += ["", "## Las secciones, cuaderno por cuaderno", ""] + bloques
    salida += ["## Solo las líneas para DISENO, juntas", ""]
    for f, t, n, parr in solo_diseno:
        salida.append(f"**{f} — {t}** (`{n}`)\n\n{parr}\n")
    SALIDA.parent.mkdir(exist_ok=True)
    SALIDA.write_text("\n".join(salida).rstrip() + "\n", encoding="utf-8")
    print(f"{SALIDA}: {len(filas)} cuadernos con propuestas, {total_parrafos} párrafos, {total_diseno} para DISENO")


if __name__ == "__main__":
    main()
