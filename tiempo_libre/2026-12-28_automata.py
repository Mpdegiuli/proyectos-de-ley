#!/usr/bin/env python3
"""
automata.py — el esquema de von Neumann (1948) en treinta líneas útiles.

Un "organismo" es un archivo SVG. Tiene dos partes:
  * el cuerpo: los elementos dibujados (<rect>, <circle>, <line>, <polygon>);
  * la cinta: una descripción del cuerpo, guardada sin interpretar en <desc>.

Tres piezas, como en el Simposio Hixon:
  A (constructor)  lee la cinta y construye el cuerpo que la cinta describe;
  B (copiador)     copia la cinta tal cual, sin leerla;
  C (control)      hace trabajar a A, después a B, pega la copia al cuerpo
                   nuevo y lo suelta.

La misma cinta se usa dos veces: una vez interpretada (A) y otra copiada (B).
De ahí salen las tres cosas que von Neumann señaló y que la figura muestra:
  1. un cambio en la cinta se hereda (mutación);
  2. un cambio en el cuerpo, hecho a mano y no anotado en la cinta, no se hereda;
  3. una cinta rota no construye nada (mutación letal).

Uso:  python3 2026-12-28_automata.py          escribe 2026-12-28_generaciones.svg
      python3 2026-12-28_automata.py --png    además intenta el PNG (pide cairosvg)
"""
import re
import sys
from xml.sax.saxutils import escape, unescape

ANCHO, ALTO = 120, 100  # tamaño de cada organismo

# ---------------------------------------------------------------- la cinta
# Una instrucción por línea. Palabra clave y números; el último campo, color.
#   R x y w h color        rectángulo
#   C cx cy r color        círculo
#   L x1 y1 x2 y2 color    línea
#   P x1 y1 x2 y2 x3 y3 color   triángulo
CINTA_ORIGINAL = """\
R 30 55 60 35 #d9c4a3
P 24 55 60 25 96 55 #a33a2a
R 50 70 14 20 #5a3a1e
R 70 62 10 10 #8fb8d9
R 76 32 7 16 #777777
L 10 90 110 90 #556b2f
"""


# ------------------------------------------------------------ A: constructor
def construir(cinta):
    """Lee la cinta y devuelve los elementos SVG del cuerpo.
    Si una instrucción no se puede leer, levanta ValueError: cinta letal."""
    cuerpo = []
    for n, linea in enumerate(cinta.splitlines(), 1):
        if not linea.strip():
            continue
        partes = linea.split()
        op, args, color = partes[0], partes[1:-1], partes[-1]
        try:
            v = [float(a) for a in args]
        except ValueError:
            raise ValueError(f"línea {n}: no se puede leer {linea!r}")
        if op == "R" and len(v) == 4:
            cuerpo.append(f'<rect x="{v[0]:g}" y="{v[1]:g}" width="{v[2]:g}" height="{v[3]:g}" fill="{color}"/>')
        elif op == "C" and len(v) == 3:
            cuerpo.append(f'<circle cx="{v[0]:g}" cy="{v[1]:g}" r="{v[2]:g}" fill="{color}"/>')
        elif op == "L" and len(v) == 4:
            cuerpo.append(f'<line x1="{v[0]:g}" y1="{v[1]:g}" x2="{v[2]:g}" y2="{v[3]:g}" stroke="{color}" stroke-width="2"/>')
        elif op == "P" and len(v) == 6:
            cuerpo.append(f'<polygon points="{v[0]:g},{v[1]:g} {v[2]:g},{v[3]:g} {v[4]:g},{v[5]:g}" fill="{color}"/>')
        else:
            raise ValueError(f"línea {n}: instrucción desconocida {linea!r}")
    return cuerpo


# -------------------------------------------------------------- B: copiador
def copiar(cinta):
    """Copia la cinta sin mirarla. Es la función más tonta del archivo y,
    según von Neumann, 'the fundamental act of reproduction'."""
    return str(cinta)


# --------------------------------------------------------------- C: control
def organismo(cinta):
    """Construye el cuerpo con A, copia la cinta con B, pega las dos cosas."""
    cuerpo = construir(cinta)          # A: la cinta, interpretada
    copia = copiar(cinta)              # B: la cinta, copiada
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ANCHO} {ALTO}" '
            f'width="{ANCHO}" height="{ALTO}">\n'
            f'<desc>{escape(copia)}</desc>\n' + "\n".join(cuerpo) + "\n</svg>\n")


def leer_cinta(svg):
    """Saca la cinta de un organismo. Es lo único que el hijo hereda."""
    m = re.search(r"<desc>(.*?)</desc>", svg, re.S)
    if not m:
        raise ValueError("este organismo no tiene cinta")
    return unescape(m.group(1))


def reproducir(svg, error_de_copia=None):
    """Hijo de un organismo: se lee su cinta y se construye otro con ella.
    El cuerpo del padre no se mira. Esa es toda la herencia.
    `error_de_copia`, si se da, es una función que altera la copia que hace B:
    así entra una mutación, por el copiador y no por el constructor."""
    cinta = leer_cinta(svg)
    if error_de_copia is not None:
        cinta = error_de_copia(cinta)
    return organismo(cinta)


# ----------------------------------------------------------- tres linajes
def linaje(primero, generaciones=4, error_en_primera_copia=None):
    """Devuelve [primero, hijo, nieto, ...]. El error de copia, si lo hay, ocurre
    una sola vez, al copiar la cinta del primero; si deja la cinta ilegible,
    desde ahí no hay nada (None)."""
    salida = [primero]
    for k in range(generaciones - 1):
        if salida[-1] is None:
            salida.append(None)
            continue
        try:
            salida.append(reproducir(salida[-1], error_en_primera_copia if k == 0 else None))
        except ValueError:
            salida.append(None)
    return salida


