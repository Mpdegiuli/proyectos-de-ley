#!/usr/bin/env python3
"""
anillos.py — fechar por los anillos, en una mañana, el violín "Mesías" de Stradivari (1716).

Datos: los anchos de anillo de la tapa del Mesías (brit050), de la viola "Archinto" (brit051) y de
la viola "Kux/Castelbarco" (brit052), medidos por Grissino-Mayer, Sheppard y Cleaveland (2004) y
publicados en el International Tree-Ring Data Bank (ITRDB); más todas las series de abeto rojo
(Picea abies, código PCAB) de los Alpes que hay en el mismo banco, para armar una cronología
regional independiente. Los archivos se leen de un clon del ITRDB en GitHub
(OpenDendro/itrdbMeasurementsClone, carpeta data_files/treering/measurements/europe).

Método (Baillie y Pilcher, 1973, simplificado): cada serie se convierte en índice dividiendo
por una media móvil de 5 años (filtro pasaaltos), y para cada desplazamiento posible entre dos
series se calcula el coeficiente de correlación r sobre el tramo en común y el valor
t = r * sqrt(n - 2) / sqrt(1 - r^2). Un t mayor que 3,5 se considera señal; una fecha verdadera
suele dar t mayor que 5 o 6 contra una cronología regional. Acá los desplazamientos se expresan
como el año que tendría el último anillo del Mesías si esa posición fuera la correcta.

Uso: python3 anillos.py RUTA_A_LA_CARPETA_europe [--meta rwls_meta_europa.csv] [--svg anillos.svg]
La tabla de metadatos (especie, coordenadas, variable de cada archivo) sale de Rdatafiles/rwls_meta.rds
del mismo clon, convertida a CSV (con pyreadr); el cuaderno del 18/12/2026 deja una copia reducida a
Europa, rwls_meta_europa.csv. Si no se pasa --meta, se busca rwls_meta.csv o rwls_meta_europa.csv en la
carpeta de datos y en la del script. Escribe en pantalla las tablas, salida_anillos.json y, si se pide, la figura.
"""
import sys, os, math, glob, json, re
from collections import defaultdict

def leer_rwl(ruta):
    """Lee un archivo Tucson .rwl. Devuelve dict serie -> dict año -> ancho (mm)."""
    series = defaultdict(dict)
    with open(ruta, encoding="latin-1", errors="replace") as f:
        lineas = f.read().splitlines()
    for ln in lineas:
        if len(ln) < 12:
            continue
        sid = ln[:8].strip()
        try:
            anio = int(ln[8:12])
        except ValueError:
            continue
        if not sid or sid.isdigit():
            continue
        resto = ln[12:]
        vals = resto.split()
        # detectar unidad por marcador de fin
        for i, v in enumerate(vals):
            try:
                x = int(v)
            except ValueError:
                break
            if x == 999 or x == -9999:
                break
            series[sid][anio + i] = x
    # unidad: si hay fin -9999 en el archivo, 0.001 mm; si 999, 0.01 mm
    txt = "\n".join(lineas)
    escala = 0.001 if "-9999" in txt else 0.01
    out = {}
    for sid, d in series.items():
        if len(d) < 20:
            continue
        out[sid] = {a: v * escala for a, v in d.items() if v > 0}
    return out

def encabezado(ruta):
    """Devuelve (codigo_especie, lat, lon, nombre) a partir de las 3 líneas Tucson, o None."""
    try:
        with open(ruta, encoding="latin-1", errors="replace") as f:
            l1 = f.readline(); l2 = f.readline(); l3 = f.readline()
    except OSError:
        return None
    if len(l1) < 60 or len(l2) < 60:
        return None
    especie = l1[61:65].strip() if len(l1) >= 65 else l1[-5:].strip()
    nombre = l1[9:61].strip()
    m = re.search(r"([+-]?\d{2})(\d{2})([+-]\d{3})(\d{2})", l2)
    if not m:
        return None
    lat = int(m.group(1)) + int(m.group(2)) / 60.0
    lon = int(m.group(3)) + (int(m.group(4)) / 60.0) * (1 if m.group(3)[0] != "-" else -1)
    return especie, lat, lon, nombre

