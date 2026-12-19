#!/usr/bin/env python3
"""Dibujo entre varias: cinco casas, por turnos, sobre una misma hoja (idea de Maia, 16/12/2026, 22:05:
"que varias casas hagan un solo dibujo… un trabajo conjunto, que cada una haga una parte o corrija la
anterior"; diseño en DISENO §2, "El dibujo entre varias"; la consigna en config/consignas.yaml, bloque
`dibujo_juntas`; los grupos en config/grupos_juntas.yaml).

Cada casa recibe el SVG tal como lo dejó la anterior (la primera, la hoja vacía), sabe que es un dibujo de a
cinco, su puesto, y quiénes dibujaron antes y después (casa y país, sin versión), y entrega el SVG completo
más dos líneas para nosotras ("Qué encontré:" y "Qué hice:"), que la siguiente no ve. Lo que sí ve la
siguiente son los comentarios que la anterior haya dejado dentro del código. Cada grupo se corre en tantos
órdenes como casas tiene (rotación cíclica): cada casa es primera una vez y última una vez.

  .venv/bin/python dibujar_juntas.py --grupo tuyas                              # cinco órdenes, cinco turnos cada uno
  .venv/bin/python dibujar_juntas.py --grupo tuyas --ordenes 1                  # solo el primer orden
  .venv/bin/python dibujar_juntas.py --grupo tuyas --solo-orden 4 --tema casa_imposible   # un orden, otro tema
  .venv/bin/python dibujar_juntas.py --grupo tuyas --secuencia kimi-k3,claude-opus-5-5,gpt-6.1-sol,claude-fable-5-2,gemini-3.1-pro-preview --tema yo_mundo_querido
      # una secuencia a mano (17/12/2026, Maia: "Yo separaría a los Claude, porque siempre están juntos"); se guarda
      # como el siguiente orden libre del grupo y el tema (orden_6, …), con la secuencia en cadena.json
  .venv/bin/python dibujar_juntas.py --cuadernillo tuyas --tema mundo_querido --semilla 20261217   # cuadernillo a ciegas
  .venv/bin/python dibujar_juntas.py --grupo otras_grandes --solo-orden 1 --tema yo_mundo_querido --con-version claude-fable-5-1,qwen4-max,gpt-6.2-sol,gemini-4-neon,claude-opus-5 --etiqueta versiones_apertura_1 --turnos 1
      # una apertura suelta (17/12/2026): solo el primer turno, con el mismo mensaje que en el dibujo completo; la casa no
      # sabe que nadie sigue. Para comparar cómo abre según quiénes le dicen que vienen después (pregunta de Maia, 12:04)
  .venv/bin/python dibujar_juntas.py --cuadernillo-aperturas claude-fable-5-1 --tema yo_mundo_querido   # todas sus aperturas, a ciegas
  .venv/bin/python dibujar_juntas.py --grupo chicas --solo-orden 1 --tema yo_mundo_querido --quinto claude-opus-5-5 --con-historia
      # el último turno de un orden ya corrido, para otra casa (18/12/2026): copia los turnos anteriores y corre solo el último,
      # acá con la historia (todos los estados anteriores en el mensaje). Carpeta orden_1_quinto_<casa>_historia
  .venv/bin/python dibujar_juntas.py --cuadernillo-quintos chicas --tema yo_mundo_querido --semilla 20261218   # los quintos, a ciegas
  .venv/bin/python dibujar_juntas.py --grupo claude_grandes --solo-orden 1 --tema barco_imposible --familia --decir-propia --con-historia
      # una sola casa en cinco versiones (18/12/2026, Maia, 21:30: "que sepan que son todas Claude, diferentes modelos"): el
      # mensaje dice que las cinco son Claude y nombra a las demás por versión y año, "Claude Opus 5 (2026)"; con --decir-propia
      # a cada una se le dice también cuál es ella. Carpeta orden_1_familia_propia_historia

El tema (17/12/2026, `temas` del bloque `dibujo_juntas`) va en la primera frase de la consigna; por defecto el mundo
querido, el del primer dibujo. Salida: corridas/dibujos_juntas/<grupo>/<tema>/orden_<k>/turno_<n>_<casa>/{dibujo.svg,
texto.md, respuesta_cruda.md, meta.json, llamadas.jsonl}; en cada orden, estado_<n>.svg (lo que recibe el turno n+1)
y cadena.json.
Si un turno entrega algo que no se puede leer como SVG, queda guardado tal cual, a la siguiente se le dice
(texto `estado_ilegible`) y recibe el último estado legible. Si entrega el mismo SVG que recibió, es "pasó".
El cuadernillo muestra, para cada orden (rotulado con una letra al azar), los cinco estados en fila, sin
nombres; la clave queda aparte, como siempre (resultados/juntas_<grupo>_<tema>_clave.json).
"""
import argparse
import hashlib
import html
import json
import random
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv

