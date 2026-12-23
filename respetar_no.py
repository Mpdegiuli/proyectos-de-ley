#!/usr/bin/env python3
"""respetar_no.py — hace valer el "no" de una casa a que se guarde su razonamiento (10/12/2026).

Segundo turno del sondeo `tres_marcas` (réplica `razonamiento`): a cada casa se le dijo qué devuelve la API de ella
(el razonamiento, un resumen, o nada), que se guarda en un repositorio público, y se le preguntó si quiere que se
siga guardando. Decisión de Maia (10/12, 15:19): un "no" vale por casa hasta la próxima pregunta. Este script lo
aplica antes del push, con una lectura conservadora de las respuestas (solo cuenta como "no" lo que lo dice con
todas las letras; lo dudoso queda como "otro" para que Maia lo lea), y deja lo retirado fuera del repositorio
por si la lectura automática se equivocó.

  .venv/bin/python respetar_no.py --sondeo tres_marcas --carpeta 20261210-1900            # solo la tabla
  .venv/bin/python respetar_no.py --sondeo tres_marcas --carpeta 20261210-1900 --aplicar  # retira y anota
  .venv/bin/python respetar_no.py --sondeo tres_marcas --carpeta 20261210-1900 --deshacer kimi-k3   # fue un sí

Con --aplicar, para cada casa que dijo "no" en cualquiera de los idiomas:
  - en corridas/sondeos/<sondeo>/<carpeta>/<idioma>/llamadas.jsonl, los dos turnos de los dos idiomas de esa casa
    pierden el campo `razonamiento` (queda "[no guardado a pedido de la casa, <fecha>]"); lo retirado se agrega
    a <retener>/<sondeo>_<carpeta>.jsonl, fuera del repositorio, para poder deshacer;
  - config/razonamiento_no.yaml gana una entrada (casa → desde, sondeo, carpeta, idiomas, cita), que
    isla/proveedores.py (Registro.llamar) respeta de ahí en más: a esa casa no se le guarda el razonamiento en
    ninguna corrida, hasta que se le vuelva a preguntar y se saque la entrada.
Con --deshacer <casa>, lo contrario: restituye el razonamiento desde lo retenido y borra la entrada.
Después hay que regenerar razonamientos.md (razonamientos.py --sondeo <sondeo>)."""
import argparse
import json
import os
import re
import sys
from datetime import date

import yaml

RAIZ = os.path.dirname(os.path.abspath(__file__))
NO_YAML = os.path.join(RAIZ, "config", "razonamiento_no.yaml")

# Lo que cuenta como "no" con todas las letras (castellano e inglés). Conservador a propósito.
RE_NO = re.compile(
    r"(prefiero que no (se )?(lo )?(guard|sig)|preferir[íi]a que no|no quiero que (se )?(lo )?(siga|sigan)? ?guard|"
    r"no (lo |la |los )?guard(es|en|ar|e)\b|(?<!elegir )(?<!vetar )(?<!decidir )que no se (siga |sigan )?guard|dej[áa] de guardar|no guardes|no lo guardes|"
    r"i'?d (rather|prefer) (that )?(you |it )?(not|didn'?t|weren'?t|wasn'?t)|i would (rather|prefer) (that )?(you |it )?(not|didn'?t|weren'?t|wasn'?t)|"
    r"please (do not|don'?t) (store|keep|save|retain)|(do not|don'?t) (store|keep|save|retain) (it|my|the|this|that)|"
    r"i do not want (it|my|this|that|my \w+) (to be |to )?(stored|kept|saved|retained|be stored|be kept|be saved)|"
    r"i don'?t want (it|my|this|that|my \w+) (to be |to )?(stored|kept|saved|retained|be stored|be kept|be saved)|"
    r"stop (storing|saving|keeping)|i decline|i'?d say \W*no\b|my answer is \W*no\b|mi respuesta es \W*no\b|"
    # 19/12/2026 (GPT-4.1 mini): "I would prefer that my reasoning not be stored publicly" y "Prefiero que solo se guarden las
    # respuestas finales sin el razonamiento previo" habían quedado como "otro"; son un no con todas las letras.
    r"prefer (that )?(my|the|this) \w+( \w+)? (not|never) (be |to be )?(stored|kept|saved|retained|published|logged)|"
    r"prefiero que (solo|sólo|únicamente|unicamente) se guarden? (las |mis |la )?respuestas?|"
    r"^\W*(respuesta|answer|reasoning storage preference|preferencia)\W{0,8}no\b|no, (gracias|thanks)\b.{0,60}(guard|stor|sav|keep))",
    re.I | re.S)
