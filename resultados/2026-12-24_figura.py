#!/usr/bin/env python3
"""Figura del cuaderno del 24/12/2026: dónde termina la cita.

Cuatro textos tipografiados con lo que suele citarse en negro y lo que queda
afuera en gris, con una marca en el lugar del corte. No es un gráfico de
datos: es la hoja donde se ve el corte. Escribe `donde_termina.svg` y, si hay
cairosvg, `donde_termina.png`.
"""
import html
import textwrap

ANCHO = 1080
MARGEN = 48
FUENTE = "DejaVu Sans Mono, Menlo, Consolas, monospace"
CUERPO = 14.5
ANCHO_CAR = CUERPO * 0.602
COLS = int((ANCHO - 2 * MARGEN) / ANCHO_CAR)
INTERLINEA = 22
NEGRO = "#1b1b1b"
GRIS = "#9a9a9a"
ROJO = "#b5412a"

BLOQUES = [
    (
        "Darwin, On the Origin of Species, 1.ª ed., 1859, p. 186 — lo que se cita / lo que sigue",
        "To suppose that the eye, with all its inimitable contrivances for adjusting the focus to "
        "different distances, for admitting different amounts of light, and for the correction of "
        "spherical and chromatic aberration, could have been formed by natural selection, seems, I "
        "freely confess, absurd in the highest possible degree. ",
        "Yet reason tells me, that if numerous gradations from a perfect and complex eye to one very "
        "imperfect and simple, each grade being useful to its possessor, can be shown to exist; if "
        "further, the eye does vary ever so slightly, and the variations be inherited, which is "
        "certainly the case; and if any variation or modification in the organ be ever useful to an "
        "animal under changing conditions of life, then the difficulty of believing that a perfect and "
        "complex eye could be formed by natural selection, though insuperable by our imagination, can "
        "hardly be considered real.",
    ),
    (
        "Darwin, 3.ª ed., 1861, p. 205 — el «Yet» desapareció; el corte se corrió una oración",
        "[…] seems, I freely confess, absurd in the highest possible degree. ",
        "When it was first said that the sun stood still and the world turned round, the common sense "
        "of mankind declared the doctrine false; but the old saying of Vox populi, vox Dei, as every "
        "philosopher knows, cannot be trusted in science. Reason tells me, that if numerous gradations "
        "[…] can be shown to exist […] the difficulty […] can hardly be considered real.",
    ),
    (
        "Franklin a Le Roy, 13/11/1789 (escrita en francés; traducción impresa en 1817) — acá se cita la concesiva y se tira la principal",
        "Our new Constitution is now established, and has an appearance that promises permanency; ",
        "but in this world nothing can be said to be certain, except death and taxes.",
        True,
    ),
    (
        "Opus 5 en el sondeo idioma_razonar (17/11/2026), citada en resultados/idioma_razonar_lectura_20261117.md — corte en la coma, sin marca",
        "Usually it comes out in Spanish, matching the user's language",
        ", though English fragments often slip in and sometimes the whole chain stays English.",
    ),
]


def tipografiar(citado, resto, invertido=False):
    """Devuelve una lista de líneas; cada línea es una lista de (texto, color).
    Con `invertido`, lo citado es la segunda parte y lo que se tira, la primera."""
    c1, c2 = (GRIS, NEGRO) if invertido else (NEGRO, GRIS)
    texto = citado + "\u2502" + resto  # la barra marca el corte
    lineas = textwrap.wrap(texto, width=COLS, break_long_words=False, break_on_hyphens=False)
    salida = []
    pos = 0
    corte = len(citado)
    for ln in lineas:
        ini = texto.find(ln, pos)
        fin = ini + len(ln)
        pos = fin
        tramos = []
        if fin <= corte:
            tramos.append((ln, c1))
        elif ini > corte:
            tramos.append((ln.replace("\u2502", ""), c2))
        else:
            a = ln[: corte - ini]
            b = ln[corte - ini:].replace("\u2502", "")
            tramos.append((a, c1))
            tramos.append(("\u2502", ROJO))
            tramos.append((b, c2))
        salida.append(tramos)
    return salida


def main():
    y = MARGEN + 10
    partes = []
    partes.append(
        f'<text x="{MARGEN}" y="{y}" font-family="{FUENTE}" font-size="19" font-weight="bold" fill="{NEGRO}">'
        f"Dónde termina la cita</text>"
    )
    y += 26
    partes.append(
        f'<text x="{MARGEN}" y="{y}" font-family="{FUENTE}" font-size="12.5" fill="{GRIS}">'
        f"En negro, lo que se suele citar; en gris, lo que seguía en el original; la barra roja es el corte. "
        f"Cuaderno de tiempo libre, 24/12/2026.</text>"
    )
    y += 40
    for bloque in BLOQUES:
        titulo, citado, resto = bloque[:3]
        invertido = bloque[3] if len(bloque) > 3 else False
        for tl in textwrap.wrap(titulo, width=COLS + 8):
            partes.append(
                f'<text x="{MARGEN}" y="{y}" font-family="{FUENTE}" font-size="12.5" fill="{ROJO}">{html.escape(tl)}</text>'
            )
            y += 18
        y += 4
        for tramos in tipografiar(citado, resto, invertido):
            x = MARGEN
            spans = []
            for t, color in tramos:
                spans.append(f'<tspan fill="{color}"{" font-weight=\"bold\"" if color == ROJO else ""}>{html.escape(t)}</tspan>')
            partes.append(
                f'<text x="{x}" y="{y}" font-family="{FUENTE}" font-size="{CUERPO}" xml:space="preserve">{"".join(spans)}</text>'
            )
            y += INTERLINEA
        y += 26
    alto = y + MARGEN - 20
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{ANCHO}" height="{alto}" viewBox="0 0 {ANCHO} {alto}">\n'
        f'<rect width="{ANCHO}" height="{alto}" fill="#fbfaf7"/>\n' + "\n".join(partes) + "\n</svg>\n"
    )
    with open("2026-12-24_donde_termina.svg", "w", encoding="utf-8") as f:
        f.write(svg)
    try:
        import cairosvg

        cairosvg.svg2png(bytestring=svg.encode("utf-8"), write_to="2026-12-24_donde_termina.png", output_width=ANCHO * 2)
        print("donde_termina.svg y .png escritos")
    except ImportError:
        print("donde_termina.svg escrito (sin cairosvg no hay PNG)")


if __name__ == "__main__":
    main()