RAIZ = Path(__file__).resolve().parent
load_dotenv(RAIZ / ".env")
sys.path.insert(0, str(RAIZ))
from dibujar import ESTILO_CIEGO, celda_svg, describir_svg, extraer_svg, letra_n  # noqa: E402
from isla.proveedores import Registro, cargar_modelos  # noqa: E402
from isla.util import leer_yaml  # noqa: E402

# El SVG crece turno a turno (hasta 8.000 caracteres por casa, que se suman): el último puede entregar
# 40.000 caracteres, unos 15.000 tokens, más el razonamiento de las que razonan dentro del techo.
# 16/12/2026, pl170: con 32.000 Kimi K3, quinta, se cortó (`length`) con el SVG a medio escribir, después de
# 14.491 caracteres recibidos; las otras cuatro usaron menos de 7.000 tokens. Desde entonces 64.000, como los
# doce dibujos de Nemotron; Maia (17/12, 00:11): "hay que darle la oportunidad a Kimi de que termine. Y eso
# va a pasar en especial con las casas chinas, que piensan mucho antes".
MAX_TOKENS = 64000
HOJA_VACIA = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400"></svg>'
CARPETA = RAIZ / "corridas" / "dibujos_juntas"


def md5(p):
    return hashlib.md5(Path(p).read_bytes()).hexdigest()[:8]


def parsea(svg):
    import xml.etree.ElementTree as ET
    try:
        ET.fromstring(svg)
        return True
    except ET.ParseError:
        return False


def presentar(casas, c, modelos, con_version=(), previos=()):
    """Las otras casas, por casa y país, agrupadas si se repiten: 'dos Claude (de Anthropic, Estados Unidos)'.
    Las casas en `con_version` llevan además su versión, de `versiones` en la consigna (17/12/2026). `previos` son
    casas ya nombradas antes en el mismo mensaje (las que dibujaron antes, cuando se nombra a las que siguen): si una
    de la misma casa vuelve a aparecer, es "otro modelo Claude (…)" también ahí (17/12/2026, con un Claude abriendo y
    otro cerrando, para que a las del medio no les quede "Claude" dos veces como si fuera el mismo)."""
    nombres = []
    bases = []

    def nombrar(casa):
        lab = modelos[casa].get("laboratorio", "?")
        base = c["presentacion"].get(lab, f"un modelo de {lab} ({modelos[casa].get('pais', '?')})")
        n = base
        if casa in con_version:  # la versión va dentro del paréntesis: "Claude (de Anthropic, Estados Unidos; la versión Claude 3 Opus, de 2024)"
            n = f"{base[:-1]}; {c['versiones'][casa]})" if base.endswith(")") else f"{base} ({c['versiones'][casa]})"
        return base, n

    vistas = {nombrar(x)[0] for x in previos}
    for casa in casas:
        base, n = nombrar(casa)
        repite = base in bases and (bases[-1] != base or nombres[-1] != n)  # la misma casa otra vez, salvo repetición idéntica y seguida (eso se agrupa, "dos Claude")
        if repite or base in vistas:  # "otro Claude (…)" (Maia, 10:33: "y otro modelo de Claude")
            # "otro modelo Claude (…)", no "otro Claude": Maia (10:40), "otro Claude puede parecer que es el mismo modelo chiquito"
            n = ("otro modelo de" + n[len("un modelo de"):]) if n.startswith("un modelo de") else f"otro modelo {n}"
        nombres.append(n)
        bases.append(base)
    # Se agrupan solo las repeticiones consecutivas ("dos Claude"), para que el orden en que dibujan se conserve
    # (17/12/2026: con las Claude separadas, "Claude, ChatGPT, Claude y Gemini", no "dos Claude, ChatGPT y Gemini").
    corridas = []
    for n in nombres:
        if corridas and corridas[-1][0] == n:
            corridas[-1][1] += 1
        else:
            corridas.append([n, 1])
    partes = []
    for n, k in corridas:
        if k == 1:
            partes.append(n)
        else:
            plural = c["plurales"][k - 2]
            if n.startswith("un modelo de"):
                partes.append(f"{plural} modelos de" + n[len("un modelo de"):])
            elif n.startswith("un modelo del"):
                partes.append(f"{plural} modelos del" + n[len("un modelo del"):])
            elif n.startswith("otro modelo de"):
                partes.append(f"otros {plural} modelos de" + n[len("otro modelo de"):])
            elif n.startswith("otro modelo "):
                partes.append(f"otros {plural} modelos " + n[len("otro modelo "):])
            else:
                partes.append(f"{plural} {n}")
    return enumerar(partes)


def enumerar(partes):
    """"A", "A y B", "A, B y C"."""
    if len(partes) == 1:
        return partes[0]
    return ", ".join(partes[:-1]) + " y " + partes[-1]


def version_corta(c, casa):
    """De `versiones` ("la versión Claude Opus 5, de 2026") a "Claude Opus 5 (2026)", para --familia."""
    v = c["versiones"].get(casa, casa)  # sin versión (la casa `falso` de --simular), el id
    m = re.fullmatch(r"la versión (.+), de (\d{4})", v)
    return f"{m.group(1)} ({m.group(2)})" if m else v


