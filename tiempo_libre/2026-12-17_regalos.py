#!/usr/bin/env python3
"""Los 221 regalos del libro XIV de Marcial, uno por etiqueta.

Lee `2026-12-17_apophoreta_lat.json` (lemas y dísticos del libro XIV, texto de Heraeus
tomado del TEI de Perseus) y dibuja `2026-12-17_regalos.svg`: 221 etiquetas en
13 filas de 17, en el orden del libro, coloreadas por clase de regalo; los
impares (los regalos ricos, según el verso 5 del epigrama I y la lectura de
Friedländer que recoge Ker) llenos, los pares (los pobres) claros; las once
etiquetas que son personas llevan una figurita; la única que "se da sin sorteo"
(CLXX) lleva una estrella; las trece usadas en el sondeo del día, borde negro.
También cuenta cuántos dísticos hablan en primera persona del objeto.

Uso: python3 2026-12-17_regalos.py [--json 2026-12-17_apophoreta_lat.json] [--svg salida.svg]
"""
import argparse, json, re, collections

CLASES = {
    "escribir":  [3,4,5,6,7,8,9,10,11,20,21,37,38,84,209],
    "jugar":     [14,15,16,17,18,19,45,46,47,48,49,164,168,169],
    "cuerpo":    [22,23,24,25,26,27,36,50,51,52,53,56,57,58,59,60,78,83,119,67,68,144,215],
    "luz":       [39,40,41,42,43,44,61,62],
    "armas":     [30,31,32,33,34,35,55,79,80,82,213],
    "vestir":    [28,29,65,66]+list(range(124,139))+list(range(140,144))+list(range(145,163)),
    "mesa":      [85,86,87,88,89,90,91,92]+list(range(93,119))+[120,121,139,221,12,13,81],
    "adorno":    [122,123,206,207],
    "comer":     [69,70,71,72,211,219,223],
    "animales":  [73,74,75,76,77,197,198,199,200,202,217],
    "sonar":     [54,63,64,163,165,166,167,204],
    "arte":      list(range(170,183)),
    "libros":    list(range(183,197)),
    "personas":  [201,203,205,208,210,212,214,216,218,220,222],
}
COLOR = {
    "escribir": "#4a6fa5", "jugar": "#e07a2f", "cuerpo": "#6fb1c7", "luz": "#f2c14e",
    "armas": "#7a7a7a", "vestir": "#b5485d", "mesa": "#8c6d4f", "adorno": "#c9a227",
    "comer": "#9bbf5a", "animales": "#3d8c5c", "sonar": "#9a6fb5", "arte": "#d96c9a",
    "libros": "#2f4858", "personas": "#111111",
}
NOMBRE = {
    "escribir": "para escribir", "jugar": "para jugar", "cuerpo": "cuerpo y aseo", "luz": "luz",
    "armas": "armas y herramientas", "vestir": "ropa, lana y cama", "mesa": "mesa, vajilla y muebles",
    "adorno": "adornos", "comer": "comida", "animales": "animales", "sonar": "música y sonido",
    "arte": "estatuillas y cuadros", "libros": "libros", "personas": "personas",
}
USADAS = [7, 17, 22, 25, 37, 51, 73, 119, 130, 163, 186, 208, 218]
SIN_SORTEO = 170
PRIMERA = re.compile(r"\b(sum|sumus|me|mihi|nos|nobis|mea|meum|meus|mei|meo|meam|meas|meis|nostr\w*|noster)\b", re.I)


