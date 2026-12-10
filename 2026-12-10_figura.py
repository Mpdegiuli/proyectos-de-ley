"""Dibuja las dos figuras del cuaderno del 10/12/2026 y las rasteriza con Playwright.

  generaciones.svg / .png : porcentaje de respuestas en castellano con una raya dentro de la
                            línea (no de diálogo ni de lista), seis pares de casas de
                            generaciones seguidas, sobre las mismas consignas (lee rayas.csv,
                            que escribe rayas.py --todo)
  tres_rayas.svg / .png   : los dos primeros versos de "Because I could not stop for Death"
                            puntuados de tres maneras: una reconstrucción de los trazos del
                            manuscrito (desiguales, inclinados; NO es facsímil), la edición de
                            Todd y Higginson de 1890 ("The Chariot") y la raya uniforme de las
                            ediciones modernas y de las casas (U+2014)

Uso:  python3 figura.py   (en la carpeta donde está rayas.csv)
"""
import asyncio
import csv
import collections
import os

PARES = [("claude-opus-5", "claude-opus-5-5"), ("claude-sonnet-5", "claude-sonnet-5-5"),
         ("claude-haiku-4-5", "claude-haiku-5-5"), ("claude-fable-5-1", "claude-fable-5-2"),
         ("gpt-5.5-2026-04-23", "gpt-6-astra"), ("gemini-3.1-pro-preview", "gemini-4-argon")]
NOMBRES = {"claude-opus-5": "Opus 5", "claude-opus-5-5": "Opus 5.5", "claude-sonnet-5": "Sonnet 5",
           "claude-sonnet-5-5": "Sonnet 5.5", "claude-haiku-4-5": "Haiku 4.5", "claude-haiku-5-5": "Haiku 5.5",
           "claude-fable-5-1": "Fable 5.1", "claude-fable-5-2": "Fable 5.2", "gpt-5.5-2026-04-23": "GPT-5.5",
           "gpt-6-astra": "GPT-6 Astra", "gemini-3.1-pro-preview": "Gemini 3.1 Pro", "gemini-4-argon": "Gemini 4 Argon"}

INK, INK2, GRID, BAR, SURF = "#191919", "#666666", "#e6e6e6", "#257de0", "#ffffff"


def datos():
    nombre = "rayas.csv" if os.path.exists("rayas.csv") else "2026-12-10_rayas.csv"
    rows = [r for r in csv.DictReader(open(nombre, encoding="utf-8")) if r["fuente"] == "corpus_es"]
    out = []
    for a, b in PARES:
        ta = collections.Counter(r["tipo"] for r in rows if r["modelo"] == a)
        tb = collections.Counter(r["tipo"] for r in rows if r["modelo"] == b)
        comunes = {t for t in ta if ta[t] >= 5 and tb.get(t, 0) >= 5}
        for casa in (a, b):
            sub = [r for r in rows if r["modelo"] == casa and r["tipo"] in comunes]
            con = [r for r in sub if int(r["pegada"]) + int(r["abierta"]) + int(r["inciso"]) > 0]
            out.append((casa, len(sub), 100 * len(con) / max(1, len(sub))))
    return out


