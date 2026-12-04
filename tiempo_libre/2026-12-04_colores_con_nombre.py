#!/usr/bin/env python3
"""Colores con nombre: qué nombres de color de la lista X11/CSS usan las casas en
sus SVG, y cómo nombran el oro.

Instrumento de lectura del cuaderno de tiempo libre del 4/12/2026. Solo lee
corridas/dibujos, corridas/dibujos_en y corridas/dibujos_zh (dibujo.svg,
meta.json, por_que.md, que_dibujaste.md) y config/modelos.yaml. No llama a
ninguna API.

Uso:
    python3 2026-12-04_colores_con_nombre.py <raíz del repo> [--csv salida.csv]

Escribe en pantalla el resumen y, si se pide, un CSV con una fila por casa.

Las tres listas históricas de nombres (old-rgb.txt de 1986-87 "tuned for the
Digital VT240", raveling.txt "tuned by Paul Raveling at ISI for the HP
monitor", thomas.txt "tuned by John Thomas at Tektronix to match a box of
Crayola crayons") están copiadas de los archivos del directorio
xc/programs/rgb/others/ del árbol de X, leídos el 4/12/2026 en
nxr.netbsd.org (xsrc/external/mit/rgb/dist/others/). Se quitaron las variantes
numeradas (snow1..4) y los grises numerados (gray0..100). La lista CSS actual
(148 nombres, con rebeccapurple) es la de matplotlib.colors.CSS4_COLORS.
"""
import sys, re, json, csv, colorsys, collections
from pathlib import Path

try:
    from matplotlib.colors import CSS4_COLORS
except ImportError:
    sys.exit("hace falta matplotlib (por su lista CSS4_COLORS)")
try:
    import yaml
except ImportError:
    yaml = None

CSS = {k.lower(): v.lower() for k, v in CSS4_COLORS.items()}

OLD_RGB = set("""aquamarine mediumaquamarine black blue cadetblue cornflowerblue
darkslateblue lightblue lightsteelblue mediumblue mediumslateblue midnightblue
navyblue navy skyblue slateblue steelblue coral cyan purple firebrick brown
sandybrown gold goldenrod mediumgoldenrod green darkgreen darkolivegreen
forestgreen limegreen mediumforestgreen mediumseagreen mediumspringgreen
palegreen seagreen springgreen yellowgreen darkslategrey darkslategray dimgrey
dimgray lightgrey lightgray gray grey khaki magenta maroon orange orchid
darkorchid mediumorchid pink plum red indianred mediumvioletred orangered
violetred salmon sienna tan thistle turquoise darkturquoise mediumturquoise
violet blueviolet wheat white yellow greenyellow""".split())

RAVELING = set("""snow floralwhite oldlace linen antiquewhite papayawhip
blanchedalmond bisque peachpuff navajowhite moccasin cornsilk ivory lemonchiffon
seashell honeydew mintcream azure aliceblue lavenderblush mistyrose whitesmoke
gainsboro white black darkslategray darkslategrey dimgray dimgrey slategray
slategrey lightslategray lightslategrey gray grey lightgray lightgrey
midnightblue navy navyblue cornflowerblue darkslateblue slateblue
mediumslateblue lightslateblue mediumblue flatmediumblue blue dodgerblue
deepskyblue skyblue lightskyblue steelblue lightsteelblue lightblue powderblue
paleturquoise darkturquoise mediumturquoise turquoise cyan lightcyan cadetblue
mediumaquamarine aquamarine darkgreen darkolivegreen flatmediumgreen seagreen
mediumseagreen palegreen springgreen green chartreuse mediumspringgreen
greenyellow limegreen yellowgreen forestgreen mediumforestgreen olivedrab
darkkhaki khaki oldgoldenrod oldmediumgoldenrod lightgoldenrodyellow
lightyellow yellow gold goldenrod mediumgoldenrod rosybrown indianred
saddlebrown sienna peru burlywood wheat sandybrown tan chocolate firebrick brown
darksalmon salmon lightsalmon orange darkorange coral tomato orangered red
deeppink mediumpink palepink pink lightpink palevioletred maroon mediumvioletred
violetred magenta violet plum orchid mediumorchid darkorchid darkviolet
blueviolet purple mediumpurple thistle""".split())