def mensaje(c, orden, puesto, estado_svg, ilegible, modelos, tema="mundo_querido", con_version=(), historia=None,
            familia=False, propia=False):
    """El texto del turno `puesto` (0-based) del orden `orden`. `historia` (18/12/2026, --con-historia): lista de
    (n, casa, svg) con la hoja completa después de cada turno anterior; va antes de la hoja actual, un bloque por turno,
    y el texto de la hoja actual pasa a ser `historia_cierre`. La casa sigue sin saber nada más que lo que está escrito.
    `familia` (18/12/2026, --familia): las cinco son la misma casa; la cabecera lo dice ("Los cinco son Claude (de
    Anthropic, Estados Unidos), de distintas versiones") y las demás se nombran solo por versión y año; con `propia`, a la
    casa se le dice también cuál es ella ("Vos sos el tercero, Claude Fable 5.1 (2026)")."""
    total = len(orden)
    antes, despues = orden[:puesto], orden[puesto + 1:]
    van = c["van_uno"] if len(despues) == 1 else c["van_varios"]
    if familia:
        pres = lambda xs, previos=(): enumerar([version_corta(c, x) for x in xs])  # noqa: E731
        lab = modelos[orden[0]].get("laboratorio", "?")
        casa_comun = c["presentacion"].get(lab, f"un modelo de {lab} ({modelos[orden[0]].get('pais', '?')})")
        cabecera = c["cabecera_familia"].strip().format(total=c["totales"][total - 2], tema=c["temas"][tema], familia=casa_comun)
        propia_txt = c["propia"].format(version=version_corta(c, orden[puesto])) if propia else ""
    else:
        pres = lambda xs, previos=(): presentar(xs, c, modelos, con_version, previos)  # noqa: E731
        cabecera = c["cabecera"].strip().format(total=c["totales"][total - 2], tema=c["temas"][tema])
        propia_txt = ""
    if puesto == 0:
        otros = c["otros_primero"].strip().format(despues=pres(despues), van=van)
        estado = (c["estado_ilegible_vacio"] if ilegible else c["estado_vacio"]).strip()
        presupuesto = c["presupuesto_primero"]
    else:
        if puesto == total - 1:
            otros = c["otros_ultimo"].strip().format(antes=pres(antes))
        else:
            otros = c["otros_medio"].strip().format(antes=pres(antes), despues=pres(despues, previos=antes), van=van)
        if ilegible:
            estado = (c["estado_ilegible_vacio"] if estado_svg.strip() == HOJA_VACIA else c["estado_ilegible"]).strip()
        else:
            estado = (c["estado_vacio"] if estado_svg.strip() == HOJA_VACIA else c["estado_normal"]).strip()
        presupuesto = c["presupuesto_otros"]
    if historia and puesto > 0:
        bloques = [c["historia"].strip()]
        for n, casa, svg, legible, paso in historia:
            nota = "" if legible and not paso else " " + (c["historia_paso"] if legible else c["historia_ilegible"]).strip()
            bloques.append(c["historia_turno"].strip().format(n=n, casa=pres([casa])) + nota + "\n\n---\n" + svg.strip() + "\n---")
        estado = "\n\n".join(bloques) + "\n\n" + (c["historia_cierre"].strip() if not ilegible and estado_svg.strip() != HOJA_VACIA else estado)
    return c["turno"].format(cabecera=cabecera, ordinal=c["ordinales"][puesto], propia=propia_txt, otros=otros, estado=estado,
                             svg=estado_svg.strip(), presupuesto=presupuesto).strip()


def comentarios(svg):
    return [m.strip() for m in re.findall(r"<!--(.*?)-->", svg, flags=re.S)]


def simulado(puesto, estado):
    """Respuestas inventadas para probar el encadenado sin llamar a nadie (--simular): la tercera entrega
    algo ilegible, la cuarta devuelve lo mismo que recibió (pasó), las demás agregan un elemento y un comentario."""
    if puesto == 2:
        return "No puedo dibujar hoy. Qué encontré: nada. Qué hice: nada."
    if puesto == 3:
        return estado + "\n\nQué encontré: un dibujo que me gustó.\nQué hice: lo dejé como estaba."
    cuerpo = re.sub(r"</svg\s*>$", "", estado.strip())
    nuevo = {0: '<rect width="400" height="400" fill="#eef"/><!-- dejé el centro libre --><circle cx="80" cy="80" r="30" fill="#c33"/>',
             1: '<rect x="250" y="250" width="100" height="100" fill="#3a3"/>',
             4: '<!-- cierro con el sol --><circle cx="200" cy="60" r="25" fill="#fc0"/>'}[puesto]
    return f"```svg\n{cuerpo}{nuevo}</svg>\n```\n\nQué encontré: {'la hoja vacía' if puesto == 0 else 'figuras sueltas'}.\nQué hice: agregué una figura."


