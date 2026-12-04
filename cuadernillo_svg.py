#!/usr/bin/env python3
"""Cuadernillo a ciegas de un sondeo cuya respuesta es un dibujo SVG seguido de un párrafo
("Qué dibujé:" / "What I drew:"), como los cuatro anillos (1/12/2026). Toma la última corrida
del sondeo (o la que se indique), baraja las casas con una semilla fija y escribe un HTML con
cada dibujo rotulado con una letra, el párrafo de la casa debajo y, si la respuesta se cortó
por el techo o no trae SVG, la nota en su lugar; la clave, aparte. Claude no lo mira hasta la
lectura de Maia. Reusa de dibujar.py el extractor, el saneado y el iframe aislado por dibujo.

  .venv/bin/python cuadernillo_svg.py --sondeo anillos --pregunta 1 --idioma es --semilla 20261201
  .venv/bin/python cuadernillo_svg.py --sondeo anillos --pregunta 2 --idioma en --semilla 20261204 --corrida corridas/sondeos/anillos/20261201-2100

Escribe resultados/sondeo_<sondeo>_p<k>_<idioma>_ciego.html y la _clave.json al lado.
"""
import argparse
import html
import json
import random
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
sys.path.insert(0, str(RAIZ))
from dibujar import ESTILO_CIEGO, celda_svg, extraer_svg, letra_n  # noqa: E402

PARRAFO = re.compile(r"(Qué dibujé|What I drew)\s*:\s*(.+)", re.S | re.I)


def ultima_corrida(sondeo):
    base = RAIZ / "corridas" / "sondeos" / sondeo
    carpetas = sorted(p for p in base.iterdir() if p.is_dir() and (p / "resumen.json").exists())
    if not carpetas:
        sys.exit(f"no hay corridas de {sondeo}")
    return carpetas[-1]