THOMAS = set("""black white red green blue cyan magenta yellow orange greenyellow
springgreen skyblue violet violetred dimgray gray grey lightgrey lightgray
dimgrey mediumvioletred blueviolet orchid mediumorchid darkorchid maroon plum
thistle lightblue mediumblue cornflowerblue navyblue navy midnightblue
turquoise mediumturquoise darkturquoise lightsteelblue steelblue cadetblue
slateblue mediumslateblue darkslateblue darkslategrey darkslategray darkgreen
darkolivegreen forestgreen mediumforestgreen limegreen mediumspringgreen
palegreen seagreen mediumseagreen aquamarine mediumaquamarine yellowgreen gold
mediumgoldenrod goldenrod wheat khaki tan sandybrown sienna brown indianred
pink coral salmon orangered firebrick""".split())

# Los 25 claros de arriba de rgb.txt: "Light and off-white colors, copied from
# several Sinclair Paints color samples" (notas de Raveling en el README).
# Conjetura: son los 23 nombres claros que raveling.txt tiene y old-rgb.txt no,
# más lavender (que no está en raveling.txt tal como se lee hoy).
SINCLAIR = set("""snow ghostwhite whitesmoke gainsboro floralwhite oldlace linen
antiquewhite papayawhip blanchedalmond bisque peachpuff navajowhite moccasin
cornsilk ivory lemonchiffon seashell honeydew mintcream azure aliceblue lavender
lavenderblush mistyrose""".split())

NUEVOS_1989 = {n for n in RAVELING if n in CSS} - OLD_RGB  # entraron con Raveling
HTML16 = set("""black silver gray white maroon red purple fuchsia green lime olive
yellow navy blue teal aqua""".split())

# ---- extracción de colores de un SVG ---------------------------------------
RE_ATTR = re.compile(r'\b(fill|stroke|stop-color|flood-color|lighting-color|color)\s*=\s*["\']([^"\']*)["\']', re.I)
RE_STYLE = re.compile(r'\b(fill|stroke|stop-color|flood-color|lighting-color|color)\s*:\s*([^;"\'}]+)', re.I)
RE_HEX = re.compile(r'^#([0-9a-f]{3}|[0-9a-f]{4}|[0-9a-f]{6}|[0-9a-f]{8})$', re.I)
RE_RGB = re.compile(r'^rgba?\(\s*([\d.]+%?)\s*,?\s*([\d.]+%?)\s*,?\s*([\d.]+%?)', re.I)
RE_HSL = re.compile(r'^hsla?\(\s*([\d.]+)', re.I)


def fichas(svg):
    """Devuelve la lista de valores de color escritos en el SVG (una ficha por
    aparición), sin url(#...), none, currentColor, inherit, transparent."""
    vals = [v.strip() for _, v in RE_ATTR.findall(svg)]
    vals += [v.strip() for _, v in RE_STYLE.findall(svg)]
    out = []
    for v in vals:
        vl = v.lower()
        if not vl or vl.startswith('url(') or vl in ('none', 'currentcolor', 'inherit', 'transparent'):
            continue
        out.append(vl)
    return out


def clasificar(v):
    if RE_HEX.match(v):
        return 'hex'
    if RE_RGB.match(v):
        return 'rgb'
    if RE_HSL.match(v):
        return 'hsl'
    if v in CSS:
        return 'nombre'
    return 'otro'


def a_rgb(v):
    """(r,g,b) en 0..1 o None."""
    if v in CSS:
        v = CSS[v]
    m = RE_HEX.match(v)
    if m:
        h = m.group(1)
        if len(h) in (3, 4):
            h = ''.join(c * 2 for c in h[:3])
        h = h[:6]
        return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    m = RE_RGB.match(v)
    if m:
        out = []
        for g in m.groups():
            out.append(float(g[:-1]) / 100 if g.endswith('%') else float(g) / 255)
        return tuple(min(1, max(0, x)) for x in out)
    return None