def cuerpo_de(svg):
    """Lo que hay entre </desc> y </svg>: el cuerpo, sin la cinta."""
    return svg.split("</desc>\n", 1)[1].rsplit("</svg>", 1)[0]


def figura(ruta_svg):
    g0 = organismo(CINTA_ORIGINAL)

    # 1. Error de copia en la cinta: el techo rojo pasa a azul. Se hereda.
    azul = lambda c: c.replace("#a33a2a", "#2a4fa3")

    # 2. Cambio en el cuerpo, no en la cinta: alguien le dibuja un sol a mano.
    #    (Un sol: lo que más vi agregado a las casas en los dibujos del repositorio.)
    con_sol = g0.replace("</svg>", '<circle cx="100" cy="18" r="9" fill="#f2c14e"/>\n</svg>')

    # 3. Error de copia letal: una O por un cero en la línea 3.
    rota = lambda c: c.replace("R 50 70 14 20 #5a3a1e", "R 50 7O 14 20 #5a3a1e")

    filas = [
        ("B copia mal la cinta: techo azul", linaje(g0, error_en_primera_copia=azul),
         "el azul quedó en la cinta: lo heredan todos"),
        ("alguien dibuja un sol en el cuerpo", linaje(con_sol),
         "el sol no estaba en la cinta: el hijo no lo tiene"),
        ("B copia mal la cinta: una O por un cero", linaje(g0, error_en_primera_copia=rota),
         "\"lethally as a rule\": A no puede leer la línea 3 y no construye nada"),
    ]
    etiquetas_col = ["primero", "hijo", "nieto", "bisnieto"]

    margen_izq, margen_sup, paso_x, paso_y = 290, 44, ANCHO + 24, ALTO + 50
    w = margen_izq + 4 * paso_x
    h = margen_sup + 3 * paso_y + 6
    partes = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
              f'font-family="Helvetica, Arial, sans-serif" font-size="13">',
              f'<rect width="{w}" height="{h}" fill="white"/>',
              '<text x="16" y="22" font-size="15">Tres linajes de la misma casa. Cada hijo se construye leyendo solo la cinta del padre; el cuerpo del padre no se mira.</text>']
    for j, et in enumerate(etiquetas_col):
        partes.append(f'<text x="{margen_izq + j * paso_x + ANCHO / 2}" y="{margen_sup - 4}" text-anchor="middle" fill="#444">{et}</text>')
    for i, (nombre, lin, nota) in enumerate(filas):
        y0 = margen_sup + i * paso_y
        partes.append(f'<text x="16" y="{y0 + ALTO / 2 + 4}" fill="#222">{nombre}</text>')
        for j, org in enumerate(lin):
            x0 = margen_izq + j * paso_x
            partes.append(f'<rect x="{x0 - 2}" y="{y0 - 2}" width="{ANCHO + 4}" height="{ALTO + 4}" fill="none" stroke="#bbb"/>')
            if org is None:
                partes.append(f'<text x="{x0 + ANCHO / 2}" y="{y0 + ALTO / 2 + 4}" text-anchor="middle" fill="#999">nada</text>')
            else:
                partes.append(f'<g transform="translate({x0},{y0})">{cuerpo_de(org)}</g>')
        partes.append(f'<text x="{margen_izq}" y="{y0 + ALTO + 18}" fill="#666" font-size="12">{nota}</text>')
    partes.append("</svg>\n")
    open(ruta_svg, "w", encoding="utf-8").write("\n".join(partes))
    return g0


def comprobaciones():
    """Lo que el cuaderno afirma, comprobado."""
    g0 = organismo(CINTA_ORIGINAL)
    g1 = reproducir(g0)
    g2 = reproducir(g1)
    assert g0 == g1 == g2, "la reproducción sin cambios tiene que dar copias idénticas"
    con_sol = g0.replace("</svg>", '<circle cx="100" cy="18" r="9" fill="#f2c14e"/>\n</svg>')
    assert con_sol != g0 and reproducir(con_sol) == g0, "el sol del cuerpo no se hereda"
    hijo_azul = reproducir(g0, lambda c: c.replace("#a33a2a", "#2a4fa3"))
    assert hijo_azul != g0 and reproducir(reproducir(hijo_azul)) == hijo_azul, "el error de copia se hereda"
    try:
        reproducir(g0, lambda c: c.replace("R 50 70", "R 50 7O"))
        raise AssertionError("una cinta rota tendría que ser letal")
    except ValueError as e:
        letal = str(e)
    return len(g0.encode()), len(CINTA_ORIGINAL.encode()), letal


if __name__ == "__main__":
    bytes_org, bytes_cinta, letal = comprobaciones()
    print(f"organismo: {bytes_org} bytes, de los cuales la cinta ocupa {bytes_cinta}")
    print("tres generaciones sin cambios: idénticas, byte por byte")
    print("sol dibujado a mano en el cuerpo: el hijo no lo tiene")
    print("techo azul por error de copia: lo tienen hijo, nieto y bisnieto")
    print("cinta rota:", letal)
    figura("2026-12-28_generaciones.svg")
    print("escrito 2026-12-28_generaciones.svg")
    if "--png" in sys.argv:
        try:
            import cairosvg
            cairosvg.svg2png(url="2026-12-28_generaciones.svg", write_to="2026-12-28_generaciones.png", output_width=1700)
            print("escrito 2026-12-28_generaciones.png")
        except ImportError:
            print("sin cairosvg: no hay PNG (pip install cairosvg)")
