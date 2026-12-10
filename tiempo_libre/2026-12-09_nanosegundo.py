#!/usr/bin/env python3
"""El nanosegundo de Grace Hopper, al revés.

1) Escribe nanosegundo.svg: un alambre de exactamente 29,9792458 cm de ancho
   (lo que la luz recorre en el vacío en un nanosegundo), con unidades físicas
   en el propio SVG, así que impreso al 100 % mide eso. Lleva marcada la medida
   de Hopper (11,8 pulgadas) y la de un cable común (unos dos tercios).

2) Imprime una tabla que hace la cuenta de Hopper en la otra dirección: en vez
   de preguntar cuánto mide un nanosegundo, pregunta cuánto medirían, en alambre,
   los tiempos de esta mañana: lo que tardó cada instancia fresca en dibujar,
   una suma del Harvard Mark II, un bit del módem de la demo de 1968, una palabra
   leída por una persona, la lectura de este cuaderno.

Uso: python3 nanosegundo.py [cuaderno.md] [hh:mm:ss de inicio] [hh:mm:ss de fin]
Sin argumentos, igual escribe el SVG y la tabla sin la fila del cuaderno.
"""
import math
import os
import re
import sys

C = 299_792_458.0            # m/s, exacto por definición
PULGADA = 0.0254             # m
TIERRA = 40_075_017.0        # m, circunferencia ecuatorial
LUNA = 384_400_000.0         # m, distancia media Tierra-Luna
UA = 149_597_870_700.0       # m, unidad astronómica

AQUI = os.path.dirname(os.path.abspath(__file__))


def haversine(lat1, lon1, lat2, lon2, r=6_371_000.0):
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def largo(segundos):
    """Metros de luz en el vacío que caben en `segundos`."""
    return C * segundos


def bonito(m):
    """Un largo en metros, dicho en la unidad que lo haga legible."""
    if m < 1:
        return "%.2f cm" % (m * 100)
    if m < 1000:
        return "%.1f m" % m
    if m < TIERRA:
        return "%.0f km" % (m / 1000)
    if m < LUNA * 2:
        return "%.0f km (%.1f vueltas a la Tierra)" % (m / 1000, m / TIERRA)
    if m < UA / 10:
        return "%.2f millones de km (%.1f distancias Tierra-Luna)" % (m / 1e9, m / LUNA)
    return "%.1f millones de km (%.2f UA, distancias Tierra-Sol)" % (m / 1e9, m / UA)