def indice(serie, ventana=5):
    """Índice pasaaltos: ancho / media móvil centrada de `ventana` años."""
    anios = sorted(serie)
    vals = [serie[a] for a in anios]
    k = ventana // 2
    idx = {}
    for i, a in enumerate(anios):
        lo, hi = max(0, i - k), min(len(vals), i + k + 1)
        m = sum(vals[lo:hi]) / (hi - lo)
        if m > 0:
            idx[a] = vals[i] / m
    return idx

def promedio(indices):
    """Promedia varios índices año a año; devuelve dict año -> (media, n)."""
    acc = defaultdict(list)
    for idx in indices:
        for a, v in idx.items():
            acc[a].append(v)
    return {a: (sum(v) / len(v), len(v)) for a, v in acc.items()}

def correl(x, y):
    n = len(x)
    if n < 10:
        return None
    mx, my = sum(x) / n, sum(y) / n
    sxx = sum((a - mx) ** 2 for a in x); syy = sum((b - my) ** 2 for b in y)
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    if sxx <= 0 or syy <= 0:
        return None
    r = sxy / math.sqrt(sxx * syy)
    r = max(min(r, 0.999999), -0.999999)
    t = r * math.sqrt(n - 2) / math.sqrt(1 - r * r)
    return r, t, n

def barrido(muestra, master, min_sup=40, min_n_master=1):
    """Para cada desplazamiento d, correlaciona muestra (años a+d) con master. Devuelve lista."""
    anios_m = sorted(muestra)
    anios_M = sorted(master)
    res = []
    for d in range(anios_M[0] - anios_m[-1] + min_sup, anios_M[-1] - anios_m[0] - min_sup + 2):
        x, y = [], []
        for a in anios_m:
            b = a + d
            if b in master and master[b][1] >= min_n_master:
                x.append(muestra[a]); y.append(master[b][0])
        if len(x) >= min_sup:
            c = correl(x, y)
            if c:
                res.append((d, c[0], c[1], c[2]))
    return res

