#!/usr/bin/env python3
"""Las remisiones ("See ...") de la primera edición de la Encyclopaedia Britannica (1768-1771).

Lee el texto reconocido (OCR) de los tres tomos de la copia de la Biblioteca Nacional de
Escocia que está en archive.org (ítem `1771EncyclopediaBritannicaNLS`, archivos
`Volume 1, A-B_djvu.txt`, `Volume 2, C-L_djvu.txt`, `Volume 3, M-Z_djvu.txt`) y hace tres cosas:

1. Parte el texto en entradas (una línea que empieza con una palabra en mayúsculas seguida
   de coma o punto) y cuenta cuántas son remisiones puras ("MAN, in zoology. See Homo.").
2. Saca todas las remisiones "See X" o "See X, p. N" y, para cada una, mira si el destino X
   va antes o después en el alfabeto que la entrada que remite, y si trae número de página.
   El prefacio dice que las remisiones a una ciencia que caen en el alfabeto antes del nombre
   de la ciencia son generales (sin página) y las que caen después son particulares (con
   página), porque la obra se imprimió en orden alfabético y por entregas: se podía citar la
   página de lo ya impreso, no de lo que faltaba imprimir.
3. Ubica las marcas de entrega ("Vol. I. No. 7.") que el impresor dejó al pie de los pliegos y
   dice en qué entrada arranca cada entrega.

Uso: python3 2026-12-06_remisiones.py <carpeta con los tres _djvu.txt> [--csv salida.csv]

El OCR trae la ese larga como "f" (fcience, phyfic) y dobles espacios entre palabras; el
script no corrige el texto, solo normaliza los espacios. Los números de página son los que
pone el OCR, no se verifican contra la imagen.
"""
import argparse
import collections
import csv
import glob
import os
import re
import sys

ROMAN = {"I": 1, "II": 2, "III": 3}

# Una entrada: al principio de línea, 2+ letras mayúsculas (puede llevar guion o espacio simple
# entre partes), seguida de coma o punto. Se excluyen las líneas de encabezado de página,
# que el OCR da con letras separadas por espacios ("H  O  O") y los títulos (PREFACE, LIST).
RE_ENTRADA = re.compile(r"^([A-Z][A-Z'’\-]{1,}(?: [A-Z][A-Z'’\-]+)*)\s*[,.]\s+(.*)$")
RE_SEE = re.compile(r"\bSee\s+([A-Z][A-Za-z'’\-]*(?:\s+[A-Z][A-Za-z'’\-]*)*)")
RE_PAG = re.compile(r"^[,.]?\s*p(?:age|ag)?\.?\s*(\d{1,4})")
RE_NUM = re.compile(r"Vo[lrx]\.?\s*([IVl]{1,3})\.?\s*N[o0]\.?\s*(\d{1,3})\b")
EXCLUIDAS = {"PREFACE", "LIST", "ENCYCLOPAEDIA", "ENCYCLOPEDIA", "BRITANNICA", "THE", "OR", "A", "AN", "OF",
             "AND", "SEE", "PLATE", "FIG", "TAB", "VOL", "NO", "CHAP", "SECT", "PART", "BOOK", "ART"}


def normalizar(linea):
    return re.sub(r"\s+", " ", linea.replace("­", "")).strip()


def leer_tomo(ruta, tomo):
    """Devuelve la lista de líneas normalizadas del tomo, con el número de tomo."""
    with open(ruta, encoding="utf-8", errors="replace") as f:
        return [(tomo, normalizar(l)) for l in f]


def partir_en_entradas(lineas):
    """Lista de dict: headword, tomo, linea (índice), texto (lista de líneas)."""
    entradas = []
    actual = None
    for idx, (tomo, l) in enumerate(lineas):
        m = RE_ENTRADA.match(l)
        if m:
            hw = m.group(1)
            cuerpo = m.group(2)
            # Encabezados de página del OCR: "H O O", letras sueltas; y palabras excluidas.
            if hw in EXCLUIDAS or len(hw.replace(" ", "")) < 2:
                pass
            elif cuerpo and (cuerpo[0].islower() or cuerpo.startswith("See") or cuerpo.startswith("(")
                             or cuerpo[0].isdigit() or cuerpo.startswith("in ")):
                actual = {"headword": hw, "tomo": tomo, "linea": idx, "texto": [cuerpo]}
                entradas.append(actual)
                continue
        if actual is not None and l:
            actual["texto"].append(l)
    return entradas