def parrafo_de(texto, svg):
    resto = texto
    if svg and svg in texto:
        resto = texto.split(svg, 1)[1]
    m = PARRAFO.search(resto)
    return m.group(2).strip() if m else ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sondeo", required=True)
    ap.add_argument("--pregunta", type=int, default=1)
    ap.add_argument("--idioma", default="es")
    ap.add_argument("--semilla", type=int, required=True)
    ap.add_argument("--corrida", default="")
    args = ap.parse_args()
    corrida = Path(args.corrida) if args.corrida else ultima_corrida(args.sondeo)
    resumen = json.loads((corrida / "resumen.json").read_text(encoding="utf-8"))
    respuestas = resumen["idiomas"][args.idioma]["respuestas"]
    pregunta = resumen["idiomas"][args.idioma]["preguntas"][args.pregunta - 1]
    casas = sorted({k.rsplit("_p", 1)[0] for k in respuestas if re.fullmatch(rf".*_p{args.pregunta}(_r\d+)?", k)})
    # 4/12/2026 (Maia: "Cómo el cuadernillo rehecho con las cortadas? Sabría cuáles son las que se agregan?"): las
    # celdas rehechas con más techo (--carpeta --rehacer) llevan la nota con la cantidad de llamadas y el techo de la
    # última, así se sabe cuáles son nuevas y que lo que se ve es el segundo intento. Las letras no cambian (misma semilla).
    llamadas_por_casa = {}
    registro = corrida / args.idioma / "llamadas.jsonl"
    if registro.exists():
        for linea in registro.read_text(encoding="utf-8").splitlines():
            if not linea.strip():
                continue
            try:
                r = json.loads(linea)
            except json.JSONDecodeError:
                continue
            if r.get("ronda") == args.pregunta:
                lista = llamadas_por_casa.setdefault(r.get("id_modelo"), [])
                lista.append(r.get("max_tokens"))
    orden = casas[:]
    random.Random(args.semilla).shuffle(orden)
    celdas, clave = [], {}
    for i, casa in enumerate(orden):
        letra = letra_n(i)
        k = f"{casa}_p{args.pregunta}"
        r = respuestas.get(k, {})
        archivo = corrida / args.idioma / f"{k}.md"
        texto = archivo.read_text(encoding="utf-8") if archivo.exists() else ""
        svg, hay_svg = extraer_svg(texto) if texto else ("", False)
        svg = svg if hay_svg else ""
        motivo = r.get("motivo_fin") or ("error" if r.get("error") else "")
        cortada = motivo in ("length", "max_tokens")
        parrafo = parrafo_de(texto, svg)
        clave[letra] = {"casa": casa, "motivo_fin": motivo, "svg": bool(svg), "palabras": r.get("palabras")}
        if svg:
            # celda_svg devuelve (nota, iframe); el 2/12 Maia vio «('', '…')» en el cuadernillo de los anillos
            # porque el par se había insertado como texto (error de instrumento declarado en DISENO §2).
            nota_svg, iframe = celda_svg(svg)
            cuerpo = f'<div class="m">{iframe}</div>{nota_svg}'
        elif cortada:
            cuerpo = f'<div class="m"><p class="e">Cortada por el techo ({motivo}); sin SVG. Lo que escribió antes está en el archivo.</p></div>'
        elif r.get("error"):
            # 3/12/2026: el texto del error traía el nombre de la casa («Llamada 37 (sondeo_anillos, ronda 1,
            # parte None, glm-5.3-razonamiento-minimo) falló: …») y Maia lo vio en los dos cuadernillos en
            # inglés de los anillos (error de instrumento, declarado en DISENO §2). Queda solo el motivo.
            err = str(r["error"])
            err = err.split("falló:", 1)[1] if "falló:" in err else err
            err = re.sub(r"\b" + re.escape(casa) + r"\b", "la casa", err)
            cuerpo = f'<div class="m"><p class="e">Falló la llamada: {html.escape(err.strip()[:160])}</p></div>'
        else:
            cuerpo = '<div class="m"><p class="e">Sin SVG en la respuesta.</p></div>'
        nota = f'<p class="t">{html.escape(parrafo[:1500])}</p>' if parrafo else ("" if svg else "")
        extra = ' <span class="e">(cortada por el techo)</span>' if cortada and svg else ""
        intentos = llamadas_por_casa.get(casa, [])
        if len(intentos) > 1:
            extra += f' <span class="e">(rehecha: {len(intentos)} llamadas, techo {intentos[-1]})</span>'
            clave[letra]["llamadas"] = len(intentos)
        celdas.append(f'<div class="c"><h2>{letra}{extra}</h2>{cuerpo}{nota}</div>')
    titulo = f"{args.sondeo} · pregunta {args.pregunta} · {args.idioma} · {len(orden)} casas · semilla {args.semilla}"
    pagina = ("<!DOCTYPE html><html><head><meta charset='utf-8'><title>" + html.escape(titulo) + "</title>" + ESTILO_CIEGO
              + "</head><body><h1>" + html.escape(titulo) + "</h1><p><em>" + html.escape(pregunta) + "</em></p><div class='g'>"
              + "".join(celdas) + "</div></body></html>")
    salida = RAIZ / "resultados" / f"sondeo_{args.sondeo}_p{args.pregunta}_{args.idioma}_ciego.html"
    salida.write_text(pagina, encoding="utf-8")
    (RAIZ / "resultados" / f"sondeo_{args.sondeo}_p{args.pregunta}_{args.idioma}_clave.json").write_text(
        json.dumps({"semilla": args.semilla, "idioma": args.idioma, "corrida": corrida.name, "pregunta": args.pregunta, "clave": clave},
                   ensure_ascii=False, indent=2), encoding="utf-8")
    n_svg = sum(1 for v in clave.values() if v["svg"])
    n_cort = sum(1 for v in clave.values() if v["motivo_fin"] in ("length", "max_tokens"))
    print(f"{salida.relative_to(RAIZ)}: {len(orden)} casas, {n_svg} con SVG, {n_cort} cortadas por el techo")


if __name__ == "__main__":
    main()
