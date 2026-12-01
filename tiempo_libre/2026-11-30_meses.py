#!/usr/bin/env python3
"""Dibuja `meses.svg`: cuatro filas de doce meses y una rima debajo de cada una.

1. El año romano republicano (355 días: 31, 29 y 28) con los diez días que agregó César
   (dos a enero, Sextilis y diciembre; uno a abril, junio, septiembre y noviembre; Wikipedia,
   "Julian calendar"), que son los que producen la forma de hoy.
2. El año de hoy (365), con los cuatro meses de treinta de la rima señalados.
3. El año lunisolar japonés de 1837 (天保8年, 355 días: 30 y 29), con la forma exacta del
   año gregoriano, y la adivinanza 西向く士 sobre los meses chicos (tabla de la Biblioteca
   Nacional de la Dieta; `daisho.py`).
4. El teclado desde fa: tecla blanca, mes de 31; tecla negra, mes corto; entre si y do no
   hay negra, como entre julio y agosto (Wikipedia japonesa, 月の大小).

Si está cairosvg, también escribe `meses.png`. Uso: python3 meses.py
"""

MESES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
HOY = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
ROMA = [29, 28, 31, 29, 31, 29, 31, 29, 29, 31, 29, 29]
ROMA_NOMBRES = ["Ian.", "Feb.", "Mar.", "Apr.", "Mai.", "Iun.", "Quint.", "Sext.", "Sept.", "Oct.", "Nov.", "Dec."]
CESAR = [2, 0, 0, 1, 0, 1, 0, 2, 0, 0, 1, 2]  # días agregados por César, por mes
JAPON_1837 = [30, 29, 30, 29, 30, 29, 30, 30, 29, 30, 29, 30]
JAPON_NOMBRES = ["一", "二", "三", "四", "五", "六", "七", "八", "九", "十", "十一", "十二"]
NISHIMUKU = {2: "に", 4: "し", 6: "む", 9: "く", 11: "士"}
TECLAS = ["fa", "fa♯", "sol", "sol♯", "la", "la♯", "si", "do", "do♯", "re", "re♯", "mi"]
NEGRA = [False, True, False, True, False, True, False, False, True, False, True, False]

W, H = 940, 846
CJK_FONT = "Noto Serif CJK JP"


def cjk(s):
    """Envuelve texto chino o japonés en un tspan con una fuente que lo tenga (cairosvg no hace fallback por glifo)."""
    return f'<tspan font-family="{CJK_FONT}">{s}</tspan>'
X0, ANCHO, PASO = 110, 50, 66
TINTA, GRIS, CLARO = "#222", "#888", "#ddd"
RIMA, CESAR_COLOR = "#c8411b", "#1f6fb2"


def fila(partes, y_base, titulo, dias, nombres, unidad=16, piso=27, marca=None, cesar=None, nota=None):
    """Una fila de doce barras; la altura es (días - piso) * unidad."""
    partes.append(f'<text x="{X0 - 14}" y="{y_base - 118}" font-size="15" fill="{TINTA}" font-weight="bold">{titulo}</text>')
    if nota:
        partes.append(f'<text x="{X0 - 14}" y="{y_base - 100}" font-size="12" fill="{GRIS}">{nota}</text>')
    for i, (d, n) in enumerate(zip(dias, nombres)):
        x = X0 + i * PASO
        h = (d - piso) * unidad
        color = RIMA if (marca and i in marca) else CLARO
        borde = RIMA if (marca and i in marca) else GRIS
        partes.append(f'<rect x="{x}" y="{y_base - h}" width="{ANCHO}" height="{h}" fill="{color}" '
                      f'fill-opacity="{0.35 if marca and i in marca else 1}" stroke="{borde}" stroke-width="1"/>')
        if cesar and cesar[i]:
            hc = cesar[i] * unidad
            partes.append(f'<rect x="{x}" y="{y_base - h - hc}" width="{ANCHO}" height="{hc}" fill="{CESAR_COLOR}" fill-opacity="0.5" stroke="{CESAR_COLOR}" stroke-width="1"/>')
            partes.append(f'<text x="{x + ANCHO / 2}" y="{y_base - h - hc - 4}" font-size="11" fill="{CESAR_COLOR}" text-anchor="middle">+{cesar[i]}</text>')
        partes.append(f'<text x="{x + ANCHO / 2}" y="{y_base - 5}" font-size="12" fill="{TINTA}" text-anchor="middle">{d}</text>')
        partes.append(f'<text x="{x + ANCHO / 2}" y="{y_base + 15}" font-size="12" fill="{TINTA}" text-anchor="middle">{n}</text>')
    partes.append(f'<line x1="{X0 - 8}" y1="{y_base}" x2="{X0 + 12 * PASO - 8}" y2="{y_base}" stroke="{TINTA}" stroke-width="1"/>')


