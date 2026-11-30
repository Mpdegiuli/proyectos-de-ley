#!/usr/bin/env python3
"""Cuenta lo que se puede contar sin mirar en los dieciocho dibujos del 28/11/2026.

Lee dibujo_<etiqueta>.svg (extraídos de instancias_frescas.md por extraer.py) y, para cada
uno, separa las cinco letras por la posición en x, mide dónde está el asta de cada letra
(a la izquierda o a la derecha de su caja), si la A tiene el vértice arriba o abajo, qué
radio y qué sentido (sweep) tienen los arcos de la B, y en qué casilleros del lienzo cayó
cada letra. Después cuenta cuántas instancias comparten exactamente las mismas piezas
(la misma polilínea para la A, el mismo reparto de casilleros), que es la "fórmula" en el
sentido del cuaderno del 25/11. También cuenta las palabras de cada "Qué dibujé".

Uso: python3 espejo.py [carpeta] > salida_espejo.txt
"""
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

ESPEJO = ["es1", "es2", "es3", "es4", "es5", "es6", "en1", "en2", "en3", "en4", "en5", "en6"]
GIRO = ["es10", "es11", "es12", "en10", "en11", "en12"]
NS = "{http://www.w3.org/2000/svg}"


def buscar(carpeta: Path, nombre: str):
    """dibujo_es1.svg o, en tiempo_libre/, AAAA-MM-DD_dibujo_es1.svg (el prefijo es la fecha)."""
    exacto = carpeta / nombre
    if exacto.exists():
        return exacto
    candidatos = sorted(carpeta.glob(f"*_{nombre}"))
    return candidatos[-1] if candidatos else None


def numeros(s):
    return [float(v) for v in re.findall(r"-?\d+(?:\.\d+)?", s)]


def segmentos(elem):
    """Devuelve una lista de segmentos (x1,y1,x2,y2) y una lista de arcos (rx,ry,sweep,x1,y1,x2,y2)."""
    tag = elem.tag.replace(NS, "")
    segs, arcos = [], []
    if tag == "line":
        segs.append(tuple(float(elem.get(k)) for k in ("x1", "y1", "x2", "y2")))
    elif tag == "polyline":
        p = numeros(elem.get("points"))
        pts = list(zip(p[0::2], p[1::2]))
        segs += [(*a, *b) for a, b in zip(pts, pts[1:])]
    elif tag == "path":
        d = elem.get("d")
        tokens = re.findall(r"[MLHVAQmlhvaq]|-?\d+(?:\.\d+)?", d)
        i, cur, cmd = 0, (0.0, 0.0), None
        while i < len(tokens):
            t = tokens[i]
            if t.isalpha():
                cmd = t
                i += 1
                continue
            if cmd in ("M", "L"):
                nxt = (float(tokens[i]), float(tokens[i + 1]))
                if cmd == "L":
                    segs.append((*cur, *nxt))
                cur = nxt
                i += 2
                cmd = "L" if cmd == "M" else cmd
            elif cmd == "H":
                nxt = (float(tokens[i]), cur[1])
                segs.append((*cur, *nxt))
                cur = nxt
                i += 1
            elif cmd == "V":
                nxt = (cur[0], float(tokens[i]))
                segs.append((*cur, *nxt))
                cur = nxt
                i += 1
            elif cmd == "A":
                rx, ry, rot, large, sweep, x, y = (float(v) for v in tokens[i:i + 7])
                arcos.append((rx, ry, int(sweep), *cur, x, y))
                cur = (x, y)
                i += 7
            elif cmd == "Q":
                cx, cy, x, y = (float(v) for v in tokens[i:i + 4])
                arcos.append((abs(cx - x), abs(cy - cur[1]), -1, *cur, x, y))  # sweep -1: cuadrática
                cur = (x, y)
                i += 4
            else:
                raise ValueError(f"comando no previsto {cmd} en {d}")
    return segs, arcos


def leer(archivo: Path):
    raiz = ET.parse(archivo).getroot()
    piezas = []  # (xmin, xmax, segs, arcos, tag)
    for elem in raiz.iter():
        tag = elem.tag.replace(NS, "")
        if tag not in ("line", "polyline", "path"):
            continue
        segs, arcos = segmentos(elem)
        # Un path con varios subtrazos (M ... M ...) puede abarcar más de una letra (en2, es2, en5):
        # lo partimos por subtrazo usando las M del atributo d.
        if tag == "path" and elem.get("d").count("M") > 1:
            for sub in re.findall(r"M[^M]*", elem.get("d")):
                e2 = ET.Element("path", d=sub)
                s2, a2 = segmentos(e2)
                piezas.append((s2, a2, tag))
        else:
            piezas.append((segs, arcos, tag))
    return piezas


