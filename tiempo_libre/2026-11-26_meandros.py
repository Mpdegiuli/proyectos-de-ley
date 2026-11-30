#!/usr/bin/env python3
"""Un río de juguete que hace meandros y se corta solo.

Modelo (simplificado del de Howard y Knutson, 1984): la línea central del
cauce es una polilínea de puntos equiespaciados; cada punto migra hacia
afuera de la curva a una velocidad proporcional a la curvatura pesada
hacia aguas arriba con un núcleo exponencial. Cuando dos tramos no
contiguos se acercan a menos de un ancho de cauce, el lazo que queda
entre ellos se corta (corte de cuello) y pasa a ser una laguna en
herradura. Las unidades son anchos de cauce.

Salidas (con el prefijo que se pase en la línea de órdenes):
  <prefijo>_meandros.svg     seis instantáneas del cauce con sus lagunas
  <prefijo>_sinuosidad.csv   sinuosidad en cada paso y cantidad de cortes
  <prefijo>_salida_meandros.txt  resumen numérico

Uso: python3 2026-11-26_meandros.py [prefijo] [semilla] [lambda] [ancho_de_corte]
"""
import sys
import math
import numpy as np

PREFIJO = sys.argv[1] if len(sys.argv) > 1 else "2026-11-26"
SEMILLA = int(sys.argv[2]) if len(sys.argv) > 2 else 20261126

# --- parámetros (en anchos de cauce) ---------------------------------
LARGO = 240.0        # largo del valle
DS = 0.5             # separación entre puntos
ANCHO = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0    # ancho del cauce: distancia a la que se corta el cuello
LAMBDA = float(sys.argv[3]) if len(sys.argv) > 3 else 3.0   # longitud de decaimiento del peso aguas arriba
E = 0.15             # coeficiente de erosión (velocidad = E * curvatura pesada)
DT = 1.0
PASOS = 6000
RUIDO = 0.05         # perturbación inicial
SUAVIZADO = 0.04     # difusión lateral chica, para que no se formen picos
RAMPA = 15.0         # cerca de los extremos la migración se apaga (en anchos)
INSTANTES = [0, 1000, 2000, 3000, 4500, 6000]

rng = np.random.default_rng(SEMILLA)