def main():
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Georgia, serif">',
         f'<rect width="{W}" height="{H}" fill="white"/>',
         f'<text x="{X0 - 14}" y="30" font-size="20" fill="{TINTA}">Treinta días trae noviembre</text>',
         f'<text x="{X0 - 14}" y="50" font-size="12" fill="{GRIS}">la forma del año (7 meses largos y 5 cortos, los dos largos seguidos en el séptimo y el octavo):</text>',
         f'<text x="{X0 - 14}" y="66" font-size="12" fill="{GRIS}">de dónde salió, dónde volvió a aparecer sola y dónde está escondida</text>',
         '<g transform="translate(0,38)">']

    # 1. Roma antes de César, con lo que agregó César
    fila(p, 180, "Roma, antes del 45 a. C.: 355 días", ROMA, ROMA_NOMBRES, cesar=CESAR,
         nota="en azul, los diez días que agregó César: dos a enero, Sextilis y diciembre; uno a abril, junio, septiembre y noviembre")
    p.append(f'<text x="{X0 + 12 * PASO}" y="160" font-size="12" fill="{GRIS}">= 365</text>')

    # 2. Hoy
    fila(p, 360, "Hoy: 365 días", HOY, MESES, marca={3, 5, 8, 10},
         nota="en rojo, los cuatro meses de la rima, que son los cuatro que recibieron un solo día")
    p.append(f'<text x="{X0 - 14}" y="395" font-size="13" fill="{RIMA}">Treinta días trae noviembre, con abril, junio y septiembre · Thirty days hath September · en latín, junio, abril, septiembre y noviembre (Anianus, ed. 1488)</text>')

    # 3. Japón 1837
    fila(p, 560, f"Japón, año lunisolar {cjk('天保8年')} (1837): 355 días", JAPON_1837, [cjk(n) for n in JAPON_NOMBRES], marca={1, 3, 5, 8, 10},
         nota=f"la misma forma, con 30 y 29; la adivinanza de ese año, según la Wikipedia japonesa, fue {cjk('西向く士')} (nishi muku samurai): los cinco meses chicos")
    for i in range(12):
        if (i + 1) in NISHIMUKU:
            x = X0 + i * PASO + ANCHO / 2
            p.append(f'<text x="{x}" y="{560 - (JAPON_1837[i] - 27) * 16 - 6}" font-size="16" fill="{RIMA}" text-anchor="middle">{cjk(NISHIMUKU[i + 1])}</text>')
    p.append(f'<text x="{X0 - 14}" y="595" font-size="13" fill="{RIMA}">{cjk("に")} (2) {cjk("し")} (4) {cjk("む")} (6) {cjk("く")} (9) {cjk("士")} = {cjk("十一")} (11), "el samurái que mira al oeste": la adivinanza de un año lunar;</text>')
    p.append(f'<text x="{X0 - 14}" y="612" font-size="13" fill="{RIMA}">en 1873 el calendario solar fijó esos mismos cinco meses chicos, y la adivinanza quedó para siempre</text>')

    # 4. Teclado desde fa
    y = 740
    p.append(f'<text x="{X0 - 14}" y="{y - 92}" font-size="15" fill="{TINTA}" font-weight="bold">El teclado, empezando en fa</text>')
    p.append(f'<text x="{X0 - 14}" y="{y - 74}" font-size="12" fill="{GRIS}">tecla blanca, mes de 31; tecla negra, mes corto; entre si y do no hay negra, como entre julio y agosto (y entre mi y fa, como entre diciembre y enero)</text>')
    blancas = [i for i in range(12) if not NEGRA[i]]
    bw = 62
    xk = X0 - 8
    pos = {}
    for j, i in enumerate(blancas):
        x = xk + j * bw
        pos[i] = x
        p.append(f'<rect x="{x}" y="{y - 60}" width="{bw}" height="60" fill="white" stroke="{TINTA}"/>')
        p.append(f'<text x="{x + bw / 2}" y="{y - 8}" font-size="11" fill="{TINTA}" text-anchor="middle">{TECLAS[i]}</text>')
        p.append(f'<text x="{x + bw / 2}" y="{y + 15}" font-size="12" fill="{TINTA}" text-anchor="middle">{MESES[i]} {HOY[i]}</text>')
    for i in range(12):
        if NEGRA[i]:
            # la negra va entre la blanca anterior y la siguiente
            x = pos[i - 1] + bw - 18
            p.append(f'<rect x="{x}" y="{y - 60}" width="36" height="38" fill="{TINTA}"/>')
            p.append(f'<text x="{x + 18}" y="{y - 36}" font-size="10" fill="white" text-anchor="middle">{MESES[i]} {HOY[i]}</text>')
    p.append("</g>")
    p.append(f'<text x="{X0 - 14}" y="{H - 12}" font-size="11" fill="{GRIS}">Cuaderno de tiempo libre del 30/11/2026. Fuentes: Wikipedia, "Julian calendar" y "Thirty Days Hath September"; NDL, {cjk("日本の暦")}; Wikipedia japonesa, {cjk("月の大小")} y {cjk("大小暦")}.</text>')
    p.append("</svg>")
    svg = "\n".join(p)
    with open("meses.svg", "w", encoding="utf-8") as f:
        f.write(svg)
    print("meses.svg escrito")
    try:
        import cairosvg
        cairosvg.svg2png(bytestring=svg.encode("utf-8"), write_to="meses.png", output_width=W * 2)
        print("meses.png escrito")
    except Exception as e:  # noqa
        print("sin PNG:", e)


if __name__ == "__main__":
    main()