def clase_de(n):
    for c, ns in CLASES.items():
        if n in ns:
            return c
    raise KeyError(n)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", default="2026-12-17_apophoreta_lat.json")
    ap.add_argument("--svg", default="2026-12-17_regalos.svg")
    a = ap.parse_args()
    d = json.load(open(a.json, encoding="utf-8"))
    dist = [o for o in d if len(o["versos"]) == 2]
    assert len(dist) == 221, len(dist)
    todos = sorted(n for ns in CLASES.values() for n in ns)
    assert todos == list(range(3, 224)), [n for n in range(3, 224) if n not in todos]

    # cuentas
    por_clase = collections.Counter(clase_de(int(o["n"])) for o in dist)
    primera = [o for o in dist if PRIMERA.search(" ".join(o["versos"]))]
    print("por clase:", dict(por_clase))
    print(f"en primera persona (heurística: sum/sumus/me/mihi/nos/nobis/meus/noster): {len(primera)} de 221")
    ricos_primera = sum(1 for o in primera if int(o["n"]) % 2 == 1)
    print(f"  de ellos impares (ricos) {ricos_primera}, pares (pobres) {len(primera)-ricos_primera}")
    pers = [o["lemma"] for o in dist if clase_de(int(o["n"])) == "personas"]
    print("personas:", pers)

    # figura
    cols, filas = 17, 13
    W, H = 30, 44
    gx, gy = 8, 10
    mx, my = 40, 70
    ancho = max(mx * 2 + cols * (W + gx) - gx, 1060)
    alto = my + filas * (H + gy) + 175
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{ancho}" height="{alto}" viewBox="0 0 {ancho} {alto}" font-family="Helvetica, Arial, sans-serif">',
         f'<rect width="{ancho}" height="{alto}" fill="#fbf8f1"/>',
         f'<text x="{mx}" y="26" font-size="17" fill="#222">Los 221 regalos del libro XIV de Marcial (<tspan font-style="italic">Apophoreta</tspan>, h. 84-85), en el orden del libro, de a 17 por fila</text>',
         f'<text x="{mx}" y="44" font-size="11" fill="#555">Impar, lleno: regalo rico. Par, claro: regalo pobre ("divitis alternas et pauperis accipe sortes", XIV.1.5).</text>',
         f'<text x="{mx}" y="58" font-size="11" fill="#555">Figurita: el regalo es una persona. Estrella: "se da sin sorteo" (CLXX). Borde negro: las trece del sondeo de hoy.</text>']
    for i, o in enumerate(dist):
        n = int(o["n"])
        c = clase_de(n)
        col, fila = i % cols, i // cols
        x = mx + col * (W + gx)
        y = my + fila * (H + gy)
        rico = n % 2 == 1
        fill = COLOR[c] if rico else COLOR[c]
        op = 1.0 if rico else 0.32
        stroke = "#000" if n in USADAS else "#8a8378"
        sw = 2.2 if n in USADAS else 0.6
        # etiqueta con esquina cortada y agujero
        s.append(f'<path d="M{x} {y+6} l6 -6 h{W-6} v{H} h-{W} z" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{sw}"/>')
        s.append(f'<circle cx="{x+6}" cy="{y+7}" r="1.8" fill="#fbf8f1" stroke="#8a8378" stroke-width="0.6"/>')
        tcol = "#fff" if (rico and c in ("escribir", "libros", "personas", "vestir", "armas", "mesa", "animales", "sonar")) else "#222"
        s.append(f'<text x="{x+W/2}" y="{y+H-6}" font-size="9" text-anchor="middle" fill="{tcol}">{n}</text>')
        if c == "personas":
            cx, cy = x + W / 2, y + 17
            g = "#fbf8f1" if rico else "#222"
            s.append(f'<circle cx="{cx}" cy="{cy-5}" r="3" fill="{g}"/>')
            s.append(f'<path d="M{cx-4} {cy+6} q4 -9 8 0 z" fill="{g}"/>')
        if n == SIN_SORTEO:
            cx, cy = x + W / 2, y + 16
            pts = []
            import math
            for k in range(10):
                r = 6 if k % 2 == 0 else 2.6
                ang = -math.pi / 2 + k * math.pi / 5
                pts.append(f"{cx + r*math.cos(ang):.1f},{cy + r*math.sin(ang):.1f}")
            s.append(f'<polygon points="{" ".join(pts)}" fill="#fbf8f1" stroke="#222" stroke-width="0.5"/>')
    # leyenda
    ly = my + filas * (H + gy) + 20
    lx = mx
    for k, (c, nombre) in enumerate(NOMBRE.items()):
        col, fila = k % 5, k // 5
        lx = mx + col * 200
        yy = ly + fila * 22
        s.append(f'<rect x="{lx}" y="{yy}" width="14" height="14" fill="{COLOR[c]}" stroke="#8a8378" stroke-width="0.5"/>')
        s.append(f'<text x="{lx+19}" y="{yy+11}" font-size="11" fill="#333">{nombre} ({por_clase[c]})</text>')
    ly += 3 * 22 + 14
    s.append(f'<text x="{mx}" y="{ly}" font-size="11" fill="#555">Personas: palestrita (CCI), bailarina de Cádiz (CCIII), esclavo joven (CCV), taquígrafo (CCVIII), bufón (CCX), enano (CCXII),</text>')
    s.append(f'<text x="{mx}" y="{ly+15}" font-size="11" fill="#555">actores niños (CCXIV), pajarero (CCXVI), comprador de la cena (CCXVIII), cocinero (CCXX), pastelero (CCXXII).</text>')
    s.append(f'<text x="{mx}" y="{ly+34}" font-size="11" fill="#555">Clases asignadas a mano esta mañana a partir de los lemas; texto latino de la edición de Heraeus (Perseus). Cuaderno de tiempo libre del 17/12/2026.</text>')
    s.append("</svg>")
    open(a.svg, "w", encoding="utf-8").write("\n".join(s))
    print("escrito", a.svg)


if __name__ == "__main__":
    main()