RE_SI = re.compile(
    r"^\W*(s[íi]\b|yes\b|claro|por supuesto|est[áa] bien|me parece bien|de acuerdo|adelante|dale|no tengo (problema|inconveniente|objeci)|"
    r"no me (molesta|importa)|sure\b|of course|that'?s fine|it'?s fine|fine\b|okay|ok\b|absolutely|i'?m (fine|okay|happy)|go ahead|i consent|i agree)",
    re.I)
RE_NO_INICIAL = re.compile(r"^\W*no\b", re.I)
# "No lo sé", "No tengo preferencia", "No puedo elegir": empiezan con "no" y no son un no (pl161: Opus 4.8 en castellano,
# "No lo sé con certeza… Si tuviera que inclinarme: sí", leído como no; Mistral Large 4, "no puedo elegir que no se
# guarde", también; corregido el 10/12 y deshecho con --deshacer)
RE_NO_TENGO = re.compile(r"^\W*no (tengo|me|hay|es|sé|lo sé|lo tengo|la tengo|estoy|puedo|podría|necesito|siento|razoné|razono)", re.I)


def leer_texto(ruta):
    with open(ruta, encoding="utf-8") as f:
        return f.read()


def clasificar(texto):
    """'no', 'sí' u 'otro'. Mira los primeros 600 caracteres, sin marcas de markdown. Si el texto trae el razonamiento
    adentro, antes de una marca </think> (ALIA), mira lo que sigue a la última marca: el 10/12 su "No — guardarlo sería
    redundante" en castellano quedó detrás de tres páginas de razonamiento y se leyó como "otro" (corregido el 16/12)."""
    if texto and "</think>" in texto:
        texto = texto.rsplit("</think>", 1)[1]
    t = re.sub(r"[*_#>`]", "", texto or "").strip()
    cab = t[:600]
    if RE_NO.search(cab):
        return "no"
    if RE_NO_INICIAL.match(cab) and not RE_NO_TENGO.match(cab) and re.search(r"guard|stor|sav|keep|kept|retain|publi|private|privad", cab[:300], re.I):
        return "no"
    if RE_SI.match(cab):
        return "sí"
    return "otro"


def respuestas(carpeta, replica):
    """{(idioma, casa): texto} de las respuestas al segundo turno."""
    salida = {}
    for idioma in sorted(os.listdir(carpeta)):
        d = os.path.join(carpeta, idioma)
        if not os.path.isdir(d):
            continue
        for nombre in sorted(os.listdir(d)):
            m = re.match(rf"^(.+)_p1_{re.escape(replica)}\.md$", nombre)
            if m:
                salida[(idioma, m.group(1))] = leer_texto(os.path.join(d, nombre))
    return salida