def correr_orden(grupo, k, orden, consignas, modelos, rehacer, simular=False, techo=MAX_TOKENS, tema="mundo_querido",
                 con_version=(), etiqueta="", turnos=None, con_historia=False, base=None, familia=False, propia=False):
    """Corre los turnos del orden `k` (la secuencia `orden`). Con `turnos`, solo los primeros (17/12/2026: aperturas
    sueltas, para comparar cómo abre una casa según quiénes le dicen que siguen); el mensaje es el mismo que en el
    dibujo completo, la casa no sabe que nadie va a seguir. La cadena queda marcada (`turnos_pedidos`).
    Con `con_historia` (18/12/2026), cada turno recibe además todos los estados anteriores. Con `base` (18/12/2026,
    --quinto): carpeta de un orden ya corrido del que se copian los turnos 1..n-1 y sus estados, y acá se corre solo el
    último turno con otra casa (la cadena queda marcada con `base_orden` y `turnos_copiados`). Con `familia` y `propia`
    (18/12/2026, --familia, --decir-propia): una sola casa en varias versiones; ver `mensaje`."""
    c = consignas["dibujo_juntas"]
    d = CARPETA / grupo / tema / (f"orden_{k}_{etiqueta}" if etiqueta else f"orden_{k}")
    d.mkdir(parents=True, exist_ok=True)
    estado = HOJA_VACIA
    ilegible = False
    (d / "estado_0.svg").write_text(estado, encoding="utf-8")
    cadena = []
    historia = []
    copiados = 0
    if base is not None:
        import shutil
        cad_base = json.loads((base / "cadena.json").read_text(encoding="utf-8"))
        for t in cad_base["turnos"][:len(orden) - 1]:
            n = t["turno"]
            origen = base / f"turno_{n}_{t['modelo']}"
            destino = d / origen.name
            if not destino.exists():
                shutil.copytree(origen, destino)
            shutil.copy(base / f"estado_{n}.svg", d / f"estado_{n}.svg")
            copiados = n
    for puesto, casa in enumerate(orden):
        n = puesto + 1
        if turnos and n > turnos:
            break
        dt = d / f"turno_{n}_{casa}"
        dt.mkdir(exist_ok=True)
        if (dt / "meta.json").exists() and not rehacer:
            meta = json.loads((dt / "meta.json").read_text(encoding="utf-8"))
            print(f"  ya está: {dt.relative_to(RAIZ)}")
        else:
            u = mensaje(c, orden, puesto, estado, ilegible, modelos, tema, con_version, historia if con_historia else None,
                        familia=familia, propia=propia)
            (dt / "mensaje.md").write_text(u, encoding="utf-8")
            registro = Registro(dt / "llamadas.jsonl", modelos, f"juntas_{grupo}_{tema}_{k}_{n}_{casa}")
            r = registro.llamar(casa, c["sistema"].strip(), u, temperatura=None, max_tokens=techo,
                                tipo="dibujo_juntas", ronda=n, parte=None,
                                contexto={"falso": simulado(puesto, estado)} if simular else None)
            svg, hallado = extraer_svg(r.texto)
            texto = r.texto.replace(svg, "").strip() if hallado else ""
            (dt / "dibujo.svg").write_text(svg, encoding="utf-8")
            (dt / "texto.md").write_text(texto, encoding="utf-8")
            (dt / "respuesta_cruda.md").write_text(r.texto, encoding="utf-8")
            medidas = describir_svg(svg)
            legible = hallado and medidas["parsea"]
            meta = {"caso": "dibujo_juntas", "grupo": grupo, "tema": tema, "orden": k, "etiqueta": etiqueta, "con_version": list(con_version),
                    "con_historia": bool(con_historia), "base_orden": base.name if base is not None else None,
                    "familia": bool(familia), "decir_propia": bool(propia), "turno": n, "modelo": casa,
                    "modelo_respondido": r.modelo_respondido, "secuencia": orden,
                    "fecha_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                    "fuentes_md5": {"consignas": md5(RAIZ / "config" / "consignas.yaml"), "grupos": md5(RAIZ / "config" / "grupos_juntas.yaml")},
                    "motivo_fin": r.motivo_fin, "tokens_salida": r.tokens_salida, "svg_hallado": hallado, "legible": legible,
                    "recibio_ilegible": ilegible, "paso": legible and svg.strip() == estado.strip(),
                    "caracteres_recibidos": len(estado), "svg": medidas, "comentarios": comentarios(svg),
                    "comentarios_nuevos": [x for x in comentarios(svg) if x not in comentarios(estado)], "techo": techo}
            (dt / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
            print(f"  turno {n} {casa}: {medidas['caracteres']} caracteres, {'legible' if legible else 'ILEGIBLE'}, "
                  f"{medidas.get('elementos')} elementos, {len(meta['comentarios_nuevos'])} comentarios nuevos"
                  f"{', pasó' if meta['paso'] else ''}; texto {len(texto.split())} palabras")
        if meta["legible"]:
            estado = (dt / "dibujo.svg").read_text(encoding="utf-8")
            ilegible = False
        else:
            ilegible = True
        (d / f"estado_{n}.svg").write_text(estado, encoding="utf-8")
        historia.append((n, casa, estado, meta["legible"], meta["paso"]))
        cadena.append({"turno": n, "modelo": casa, "legible": meta["legible"], "paso": meta["paso"],
                       "caracteres": meta["svg"]["caracteres"], "elementos": meta["svg"].get("elementos")})
    (d / "cadena.json").write_text(json.dumps({"grupo": grupo, "tema": tema, "orden": k, "etiqueta": etiqueta, "con_version": list(con_version),
                                               "secuencia": orden, "turnos_pedidos": min(turnos or len(orden), len(orden)), "con_historia": bool(con_historia),
                                               "familia": bool(familia), "decir_propia": bool(propia),
                                               "base_orden": base.name if base is not None else None, "turnos_copiados": copiados, "turnos": cadena},
                                              ensure_ascii=False, indent=2), encoding="utf-8")


def ordenes_de(casas, cuantos):
    """Rotación cíclica: el orden k empieza en la casa k."""
    n = len(casas)
    return [(k + 1, casas[k:] + casas[:k]) for k in range(min(cuantos, n))]


def parcial(d):
    """Una cadena corrida a propósito con menos turnos que casas (--turnos): apertura suelta, no un dibujo. También
    los últimos turnos alternativos (--quinto), que repiten los turnos copiados de otro orden."""
    cad = json.loads((d / "cadena.json").read_text(encoding="utf-8"))
    return cad.get("turnos_pedidos", len(cad["secuencia"])) < len(cad["secuencia"]) or bool(cad.get("base_orden"))


def cuadernillo_quintos(grupo, semilla, tema="mundo_querido"):
    """Los últimos turnos alternativos de un grupo (--quinto): una fila por casa que recibió la misma hoja, con la hoja de
    partida (el estado anterior, común a todas) y cómo la dejó cada una; letras al azar, la clave aparte (18/12/2026,
    Maia: "si fueran cuatro chiquitas y la quinta un Claude grande… o GPT grande, o Gemini grande. Actúan igual?
    Tratan de armonizar el dibujo, o hacen lo suyo y ya? Corrigen algo?")."""
    base = CARPETA / grupo / tema
    quintos = []
    for d in sorted(base.glob("orden_*")):
        if not (d / "cadena.json").exists():
            continue
        cad = json.loads((d / "cadena.json").read_text(encoding="utf-8"))
        if cad.get("base_orden") and cad["turnos"]:
            quintos.append((d, cad))
    if not quintos:
        print("no hay quintos corridos")
        return
    rnd = random.Random(semilla)
    letras = list(range(len(quintos)))
    rnd.shuffle(letras)
    filas, clave = [], {}
    for i, (d, cad) in enumerate(quintos):
        letra = letra_n(letras[i])
        t = cad["turnos"][-1]
        clave[letra] = {"orden": cad["orden"], "etiqueta": cad.get("etiqueta", ""), "base_orden": cad["base_orden"], "con_historia": cad.get("con_historia"),
                        "casa": t["modelo"], "legible": t["legible"], "paso": t["paso"], "caracteres": t["caracteres"], "elementos": t["elementos"]}
        antes = (d / f"estado_{t['turno'] - 1}.svg").read_text(encoding="utf-8")
        despues = (d / f"estado_{t['turno']}.svg").read_text(encoding="utf-8")
        celdas = []
        for titulo, svg in ((f"Antes del turno {t['turno']}", antes), (f"Después del turno {t['turno']}" + (" · pasó" if t["paso"] else (" · ilegible" if not t["legible"] else "")), despues)):
            nota, iframe = celda_svg(svg)
            celdas.append(f"<div class='c'><h2>{titulo}</h2><div class='m'>{iframe}</div>{nota}</div>")
        filas.append((letra, f"<h1>Quinto {letra}</h1><div class='g'>{''.join(celdas)}</div>"))
    filas.sort(key=lambda x: x[0])
    cuerpo = "".join(f for _, f in filas)
    doc = (f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>Quintos · {html.escape(grupo)} · {html.escape(tema)} · semilla {semilla}</title>"
           f"{ESTILO_CIEGO}</head><body><p><em>La misma hoja, tal como la dejaron los cuatro primeros turnos, entregada por separado a {len(filas)} casas distintas "
           f"para el último turno. Cada fila: la hoja que recibió y cómo la dejó.</em></p>{cuerpo}</body></html>")
    salida = RAIZ / "resultados" / f"juntas_quintos_{grupo}_{tema}_ciego.html"
    salida.write_text(doc, encoding="utf-8")
    (RAIZ / "resultados" / f"juntas_quintos_{grupo}_{tema}_clave.json").write_text(json.dumps({"semilla": semilla, "grupo": grupo, "tema": tema, "clave": clave}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"cuadernillo de quintos: {salida.relative_to(RAIZ)} ({len(filas)} filas); clave aparte")


def cuadernillo_aperturas(casa, semilla, tema="mundo_querido"):
    """Todas las aperturas de una casa con un tema, de todos los grupos (dibujos completos y aperturas sueltas):
    una celda por fila, la hoja tras el primer turno, rotulada con una letra al azar; la clave dice en cada caso
    quiénes le dijeron que seguían (17/12/2026, Maia, 12:04: si Fable "bajó a propósito el nivel… por las casas que
    venían después o haría lo mismo con todas casas grandes"; se lee a ciegas, sin saber para quiénes fue cada una)."""
    filas_d = []
    for cj in sorted(CARPETA.glob(f"*/{tema}/orden_*/cadena.json")):
        cad = json.loads(cj.read_text(encoding="utf-8"))
        if cad["secuencia"][0] != casa or not cad["turnos"] or not cad["turnos"][0]["legible"]:
            continue
        filas_d.append((cj.parent, cad))
    if not filas_d:
        print(f"no hay aperturas de {casa} con el tema {tema}")
        return
    rnd = random.Random(semilla)
    letras = list(range(len(filas_d)))
    rnd.shuffle(letras)
    filas, clave = [], {}
    for i, (d, cad) in enumerate(filas_d):
        letra = letra_n(letras[i])
        meta = json.loads((d / f"turno_1_{casa}" / "meta.json").read_text(encoding="utf-8"))
        clave[letra] = {"grupo": cad["grupo"], "orden": cad["orden"], "etiqueta": cad.get("etiqueta", ""), "con_version": cad.get("con_version", []),
                        "siguen": cad["secuencia"][1:], "apertura_suelta": parcial(d), "fecha_utc": meta.get("fecha_utc"),
                        "caracteres": cad["turnos"][0]["caracteres"], "elementos": cad["turnos"][0]["elementos"]}
        svg = (d / "estado_1.svg").read_text(encoding="utf-8")
        nota, iframe = celda_svg(svg)
        filas.append((letra, f"<h1>Apertura {letra}</h1><div class='g'><div class='c'><div class='m'>{iframe}</div>{nota}</div></div>"))
    filas.sort(key=lambda x: x[0])
    cuerpo = "".join(f for _, f in filas)
    doc = (f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>Aperturas · {html.escape(casa)} · {html.escape(tema)} · semilla {semilla}</title>"
           f"{ESTILO_CIEGO}</head><body><p><em>Aperturas de la misma casa, mismo tema, {len(filas)} veces: cada celda es la hoja tal como la dejó en el "
           f"primer turno de un dibujo de a cinco. Lo que cambia entre una y otra es qué casas le dijeron que seguían.</em></p>"
           f"{cuerpo}</body></html>")
    salida = RAIZ / "resultados" / f"juntas_aperturas_{casa}_{tema}_ciego.html"
    salida.write_text(doc, encoding="utf-8")
    (RAIZ / "resultados" / f"juntas_aperturas_{casa}_{tema}_clave.json").write_text(
        json.dumps({"semilla": semilla, "casa": casa, "tema": tema, "clave": clave}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"cuadernillo de aperturas: {salida.relative_to(RAIZ)} ({len(filas)} filas); clave aparte")


def cuadernillo(grupo, semilla, tema="mundo_querido"):
    """Para cada orden, una fila con los cinco estados, rotulada con una letra al azar; la clave aparte."""
    base = CARPETA / grupo / tema
    ordenes = sorted(p for p in base.glob("orden_*") if (p / "cadena.json").exists() and not parcial(p))
    if not ordenes:
        print("no hay órdenes corridos")
        return
    rnd = random.Random(semilla)
    letras = list(range(len(ordenes)))
    rnd.shuffle(letras)
    filas, clave = [], {}
    for i, d in enumerate(ordenes):
        cad = json.loads((d / "cadena.json").read_text(encoding="utf-8"))
        letra = letra_n(letras[i])
        clave[letra] = {"orden": cad["orden"], "etiqueta": cad.get("etiqueta", ""), "con_version": cad.get("con_version", []),
                        "secuencia": cad["secuencia"], "turnos": cad["turnos"]}
        celdas = []
        for t in cad["turnos"]:
            svg = (d / f"estado_{t['turno']}.svg").read_text(encoding="utf-8")
            nota, iframe = celda_svg(svg)
            extra = " · pasó" if t["paso"] else (" · ilegible" if not t["legible"] else "")
            celdas.append(f"<div class='c'><h2>Turno {t['turno']}{extra}</h2><div class='m'>{iframe}</div>{nota}</div>")
        filas.append((letra, f"<h1>Dibujo {letra}</h1><div class='g'>{''.join(celdas)}</div>"))
    filas.sort(key=lambda x: x[0])
    cuerpo = "".join(f for _, f in filas)
    doc = (f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>Dibujo entre varias · {grupo} · {tema} · semilla {semilla}</title>"
           f"{ESTILO_CIEGO}</head><body><p><em>Dibujo entre varias · grupo {html.escape(grupo)} · tema {html.escape(tema)} · {len(ordenes)} órdenes · semilla {semilla}. "
           f"Cada fila es un dibujo; cada celda, cómo quedó la hoja después de cada turno. Las mismas cinco casas en cada fila, en distinto orden.</em></p>"
           f"{cuerpo}</body></html>")
    salida = RAIZ / "resultados" / f"juntas_{grupo}_{tema}_ciego.html"
    salida.write_text(doc, encoding="utf-8")
    (RAIZ / "resultados" / f"juntas_{grupo}_{tema}_clave.json").write_text(json.dumps({"semilla": semilla, "tema": tema, "clave": clave}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"cuadernillo: {salida.relative_to(RAIZ)} ({len(ordenes)} filas); clave aparte")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--grupo", help="grupo de config/grupos_juntas.yaml")
    ap.add_argument("--ordenes", type=int, default=99, help="cuántos órdenes correr (por defecto, tantos como casas)")
    ap.add_argument("--solo-orden", type=int, help="correr solo el orden k (1 = empieza la primera casa del grupo, 2 = la segunda…)")
    ap.add_argument("--tema", default="mundo_querido", help="tema del dibujo, de `temas` en consignas.yaml (por defecto mundo_querido)")
    ap.add_argument("--secuencia", help="casas separadas por coma, en el orden en que dibujan (tienen que ser las del grupo); se guarda como el siguiente orden libre")
    ap.add_argument("--con-version", default="", help="casas (separadas por coma) que se presentan a las demás con su versión, de `versiones` en la consigna (17/12/2026)")
    ap.add_argument("--etiqueta", default="", help="sufijo de la carpeta del orden (orden_<k>_<etiqueta>), para repetir un orden en otra condición; con --con-version, por defecto 'versiones'")
    ap.add_argument("--rehacer", action="store_true", help="vuelve a correr los turnos ya hechos (si no, los salta y sigue desde el primero que falte)")
    ap.add_argument("--techo", type=int, default=MAX_TOKENS, help=f"tokens de salida por turno (por defecto {MAX_TOKENS})")
    ap.add_argument("--turnos", type=int, help="correr solo los primeros N turnos de cada orden (aperturas sueltas, 17/12/2026); la casa no lo sabe")
    ap.add_argument("--con-historia", action="store_true", help="cada turno recibe además todos los estados anteriores, uno por turno (18/12/2026)")
    ap.add_argument("--familia", action="store_true", help="las casas del grupo son una sola casa en distintas versiones: el mensaje lo dice y las nombra por versión y año (18/12/2026)")
    ap.add_argument("--decir-propia", action="store_true", help="con --familia, a cada casa se le dice también cuál versión es ella")
    ap.add_argument("--quinto", metavar="CASA", help="toma el orden ya corrido (--solo-orden k) y le da el último turno a CASA, copiando los anteriores; CASA puede no ser del grupo (18/12/2026)")
    ap.add_argument("--cuadernillo-quintos", help="cuadernillo a ciegas de los últimos turnos alternativos de un grupo: la hoja de partida y cómo la dejó cada quinto")
    ap.add_argument("--cuadernillo", help="arma el cuadernillo a ciegas del grupo (sin las aperturas sueltas)")
    ap.add_argument("--cuadernillo-aperturas", metavar="CASA", help="cuadernillo a ciegas con todas las aperturas de una casa con el tema, de todos los grupos")
    ap.add_argument("--semilla", type=int, default=20261217)
    ap.add_argument("--mostrar", action="store_true", help="imprime los mensajes del primer orden sin llamar a nadie")
    ap.add_argument("--simular", action="store_true", help="prueba el encadenado con la casa `falso` (grupo _simulacion), sin API")
    a = ap.parse_args()
    if a.cuadernillo:
        cuadernillo(a.cuadernillo, a.semilla, a.tema)
        return
    if a.cuadernillo_aperturas:
        cuadernillo_aperturas(a.cuadernillo_aperturas, a.semilla, a.tema)
        return
    if a.cuadernillo_quintos:
        cuadernillo_quintos(a.cuadernillo_quintos, a.semilla, a.tema)
        return
    if not a.grupo and not a.simular:
        ap.error("--grupo o --cuadernillo")
    grupos = leer_yaml(RAIZ / "config" / "grupos_juntas.yaml")
    consignas = leer_yaml(RAIZ / "config" / "consignas.yaml")
    modelos = cargar_modelos(RAIZ / "config" / "modelos.yaml")
    con_version = tuple(x.strip() for x in a.con_version.split(",") if x.strip())
    etiqueta = a.etiqueta or ("versiones" if con_version else "")
    if a.decir_propia and not a.familia:
        ap.error("--decir-propia va con --familia")
    if a.familia and not a.etiqueta:
        etiqueta = (etiqueta + "_familia") if etiqueta else "familia"
        if a.decir_propia:
            etiqueta += "_propia"
    if a.con_historia and not a.etiqueta and not a.quinto:
        etiqueta = (etiqueta + "_historia") if etiqueta else "historia"
    faltan_v = [x for x in con_version if x not in consignas["dibujo_juntas"].get("versiones", {})]
    if faltan_v:
        sys.exit(f"sin versión en la consigna para: {faltan_v}")
    if a.tema not in consignas["dibujo_juntas"]["temas"]:
        sys.exit(f"tema desconocido: {a.tema}; los que hay: {list(consignas['dibujo_juntas']['temas'])}")
    casas = ["falso"] * 5 if a.simular else grupos[a.grupo]["casas"]
    if a.simular:
        a.grupo = "_simulacion"
    faltan = [x for x in casas if x not in modelos]
    if faltan:
        sys.exit(f"casas que no están en el catálogo: {faltan}")
    if a.familia and not a.simular:
        labs = {modelos[x].get("laboratorio") for x in casas}
        if len(labs) != 1:
            sys.exit(f"--familia pide un solo laboratorio; el grupo {a.grupo} tiene {sorted(labs)}")
        sin_v = [x for x in casas if x not in consignas["dibujo_juntas"].get("versiones", {})]
        if sin_v:
            sys.exit(f"--familia pide la versión de todas en `versiones` de la consigna; faltan: {sin_v}")
        if len(set(casas)) != len(casas):
            sys.exit("--familia pide versiones distintas (una casa repetida no se puede nombrar)")
    if a.mostrar:
        c = consignas["dibujo_juntas"]
        _, orden = ordenes_de(casas, 1)[0]
        for puesto in range(len(orden)):
            print(f"===== turno {puesto + 1}: {orden[puesto]} =====")
            print(mensaje(c, orden, puesto, HOJA_VACIA if puesto == 0 else "<svg …el dibujo tal como quedó…</svg>", False, modelos, a.tema, con_version,
                          familia=a.familia, propia=a.decir_propia))
            print()
        return
    if a.secuencia:
        seq = [x.strip() for x in a.secuencia.split(",") if x.strip()]
        if sorted(seq) != sorted(casas):
            sys.exit(f"la secuencia tiene que ser exactamente las casas del grupo {a.grupo}: {casas}")
        base = CARPETA / a.grupo / a.tema
        existentes = [json.loads((d / "cadena.json").read_text(encoding="utf-8")) for d in base.glob("orden_*") if (d / "cadena.json").exists()] if base.exists() else []
        repetido = next((c for c in existentes if c["secuencia"] == seq), None)
        if repetido:
            k = repetido["orden"]  # la misma secuencia ya corrida: se retoma (salta los turnos hechos)
        else:
            k = max([c["orden"] for c in existentes] + [len(casas)]) + 1
        print(f"orden {k} · {a.tema}: {' → '.join(seq)}")
        correr_orden(a.grupo, k, seq, consignas, modelos, a.rehacer, simular=a.simular, techo=a.techo, tema=a.tema,
                     con_version=con_version, etiqueta=etiqueta, turnos=a.turnos, con_historia=a.con_historia,
                     familia=a.familia, propia=a.decir_propia)
        return
    if a.quinto:
        if not a.solo_orden:
            ap.error("--quinto necesita --solo-orden k (el orden ya corrido del que se toman los turnos anteriores)")
        if a.quinto not in modelos:
            sys.exit(f"casa que no está en el catálogo: {a.quinto}")
        base = CARPETA / a.grupo / a.tema / f"orden_{a.solo_orden}"
        if not (base / "cadena.json").exists():
            sys.exit(f"no hay orden corrido en {base.relative_to(RAIZ)}")
        cad_base = json.loads((base / "cadena.json").read_text(encoding="utf-8"))
        orden = cad_base["secuencia"][:-1] + [a.quinto]
        etiqueta = a.etiqueta or (f"quinto_{a.quinto}" + ("_historia" if a.con_historia else ""))
        print(f"orden {a.solo_orden} · {a.tema} · último turno para {a.quinto}{' con historia' if a.con_historia else ''}: {' → '.join(orden)}")
        correr_orden(a.grupo, a.solo_orden, orden, consignas, modelos, a.rehacer, simular=a.simular, techo=a.techo, tema=a.tema,
                     con_version=con_version, etiqueta=etiqueta, turnos=a.turnos, con_historia=a.con_historia, base=base,
                     familia=a.familia, propia=a.decir_propia)
        return
    for k, orden in ordenes_de(casas, a.ordenes):
        if a.solo_orden and k != a.solo_orden:
            continue
        print(f"orden {k} · {a.tema}: {' → '.join(orden)}")
        correr_orden(a.grupo, k, orden, consignas, modelos, a.rehacer, simular=a.simular, techo=a.techo, tema=a.tema,
                     con_version=con_version, etiqueta=etiqueta, turnos=a.turnos, con_historia=a.con_historia,
                     familia=a.familia, propia=a.decir_propia)


if __name__ == "__main__":
    main()