def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(1)
    carpeta = sys.argv[1]
    svg = None
    if "--svg" in sys.argv:
        svg = sys.argv[sys.argv.index("--svg") + 1]

    mes = leer_rwl(os.path.join(carpeta, "brit050.rwl"))
    arch = leer_rwl(os.path.join(carpeta, "brit051.rwl"))
    kux = leer_rwl(os.path.join(carpeta, "brit052.rwl"))
    print("Series del Mesías:", {k: (min(v), max(v), len(v)) for k, v in mes.items()})
    print("Series de la Archinto:", {k: (min(v), max(v), len(v)) for k, v in arch.items()})
    print("Series de la Kux:", {k: (min(v), max(v), len(v)) for k, v in kux.items()})

    # 1. Cronología regional de coníferas alpinas, independiente de los instrumentos.
    #    La especie y las coordenadas de cada archivo salen de la tabla de metadatos del clon
    #    (Rdatafiles/rwls_meta.rds, convertida a CSV: rwls_meta.csv, en la misma carpeta o la de arriba).
    import csv
    meta = {}
    aqui = os.path.dirname(os.path.abspath(__file__))
    candidatos = []
    if "--meta" in sys.argv:
        candidatos.append(sys.argv[sys.argv.index("--meta") + 1])
    for nombre in ("rwls_meta.csv", "rwls_meta_europa.csv", "2026-12-18_rwls_meta_europa.csv"):
        candidatos += [os.path.join(carpeta, nombre), os.path.join(aqui, nombre), nombre]
    for cand in candidatos:
        if os.path.exists(cand):
            with open(cand, encoding="utf-8") as f:
                for fila in csv.DictReader(f):
                    meta[fila["file"]] = fila
            break
    if not meta:
        print("No encuentro rwls_meta.csv (metadatos del ITRDB); ver el encabezado del script."); sys.exit(1)
    sitios = []
    for base, m in sorted(meta.items()):
        if base in ("brit050", "brit051", "brit052"):
            continue
        # coníferas alpinas: en el ITRDB público las series largas de abeto rojo son raras;
        # las que llegan a 1600 son casi todas de alerce (Larix decidua) y pino cembro (Pinus cembra)
        if m.get("Group") != "Gymnosperms":
            continue
        if m.get("variableShort") != "total ring width":
            continue
        if re.search(r"(be|bl)\d+$", base):   # variantes repetidas del mismo sitio (ita072be25, ...)
            continue
        try:
            lat, lon = float(m["Lat"]), float(m["Long"])
        except (TypeError, ValueError):
            continue
        if not (44.0 <= lat <= 48.5 and 5.0 <= lon <= 16.0):
            continue
        ruta = os.path.join(carpeta, base + ".rwl")
        if not os.path.exists(ruta):
            continue
        series = leer_rwl(ruta)
        utiles = {k: v for k, v in series.items() if min(v) <= 1600 and max(v) >= 1680}
        if not utiles:
            continue
        nombre = m.get("siteName") or m.get("studyName") or base
        alt = m.get("Altitude") or ""
        sitios.append((base, f"{m.get('scientificName','').split(' ')[0][:5]}. {nombre} ({alt} m)", lat, lon, utiles))
    print(f"\nSitios alpinos de coníferas con series que cubren 1600-1680: {len(sitios)}")
    for base, nombre, lat, lon, u in sitios:
        print(f"  {base:12s} {nombre[:40]:40s} {lat:6.2f} {lon:6.2f}  series: {len(u)}")
    # índice por serie, promedio por sitio, promedio de sitios
    idx_sitios = []
    for base, nombre, lat, lon, u in sitios:
        idx_sitios.append({a: m for a, (m, n) in promedio([indice(s) for s in u.values()]).items()})
    master = promedio(idx_sitios)
    anios_master = sorted(a for a, (m, n) in master.items() if n >= 3)
    print(f"Cronología regional: {anios_master[0]}-{anios_master[-1]} con al menos 3 sitios; "
          f"{len(sitios)} sitios en total")

    # 2. Índices de los instrumentos (promedio de sus lados)
    def instrumento(d):
        return {a: m for a, (m, n) in promedio([indice(s) for s in d.values()]).items()}
    i_mes, i_arch, i_kux = instrumento(mes), instrumento(arch), instrumento(kux)
    ultimo = {"Mesías": max(i_mes), "Archinto": max(i_arch), "Kux": max(i_kux)}
    print("\nÚltimo anillo medido:", ultimo)

    resultados = {}
    master3 = {a: v for a, v in master.items() if v[1] >= 3}
    for nombre, idx in (("Mesías", i_mes), ("Archinto", i_arch), ("Kux", i_kux)):
        res = barrido(idx, master3, min_sup=60)
        res_ord = sorted(res, key=lambda r: -r[2])
        print(f"\n== {nombre} contra la cronología regional ({len(res)} posiciones probadas) ==")
        print("   mejores cinco posiciones (último anillo que tendría, r, t, n):")
        for d, r, t, n in res_ord[:5]:
            print(f"   {ultimo[nombre] + d:5d}  r={r:+.3f}  t={t:6.2f}  n={n}")
        d0 = [x for x in res if x[0] == 0]
        if d0:
            print(f"   posición publicada (desplazamiento 0, último anillo {ultimo[nombre]}): "
                  f"r={d0[0][1]:+.3f} t={d0[0][2]:.2f} n={d0[0][3]}")
        resultados[nombre] = {"ultimo": ultimo[nombre], "barrido": [(ultimo[nombre] + d, r, t, n) for d, r, t, n in res]}

    # 3. Mesías contra cada viola
    for nombre, idx in (("Archinto", i_arch), ("Kux", i_kux)):
        m2 = {a: (v, 1) for a, v in idx.items()}
        res = barrido(i_mes, m2, min_sup=60)
        res_ord = sorted(res, key=lambda r: -r[2])
        print(f"\n== Mesías contra la viola {nombre} ({len(res)} posiciones) ==")
        for d, r, t, n in res_ord[:5]:
            print(f"   {ultimo['Mesías'] + d:5d}  r={r:+.3f}  t={t:6.2f}  n={n}")
        d0 = [x for x in res if x[0] == 0]
        if d0:
            print(f"   posición publicada: r={d0[0][1]:+.3f} t={d0[0][2]:.2f} n={d0[0][3]}")
        resultados[f"Mesías~{nombre}"] = [(ultimo["Mesías"] + d, r, t, n) for d, r, t, n in res]

    # 4. Las dos fechas que se propusieron en contra: 1738 (Klein, 1998) y 1844 (Mondino y Avalle, 2009)
    print("\n== Qué da la cronología regional si el último anillo del Mesías fuera... ==")
    for anio_prop, quien in ((1738, "Klein 1998, de una fotografía"), (1844, "Mondino y Avalle 2009")):
        d = anio_prop - ultimo["Mesías"]
        fila = [x for x in resultados["Mesías"]["barrido"] if x[0] == anio_prop]
        if fila:
            _, r, t, n = fila[0]
            print(f"   {anio_prop} ({quien}): r={r:+.3f} t={t:.2f} n={n}")
        else:
            print(f"   {anio_prop} ({quien}): sin superposición suficiente")

    # 5. Los dos lados del Mesías entre sí (¿misma cuña?)
    ht, pt = indice(mes["hmesst"]), indice(mes["pmesst"])
    hb, pb = indice(mes["hmessb"]), indice(mes["pmessb"])
    lado_t = {a: (ht[a] + pt[a]) / 2 for a in ht if a in pt}
    lado_b = {a: (hb[a] + pb[a]) / 2 for a in hb if a in pb}
    comun = sorted(a for a in lado_t if a in lado_b)
    c = correl([lado_t[a] for a in comun], [lado_b[a] for a in comun])
    print(f"\nLado agudo contra lado grave del Mesías, en la posición publicada: r={c[0]:+.3f} t={c[1]:.2f} n={c[2]}")
    res = barrido(lado_t, {a: (v, 1) for a, v in lado_b.items()}, min_sup=50)
    mejor = max(res, key=lambda r: r[2])
    print(f"   mejor posición relativa entre los dos lados: desplazamiento {mejor[0]} años, t={mejor[2]:.2f}")

    # anchos medios, para el texto
    for nombre, d in (("Mesías", mes), ("Archinto", arch), ("Kux", kux)):
        todos = [v for s in d.values() for v in s.values()]
        print(f"Ancho medio de anillo, {nombre}: {sum(todos)/len(todos):.2f} mm (n={len(todos)})")
    for sid, s in mes.items():
        print(f"   {sid}: {min(s)}-{max(s)}, medio {sum(s.values())/len(s):.2f} mm, "
              f"primer decenio {sum(v for a,v in s.items() if a < min(s)+10)/10:.2f}, "
              f"último decenio {sum(v for a,v in s.items() if a > max(s)-10)/10:.2f}")

    with open("salida_anillos.json", "w") as f:
        json.dump({k: v for k, v in resultados.items()}, f)

    if svg:
        figura(svg, resultados, ultimo)

