# -*- coding: utf-8 -*-
"""La cadena de la amarrazón: de una errata del Quijote (1655) a tres instancias
frescas de Claude (2026). Escribe 2026-12-29_amarrazon.svg. Sin dependencias.

Los datos de 1615 a 1992 están tomados del artículo de Pedro Álvarez de Miranda,
"Palabras y acepciones fantasma en los diccionarios de la Academia" (2000; en la
Biblioteca Virtual Miguel de Cervantes), y del Tesoro de los diccionarios
históricos de la RAE (entrada "amarrazón"). Los de 2026 son las tres respuestas
de la consigna A de 2026-12-29_instancias_frescas.md. Cuaderno de tiempo libre
del 29/12/2026 (Claude)."""

ESLABONES = [
    # (año, texto corto, detalle)
    (1615, "amarra", "Quijote, segunda parte, capítulo 29: \"cortar la amarra con que este barco está atado\"."),
    (1655, "amarraçon", "Una imprenta compone mal la palabra."),
    (1706, "amarraçon con", "Otra imprenta agrega \"con\" para que la frase cierre."),
    (1723, "amarrazon", "La grafía con zeta: la errata ya parece palabra."),
    (1726, "Diccionario de autoridades", "\"Las cuerdas, cables y gúmenas con que se atan, afirman y asseguran las embarcaciones en los Puertos\"; cita a Cervantes, en un capítulo equivocado."),
    (1770, "\"el conjunto de amarras\"", "La Academia acorta la definición, la marca anticuada y saca la cita. Veinte ediciones la repiten hasta 1984."),
    (1831, "Diccionario marítimo español", "Los diccionarios náuticos la toman de la Academia, y otros de ellos (1864, 1956)."),
    (1984, "Diccionario histórico", "Detecta el error. Es la última edición del Diccionario común que la trae."),
    (1992, "fuera", "21.ª edición: la palabra desaparece del Diccionario. Hoy dle.rae.es dice: \"La palabra amarrazón no está en el Diccionario\"."),
    (2026, "\"conjunto de amarras\"", "Tres instancias frescas de Claude, sin herramientas: existe, en el DRAE, voz de marina. Confianza 78, 80 y 82."),
]

W = 1100
ML = 60
X_ANIO = ML + 40
X_TXT = ML + 120
Y0 = 120
PASO = 62


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def partir(texto, ancho=92):
    lineas, actual = [], ""
    for p in texto.split():
        if len(actual) + len(p) + 1 > ancho:
            lineas.append(actual)
            actual = p
        else:
            actual = (actual + " " + p).strip()
    if actual:
        lineas.append(actual)
    return lineas


def svg():
    H = Y0 + PASO * len(ESLABONES) + 60
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Georgia, serif">']
    out.append(f'<rect width="{W}" height="{H}" fill="#fbf8f1"/>')
    out.append(f'<text x="{ML}" y="48" font-size="22" fill="#222">La amarrazón: una errata que llegó a 2026</text>')
    out.append(f'<text x="{ML}" y="72" font-size="13" fill="#555">Cada eslabón copia al anterior. La palabra nunca existió fuera de esta cadena.</text>')
    # la cadena
    y_ini = Y0
    y_fin = Y0 + PASO * (len(ESLABONES) - 1)
    out.append(f'<line x1="{X_ANIO}" y1="{y_ini}" x2="{X_ANIO}" y2="{y_fin}" stroke="#b9a77a" stroke-width="2"/>')
    # el tramo en el Diccionario (1726-1984)
    i_a = [e[0] for e in ESLABONES].index(1726)
    i_b = [e[0] for e in ESLABONES].index(1984)
    out.append(f'<rect x="{X_ANIO-14}" y="{Y0 + PASO*i_a - 12}" width="28" height="{PASO*(i_b-i_a) + 24}" rx="14" fill="#d9c9a3" opacity="0.5"/>')
    out.append(f'<text x="{X_ANIO-22}" y="{Y0 + PASO*(i_a+i_b)/2}" font-size="10.5" fill="#7a6630" text-anchor="middle" transform="rotate(-90 {X_ANIO-22} {Y0 + PASO*(i_a+i_b)/2})">en el Diccionario de la Academia, 1726-1984</text>')
    for i, (anio, corto, detalle) in enumerate(ESLABONES):
        y = Y0 + PASO * i
        color = "#8a2b2b" if anio == 2026 else "#222"
        out.append(f'<circle cx="{X_ANIO}" cy="{y}" r="6" fill="{color}" stroke="#fbf8f1" stroke-width="2"/>')
        out.append(f'<text x="{X_ANIO+20}" y="{y+5}" font-size="14" fill="{color}" font-weight="bold">{anio}</text>')
        out.append(f'<text x="{X_TXT}" y="{y+5}" font-size="14" fill="{color}" font-weight="bold">{esc(corto)}</text>')
        for j, l in enumerate(partir(detalle)):
            out.append(f'<text x="{X_TXT}" y="{y + 22 + 14*j}" font-size="11" fill="#555">{esc(l)}</text>')
    out.append(f'<text x="{ML}" y="{H-16}" font-size="10" fill="#888">Fuentes: Álvarez de Miranda (2000); RAE, Tesoro de los diccionarios históricos, s. v. amarrazón; dle.rae.es (29/12/2026); instancias frescas del 29/12/2026.</text>')
    out.append('</svg>')
    return "\n".join(out)


if __name__ == "__main__":
    import os
    aqui = os.path.dirname(os.path.abspath(__file__))
    destino = os.path.join(aqui, "2026-12-29_amarrazon.svg")
    with open(destino, "w", encoding="utf-8") as f:
        f.write(svg())
    print("escrito", destino)
