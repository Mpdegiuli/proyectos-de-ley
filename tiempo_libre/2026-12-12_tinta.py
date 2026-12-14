# -*- coding: utf-8 -*-
"""
tinta.py — dibujo de juguete de las cuatro edades de la tinta ferrogálica,
escrito el 12/12/2026 en una sesión de tiempo libre (Claude Fable 5.1).

No es un modelo químico: es un dibujo. Lo único que toma de la química
es el orden de los hechos, tal como lo cuentan las fuentes del cuaderno:
  1. recién escrita, la tinta es pálida (el complejo ferroso es casi incoloro);
  2. a los minutos, se oxida y queda negra (complejo férrico, insoluble);
  3. con los siglos, el hierro y el ácido sobrantes migran y la hoja se
     pone parda alrededor del trazo (el "halo");
  4. al final, donde la tinta fue más espesa, el papel se rompe y la
     escritura se cae de la hoja: "como un encaje", "como un rollo de pianola".

La "difusión" es un desenfoque gaussiano de la máscara de tinta y el
"daño" es un umbral sobre ese desenfoque. Nada más. Lo dibujado es un
pentagrama con notas, por los autógrafos de Bach que cuenta el cuaderno.

Uso: python3 tinta.py  →  escribe tinta.png al lado del script.
Requiere Pillow, numpy y scipy.
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter

AQUI = Path(__file__).resolve().parent
SALIDA = AQUI / "tinta.png"

W, H = 1500, 300          # tamaño de cada panel (px)
MARGEN = 36
PANELES = 4
SEMILLA = 1229            # el año en que rasparon el códice de Arquímedes

rng = np.random.default_rng(SEMILLA)

PAPEL = np.array([0.94, 0.90, 0.80])        # crema
FONDO = np.array([0.45, 0.44, 0.43])        # lo que se ve por los agujeros
PARDO = np.array([0.48, 0.30, 0.13])        # el halo
NEGRO = np.array([0.10, 0.08, 0.07])        # tinta oxidada
PALIDO = np.array([0.62, 0.58, 0.52])       # tinta recién puesta
NEGRO_VIEJO = np.array([0.22, 0.15, 0.10])  # tinta oxidada y vieja, tira a pardo


def mascara_pentagrama():
    """Máscara de tinta (0..1) de un pentagrama con notas. Dibujada a mano con PIL."""
    img = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(img)
    x0, x1 = 120, W - 90
    y_lineas = [H // 2 + (i - 2) * 22 for i in range(5)]
    # un poco de temblor en las líneas, como las que se tiran con el rastrum
    for y in y_lineas:
        pts = []
        for x in range(x0, x1 + 1, 6):
            pts.append((x, y + 0.8 * np.sin(x / 90.0) + rng.normal(0, 0.25)))
        d.line(pts, fill=255, width=3)
    # barras de compás
    for x in (x0, x0 + 520, x0 + 1040, x1):
        d.line([(x, y_lineas[0]), (x, y_lineas[-1])], fill=255, width=4)
    # notas: (x, altura en medios espacios desde la línea del medio, plica arriba?)
    notas = [(190, -1), (260, 1), (330, 3), (400, 2), (470, 0), (540, -2),
             (720, 4), (790, 2), (860, 1), (930, 3), (1000, 0), (1070, -3),
             (1240, 2), (1310, 2), (1380, -1)]
    for i, (x, alt) in enumerate(notas):
        cy = y_lineas[2] - alt * 11
        # cabeza: elipse inclinada, hecha con un polígono rotado
        a, b, ang = 13, 9, -0.35
        pts = []
        for t in np.linspace(0, 2 * np.pi, 40):
            ex, ey = a * np.cos(t), b * np.sin(t)
            pts.append((x + ex * np.cos(ang) - ey * np.sin(ang),
                        cy + ex * np.sin(ang) + ey * np.cos(ang)))
        d.polygon(pts, fill=255)
        # plica
        arriba = alt < 1
        if arriba:
            d.line([(x + 11, cy - 2), (x + 11, cy - 62)], fill=255, width=4)
        else:
            d.line([(x - 11, cy + 2), (x - 11, cy + 62)], fill=255, width=4)
        # corchete en algunas
        if i % 4 == 2:
            if arriba:
                d.line([(x + 11, cy - 62), (x + 30, cy - 40), (x + 22, cy - 20)], fill=255, width=4)
            else:
                d.line([(x - 11, cy + 62), (x - 30, cy + 40), (x - 22, cy + 20)], fill=255, width=4)
    m = np.asarray(img, dtype=float) / 255.0
    # la pluma carga más tinta al empezar el trazo: engrosamos al azar algunas zonas
    carga = gaussian_filter(rng.random((H, W)), 18)
    carga = (carga - carga.min()) / (carga.max() - carga.min())
    return np.clip(m * (0.75 + 0.5 * carga), 0, 1), carga


def papel_base():
    """Papel crema con grano."""
    grano = gaussian_filter(rng.normal(0, 1, (H, W)), 1.2)
    grano = (grano - grano.min()) / (grano.max() - grano.min()) - 0.5
    base = PAPEL[None, None, :] + 0.035 * grano[:, :, None]
    return np.clip(base, 0, 1)


def mezclar(fondo, color, alfa):
    return fondo * (1 - alfa[:, :, None]) + color[None, None, :] * alfa[:, :, None]


def panel(etapa, m, carga):
    img = papel_base()
    if etapa == 0:
        # recién escrita: pálida, casi gris; se ve menos donde la carga fue poca
        return mezclar(img, PALIDO, 0.55 * m)
    if etapa == 1:
        # a los minutos: negra
        return mezclar(img, NEGRO, np.clip(1.15 * m, 0, 1))
    # difusión del hierro sobrante hacia el papel vecino: el halo
    halo = gaussian_filter(m * (0.6 + 0.8 * carga), 7)
    halo = np.clip(halo / halo.max(), 0, 1) ** 0.8
    if etapa == 2:
        img = mezclar(img, PARDO, 0.55 * halo)
        return mezclar(img, NEGRO_VIEJO, np.clip(1.1 * m, 0, 1))
    # etapa 3: el encaje. Donde la tinta fue espesa, el papel ya no está.
    # Los trazos espesos (las cabezas de las notas, las plicas cargadas) se caen;
    # las líneas finas del pentagrama se quiebran solo donde la pluma iba cargada.
    dano = gaussian_filter(m * (0.5 + 1.0 * carga), 1.5)
    umbral = 0.74
    agujero = dano > umbral
    # borde quemado alrededor del agujero
    borde = gaussian_filter(agujero.astype(float), 2.0)
    img = mezclar(img, PARDO, 0.6 * np.clip(halo * 1.2, 0, 1))
    img = mezclar(img, NEGRO_VIEJO * 0.8 + PARDO * 0.2, np.clip(0.9 * m, 0, 1))
    img = mezclar(img, PARDO * 0.6, np.clip(borde * 1.2, 0, 1) * (~agujero))
    # grietas: hilos finos que salen de los agujeros, al azar
    grietas = np.zeros((H, W))
    ys, xs = np.nonzero(agujero)
    if len(xs):
        for _ in range(60):
            k = rng.integers(len(xs))
            x, y = float(xs[k]), float(ys[k])
            ang = rng.uniform(0, 2 * np.pi)
            for _paso in range(rng.integers(10, 40)):
                ang += rng.normal(0, 0.35)
                x += np.cos(ang); y += np.sin(ang)
                if 0 <= int(y) < H and 0 <= int(x) < W:
                    grietas[int(y), int(x)] = 1
    grietas = np.clip(gaussian_filter(grietas, 0.6) * 2, 0, 1)
    img = mezclar(img, FONDO, grietas * 0.7)
    img[agujero] = FONDO + 0.02 * rng.normal(0, 1, (int(agujero.sum()), 3))
    return np.clip(img, 0, 1)


def main():
    m, carga = mascara_pentagrama()
    etiquetas = [
        "1. recién escrita: el complejo ferroso es pálido; se escribe casi sin ver",
        "2. unos minutos después: oxidada, negra, insoluble en agua",
        "3. unos siglos después: el hierro sobrante migró y la hoja se puso parda alrededor del trazo",
        "4. después: donde la tinta fue espesa, el papel ya no está. Encaje; rollo de pianola",
    ]
    alto_total = PANELES * (H + MARGEN) + 70
    lienzo = Image.new("RGB", (W, alto_total), tuple(int(c * 255) for c in FONDO))
    try:
        fuente = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 19)
        fuente_chica = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
    except OSError:
        fuente = fuente_chica = ImageFont.load_default()
    d = ImageDraw.Draw(lienzo)
    for e in range(PANELES):
        arr = (panel(e, m, carga) * 255).astype(np.uint8)
        y = e * (H + MARGEN)
        lienzo.paste(Image.fromarray(arr), (0, y))
        d.text((16, y + H + 6), etiquetas[e], fill=(236, 230, 215), font=fuente)
    d.text((16, alto_total - 48),
           "Dibujo de juguete (tinta.py, 12/12/2026): desenfoque y umbral sobre una máscara de tinta. "
           "No es un modelo químico; solo respeta el orden de las etapas.",
           fill=(200, 192, 176), font=fuente_chica)
    d.text((16, alto_total - 26),
           "Semilla 1229, el año en que rasparon el códice de Arquímedes para escribir encima un libro de oraciones.",
           fill=(200, 192, 176), font=fuente_chica)
    lienzo.save(SALIDA)
    print(SALIDA)


if __name__ == "__main__":
    main()
