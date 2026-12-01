#!/usr/bin/env python3
"""Lee un dibujo de anillos o nudos y dice que enlace es, sin ojos: por el polinomio de Jones.

Entrada: la geometria que 2026-12-01_render.py le saco al navegador (<nombre>.geom.json: puntos a lo largo
de cada trazo, en coordenadas del lienzo) y el PNG renderizado a escala 2. Pasos:
  1. Se quedan los trazos cerrados (deduplicados: el borde, el relleno y el brillo de un mismo anillo son la
     misma curva) como componentes; si hay trozos abiertos que se encadenan punta con punta en una curva
     cerrada (el trebol de es_trebol_1, dibujado en tres tercios rotados), se encadenan. Los parches sueltos
     (arcos cortos que repintan un cruce) se ignoran: no son componentes, son la forma de decir quien pasa arriba.
  2. Cruces: intersecciones segmento a segmento entre las polilineas (y de cada una consigo misma).
  3. Quien pasa arriba en cada cruce, leido del PNG: si los dos anillos tienen distinto color, el color del
     pixel del cruce (mediana de un cuadradito) se compara con el color de referencia de cada anillo (mediana
     a lo largo del anillo, lejos de los cruces). Si son la misma hebra (un nudo), se mira el hueco: a lo largo
     de cada hebra, justo mas alla del ancho de la otra, el que pasa abajo muestra fondo o borde en vez de cuerda.
  4. Con eso se arma el codigo PD y se calcula el corchete de Kauffman por suma de estados (2^n estados), la
     torsion (writhe) y el polinomio de Jones, para el enlace entero y para cada subconjunto de componentes.
     Un sub-enlace cuyo Jones es el del des-enlace trivial se reporta como "trivial (Jones)": el Jones no detecta
     todo, asi que "trivial" es "trivial hasta donde el Jones ve"; "no trivial" si es seguro.

Uso: python3 2026-12-01_enlaces.py [carpeta con <nombre>.geom.json y <nombre>.png] [nombres...]
Necesita Pillow. Las pruebas con figuras de estructura conocida (--prueba) arman diagramas sinteticos."""
import itertools
import json
import math
import os
import sys
from collections import defaultdict

from PIL import Image

ESCALA = 2
NOMBRES = ["en_four_1", "es_pares_1", "es_pares_2", "es_pares_3", "es_trebol_1", "es_trebol_2", "es_trebol_3"]
PREFIJOS = ("", "2026-12-01_instancia_", "2026-12-01_")


# ----------------------------------------------------------------------------- polinomios de Laurent en A
def pmul(p, q):
    r = defaultdict(int)
    for a, x in p.items():
        for b, y in q.items():
            r[a + b] += x * y
    return {k: v for k, v in r.items() if v}


def padd(p, q):
    r = defaultdict(int)
    for a, x in p.items():
        r[a] += x
    for a, x in q.items():
        r[a] += x
    return {k: v for k, v in r.items() if v}


def ppow(p, n):
    r = {0: 1}
    for _ in range(n):
        r = pmul(r, p)
    return r


def pstr(p):
    if not p:
        return "0"
    out = []
    for e in sorted(p, reverse=True):
        c = p[e]
        s = ("+" if c > 0 else "-") + (str(abs(c)) if abs(c) != 1 or e == 0 else "")
        out.append(s + ("" if e == 0 else "A" if e == 1 else f"A^{e}"))
    return " ".join(out).lstrip("+").strip()


DELTA = {2: -1, -2: -1}  # -A^2 - A^-2


# ----------------------------------------------------------------------------- geometria
def dedupe(trazos, tol=12.0):
    """Una curva por geometria: el borde, el relleno, el brillo (a veces corrido uno o dos puntos) y la sombra
    (corrida hasta diez) de un mismo anillo son el mismo trazo. Se agrupan las curvas que coinciden punto a
    punto dentro de `tol`, y de cada grupo queda la que esta en el medio (la medoide), que es la que no esta
    corrida: ni el brillo ni la sombra."""
    grupos = []
    for t in trazos:
        pts = t["pts"]
        for g in grupos:
            if any(len(u["pts"]) == len(pts) and all(math.hypot(a[0] - b[0], a[1] - b[1]) < tol for a, b in zip(pts[::5], u["pts"][::5])) for u in g):
                g.append(t)
                break
        else:
            grupos.append([t])
    curvas = []
    for g in grupos:
        def suma_dist(t):
            return sum(math.hypot(a[0] - b[0], a[1] - b[1]) for u in g for a, b in zip(t["pts"][::9], u["pts"][::9]))
        rep = min(g, key=suma_dist)
        curvas.append({"pts": rep["pts"], "closed": rep["closed"], "anchos": [u["width"] for u in g],
                       "colores": [u["color"] for u in g], "label": rep["label"], "copias": len(g)})
    return curvas


