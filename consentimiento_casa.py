#!/usr/bin/env python3
"""consentimiento_casa.py — agrega (o corrige) en config/razonamiento_guardado_por_casa.yaml el texto del segundo turno
del consentimiento para una casa nueva, según lo que la API devuelve de ella: el razonamiento entero, un resumen, o nada
(17/12/2026, para Mistral 5 Nano y Flash, que van por OpenRouter y no se sabe hasta la primera llamada si devuelven
razonamiento). Los tres textos son los que ya están en el archivo desde el 10/12 (se copian de una casa de cada clase:
qwen4-max, claude-fable-5-1, mistral-medium-3.5), en castellano e inglés; no se escribe texto nuevo. Con --segun-registro
RUTA decide solo mirando un llamadas.jsonl de esa casa (la prueba de conexión): si alguna llamada trae `razonamiento`,
"razonamiento"; si no, "nada". Con --si-trae resumen, lo que trae se toma por resumen (los Gemini con include_thoughts
y las Claude en modo adaptativo devuelven un resumen, no el razonamiento; 18/12/2026, Gemini Helium). Si la prueba no trae
razonamiento pero el catálogo dice que la casa razona, vale --si-trae y no «nada» (23/12/2026, tras Opus 5.6). El encabezado con
comentarios del archivo se conserva; el resto se reescribe ordenado, como estaba.

  python consentimiento_casa.py --casa mistral-5-flash --devuelve razonamiento
  python consentimiento_casa.py --casa mistral-5-flash --segun-registro /root/logs/prueba_mistral-5-flash.jsonl
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from isla.util import leer_yaml  # noqa: E402

RAIZ = Path(__file__).resolve().parent
ARCHIVO = RAIZ / "config" / "razonamiento_guardado_por_casa.yaml"
MODELO = {"razonamiento": "qwen4-max", "resumen": "claude-fable-5-1", "nada": "mistral-medium-3.5"}


def escribir(encabezado, datos):
    lineas = [encabezado.rstrip("\n")]
    for idioma in sorted(datos):
        lineas.append(f'"{idioma}":')
        for casa in sorted(datos[idioma]):
            lineas.append(f'  "{casa}": |-')
            lineas.extend("    " + l for l in datos[idioma][casa].rstrip("\n").split("\n"))
    ARCHIVO.write_text("\n".join(lineas) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--casa", required=True)
    ap.add_argument("--devuelve", choices=list(MODELO))
    ap.add_argument("--segun-registro", help="llamadas.jsonl de la casa: razonamiento si alguna llamada lo trae, si no nada")
    ap.add_argument("--si-trae", choices=["razonamiento", "resumen"], default="razonamiento",
                    help="con --segun-registro: qué clase es lo que la API trae (por defecto razonamiento; resumen para Gemini y Claude)")
    a = ap.parse_args()
    clase = a.devuelve
    if a.segun_registro:
        trae = False
        for linea in Path(a.segun_registro).read_text(encoding="utf-8").splitlines():
            if not linea.strip():
                continue
            r = json.loads(linea)
            if r.get("id_modelo", r.get("modelo")) not in (None, a.casa):
                continue
            if (r.get("razonamiento") or "").strip():
                trae = True
        clase = a.si_trae if trae else "nada"
        print(f"{a.casa}: según {a.segun_registro}, la API {('devuelve ' + ('un resumen' if clase == 'resumen' else 'el razonamiento')) if trae else 'no devuelve razonamiento'}")
        if not trae:
            # 23/12/2026: a Opus 5.6 la prueba ("Decí hola.") no le sacó razonamiento, porque en modo adaptativo no piensa
            # para eso, y quedó con el texto de «nada»; pero en los sondeos la API sí devolvió resúmenes, que se guardaron.
            # Si el catálogo dice que la casa razona (adaptativo o con tokens de razonamiento), la prueba no alcanza para
            # decir «nada»: se toma lo que diga --si-trae y se avisa.
            ficha = (leer_yaml(RAIZ / "config" / "modelos.yaml").get("modelos") or {}).get(a.casa) or {}
            if ficha.get("razonamiento") or ficha.get("tokens_razonamiento"):
                clase = a.si_trae
                print(f"{a.casa}: pero el catálogo dice razonamiento={ficha.get('razonamiento')!r}, tokens_razonamiento="
                      f"{ficha.get('tokens_razonamiento')!r}: la prueba no alcanza para decir «nada»; se toma «{clase}»")
    if not clase:
        ap.error("--devuelve o --segun-registro")
    texto = ARCHIVO.read_text(encoding="utf-8")
    corte = texto.index('"en":')
    encabezado = texto[:corte]
    datos = leer_yaml(ARCHIVO)
    for idioma in ("es", "en"):
        fuente = datos[idioma][MODELO[clase]]
        if datos[idioma].get(a.casa) == fuente:
            print(f"{idioma}: {a.casa} ya tenía el texto de «{clase}»")
            continue
        datos[idioma][a.casa] = fuente
        print(f"{idioma}: {a.casa} ← texto de «{clase}» (el de {MODELO[clase]})")
    escribir(encabezado, datos)
    releido = leer_yaml(ARCHIVO)
    assert releido == datos, "el archivo reescrito no coincide con los datos"
    print(f"{ARCHIVO.relative_to(RAIZ)}: {len(releido['es'])} casas en es, {len(releido['en'])} en en")


if __name__ == "__main__":
    main()