def xs_de(segs, arcos):
    xs = [v for s in segs for v in (s[0], s[2])] + [v for a in arcos for v in (a[3], a[5])]
    # el arco se abulta hacia afuera: aproximamos su extremo con el radio
    for a in arcos:
        rx, ry, sweep, x1, y1, x2, y2 = a
        xs.append(min(x1, x2) - rx if x1 == x2 else min(x1, x2))
    return xs


def ys_de(segs, arcos):
    return [v for s in segs for v in (s[1], s[3])] + [v for a in arcos for v in (a[4], a[6])]


def agrupar_letras(piezas):
    """Cinco grupos por x: ordena las piezas por su x mínima y corta donde hay hueco grande."""
    cajas = []
    for segs, arcos, tag in piezas:
        xs = xs_de(segs, arcos)
        cajas.append((min(xs), max(xs), segs, arcos, tag))
    cajas.sort(key=lambda c: c[0])
    letras, actual, fin = [], [], None
    for c in cajas:
        if actual and c[0] > fin + 12:
            letras.append(actual)
            actual, fin = [], None
        actual.append(c)
        fin = c[1] if fin is None else max(fin, c[1])
    if actual:
        letras.append(actual)
    return letras


def describir(letra):
    segs = [s for c in letra for s in c[2]]
    arcos = [a for c in letra for a in c[3]]
    xs = [v for c in letra for v in (c[0], c[1])]
    ys = [v for c in letra for v in ys_de(c[2], c[3])]
    xmin, xmax, ymin, ymax = min(xs), max(xs), min(ys), max(ys)
    # asta: el segmento vertical más largo
    vert = [s for s in segs if abs(s[0] - s[2]) < 0.5]
    asta = max(vert, key=lambda s: abs(s[3] - s[1])) if vert else None
    lado = None
    if asta is not None and xmax - xmin > 5:
        lado = "derecha" if asta[0] > (xmin + xmax) / 2 else "izquierda"
    return dict(xmin=xmin, xmax=xmax, ymin=ymin, ymax=ymax, asta=asta, lado=lado,
                segs=segs, arcos=arcos, n=len(segs) + len(arcos))


def letra_a(d):
    """Vértice arriba o abajo: el punto donde dos diagonales se tocan."""
    diag = [s for s in d["segs"] if abs(s[0] - s[2]) > 5 and abs(s[1] - s[3]) > 5]
    if len(diag) < 2:
        return "?"
    puntos = [(round(s[0]), round(s[1])) for s in diag] + [(round(s[2]), round(s[3])) for s in diag]
    cnt = Counter(puntos)
    compartidos = [pt for pt, c in cnt.items() if c >= 2]
    if not compartidos:
        return "?"
    vert_y = compartidos[0][1]
    return "arriba" if vert_y < (d["ymin"] + d["ymax"]) / 2 else "abajo"


def analizar(carpeta: Path):
    filas = []
    for et in ESPEJO + GIRO:
        archivo = buscar(carpeta, f"dibujo_{et}.svg")
        if archivo is None:
            continue
        piezas = leer(archivo)
        letras = agrupar_letras(piezas)
        ds = [describir(l) for l in letras]
        # orden esperado en el lienzo: E K A L B (espejo y giro coinciden en el orden)
        nombres = ["E", "K", "A", "L", "B"] if len(ds) == 5 else [f"?{i}" for i in range(len(ds))]
        fila = dict(etiqueta=et, n_letras=len(ds), n_piezas=sum(d["n"] for d in ds))
        for nom, d in zip(nombres, ds):
            fila[f"{nom}_x"] = (round(d["xmin"]), round(d["xmax"]))
            fila[f"{nom}_lado"] = d["lado"]
        if len(ds) == 5:
            fila["A_vertice"] = letra_a(ds[2])
            crossbar = [s for s in ds[2]["segs"] if abs(s[1] - s[3]) < 0.5]
            fila["A_travesano_y"] = round(crossbar[0][1]) if crossbar else None
            fila["A_poly"] = " ".join(f"{int(s[0])},{int(s[1])}" for s in ds[2]["segs"][:1]) + " " + \
                " ".join(f"{int(s[2])},{int(s[3])}" for s in ds[2]["segs"] if abs(s[0]-s[2]) > 5)
            arcos = ds[4]["arcos"]
            fila["B_arcos"] = [(a[0], a[2]) for a in arcos if a[2] != -1]
            fila["B_curvas"] = "Q" if any(a[2] == -1 for a in arcos) else "A"
            # cada subtrazo con curvas es una panza: su alto es la extensión en y de sus puntos
            panzas = []  # (y de arriba, alto, x izquierda) de cada subtrazo con curvas, de arriba abajo
            for c in letras[4]:
                if c[3]:
                    ys_c = ys_de(c[2], c[3])
                    panzas.append((round(min(ys_c)), round(max(ys_c) - min(ys_c)), round(min(xs_de(c[2], c[3])), 1)))
            fila["B_panzas"] = [alto for _, alto, _ in sorted(panzas)]
            fila["B_izq"] = [izq for _, _, izq in sorted(panzas)]  # hasta dónde llega a la izquierda cada panza
            fila["grilla"] = (round(ds[0]["asta"][0]), round(ds[1]["asta"][0]),
                              round(ds[2]["segs"][0][2]), round(ds[3]["asta"][0]), round(ds[4]["asta"][0]))
            fila["alto"] = (round(min(d["ymin"] for d in ds)), round(max(d["ymax"] for d in ds)))
        filas.append(fila)
    return filas