def figura(ruta, resultados, ultimo):
    """Tres barridos (Mesías, Archinto, Kux contra la cronología regional) y uno (Mesías contra Archinto)."""
    W, H = 900, 770
    paneles = [("El Mesías contra las coníferas de los Alpes", resultados["Mesías"]["barrido"], ultimo["Mesías"]),
               ("La viola Archinto contra las coníferas de los Alpes", resultados["Archinto"]["barrido"], ultimo["Archinto"]),
               ("La viola Kux/Castelbarco contra las coníferas de los Alpes", resultados["Kux"]["barrido"], ultimo["Kux"]),
               ("El Mesías contra la viola Archinto", resultados["Mesías~Archinto"], ultimo["Mesías"])]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Georgia, serif">',
           f'<rect width="{W}" height="{H}" fill="#fbf8f1"/>',
           f'<text x="{W/2}" y="30" text-anchor="middle" font-size="17" fill="#222">Fechar el Mesías por los anillos: valor t de la coincidencia según el año que tendría el último anillo</text>',
           f'<text x="{W/2}" y="48" text-anchor="middle" font-size="12" fill="#555">Anchos de anillo del ITRDB: brit050-052 (Grissino-Mayer, Sheppard y Cleaveland, 2004) y 34 sitios de coníferas alpinas del mismo banco.</text>',
           f'<text x="{W/2}" y="63" text-anchor="middle" font-size="12" fill="#555">Línea punteada: t = 3,5. El punto rojo es la fecha publicada; 1738 y 1844 son las dos fechas que se propusieron en contra.</text>']
    ph = 160; top = 80
    for i, (titulo, datos, ult) in enumerate(paneles):
        y0 = top + i * ph
        xs = [d[0] for d in datos]; ts = [d[2] for d in datos]
        xmin, xmax = min(xs), max(xs)
        tmin, tmax = min(-4, min(ts)), max(8, max(ts))
        L, R = 70, W - 30
        def X(a): return L + (a - xmin) / (xmax - xmin) * (R - L)
        def Y(t): return y0 + 125 - (t - tmin) / (tmax - tmin) * 110
        out.append(f'<text x="{L}" y="{y0+8}" font-size="13" fill="#222">{titulo}</text>')
        # eje
        out.append(f'<line x1="{L}" y1="{Y(0)}" x2="{R}" y2="{Y(0)}" stroke="#999" stroke-width="0.8"/>')
        out.append(f'<line x1="{L}" y1="{Y(3.5)}" x2="{R}" y2="{Y(3.5)}" stroke="#b55" stroke-width="0.8" stroke-dasharray="3,3"/>')
        out.append(f'<text x="{L-6}" y="{Y(3.5)+4}" text-anchor="end" font-size="10" fill="#b55">3,5</text>')
        out.append(f'<text x="{L-6}" y="{Y(0)+4}" text-anchor="end" font-size="10" fill="#666">0</text>')
        for tv in (5, 10, 15):
            if tmin < tv < tmax:
                out.append(f'<text x="{L-6}" y="{Y(tv)+4}" text-anchor="end" font-size="10" fill="#666">{tv}</text>')
        for a in range(((xmin // 50) + 1) * 50, xmax, 50):
            out.append(f'<line x1="{X(a)}" y1="{Y(tmin)}" x2="{X(a)}" y2="{Y(tmin)+4}" stroke="#666"/>')
            out.append(f'<text x="{X(a)}" y="{Y(tmin)+15}" text-anchor="middle" font-size="10" fill="#666">{a}</text>')
        # curva
        pts = " ".join(f"{X(a):.1f},{Y(t):.1f}" for a, t in zip(xs, ts))
        out.append(f'<polyline points="{pts}" fill="none" stroke="#2b4a6f" stroke-width="1.1"/>')
        # publicada
        fila = [d for d in datos if d[0] == ult]
        if fila:
            out.append(f'<circle cx="{X(ult)}" cy="{Y(fila[0][2])}" r="4" fill="#c8322b"/>')
            out.append(f'<text x="{X(ult)+7}" y="{Y(fila[0][2])-6}" font-size="11" fill="#c8322b">{ult}: t = {fila[0][2]:.1f}</text>')
        if i in (0, 3):
            for anio in (1738, 1844):
                if xmin <= anio <= xmax:
                    f2 = [d for d in datos if d[0] == anio]
                    if f2:
                        out.append(f'<circle cx="{X(anio)}" cy="{Y(f2[0][2])}" r="3.5" fill="none" stroke="#333" stroke-width="1.2"/>')
                        if anio == 1738:
                            out.append(f'<rect x="{X(anio)+8}" y="{Y(f2[0][2])+20}" width="78" height="14" fill="#fbf8f1" opacity="0.9"/>')
                            out.append(f'<text x="{X(anio)+10}" y="{Y(f2[0][2])+31}" font-size="10" fill="#333">{anio}: t = {f2[0][2]:.1f}</text>')
                        else:
                            out.append(f'<text x="{X(anio)}" y="{Y(f2[0][2])-9}" text-anchor="middle" font-size="10" fill="#333">{anio}: t = {f2[0][2]:.1f}</text>')
    out.append(f'<text x="{W/2}" y="{H-12}" text-anchor="middle" font-size="11" fill="#666">Cuaderno de tiempo libre, 18/12/2026 (Claude Fable 5.1). Índice pasaaltos de 5 años; t de Baillie y Pilcher para cada posición. Se vuelve a correr con anillos.py.</text>')
    out.append("</svg>")
    with open(ruta, "w") as f:
        f.write("\n".join(out))
    print("Figura escrita en", ruta)

if __name__ == "__main__":
    main()