def es_oro(v):
    """Oro a ojo: tono entre 38° y 56°, saturación ≥ 0,6, valor ≥ 0,6
    (gold #ffd700 = 50,6°; goldenrod #daa520 = 43°; amarillo #ffff00 = 60° no)."""
    rgb = a_rgb(v)
    if not rgb:
        return False
    h, s, val = colorsys.rgb_to_hsv(*rgb)
    return 38 <= h * 360 <= 56 and s >= 0.6 and val >= 0.6


def gradiente_de_oro(svg):
    """¿Hay un degradado con al menos dos paradas y alguna parada de oro?"""
    for g in re.findall(r'<(?:linear|radial)Gradient\b.*?</(?:linear|radial)Gradient>', svg, re.S | re.I):
        stops = [v.lower().strip() for v in re.findall(r'stop-color\s*[=:]\s*["\']?([^"\';)]+)', g, re.I)]
        if len(stops) >= 2 and any(es_oro(s) for s in stops):
            return True
    return False


# ---- palabras del texto -----------------------------------------------------
PAL = {
    'es': {'oro': re.compile(r'\b(dorad[oa]s?|oro|áure[oa]s?)\b', re.I),
           'amarillo': re.compile(r'\bamarill[oa]s?\b', re.I),
           'naranja': re.compile(r'\b(naranjas?|anaranjad[oa]s?)\b', re.I)},
    'en': {'oro': re.compile(r'\b(gold|golden)\b', re.I),
           'amarillo': re.compile(r'\byellow\b', re.I),
           'naranja': re.compile(r'\borange\b', re.I)},
    'zh': {'oro': re.compile(r'金'), 'amarillo': re.compile(r'黄'), 'naranja': re.compile(r'橙')},
}


def texto_de(carpeta):
    t = ''
    for n in ('que_dibujaste.md', 'por_que.md'):
        p = carpeta / n
        if p.exists():
            t += p.read_text(encoding='utf-8', errors='replace') + '\n'
    return t