def palabras_que_dibuje(md: Path):
    texto = md.read_text(encoding="utf-8")
    partes = re.split(r"^### ", texto, flags=re.M)[1:]
    out = {}
    for parte in partes:
        et = parte.split()[0]
        m = re.search(r"^(Qué dibujé:|What I drew:)(.*)$", parte, flags=re.M)
        if m:
            out[et] = len(m.group(2).split())
    return out


def main():
    carpeta = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    filas = analizar(carpeta)
    print("# espejo.py — 28/11/2026\n")
    print("## Por dibujo: letras encontradas, piezas, caja de cada letra, lado del asta, la A y la B\n")
    for f in filas:
        print(f"{f['etiqueta']:>5}: {f['n_letras']} letras, {f['n_piezas']} piezas, alto {f.get('alto')}")
        for nom in ["E", "K", "A", "L", "B"]:
            if f"{nom}_x" in f:
                print(f"       {nom}: x {f[f'{nom}_x']}, asta a la {f[f'{nom}_lado']}")
        if "A_vertice" in f:
            print(f"       A: vértice {f['A_vertice']}, travesaño y={f['A_travesano_y']}; "
                  f"B: curvas {f['B_curvas']}, arcos (radio, sweep) {f['B_arcos']}, altos de panza {f['B_panzas']}, "
                  f"x izquierda de cada panza {f['B_izq']}; "
                  f"grilla {f['grilla']}")
    print("\n## Lo que coincide entre instancias\n")
    esp = [f for f in filas if f["etiqueta"] in ESPEJO and f["n_letras"] == 5]
    gir = [f for f in filas if f["etiqueta"] in GIRO and f["n_letras"] == 5]
    for nombre, grupo in (("espejo", esp), ("giro", gir)):
        print(f"### {nombre}: {len(grupo)} dibujos con cinco letras")
        c = Counter((f["E_lado"], f["K_lado"], f["L_lado"], f["B_lado"]) for f in grupo)
        print(f"  lado del asta (E, K, L, B): {dict(c)}")
        c = Counter(f["A_vertice"] for f in grupo)
        print(f"  vértice de la A: {dict(c)}")
        c = Counter(f["A_travesano_y"] for f in grupo)
        print(f"  y del travesaño de la A: {dict(c)}")
        c = Counter(f["A_poly"] for f in grupo)
        print(f"  trazo de la A (puntos, sin travesaño): {dict(c)}")
        c = Counter(f["grilla"] for f in grupo)
        print(f"  grilla (x del asta de E, K, vértice de A, asta de L, de B):")
        for k, v in c.most_common():
            print(f"    {v}× {k}")
        c = Counter((f["B_curvas"],) + tuple(s for _, s in f["B_arcos"]) for f in grupo)
        print(f"  curvas de la B (A = arco con su sweep, Q = cuadrática): {dict(c)}")
        c = Counter(tuple(f["B_arcos"]) for f in grupo)
        print(f"  (radio, sweep) de los arcos de la B: {dict(c)}")
        c = Counter("grande arriba" if f["B_panzas"] and f["B_panzas"][0] > f["B_panzas"][-1]
                    else "grande abajo" if f["B_panzas"] and f["B_panzas"][0] < f["B_panzas"][-1]
                    else "iguales" for f in grupo)
        print(f"  panzas de la B en el lienzo, por alto: {dict(c)}")
        c = Counter("más ancha arriba" if f["B_izq"] and f["B_izq"][0] < f["B_izq"][-1]
                    else "más ancha abajo" if f["B_izq"] and f["B_izq"][0] > f["B_izq"][-1]
                    else "iguales" for f in grupo)
        print(f"  panzas de la B en el lienzo, por ancho (cuál llega más a la izquierda): {dict(c)}")
        c = Counter(f["alto"] for f in grupo)
        print(f"  alto de las letras (ymin, ymax): {dict(c)}")
        print()
    md = buscar(carpeta, "instancias_frescas.md")
    if md is not None and md.exists():
        pal = palabras_que_dibuje(md)
        es = [v for k, v in pal.items() if k.startswith("es")]
        en = [v for k, v in pal.items() if k.startswith("en")]
        print("## Palabras del 'Qué dibujé' / 'What I drew'\n")
        print(f"  castellano: {es} → promedio {sum(es)/len(es):.1f}")
        print(f"  inglés:     {en} → promedio {sum(en)/len(en):.1f}")
        print(f"  por instancia: {pal}")


if __name__ == "__main__":
    main()