def clave_alfabetica(s):
    s = s.upper().replace("’", "'")
    s = re.sub(r"[^A-Z]", "", s)
    return s


def remisiones_de(entrada):
    texto = " ".join(entrada["texto"])
    salida = []
    for m in RE_SEE.finditer(texto):
        destino = m.group(1).strip()
        # Cortar el destino en la primera palabra que no parezca parte del nombre (p. ej. "See Anatomy, p. 274").
        resto = texto[m.end():m.end() + 24]
        mp = RE_PAG.match(resto)
        pagina = int(mp.group(1)) if mp else None
        # El destino puede ser de más de una palabra ("Natural History", "Materia Medica"); se queda con hasta 3.
        palabras = destino.split()
        if len(palabras) > 3:
            palabras = palabras[:3]
        destino = " ".join(palabras)
        salida.append((destino, pagina))
    return salida


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("carpeta")
    ap.add_argument("--csv", default=None)
    ap.add_argument("--entregas", default=None, help="CSV con la entrada en que arranca cada entrega")
    args = ap.parse_args()

    archivos = sorted(glob.glob(os.path.join(args.carpeta, "*_djvu.txt")))
    if len(archivos) != 3:
        sys.exit(f"Esperaba tres archivos _djvu.txt en {args.carpeta}, hay {len(archivos)}")
    lineas = []
    for tomo, ruta in enumerate(archivos, start=1):
        lineas.extend(leer_tomo(ruta, tomo))
    print(f"Líneas leídas: {len(lineas):,} en {len(archivos)} tomos")

    entradas = partir_en_entradas(lineas)
    print(f"Entradas detectadas (encabezado en mayúsculas + coma o punto): {len(entradas):,}")

    # Largo de las entradas en palabras
    largos = [sum(len(l.split()) for l in e["texto"]) for e in entradas]
    largos_ord = sorted(largos)
    n = len(largos)
    print(f"Palabras por entrada: mediana {largos_ord[n // 2]}, media {sum(largos) / n:.0f}, máximo {largos_ord[-1]:,}")
    cortas = sum(1 for x in largos if x <= 12)
    print(f"Entradas de hasta 12 palabras: {cortas:,} ({100 * cortas / n:.0f} %)")
    top = sorted(zip(largos, [e["headword"] for e in entradas]), reverse=True)[:30]
    print("Las treinta más largas (palabras, encabezado):")
    for w, hw in top:
        print(f"   {w:>7,}  {hw}")
    # Cuánto del texto total está en las entradas más largas
    total = sum(largos)
    acum = 0
    for k in (10, 20, 44, 100):
        acum = sum(w for w, _ in sorted(zip(largos, range(n)), reverse=True)[:k])
        print(f"Las {k} entradas más largas tienen el {100 * acum / total:.0f} % de las palabras")

    # Remisiones
    filas = []
    puras = 0
    for e in entradas:
        texto = " ".join(e["texto"])
        rems = remisiones_de(e)
        if not rems:
            continue
        palabras = len(texto.split())
        es_pura = palabras <= 12 and "See" in texto
        if es_pura:
            puras += 1
        for destino, pagina in rems:
            ka, kd = clave_alfabetica(e["headword"]), clave_alfabetica(destino)
            if not kd:
                continue
            if kd < ka:
                sentido = "atras"
            elif kd > ka:
                sentido = "adelante"
            else:
                sentido = "misma"
            filas.append({
                "tomo": e["tomo"], "entrada": e["headword"], "destino": destino,
                "pagina": pagina if pagina is not None else "", "sentido": sentido,
                "remision_pura": int(es_pura), "palabras_entrada": palabras,
            })
    print(f"\nRemisiones 'See X' encontradas: {len(filas):,} en {sum(1 for e in entradas if remisiones_de(e)):,} entradas")
    print(f"Entradas que son solo una remisión (hasta 12 palabras con 'See'): {puras:,} de {len(entradas):,} ({100 * puras / len(entradas):.0f} %)")

    con = [f for f in filas if f["pagina"] != ""]
    sin = [f for f in filas if f["pagina"] == ""]
    def cuenta(fs):
        c = collections.Counter(f["sentido"] for f in fs)
        return f"atrás {c['atras']:,}, adelante {c['adelante']:,}, misma letra {c['misma']:,}"
    print(f"Con número de página ({len(con):,}): {cuenta(con)}")
    print(f"Sin número de página ({len(sin):,}): {cuenta(sin)}")
    if con:
        atras = sum(1 for f in con if f["sentido"] == "atras")
        print(f"De las remisiones con página, apuntan hacia atrás en el alfabeto el {100 * atras / len(con):.1f} %")
    # Destinos más remitidos, con y sin página
    dest = collections.Counter(clave_alfabetica(f["destino"]) for f in filas)
    print("\nLos veinte destinos más remitidos (todas las remisiones):")
    for d, k in dest.most_common(20):
        cp = sum(1 for f in filas if clave_alfabetica(f["destino"]) == d and f["pagina"] != "")
        at = sum(1 for f in filas if clave_alfabetica(f["destino"]) == d and f["sentido"] == "atras")
        print(f"   {k:>5}  {d:<16} con página {cp:>5}  hacia atrás {at:>5}")

    # Las excepciones: remisiones hacia adelante que traen página (no debería haber, según el prefacio)
    exc = [f for f in con if f["sentido"] == "adelante"]
    print(f"\nRemisiones hacia adelante con página (las que el prefacio dice que no podían existir): {len(exc):,}")
    exc_dest = collections.Counter(clave_alfabetica(f["destino"]) for f in exc)
    for d, k in exc_dest.most_common(12):
        print(f"   {k:>5}  {d}")

    # Por destino-ciencia: proporción con página antes y después de la ciencia
    print("\nPara los diez tratados más remitidos: remisiones desde antes y desde después del tratado en el alfabeto, con y sin página")
    for d, k in dest.most_common(10):
        fs = [f for f in filas if clave_alfabetica(f["destino"]) == d]
        ad = [f for f in fs if f["sentido"] == "adelante"]  # la entrada va antes que la ciencia
        at = [f for f in fs if f["sentido"] == "atras"]     # la entrada va después
        ad_p = sum(1 for f in ad if f["pagina"] != "")
        at_p = sum(1 for f in at if f["pagina"] != "")
        print(f"   {d:<16} desde antes: {ad_p:>4} con página de {len(ad):>4} | desde después: {at_p:>4} con página de {len(at):>4}")

    if args.csv:
        with open(args.csv, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(filas[0].keys()))
            w.writeheader()
            w.writerows(filas)
        print(f"\nCSV: {args.csv} ({len(filas):,} filas)")

    # Entregas: la primera marca "Vol. I. No. N." de cada N, y la entrada en que cae
    marcas = {}
    for idx, (tomo, l) in enumerate(lineas):
        for m in RE_NUM.finditer(l):
            try:
                num = int(m.group(2))
            except ValueError:
                continue
            if 1 <= num <= 100 and num not in marcas:
                marcas[num] = idx
    print(f"\nMarcas de entrega encontradas: {len(marcas)} números distintos (de 100); primer número {min(marcas)}, último {max(marcas)}")
    # Entrada vigente en cada marca
    indices = [e["linea"] for e in entradas]
    import bisect
    filas_e = []
    for num in sorted(marcas):
        idx = marcas[num]
        pos = bisect.bisect_right(indices, idx) - 1
        hw = entradas[pos]["headword"] if pos >= 0 else ""
        filas_e.append({"entrega": num, "tomo": lineas[idx][0], "linea": idx, "entrada": hw})
    for f in filas_e:
        if f["entrega"] in (1, 2, 3, 10, 20, 30, 40, 50, 59, 60, 70, 80, 90, 99, 100):
            print(f"   entrega {f['entrega']:>3}  tomo {f['tomo']}  entrada {f['entrada']}")
    if args.entregas:
        with open(args.entregas, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["entrega", "tomo", "linea", "entrada"])
            w.writeheader()
            w.writerows(filas_e)
        print(f"CSV de entregas: {args.entregas}")


if __name__ == "__main__":
    main()