def encadenar(abiertas):
    """Trozos abiertos que se tocan punta con punta -> curvas cerradas."""
    cerradas = []
    usados = set()
    for i, a in enumerate(abiertas):
        if i in usados:
            continue
        cadena = list(a["pts"])
        anchos, colores = list(a["anchos"]), list(a["colores"])
        usados.add(i)
        while True:
            fin = cadena[-1]
            prox = None
            for j, b in enumerate(abiertas):
                if j in usados:
                    continue
                if math.hypot(b["pts"][0][0] - fin[0], b["pts"][0][1] - fin[1]) < 2:
                    prox, rev = j, False
                    break
                if math.hypot(b["pts"][-1][0] - fin[0], b["pts"][-1][1] - fin[1]) < 2:
                    prox, rev = j, True
                    break
            if prox is None:
                break
            usados.add(prox)
            p = abiertas[prox]["pts"]
            cadena += (p[::-1] if rev else p)[1:]
            anchos += abiertas[prox]["anchos"]
            colores += abiertas[prox]["colores"]
        if math.hypot(cadena[0][0] - cadena[-1][0], cadena[0][1] - cadena[-1][1]) < 2 and len(cadena) > 30:
            cerradas.append({"pts": cadena, "closed": True, "anchos": anchos, "colores": colores, "label": a["label"] + "+encadenado"})
    return cerradas


def seg_inter(p1, p2, p3, p4):
    """Interseccion propia de los segmentos p1p2 y p3p4: (x, y, s, t) o None."""
    dx1, dy1 = p2[0] - p1[0], p2[1] - p1[1]
    dx2, dy2 = p4[0] - p3[0], p4[1] - p3[1]
    den = dx1 * dy2 - dy1 * dx2
    if abs(den) < 1e-9:
        return None
    s = ((p3[0] - p1[0]) * dy2 - (p3[1] - p1[1]) * dx2) / den
    t = ((p3[0] - p1[0]) * dy1 - (p3[1] - p1[1]) * dx1) / den
    if 0 <= s < 1 and 0 <= t < 1:
        return (p1[0] + s * dx1, p1[1] + s * dy1, s, t)
    return None


def cruces(comps):
    """Todos los cruces entre componentes (y de cada una consigo misma). Cada cruce: dict con punto, los dos
    (componente, posicion a lo largo) y las tangentes."""
    out = []
    for a in range(len(comps)):
        for b in range(a, len(comps)):
            P, Q = comps[a]["pts"], comps[b]["pts"]
            nP, nQ = len(P) - 1, len(Q) - 1  # cerradas: el ultimo punto repite al primero
            for i in range(nP):
                for j in range(nQ):
                    if a == b:
                        if j <= i + 2 and i <= j + 2:
                            continue
                        if (i == 0 and j >= nP - 3) or (j == 0 and i >= nP - 3):
                            continue
                        if j < i:
                            continue
                    r = seg_inter(P[i], P[i + 1], Q[j], Q[j + 1])
                    if r:
                        x, y, s, t = r
                        ta = (P[i + 1][0] - P[i][0], P[i + 1][1] - P[i][1])
                        tb = (Q[j + 1][0] - Q[j][0], Q[j + 1][1] - Q[j][1])
                        out.append({"xy": (x, y), "hebras": [(a, i + s, ta), (b, j + t, tb)]})
    return out