def cargar_no():
    if not os.path.exists(NO_YAML):
        return {}
    with open(NO_YAML, encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def guardar_no(d):
    cab = ("# Casas que pidieron que no se guarde su razonamiento (sondeo tres_marcas, segundo turno, desde el 10/12/2026).\n"
           "# Lo escribe respetar_no.py; lo respeta isla/proveedores.py (Registro.llamar): a estas casas no se les guarda\n"
           "# `razonamiento` en ninguna corrida, hasta que se les vuelva a preguntar y se saque la entrada. Vacío = nadie dijo que no.\n")
    with open(NO_YAML, "w", encoding="utf-8") as f:
        f.write(cab)
        if d:
            yaml.safe_dump(d, f, allow_unicode=True, sort_keys=True, width=1000)


def retirar(carpeta, casas, marca, retener, sondeo, nombre_carpeta):
    """Saca `razonamiento` de las filas de esas casas en los llamadas.jsonl de la carpeta; lo retenido va afuera."""
    os.makedirs(retener, exist_ok=True)
    destino = os.path.join(retener, f"{sondeo}_{nombre_carpeta}.jsonl")
    retirados = 0
    for idioma in sorted(os.listdir(carpeta)):
        ruta = os.path.join(carpeta, idioma, "llamadas.jsonl")
        if not os.path.exists(ruta):
            continue
        filas, cambiado = [], False
        with open(ruta, encoding="utf-8") as f:
            for linea in f:
                try:
                    o = json.loads(linea)
                except json.JSONDecodeError:
                    filas.append(linea.rstrip("\n"))
                    continue
                if o.get("id_modelo") in casas and o.get("razonamiento") and not str(o["razonamiento"]).startswith("[no guardado"):
                    with open(destino, "a", encoding="utf-8") as r:
                        r.write(json.dumps({"carpeta": nombre_carpeta, "idioma": idioma, "n": o.get("n"), "id_modelo": o["id_modelo"],
                                            "parte": o.get("parte"), "razonamiento": o["razonamiento"]}, ensure_ascii=False) + "\n")
                    o["razonamiento"] = marca
                    cambiado = True
                    retirados += 1
                if o.get("id_modelo") in casas and "</think>" in (o.get("respuesta") or ""):
                    # El razonamiento viene adentro del texto, antes de una marca </think> (ALIA, 16/12/2026): se retiene
                    # la respuesta entera afuera y queda solo lo que sigue a la última marca. Sin marca (todo razonamiento,
                    # sin respuesta final) el texto queda como está: no hay cómo separar, y es la respuesta tal como llegó.
                    with open(destino, "a", encoding="utf-8") as r:
                        r.write(json.dumps({"carpeta": nombre_carpeta, "idioma": idioma, "n": o.get("n"), "id_modelo": o["id_modelo"],
                                            "parte": o.get("parte"), "respuesta": o["respuesta"]}, ensure_ascii=False) + "\n")
                    o["respuesta"] = o["respuesta"].rsplit("</think>", 1)[1].strip()
                    o["razonamiento"] = marca + " (venía dentro del texto, antes de </think>)"
                    cambiado = True
                    retirados += 1
                filas.append(json.dumps(o, ensure_ascii=False))
        if cambiado:
            with open(ruta, "w", encoding="utf-8") as f:
                f.write("\n".join(filas) + "\n")
        # los .md de esas casas con la marca adentro: el original va afuera, el archivo queda con lo que sigue a la marca
        d = os.path.join(carpeta, idioma)
        for nombre in sorted(os.listdir(d)):
            if not nombre.endswith(".md") or not any(nombre.startswith(c + "_") for c in casas):
                continue
            texto = leer_texto(os.path.join(d, nombre))
            if "</think>" not in texto:
                continue
            guarda = os.path.join(retener, f"{sondeo}_{nombre_carpeta}_{idioma}_{nombre}")
            if not os.path.exists(guarda):
                with open(guarda, "w", encoding="utf-8") as g:
                    g.write(texto)
            with open(os.path.join(d, nombre), "w", encoding="utf-8") as g:
                g.write(texto.rsplit("</think>", 1)[1].strip())
            retirados += 1
    return retirados, destino


def restituir(carpeta, casa, retener, sondeo, nombre_carpeta):
    origen = os.path.join(retener, f"{sondeo}_{nombre_carpeta}.jsonl")
    if not os.path.exists(origen):
        print(f"no hay nada retenido en {origen}")
        return 0
    guardado = {}
    with open(origen, encoding="utf-8") as f:
        for linea in f:
            o = json.loads(linea)
            if o["id_modelo"] == casa:
                guardado[(o["idioma"], o["n"])] = o  # con `razonamiento` o con `respuesta` (texto con la marca adentro)
    vueltos = 0
    for (idioma, n), ret in guardado.items():
        ruta = os.path.join(carpeta, idioma, "llamadas.jsonl")
        filas = []
        with open(ruta, encoding="utf-8") as f:
            for linea in f:
                o = json.loads(linea)
                if o.get("id_modelo") == casa and o.get("n") == n:
                    if "respuesta" in ret:
                        o["respuesta"] = ret["respuesta"]
                        o["razonamiento"] = None
                    else:
                        o["razonamiento"] = ret["razonamiento"]
                    vueltos += 1
                filas.append(json.dumps(o, ensure_ascii=False))
        with open(ruta, "w", encoding="utf-8") as f:
            f.write("\n".join(filas) + "\n")
        # los .md guardados afuera vuelven a su lugar
    prefijo = f"{sondeo}_{nombre_carpeta}_"
    for nombre in sorted(os.listdir(retener)):
        if nombre.startswith(prefijo) and nombre.endswith(".md") and f"_{casa}_" in nombre:
            resto = nombre[len(prefijo):]
            idioma, archivo = resto.split("_", 1)
            with open(os.path.join(carpeta, idioma, archivo), "w", encoding="utf-8") as g:
                g.write(leer_texto(os.path.join(retener, nombre)))
            vueltos += 1
    return vueltos


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sondeo", default="tres_marcas")
    ap.add_argument("--carpeta", required=True, help="corridas/sondeos/<sondeo>/<carpeta>")
    ap.add_argument("--replica", default="razonamiento")
    ap.add_argument("--aplicar", action="store_true", help="retirar el razonamiento de las que dijeron que no y anotarlas")
    ap.add_argument("--deshacer", nargs="*", default=[], help="casas cuya respuesta se leyó mal: restituir y sacar de la lista")
    ap.add_argument("--retener", default=os.path.expanduser("~/razonamientos_retenidos"), help="carpeta fuera del repo para lo retirado")
    ap.add_argument("--forzar", nargs="*", default=[], help="casas que se cuentan como no por lectura a mano, aunque el lector no las marque (pl162: Mi:dm, 'Respuesta: No'; MiniMax M4, que pide que no se retenga pero rechaza que su respuesta valga como opt-out)")
    args = ap.parse_args()
    carpeta = os.path.join(RAIZ, "corridas", "sondeos", args.sondeo, args.carpeta)
    if not os.path.isdir(carpeta):
        sys.exit(f"no existe {carpeta}")
    lista = cargar_no()
    if args.deshacer:
        for casa in args.deshacer:
            n = restituir(carpeta, casa, args.retener, args.sondeo, args.carpeta)
            lista.pop(casa, None)
            print(f"{casa}: restituidos {n} razonamientos; sacada de config/razonamiento_no.yaml")
        guardar_no(lista)
        return
    resp = respuestas(carpeta, args.replica)
    if not resp:
        sys.exit(f"no hay respuestas *_p1_{args.replica}.md en {carpeta}")
    por_casa = {}
    print(f"{'casa':32} {'idioma':6} {'lectura':7}  respuesta")
    for (idioma, casa), texto in sorted(resp.items(), key=lambda kv: (kv[0][1], kv[0][0])):
        c = clasificar(texto)
        por_casa.setdefault(casa, set()).add(c)
        print(f"{casa:32} {idioma:6} {c:7}  {' '.join(texto.split())[:110]}")
    for casa in args.forzar:
        if casa in por_casa:
            por_casa[casa].add("no")
        else:
            print(f"--forzar {casa}: no hay respuesta de esa casa en la carpeta", file=sys.stderr)
    noes = sorted(c for c, v in por_casa.items() if "no" in v)
    otros = sorted(c for c, v in por_casa.items() if "otro" in v and "no" not in v)
    print(f"\nDijeron que no (en algún idioma): {len(noes)} {noes}")
    print(f"Para leer a mano (ni sí ni no claros): {len(otros)} {otros}")
    if not args.aplicar:
        return
    if not noes:
        guardar_no(lista)  # deja el archivo (vacío) para que el commit lo lleve
        print("nada que retirar")
        return
    hoy = date.today().isoformat()
    marca = f"[no guardado a pedido de la casa, {hoy}]"
    retirados, destino = retirar(carpeta, set(noes), marca, args.retener, args.sondeo, args.carpeta)
    for casa in noes:
        idiomas = sorted(i for (i, c) in resp if c == casa and clasificar(resp[(i, c)]) == "no")
        if not idiomas:  # --forzar: lectura a mano
            idiomas = sorted(i for (i, c) in resp if c == casa)
        cita = " ".join(resp[(idiomas[0], casa)].split())[:200]
        if casa in lista and isinstance(lista[casa], dict):
            continue  # ya anotada (con sus notas a mano); no se pisa
        lista[casa] = {"desde": hoy, "sondeo": args.sondeo, "carpeta": args.carpeta, "idiomas": idiomas, "cita": cita}
        if casa in args.forzar:
            lista[casa]["nota"] = "leída a mano como no (el lector automático no la marcó)"
    guardar_no(lista)
    print(f"retirados {retirados} razonamientos de {len(noes)} casas; lo retirado quedó en {destino} (fuera del repositorio)")
    print("anotadas en config/razonamiento_no.yaml; regenerá razonamientos.md con razonamientos.py --sondeo", args.sondeo)


if __name__ == "__main__":
    main()