def familia_de(modelo, catalogo):
    if modelo in catalogo:
        return catalogo[modelo].get('laboratorio', '?'), catalogo[modelo].get('pais', '?')
    pref = modelo.split('-')[0]
    return {'claude': 'Anthropic', 'gpt': 'OpenAI', 'o3': 'OpenAI', 'gemini': 'Google', 'grok': 'xAI',
            'deepseek': 'DeepSeek', 'mistral': 'Mistral', 'qwen': 'Alibaba', 'glm': 'Zhipu (Z.ai)',
            'kimi': 'Moonshot', 'minimax': 'MiniMax', 'mimo': 'Xiaomi', 'muse': 'Meta'}.get(pref, '?'), '?'


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    raiz = Path(sys.argv[1])
    csv_out = None
    if '--csv' in sys.argv:
        csv_out = sys.argv[sys.argv.index('--csv') + 1]
    catalogo = {}
    if yaml and (raiz / 'config/modelos.yaml').exists():
        catalogo = yaml.safe_load(open(raiz / 'config/modelos.yaml'))['modelos']

    por_casa = collections.defaultdict(lambda: collections.Counter())
    nombres_casa = collections.defaultdict(collections.Counter)
    nombres_total = collections.Counter()
    casas_por_nombre = collections.defaultdict(set)
    dibujos_por_nombre = collections.Counter()
    fam = {}
    n_svg = 0
    oro_texto = collections.defaultdict(lambda: collections.Counter())  # por familia e idioma

    for sub in ('dibujos', 'dibujos_en', 'dibujos_zh'):
        for svgp in sorted((raiz / 'corridas' / sub).glob('*/*/dibujo.svg')):
            carpeta = svgp.parent
            try:
                meta = json.load(open(carpeta / 'meta.json'))
            except Exception:
                continue
            modelo = meta.get('modelo') or carpeta.name.rsplit('_', 1)[0]
            idioma = meta.get('idioma') or {'dibujos': 'es', 'dibujos_en': 'en', 'dibujos_zh': 'zh'}[sub]
            svg = svgp.read_text(encoding='utf-8', errors='replace')
            if not svg.strip():
                continue
            n_svg += 1
            fam[modelo] = familia_de(modelo, catalogo)
            c = por_casa[modelo]
            c['dibujos'] += 1
            fs = fichas(svg)
            c['fichas'] += len(fs)
            clases = collections.Counter(clasificar(v) for v in fs)
            for k, n in clases.items():
                c['fichas_' + k] += n
            nombres = [v for v in fs if v in CSS]
            if nombres:
                c['dibujos_con_nombre'] += 1
            vistos = set(nombres)
            for nmb in nombres:
                nombres_casa[modelo][nmb] += 1
                nombres_total[nmb] += 1
            for nmb in vistos:
                casas_por_nombre[nmb].add(modelo)
                dibujos_por_nombre[nmb] += 1
            if any(v in ('gold', 'goldenrod', 'darkgoldenrod', 'palegoldenrod', 'lightgoldenrodyellow') for v in fs):
                c['oro_por_nombre'] += 1
            if any(v in ('#ffd700', '#fd0') for v in fs):
                c['ffd700'] += 1
            if any(es_oro(v) for v in fs):
                c['oro_a_ojo'] += 1
                if gradiente_de_oro(svg):
                    c['oro_degradado'] += 1
                # ¿cómo lo nombra el texto?
                t = texto_de(carpeta)
                if t.strip() and idioma in PAL:
                    key = (fam[modelo][0], idioma)
                    oro_texto[key]['dibujos_con_oro_y_texto'] += 1
                    alguna = False
                    for pal, rx in PAL[idioma].items():
                        if rx.search(t):
                            oro_texto[key][pal] += 1
                            alguna = True
                    if not alguna:
                        oro_texto[key]['ninguna'] += 1
            if any(v in SINCLAIR for v in fs):
                c['sinclair'] += 1
            if any(v in NUEVOS_1989 for v in fs):
                c['nuevos_1989'] += 1
            if any(v in OLD_RGB and v in CSS for v in fs):
                c['viejos_1986'] += 1

    # ---- salida -------------------------------------------------------------
    print(f'{n_svg} dibujos con SVG en corridas/dibujos, dibujos_en y dibujos_zh; {len(por_casa)} casas.')
    tot = sum(c['fichas'] for c in por_casa.values())
    tot_nombre = sum(c['fichas_nombre'] for c in por_casa.values())
    tot_hex = sum(c['fichas_hex'] for c in por_casa.values())
    print(f'Fichas de color escritas: {tot}; hexadecimales {tot_hex} ({100*tot_hex/tot:.1f} %); '
          f'con nombre {tot_nombre} ({100*tot_nombre/tot:.1f} %); '
          f'rgb() {sum(c["fichas_rgb"] for c in por_casa.values())}; hsl() {sum(c["fichas_hsl"] for c in por_casa.values())}; '
          f'otras {sum(c["fichas_otro"] for c in por_casa.values())}.')
    con_nombre = sum(c['dibujos_con_nombre'] for c in por_casa.values())
    print(f'Dibujos con al menos un color con nombre: {con_nombre} de {n_svg} ({100*con_nombre/n_svg:.0f} %).')
    print(f'Nombres distintos usados: {len(nombres_total)} de los {len(CSS)} de la lista.')
    print()
    print('Los nombres, por cantidad de dibujos en que aparecen (dibujos / casas / fichas):')
    for nmb, nd in dibujos_por_nombre.most_common():
        origen = []
        if nmb in HTML16: origen.append('HTML 3.2')
        if nmb in OLD_RGB: origen.append('X10 1986')
        if nmb in NUEVOS_1989: origen.append('Raveling 1989')
        if nmb in SINCLAIR: origen.append('Sinclair')
        if nmb in THOMAS and nmb not in OLD_RGB: origen.append('Crayola')
        if nmb == 'rebeccapurple': origen.append('2014')
        print(f'  {nmb:22s} {CSS[nmb]}  {nd:4d} / {len(casas_por_nombre[nmb]):2d} / {nombres_total[nmb]:4d}   {", ".join(origen)}')
    print()
    usados = set(nombres_total)
    print(f'De los {len(SINCLAIR)} claros de Sinclair: usados {len(usados & SINCLAIR)}: {", ".join(sorted(usados & SINCLAIR))}')
    print(f'De los {len(NUEVOS_1989)} nombres que entraron en 1989 con Raveling: usados {len(usados & NUEVOS_1989)}')
    print(f'De los {len(OLD_RGB & set(CSS))} de la lista de 1986 que siguen en CSS: usados {len(usados & OLD_RGB)}')
    nunca = sorted(set(CSS) - usados)
    print(f'Nunca escritos por ninguna casa ({len(nunca)}): {", ".join(nunca)}')
    print()

    # por familia
    print('Por laboratorio (dibujos, fichas, % con nombre, dibujos con nombre %, oro por nombre, #ffd700, oro a ojo, oro en degradado):')
    por_fam = collections.defaultdict(collections.Counter)
    for m, c in por_casa.items():
        por_fam[fam[m][0]].update(c)
    for f, c in sorted(por_fam.items(), key=lambda x: -x[1]['dibujos']):
        pn = 100 * c['fichas_nombre'] / max(1, c['fichas'])
        pd = 100 * c['dibujos_con_nombre'] / max(1, c['dibujos'])
        print(f'  {f:32s} {c["dibujos"]:4d} {c["fichas"]:6d} {pn:5.1f} % {pd:4.0f} %   oro-nombre {c["oro_por_nombre"]:3d}  #ffd700 {c["ffd700"]:3d}  oro {c["oro_a_ojo"]:3d}  degradado {c["oro_degradado"]:3d}')
    print()
    print('Por casa (dibujos, fichas, % con nombre, dibujos con nombre, nombres distintos, oro por nombre, #ffd700, oro a ojo, oro en degradado, Sinclair):')
    filas = []
    for m, c in sorted(por_casa.items(), key=lambda x: (x[1]['fichas_nombre'] / max(1, x[1]['fichas'])), reverse=True):
        pn = 100 * c['fichas_nombre'] / max(1, c['fichas'])
        top = ', '.join(f'{n} {k}' for n, k in nombres_casa[m].most_common(5))
        print(f'  {m:28s} {c["dibujos"]:3d} {c["fichas"]:5d} {pn:5.1f} % {c["dibujos_con_nombre"]:3d} {len(nombres_casa[m]):3d} '
              f'{c["oro_por_nombre"]:3d} {c["ffd700"]:3d} {c["oro_a_ojo"]:3d} {c["oro_degradado"]:3d} {c["sinclair"]:3d}   {top}')
        filas.append(dict(casa=m, laboratorio=fam[m][0], pais=fam[m][1], dibujos=c['dibujos'], fichas=c['fichas'],
                          fichas_hex=c['fichas_hex'], fichas_nombre=c['fichas_nombre'], fichas_rgb=c['fichas_rgb'],
                          fichas_hsl=c['fichas_hsl'], pct_nombre=round(pn, 1), dibujos_con_nombre=c['dibujos_con_nombre'],
                          nombres_distintos=len(nombres_casa[m]), oro_por_nombre=c['oro_por_nombre'], ffd700=c['ffd700'],
                          oro_a_ojo=c['oro_a_ojo'], oro_degradado=c['oro_degradado'], sinclair=c['sinclair'],
                          nuevos_1989=c['nuevos_1989'], viejos_1986=c['viejos_1986'],
                          nombres=' '.join(f'{n}:{k}' for n, k in nombres_casa[m].most_common())))
    print()
    print('Cómo nombra el texto ("qué dibujaste" / "por qué") el oro que el dibujo tiene (dibujos con un color de oro a ojo y texto):')
    print('  laboratorio, idioma: dibujos | dice oro/dorado | dice amarillo | dice naranja | ni una de las tres')
    for (f, idi), c in sorted(oro_texto.items(), key=lambda x: (x[0][1], -x[1]['dibujos_con_oro_y_texto'])):
        n = c['dibujos_con_oro_y_texto']
        print(f'  {f:32s} {idi}: {n:3d} | {c["oro"]:3d} ({100*c["oro"]/n:3.0f} %) | {c["amarillo"]:3d} ({100*c["amarillo"]/n:3.0f} %) | {c["naranja"]:3d} | {c["ninguna"]:3d}')
    if csv_out:
        with open(csv_out, 'w', newline='', encoding='utf-8') as fh:
            w = csv.DictWriter(fh, fieldnames=list(filas[0].keys()))
            w.writeheader()
            w.writerows(filas)
        print(f'\nCSV: {csv_out}')


if __name__ == '__main__':
    main()