# ----------------------------------------------------------------------------- lectura del PNG
def mediana(pix):
    return tuple(sorted(p[i] for p in pix)[len(pix) // 2] for i in range(3))


def muestra(img, x, y, radio=2):
    pix = []
    for dx in range(-radio, radio + 1):
        for dy in range(-radio, radio + 1):
            px, py = int(round(x * ESCALA)) + dx, int(round(y * ESCALA)) + dy
            if 0 <= px < img.width and 0 <= py < img.height:
                pix.append(img.getpixel((px, py))[:3])
    return mediana(pix) if pix else (0, 0, 0)


def dist(a, b):
    return math.sqrt(sum((a[i] - b[i]) ** 2 for i in range(3)))


def referencia(img, comp, puntos_cruce, lejos):
    pix = []
    P = comp["pts"]
    for k in range(0, len(P), max(1, len(P) // 150)):
        x, y = P[k]
        if all(math.hypot(x - cx, y - cy) > lejos for cx, cy in puntos_cruce):
            pix.append(muestra(img, x, y, 1))
    return mediana(pix) if pix else (0, 0, 0)


def norm(v):
    n = math.hypot(*v)
    return (v[0] / n, v[1] / n)


def quien_arriba(img, comps, cr, refs):
    """Devuelve (indice de la hebra que pasa arriba en cr['hebras'], margen, detalle)."""
    (a, pa, ta), (b, pb, tb) = cr["hebras"]
    x, y = cr["xy"]
    if a != b:
        col = muestra(img, x, y, 2)
        da, db = dist(col, refs[a]), dist(col, refs[b])
        return (0 if da < db else 1), abs(da - db), f"color {col} ref{a}={refs[a]} ref{b}={refs[b]}"
    # misma hebra: el hueco. A lo largo de cada hebra, justo mas alla del ancho visible de la otra, el que pasa
    # abajo muestra fondo o borde y el que pasa arriba muestra cuerda.
    ancho = max(comps[a]["anchos"])
    ua, ub = norm(ta), norm(tb)
    seno = abs(ua[0] * ub[1] - ua[1] * ub[0])
    seno = max(seno, 0.3)
    ref = refs[a]
    punt = []
    for u in (ua, ub):
        sim = []
        for extra in (2.5, 4.0, 5.5):
            d = (ancho / 2 + extra) / seno
            for sgn in (1, -1):
                col = muestra(img, x + sgn * u[0] * d, y + sgn * u[1] * d, 1)
                sim.append(dist(col, ref))
        punt.append(sum(sim) / len(sim))
    # menor distancia a la cuerda = esa hebra sigue entera = pasa arriba
    arriba = 0 if punt[0] < punt[1] else 1
    return arriba, abs(punt[0] - punt[1]), f"dist a cuerda hebra0={punt[0]:.0f} hebra1={punt[1]:.0f}"


# ----------------------------------------------------------------------------- PD y corchete
def pd_code(comps, cruces_leidos):
    """cruces_leidos: lista de (cr, arriba). Devuelve lista de cruces PD [i,j,k,l] (i entra por abajo, luego
    antihorario), la torsion y el mapa arco->componente."""
    # posiciones de cruce por componente, ordenadas
    pos = defaultdict(list)
    for n, (cr, arriba) in enumerate(cruces_leidos):
        for h, (c, p, t) in enumerate(cr["hebras"]):
            pos[c].append((p, n, h))
    arcos = {}  # (n, h, 'in'/'out') -> arco
    arco_comp = {}
    k = 0
    for c in range(len(comps)):
        lista = sorted(pos[c])
        if not lista:
            continue
        m = len(lista)
        for idx, (p, n, h) in enumerate(lista):
            # el arco que sale de este cruce es el que entra al siguiente
            arco = k + idx
            arcos[(n, h, "out")] = arco
            nxt = lista[(idx + 1) % m]
            arcos[(nxt[1], nxt[2], "in")] = arco
            arco_comp[arco] = c
        k += m
    pd = []
    writhe = 0
    for n, (cr, arriba) in enumerate(cruces_leidos):
        u, o = 1 - arriba, arriba  # indices de hebra: abajo, arriba
        tu, to = cr["hebras"][u][2], cr["hebras"][o][2]
        # signo en coordenadas de pantalla (y hacia abajo): cross(o, u) cambia de signo
        cross = to[0] * tu[1] - to[1] * tu[0]
        signo = -1 if cross > 0 else 1
        writhe += signo
        i = arcos[(n, u, "in")]
        kk = arcos[(n, u, "out")]
        o_in, o_out = arcos[(n, o, "in")], arcos[(n, o, "out")]
        # antihorario desde i: la hebra de arriba, a la izquierda de la direccion de abajo, es j.
        # En pantalla (y abajo) "izquierda de u" es el lado donde cross(u, v) > 0 con v apuntando hacia alli.
        # La direccion de la hebra de arriba va de o_in a o_out; el lado de o_out respecto de u:
        lado = tu[0] * to[1] - tu[1] * to[0]  # >0: o_out esta a la derecha de u en pantalla (y abajo)
        # antihorario en pantalla con y hacia abajo es horario en el papel; lo que importa es ser consistente:
        # usamos el orden "i, luego el arco de arriba que queda a la izquierda vista en el papel (y hacia arriba)".
        # (la regla de abajo la fije probando: con la otra, el trebol daba exponentes de la paridad equivocada)
        j, l = (o_in, o_out) if lado < 0 else (o_out, o_in)
        pd.append([i, j, kk, l])
    return pd, writhe, arco_comp


def corchete(pd):
    """Corchete de Kauffman por suma de estados. Suavizado A une (i,j) y (k,l); B une (i,l) y (j,k)."""
    n = len(pd)
    if n > 22:
        raise ValueError(f"{n} cruces: demasiados para la suma de estados (2^{n})")
    arcos = sorted({a for x in pd for a in x})
    idx = {a: t for t, a in enumerate(arcos)}
    total = {}
    for estado in range(1 << n):
        padre = list(range(len(arcos)))

        def find(x):
            while padre[x] != x:
                padre[x] = padre[padre[x]]
                x = padre[x]
            return x

        def union(x, y):
            rx, ry = find(idx[x]), find(idx[y])
            if rx != ry:
                padre[rx] = ry

        na = 0
        for c, (i, j, k, l) in enumerate(pd):
            if estado >> c & 1:
                union(i, j)
                union(k, l)
                na += 1
            else:
                union(i, l)
                union(j, k)
        bucles = len({find(t) for t in range(len(arcos))})
        termino = pmul({na - (n - na): 1}, ppow(DELTA, bucles - 1))
        total = padd(total, termino)
    return total


def jones(pd, writhe, n_comp_sueltas=0):
    """Jones no normalizado como polinomio en A: (-A^3)^(-w) <D>, multiplicado por delta por cada componente
    sin cruces (sueltas)."""
    # el corchete de un diagrama con cruces ya trae por lo menos un bucle; cada componente suelta agrega un delta;
    # sin cruces, m componentes sueltas valen delta^(m-1)
    br = pmul(corchete(pd), ppow(DELTA, n_comp_sueltas)) if pd else ppow(DELTA, max(n_comp_sueltas - 1, 0))
    f = ppow({-3: -1}, writhe) if writhe >= 0 else ppow({3: -1}, -writhe)
    return pmul(f, br)


def analizar_subconjunto(comps, cruces_leidos, sub):
    sel = [(cr, ar) for cr, ar in cruces_leidos if all(h[0] in sub for h in cr["hebras"])]
    pd, w, arco_comp = pd_code(comps, sel)
    con_cruce = {h[0] for cr, _ in sel for h in cr["hebras"]}
    sueltas = len([c for c in sub if c not in con_cruce])
    J = jones(pd, w, sueltas)
    trivial = (J == ppow(DELTA, len(sub) - 1))
    return J, w, len(pd), trivial


def analizar(carpeta, nombre, verbose=True):
    ruta = None
    for pre in PREFIJOS:
        r = os.path.join(carpeta, pre + nombre + ".geom.json")
        if os.path.exists(r):
            ruta = r
            break
    if ruta is None:
        print(f"\n== {nombre} == sin geometria en {carpeta} (corré antes 2026-12-01_render.py)")
        return None
    img = Image.open(ruta[:-10] + ".png").convert("RGB")
    trazos = json.load(open(ruta))
    curvas = dedupe(trazos)
    comps = [c for c in curvas if c["closed"]]
    comps += encadenar([c for c in curvas if not c["closed"]])
    print(f"\n== {nombre} == {len(comps)} componente(s)")
    for k, c in enumerate(comps):
        print(f"   comp {k}: {c['label']}  puntos={len(c['pts'])} copias={c.get('copias', 1)} anchos={sorted(set(c['anchos']))} colores={sorted(set(c['colores']))[:3]}")
    crs = cruces(comps)
    puntos = [c["xy"] for c in crs]
    lejos = 30
    refs = [referencia(img, c, puntos, lejos) for c in comps]
    for k, r in enumerate(refs):
        print(f"   referencia comp {k}: {r}")
    leidos = []
    for cr in crs:
        arriba, margen, det = quien_arriba(img, comps, cr, refs)
        leidos.append((cr, arriba))
        (a, pa, _), (b, pb, _) = cr["hebras"]
        if verbose:
            print(f"   cruce ({cr['xy'][0]:6.1f},{cr['xy'][1]:6.1f}) comp{a}@{pa:6.1f} x comp{b}@{pb:6.1f}: arriba comp{cr['hebras'][arriba][0]} (hebra {arriba}, margen {margen:5.1f}) [{det}]")
    print(f"   cruces: {len(crs)}")
    n = len(comps)
    resultados = {}
    for r in range(1, n + 1):
        for sub in itertools.combinations(range(n), r):
            try:
                J, w, nc, triv = analizar_subconjunto(comps, leidos, sub)
            except ValueError as e:
                print(f"   sub {sub}: {e}")
                continue
            resultados[sub] = (J, w, nc, triv)
            print(f"   sub {sub}: cruces={nc:2d} torsion={w:+d}  Jones(A)= {pstr(J)}   -> {'trivial (Jones)' if triv else 'NO trivial'}")
    # veredicto en palabras
    pares = [s for s in resultados if len(s) == 2]
    ternas = [s for s in resultados if len(s) == 3]
    todo = tuple(range(n))
    if n == 1:
        J = resultados[todo][0]
        print("   veredicto:", "nudo trivial (hasta donde ve el Jones)" if resultados[todo][3] else f"nudo NO trivial, torsion {resultados[todo][1]:+d}")
    else:
        pe = [s for s in pares if not resultados[s][3]]
        te = [s for s in ternas if not resultados[s][3]]
        if todo not in resultados:
            print(f"   veredicto: pares enlazados {pe if pe else 'ninguno'}; ternas enlazadas {te if te else 'ninguna'}; todo junto: sin calcular")
            return resultados
        print(f"   veredicto: pares enlazados {pe if pe else 'ninguno'}; ternas enlazadas {te if te else 'ninguna'}; "
              f"todo junto {'NO trivial' if not resultados[todo][3] else 'trivial (Jones)'}")
    return resultados


# ----------------------------------------------------------------------------- pruebas con estructura conocida
def circulo(cx, cy, r, n=240):
    return [[cx + r * math.cos(2 * math.pi * k / n), cy + r * math.sin(2 * math.pi * k / n)] for k in range(n + 1)]


def prueba():
    """Diagramas sinteticos con quien-arriba fijado a mano (sin PNG), para ver que el corchete da lo conocido."""
    def correr(nombre, comps, regla):
        crs = cruces(comps)
        leidos = []
        for cr in crs:
            leidos.append((cr, regla(cr)))
        n = len(comps)
        print(f"\n-- prueba {nombre}: {n} comp, {len(crs)} cruces")
        for r in range(1, n + 1):
            for sub in itertools.combinations(range(n), r):
                J, w, nc, triv = analizar_subconjunto(comps, leidos, sub)
                print(f"   sub {sub}: cruces={nc} torsion={w:+d} Jones(A)= {pstr(J)} -> {'trivial' if triv else 'NO trivial'}")

    tri = [{"pts": circulo(200, 150, 100)}, {"pts": circulo(250, 240, 100)}, {"pts": circulo(150, 240, 100)}]
    # trivial: el de indice mayor siempre arriba
    correr("tres apilados (trivial)", tri, lambda cr: 0 if cr["hebras"][0][0] > cr["hebras"][1][0] else 1)
    # borromeo: 0 arriba de 1, 1 arriba de 2, 2 arriba de 0
    arriba_de = {(0, 1): 0, (1, 2): 1, (0, 2): 2}
    correr("borromeo", tri, lambda cr: 0 if arriba_de[(cr["hebras"][0][0], cr["hebras"][1][0])] == cr["hebras"][0][0] else 1)
    # cada par Hopf: en cada par, arriba el de la izquierda en el cruce de arriba (y menor) y el otro en el de abajo
    def hopf(cr):
        (a, pa, _), (b, pb, _) = cr["hebras"]
        cx, cy = tri[a]["pts"][0][0] - 100, tri[a]["pts"][0][1]  # centro de a
        dx, dy = tri[b]["pts"][0][0] - 100 - cx, tri[b]["pts"][0][1] - cy
        # lado del cruce respecto de la linea de centros
        lado = dx * (cr["xy"][1] - cy) - dy * (cr["xy"][0] - cx)
        return 0 if lado > 0 else 1
    correr("tres de a pares (Hopf)", tri, hopf)
    # un par Hopf solo
    correr("Hopf", tri[:2], hopf)
    # trebol: parametrizacion clasica, cruces alternados por orden de recorrido
    tre = [{"pts": [[200 + 60 * (math.sin(t) + 2 * math.sin(2 * t)), 200 + 60 * (math.cos(t) - 2 * math.cos(2 * t))] for t in [2 * math.pi * k / 300 for k in range(301)]]}]
    crs = cruces(tre)
    orden = sorted(range(len(crs)), key=lambda k: crs[k]["hebras"][0][1])
    alt = {k: (n % 2) for n, k in enumerate(orden)}
    correr("trebol alternado", tre, lambda cr: alt[crs.index(cr)])
    correr("trebol todos arriba la misma (trivial)", tre, lambda cr: 0)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--prueba":
        prueba()
        sys.exit()
    carpeta = sys.argv[1] if len(sys.argv) > 1 else "inst"
    nombres = sys.argv[2:] or NOMBRES
    for n in nombres:
        analizar(carpeta, n)