def resamplear(p, ds):
    """Devuelve la polilínea remuestreada a separación ds."""
    seg = np.hypot(np.diff(p[:, 0]), np.diff(p[:, 1]))
    s = np.concatenate([[0.0], np.cumsum(seg)])
    n = max(int(s[-1] // ds), 4)
    si = np.linspace(0.0, s[-1], n + 1)
    x = np.interp(si, s, p[:, 0])
    y = np.interp(si, s, p[:, 1])
    return np.column_stack([x, y])


def curvatura(p):
    """Curvatura con signo en cada punto interior (ángulo girado / ds)."""
    d = np.diff(p, axis=0)
    ang = np.arctan2(d[:, 1], d[:, 0])
    dang = np.diff(ang)
    dang = (dang + np.pi) % (2 * np.pi) - np.pi
    seg = np.hypot(d[:, 0], d[:, 1])
    k = np.zeros(len(p))
    k[1:-1] = dang / (0.5 * (seg[:-1] + seg[1:]))
    return k


def normales(p):
    d = np.gradient(p, axis=0)
    n = np.column_stack([-d[:, 1], d[:, 0]])
    n /= np.maximum(np.hypot(n[:, 0], n[:, 1])[:, None], 1e-12)
    return n


def pesar_aguas_arriba(k, ds, lam):
    """Promedio exponencial de la curvatura hacia aguas arriba."""
    a = math.exp(-ds / lam)
    out = np.empty_like(k)
    acc = 0.0
    for i in range(len(k)):
        acc = a * acc + (1 - a) * k[i]
        out[i] = acc
    return out


def cortar_cuellos(p, ancho, min_sep):
    """Busca el primer par de puntos no contiguos a menos de un ancho y
    corta el lazo entre ellos. Devuelve (p_nuevo, lazo o None)."""
    n = len(p)
    # distancia entre todos los pares (n ~ 600: n^2 = 360.000, bien)
    dx = p[:, 0][:, None] - p[:, 0][None, :]
    dy = p[:, 1][:, None] - p[:, 1][None, :]
    d = np.hypot(dx, dy)
    idx = np.arange(n)
    lejos = np.abs(idx[:, None] - idx[None, :]) >= min_sep
    cerca = (d < ancho) & lejos
    if not cerca.any():
        return p, None
    i, j = np.argwhere(cerca)[0]
    if i > j:
        i, j = j, i
    lazo = p[i:j + 1].copy()
    p2 = np.concatenate([p[:i + 1], p[j:]])
    return p2, lazo


def sinuosidad(p):
    seg = np.hypot(np.diff(p[:, 0]), np.diff(p[:, 1]))
    recta = np.hypot(p[-1, 0] - p[0, 0], p[-1, 1] - p[0, 1])
    return seg.sum() / recta


# --- estado inicial: casi recto, con ruido ----------------------------
x = np.arange(0.0, LARGO + DS, DS)
y = rng.normal(0.0, RUIDO, size=len(x))
# una onda suave para romper la simetría y que no se vayan todos a un lado
y += 0.2 * np.sin(2 * np.pi * x / 23.0)
p = np.column_stack([x, y])

lazos = []          # (paso, polilínea) de cada laguna en herradura
instantaneas = {}   # paso -> (cauce, lazos hasta ese paso)
serie = []          # (paso, sinuosidad, cortes acumulados, puntos)
min_sep = int(8 * ANCHO / DS)   # un lazo tiene que medir al menos 8 anchos para contar como lazo

for paso in range(PASOS + 1):
    if paso in INSTANTES:
        instantaneas[paso] = (p.copy(), [l.copy() for _, l in lazos])
    serie.append((paso, sinuosidad(p), len(lazos), len(p)))
    if paso == PASOS:
        break
    k = curvatura(p)
    kw = pesar_aguas_arriba(k, DS, LAMBDA)
    nrm = normales(p)
    # la orilla externa se erosiona: el punto se mueve en contra de la
    # normal izquierda cuando gira a la izquierda (k > 0)
    desplaz = -(E * kw)[:, None] * nrm * DT
    # rampa en los extremos: la migración se apaga sobre los últimos RAMPA anchos
    ramp = np.minimum(1.0, np.minimum(p[:, 0] - p[0, 0], p[-1, 0] - p[:, 0]) / RAMPA)
    ramp = np.clip(ramp, 0.0, 1.0)
    desplaz *= ramp[:, None]
    # difusión lateral chica (laplaciano discreto) para suavizar picos
    lap = np.zeros_like(p)
    lap[1:-1] = p[:-2] - 2 * p[1:-1] + p[2:]
    desplaz += SUAVIZADO * lap
    desplaz[0] = 0.0
    desplaz[-1] = 0.0
    p = p + desplaz
    p = resamplear(p, DS)
    # cortes (puede haber más de uno por paso)
    while True:
        p, lazo = cortar_cuellos(p, ANCHO, min_sep)
        if lazo is None:
            break
        lazos.append((paso, lazo))
        p = resamplear(p, DS)

# --- resumen --------------------------------------------------------
pasos = np.array([s[0] for s in serie])
sin = np.array([s[1] for s in serie])
cortes = np.array([s[2] for s in serie])

with open(f"{PREFIJO}_sinuosidad.csv", "w") as f:
    f.write("paso,sinuosidad,cortes_acumulados,puntos\n")
    for s in serie:
        f.write(f"{s[0]},{s[1]:.4f},{s[2]},{s[3]}\n")

primer_corte = int(pasos[cortes > 0][0]) if (cortes > 0).any() else None
estac = pasos >= (primer_corte if primer_corte else PASOS // 2)
lineas = []
lineas.append(f"semilla {SEMILLA}; largo {LARGO:g} anchos; ds {DS}; lambda {LAMBDA}; ancho de corte {ANCHO}; E {E}; pasos {PASOS}")
lineas.append(f"sinuosidad inicial {sin[0]:.3f}")
lineas.append(f"primer corte en el paso {primer_corte}")
lineas.append(f"cortes totales {int(cortes[-1])}")
lineas.append(f"sinuosidad máxima {sin.max():.3f} en el paso {int(pasos[sin.argmax()])}")
lineas.append(f"sinuosidad final {sin[-1]:.3f}")
if estac.any():
    lineas.append(f"desde el primer corte: media {sin[estac].mean():.3f}, mediana {np.median(sin[estac]):.3f}, mínimo {sin[estac].min():.3f}, máximo {sin[estac].max():.3f}, desvío {sin[estac].std():.3f}")
    mitad = pasos >= PASOS // 2
    lineas.append(f"segunda mitad de la corrida: media {sin[mitad].mean():.3f}, mínimo {sin[mitad].min():.3f}, máximo {sin[mitad].max():.3f}")
lineas.append(f"pi = {math.pi:.3f}")
for t, (c, ls) in instantaneas.items():
    lineas.append(f"instantánea paso {t}: sinuosidad {sinuosidad(c):.3f}, lagunas {len(ls)}")
# largo de los lazos cortados, en anchos
if lazos:
    largos = [np.hypot(np.diff(l[:, 0]), np.diff(l[:, 1])).sum() for _, l in lazos]
    lineas.append(f"largo de los lazos cortados: media {np.mean(largos):.1f} anchos, mínimo {min(largos):.1f}, máximo {max(largos):.1f}")
salida = "\n".join(lineas)
print(salida)
with open(f"{PREFIJO}_salida_meandros.txt", "w") as f:
    f.write(salida + "\n")

# --- figura SVG -----------------------------------------------------
ANCHO_SVG = 1200
MARGEN = 40
escala = (ANCHO_SVG - 2 * MARGEN) / LARGO
# altura de cada panel según la excursión máxima en y
todo_y = []
for t, (c, ls) in instantaneas.items():
    todo_y.append(c[:, 1])
    for l in ls:
        todo_y.append(l[:, 1])
ymin = min(v.min() for v in todo_y) - 2
ymax = max(v.max() for v in todo_y) + 2
alto_panel = (ymax - ymin) * escala
alto_strip = 150
alto_total = MARGEN + len(INSTANTES) * (alto_panel + 18) + alto_strip + MARGEN


def path(pts, ox, oy):
    cmds = []
    for i, (px, py) in enumerate(pts):
        X = ox + px * escala
        Y = oy + (ymax - py) * escala
        cmds.append(("M" if i == 0 else "L") + f"{X:.1f},{Y:.1f}")
    return " ".join(cmds)


svg = []
svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{ANCHO_SVG}" height="{alto_total:.0f}" viewBox="0 0 {ANCHO_SVG} {alto_total:.0f}" font-family="Helvetica, Arial, sans-serif">')
svg.append(f'<rect width="100%" height="100%" fill="#fbf8f1"/>')
svg.append(f'<text x="{MARGEN}" y="26" font-size="16" fill="#333">Un río de juguete: migración proporcional a la curvatura (pesada aguas arriba) y cortes de cuello. Unidades: anchos de cauce. Semilla {SEMILLA}.</text>')
oy = MARGEN + 6
for t in INSTANTES:
    c, ls = instantaneas[t]
    for l in ls:
        svg.append(f'<path d="{path(l, MARGEN, oy)}" fill="none" stroke="#9db7c9" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" opacity="0.9"/>')
    svg.append(f'<path d="{path(c, MARGEN, oy)}" fill="none" stroke="#1f4e79" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>')
    svg.append(f'<text x="{MARGEN}" y="{oy + 14:.0f}" font-size="13" fill="#555">paso {t} · sinuosidad {sinuosidad(c):.2f} · lagunas {len(ls)}</text>')
    oy += alto_panel + 18

# tira: sinuosidad en el tiempo, con la línea de pi
ox0 = MARGEN
oy0 = oy + 10
w = ANCHO_SVG - 2 * MARGEN
h = alto_strip - 40
smax = max(sin.max(), 3.6)
def X(t): return ox0 + t / PASOS * w
def Y(v): return oy0 + h - (v - 1.0) / (smax - 1.0) * h
svg.append(f'<rect x="{ox0}" y="{oy0}" width="{w}" height="{h}" fill="none" stroke="#bbb"/>')
svg.append(f'<line x1="{ox0}" y1="{Y(math.pi):.1f}" x2="{ox0 + w}" y2="{Y(math.pi):.1f}" stroke="#c0392b" stroke-dasharray="6 5" stroke-width="1.2"/>')
svg.append(f'<text x="{ox0 + w - 4}" y="{Y(math.pi) - 5:.1f}" font-size="12" fill="#c0392b" text-anchor="end">π = 3,14</text>')
for v in (1.0, 2.0, 3.0):
    svg.append(f'<text x="{ox0 - 6}" y="{Y(v) + 4:.1f}" font-size="11" fill="#777" text-anchor="end">{v:.0f}</text>')
    svg.append(f'<line x1="{ox0}" y1="{Y(v):.1f}" x2="{ox0 + w}" y2="{Y(v):.1f}" stroke="#e4e0d6" stroke-width="1"/>')
pts = " ".join(f"{X(t):.1f},{Y(v):.1f}" for t, v in zip(pasos, sin))
svg.append(f'<polyline points="{pts}" fill="none" stroke="#1f4e79" stroke-width="1.6"/>')
# marcas de los cortes
prev = 0
for t, c in zip(pasos, cortes):
    if c > prev:
        svg.append(f'<line x1="{X(t):.1f}" y1="{oy0 + h}" x2="{X(t):.1f}" y2="{oy0 + h + 6}" stroke="#9db7c9" stroke-width="1"/>')
        prev = c
svg.append(f'<text x="{ox0}" y="{oy0 + h + 22}" font-size="12" fill="#555">sinuosidad (largo del cauce / distancia en línea recta) en cada paso; las marcas de abajo son los cortes de cuello; la línea punteada es π</text>')
svg.append('</svg>')
with open(f"{PREFIJO}_meandros.svg", "w") as f:
    f.write("\n".join(svg))
print(f"figura: {PREFIJO}_meandros.svg")