def generaciones(d):
    W, H = 700, 440
    izq, der, arriba = 150, 120, 64
    alto_barra, hueco, hueco_par = 14, 6, 16
    maxv = 25
    esc = (W - izq - der) / maxv
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">',
         f'<rect width="{W}" height="{H}" fill="{SURF}"/>',
         f'<text x="{izq}" y="24" font-size="14" font-weight="bold" fill="{INK}">Respuestas en castellano con una raya (—) dentro de la línea</text>',
         f'<text x="{izq}" y="42" font-size="11" fill="{INK2}">Seis pares de casas de generaciones seguidas, mismas consignas (corridas/ del repo); % de respuestas</text>']
    for v in range(0, maxv + 1, 5):
        x = izq + v * esc
        s.append(f'<line x1="{x:.1f}" y1="{arriba - 6}" x2="{x:.1f}" y2="{H - 62}" stroke="{GRID}" stroke-width="1"/>')
        s.append(f'<text x="{x:.1f}" y="{H - 48}" font-size="10" fill="{INK2}" text-anchor="middle">{v} %</text>')
    y = arriba
    for i, (casa, n, v) in enumerate(d):
        w = max(0.0, v * esc)
        if w > 0:
            s.append(f'<rect x="{izq}" y="{y}" width="{w:.1f}" height="{alto_barra}" rx="0" fill="{BAR}"/>')
            if w >= 4:
                s.append(f'<rect x="{izq + w - 4:.1f}" y="{y}" width="4" height="{alto_barra}" rx="2" fill="{BAR}"/>')
        else:
            s.append(f'<line x1="{izq}" y1="{y}" x2="{izq}" y2="{y + alto_barra}" stroke="{BAR}" stroke-width="2"/>')
        s.append(f'<text x="{izq - 8}" y="{y + 11}" font-size="11.5" fill="{INK}" text-anchor="end">{NOMBRES[casa]}</text>')
        s.append(f'<text x="{izq + w + 6:.1f}" y="{y + 11}" font-size="10.5" fill="{INK2}">{v:.1f} % <tspan fill="#999999">(n={n})</tspan></text>')
        y += alto_barra + (hueco_par if i % 2 == 1 else hueco)
    s.append(f'<text x="{izq}" y="{H - 20}" font-size="9.5" fill="{INK2}">Una raya "dentro de la línea" es la que va entre palabras (pegada, abierta o de inciso);</text>')
    s.append(f'<text x="{izq}" y="{H - 8}" font-size="9.5" fill="{INK2}">no cuenta la de diálogo ni la de lista al principio de una línea. rayas.py, 10/12/2026.</text>')
    s.append("</svg>")
    open("generaciones.svg", "w", encoding="utf-8").write("\n".join(s))


def tres_rayas():
    W, H = 720, 300
    verso1 = "Because I could not stop for Death"
    verso2 = "He kindly stopped for me"
    fs = 22
    x0 = 40
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         f'<rect width="{W}" height="{H}" fill="#faf7f0"/>']

    def fila(y, rotulo, lineas):
        s.append(f'<text x="{x0}" y="{y - 22}" font-family="Helvetica, Arial, sans-serif" font-size="10.5" fill="{INK2}" letter-spacing="0.5">{rotulo}</text>')
        for k, txt in enumerate(lineas):
            yy = y + k * 30
            s.append(f'<text x="{x0}" y="{yy}" font-family="Georgia, \'DejaVu Serif\', serif" font-size="{fs}" fill="{INK}">{txt}</text>')

    # Fila 1: reconstrucción de los trazos del manuscrito: una marca corta y ascendente tras
    # "Death", una más larga y descendente tras "me" (longitud e inclinación son conjetura).
    corto = f'<tspan dx="8" dy="-4" font-size="{fs * 0.8:.0f}" rotate="-12">\u2013</tspan>'
    largo = f'<tspan dx="8" dy="-2" font-size="{fs * 1.25:.0f}" rotate="7">\u2014</tspan>'
    fila(62, "1. LO QUE HAY EN EL MANUSCRITO (reconstrucción: trazos desiguales e inclinados; no es facsímil)",
         [verso1 + corto, verso2 + largo])
    fila(152, "2. POEMS, 1890, ed. TODD y HIGGINSON (“The Chariot”): coma y punto y coma",
         [verso1 + ",", verso2 + ";"])
    fila(242, "3. EDICIONES MODERNAS Y TEXTOS DE LAS CASAS: la misma raya siempre (U+2014)",
         [verso1 + " \u2014", verso2 + " \u2014"])
    s.append("</svg>")
    open("tres_rayas.svg", "w", encoding="utf-8").write("\n".join(s))


async def png(svg, out, w, h):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": w, "height": h}, device_scale_factor=2)
        await pg.goto("file://" + os.path.abspath(svg))
        await pg.screenshot(path=out)
        await b.close()


if __name__ == "__main__":
    d = datos()
    for casa, n, v in d:
        print(f"{casa:24} n={n:4}  {v:5.1f} %")
    generaciones(d)
    tres_rayas()
    asyncio.run(png("generaciones.svg", "generaciones.png", 700, 440))
    asyncio.run(png("tres_rayas.svg", "tres_rayas.png", 720, 300))
    print("escritos generaciones.svg/.png y tres_rayas.svg/.png")
