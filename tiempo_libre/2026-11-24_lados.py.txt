#!/usr/bin/env python3
"""Lee los seis SVG de las instancias frescas (dibujo_d_*.svg) y, sin mirar la imagen,
cuenta piezas y dice de qué lado del dibujo quedó el hueso más largo (el fémur) y la
pelvis. Cajas aproximadas: números del atributo d/points sin aplicar rotaciones (solo
translate); las piezas de fondo (rect de 400x400, marcos, puntitos de polvo) se excluyen.
"Piezas" son elementos SVG, no huesos: un hueso dibujado como sombra y encima como trazo cuenta dos veces."""
import re, pathlib, xml.etree.ElementTree as ET
NS = "{http://www.w3.org/2000/svg}"
def nums(s): return [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", s)]
def caja(el, tr=(0,0)):
    t = el.tag.replace(NS, "")
    a = el.attrib
    dx, dy = tr
    m = re.search(r"translate\(\s*(-?[\d.]+)[ ,]+(-?[\d.]+)", a.get("transform", ""))
    if m: dx += float(m.group(1)); dy += float(m.group(2))
    if t == "rect":
        x, y, w, h = (float(a.get(k, 0)) for k in ("x", "y", "width", "height"))
        return (x+dx, y+dy, x+w+dx, y+h+dy)
    if t == "circle":
        cx, cy, r = (float(a.get(k, 0)) for k in ("cx", "cy", "r"))
        return (cx-r+dx, cy-r+dy, cx+r+dx, cy+r+dy)
    if t == "ellipse":
        cx, cy, rx, ry = (float(a.get(k, 0)) for k in ("cx", "cy", "rx", "ry"))
        return (cx-rx+dx, cy-ry+dy, cx+rx+dx, cy+ry+dy)
    if t in ("path", "polygon"):
        v = nums(a.get("d", a.get("points", "")))
        xs, ys = v[0::2], v[1::2]
        if not xs: return None
        return (min(xs)+dx, min(ys)+dy, max(xs)+dx, max(ys)+dy)
    return None
def piezas(svg):
    root = ET.fromstring(pathlib.Path(svg).read_text(encoding="utf-8"))
    out = []
    def walk(el, tr=(0,0)):
        m = re.search(r"translate\(\s*(-?[\d.]+)[ ,]+(-?[\d.]+)", el.attrib.get("transform", ""))
        if m and el.tag == NS+"g": tr = (tr[0]+float(m.group(1)), tr[1]+float(m.group(2)))
        for ch in el:
            if ch.tag in (NS+"defs",): continue
            c = caja(ch, tr)
            if c:
                w, h = c[2]-c[0], c[3]-c[1]
                fondo = (w >= 300 and h >= 300)          # fondo y marcos
                fill = ch.attrib.get("fill", "")
                polvo = (max(w, h) < 4) or float(el.attrib.get("opacity", 1)) < 1   # puntitos de polvo (sueltos o en un grupo translúcido)
                out.append(dict(tag=ch.tag.replace(NS, ""), caja=c, w=w, h=h, fondo=fondo, polvo=polvo,
                                fill=fill, dash="stroke-dasharray" in ch.attrib or "stroke-dasharray" in el.attrib))
            walk(ch, tr)
    walk(root)
    return out
for k in ["d_es1", "d_es2", "d_es3", "d_en1", "d_en2", "d_en3"]:
    p = piezas(f"2026-11-24_dibujo_{k}.svg")
    huesos = [q for q in p if not q["fondo"] and not q["polvo"] and not q["dash"]]
    fantasmas = [q for q in p if q["dash"]]
    # el hueso más largo de la mitad de abajo (y > 230): el fémur
    abajo = [q for q in huesos if q["caja"][1] > 230]
    femur = max(abajo, key=lambda q: q["h"]) if abajo else None
    cx = (femur["caja"][0]+femur["caja"][2])/2 if femur else None
    # piezas anchas a la altura de la cadera (y entre 190 y 270, ancho > 25): la pelvis
    pelvis = [q for q in huesos if 185 <= q["caja"][1] < 270 and q["w"] > 25 and q["h"] > 20]
    lados = sorted(set("der" if (q["caja"][0]+q["caja"][2])/2 > 205 else ("izq" if (q["caja"][0]+q["caja"][2])/2 < 195 else "centro") for q in pelvis))
    chicas = [q for q in huesos if q["w"] < 8 and q["h"] < 16]   # falanges, dientes
    print(f"{k.replace('_','-')}: piezas {len(huesos):3d} (fantasmas {len(fantasmas)}), "
          f"fémur alto {femur['h']:.0f} en x={cx:.0f} ({'derecha del dibujo' if cx>205 else 'izquierda del dibujo'}), "
          f"pelvis en {lados}, piezas chicas {len(chicas)}")