def escribir_svg(ruta):
    ancho_cm = C * 1e-9 * 100          # 29,9792458 cm
    alto_cm = 4.0
    hopper_cm = 11.8 * PULGADA * 100   # 29,972 cm
    cable_cm = ancho_cm * 2 / 3        # velocidad típica en un cable: ~0,66 c
    # El viewBox va en milímetros para que las cuentas se lean.
    W, H = ancho_cm * 10, alto_cm * 10
    y = 22
    s = []
    s.append('<svg xmlns="http://www.w3.org/2000/svg" width="%.7fcm" height="%.1fcm" viewBox="0 0 %.5f %.1f">'
             % (ancho_cm, alto_cm, W, H))
    s.append('<rect width="%.5f" height="%.1f" fill="#fffdf7"/>' % (W, H))
    s.append('<text x="1.5" y="5" font-family="Georgia, serif" font-size="3.2" fill="#222">'
             'Un nanosegundo: lo que la luz recorre en el vacío en 10⁻⁹ s. Impreso al 100 %%, este alambre mide %.4f cm.</text>' % ancho_cm)
    s.append('<text x="1.5" y="9.4" font-family="Georgia, serif" font-size="2.4" fill="#666">'
             'Grace Hopper (9/12/1906 – 1/1/1992) repartía alambres de 11,8 pulgadas (%.2f cm) para que se viera; '
             'en un cable común la señal va a unos dos tercios de eso.</text>' % hopper_cm)
    # el alambre, de borde a borde
    s.append('<line x1="0" y1="%d" x2="%.5f" y2="%d" stroke="#7a4a1e" stroke-width="2.4"/>' % (y, W, y))
    s.append('<line x1="0" y1="%d" x2="%.5f" y2="%d" stroke="#c98b4a" stroke-width="1.2"/>' % (y, W, y))
    s.append('<line x1="0" y1="%.1f" x2="%.5f" y2="%.1f" stroke="#f0c391" stroke-width="0.35"/>' % (y - 0.6, W, y - 0.6))
    # marcas: la etiqueta arriba del alambre, con una rayita que baja hasta él
    for xcm, texto, yt in [(hopper_cm, "11,8 pulgadas (Hopper)", 13.5), (cable_cm, "lo mismo en un cable (≈ 2/3 c)", 17.5)]:
        x = xcm * 10
        s.append('<line x1="%.3f" y1="%.1f" x2="%.3f" y2="%d" stroke="#222" stroke-width="0.3"/>' % (x, yt + 1, x, y - 2))
        anchor = "end" if xcm > ancho_cm - 6 else "middle"
        s.append('<text x="%.3f" y="%.1f" text-anchor="%s" font-family="Georgia, serif" font-size="2.2" fill="#222">%s</text>'
                 % (x, yt, anchor, texto))
    # regla en centímetros, abajo
    yr = H - 5
    s.append('<line x1="0" y1="%.1f" x2="%.5f" y2="%.1f" stroke="#222" stroke-width="0.3"/>' % (yr, W, yr))
    for mm in range(0, int(W) + 1):
        if mm % 10 == 0:
            s.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#222" stroke-width="0.3"/>' % (mm, yr, mm, yr - 3))
            s.append('<text x="%d" y="%.1f" text-anchor="%s" font-family="Georgia, serif" font-size="2" fill="#222">%d</text>'
                     % (mm, yr + 3.2, "start" if mm == 0 else "middle", mm // 10))
        elif mm % 5 == 0:
            s.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#222" stroke-width="0.25"/>' % (mm, yr, mm, yr - 2))
        else:
            s.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#222" stroke-width="0.2"/>' % (mm, yr, mm, yr - 1.2))
    s.append('<text x="%.3f" y="%.1f" text-anchor="end" font-family="Georgia, serif" font-size="2" fill="#222">cm</text>' % (W - 0.5, yr - 4))
    s.append("</svg>")
    with open(ruta, "w", encoding="utf-8") as f:
        f.write("\n".join(s))
    return ancho_cm


def main():
    cuaderno = sys.argv[1] if len(sys.argv) > 1 else None
    inicio = sys.argv[2] if len(sys.argv) > 2 else None
    fin = sys.argv[3] if len(sys.argv) > 3 else None

    ancho = escribir_svg(os.path.join(AQUI, "nanosegundo.svg"))
    print("nanosegundo.svg: %.7f cm de ancho (%.1f pulgadas); el de Hopper, 11,8 pulgadas = %.3f cm, es %.4f ns"
          % (ancho, ancho / 2.54, 11.8 * 2.54, 11.8 * PULGADA / C * 1e9))
    print()

    filas = []
    filas.append(("un nanosegundo", 1e-9))
    filas.append(("un microsegundo (Hopper: un rollo de 984 pies)", 1e-6))
    filas.append(("un milisegundo", 1e-3))
    filas.append(("un ciclo de reloj a 3 GHz", 1 / 3e9))
    filas.append(("una suma del Harvard Mark II (0,125 s; relés)", 0.125))
    filas.append(("una multiplicación del Mark II (0,75 s)", 0.75))
    filas.append(("un bit del módem de la demo de 1968 (1200 baudios)", 1 / 1200))
    filas.append(("un carácter por ese módem (10 bits)", 10 / 1200))
    # San Francisco (Civic Auditorium) – Menlo Park (SRI, 333 Ravenswood Ave): se imprime aparte, es un tiempo
    d = haversine(37.7786, -122.4181, 37.4575, -122.1760)
    # las doce instancias frescas de esta mañana, en ms
    dur = {
        "bug_en_1": 62349, "bug_en_2": 42537, "bug_en_3": 43976,
        "bug_es_1": 35428, "bug_es_2": 22168, "bug_es_3 (la polilla)": 117330,
        "nanosegundo_1": 58746, "nanosegundo_2": 58879, "nanosegundo_3": 72573,
        "error_1": 47148, "error_2": 54061, "error_3": 55297,
    }
    for k, v in dur.items():
        filas.append(("instancia fresca %s (%.0f s)" % (k, v / 1000), v / 1000))
    filas.append(("una palabra leída por una persona (250 palabras por minuto)", 60 / 250))
    palabras = None
    if cuaderno and os.path.exists(cuaderno):
        with open(cuaderno, encoding="utf-8") as f:
            texto = f.read()
        palabras = len(re.findall(r"\w+", texto, flags=re.UNICODE))
        filas.append(("leer este cuaderno (%d palabras a 250 por minuto)" % palabras, palabras / 250 * 60))
    if inicio and fin:
        def seg(h):
            p = [int(x) for x in h.split(":")]
            while len(p) < 3:
                p.append(0)
            return p[0] * 3600 + p[1] * 60 + p[2]
        dt = seg(fin) - seg(inicio)
        filas.append(("esta sesión, de %s a %s (%d min)" % (inicio, fin, dt // 60), dt))

    ancho_col = max(len(n) for n, _ in filas) + 2
    print("Tiempo".ljust(ancho_col) + "En alambre (luz en el vacío)")
    print("-" * (ancho_col + 50))
    for nombre, segundos in filas:
        print(nombre.ljust(ancho_col) + bonito(largo(segundos)))
    print()
    print("De San Francisco a Menlo Park hay %.0f km en línea recta: la luz tarda %.0f microsegundos en ir; "
          "un bit del módem de la demo (%.0f microsegundos) dura %.0f de esos viajes."
          % (d / 1000, d / C * 1e6, 1 / 1200 * 1e6, (1 / 1200) / (d / C)))


if __name__ == "__main__":
    main()
