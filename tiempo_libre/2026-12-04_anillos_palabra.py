#!/usr/bin/env python3
"""La palabra y el número en los anillos: cruza el "Qué dibujé" de cada
brunniano (corridas/sondeos/anillos/<corrida>/{es,en}/<casa>_p{1,2}.md, que
llevan el SVG y debajo el texto) con los colores cálidos escritos en ese SVG.

Pregunta de Maia (4/12/2026): cuando unos dicen "dorado", otros "naranja",
"amarillo", "ámbar", ¿es sobre el mismo código de color o no?

Uso: python3 2026-12-04_anillos_palabra.py <carpeta de la corrida de anillos>
"""
import sys, re, colorsys, collections, glob, os

PAL = [('dorado', r'\bdorad[oa]s?\b|\boro\b|\báure[oa]s?\b'), ('amarillo', r'\bamarill[oa]s?\b'),
       ('naranja', r'\bnaranjas?\b|\banaranjad[oa]s?\b'), ('ámbar', r'\bámbar\b|\bamber\b'),
       ('gold', r'\bgold(en)?\b'), ('yellow', r'\byellow\b'), ('orange', r'\borange\b'),
       ('mostaza', r'\bmostaza\b|\bmustard\b'), ('ocre', r'\bocre\b|\bochre\b')]

# Paleta "amber" de Tailwind CSS v3 (copiada de memoria de su documentación;
# los tres valores que importan acá, 400, 500 y 600, los cotejé contra lo que
# escriben las casas y coinciden letra por letra).
TAILWIND_AMBER = {'#fef3c7': 'amber-100', '#fde68a': 'amber-200', '#fcd34d': 'amber-300', '#fbbf24': 'amber-400',
                  '#f59e0b': 'amber-500', '#d97706': 'amber-600', '#b45309': 'amber-700', '#92400e': 'amber-800'}


def hexrgb(h):
    h = h.lstrip('#')
    if len(h) == 3:
        h = ''.join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def hsv(h):
    H, S, V = colorsys.rgb_to_hsv(*hexrgb(h))
    return H * 360, S, V


def familia(casa):
    p = casa.split('-')[0]
    return {'claude': 'Claude', 'gpt': 'GPT', 'gemini': 'Gemini', 'grok': 'Grok'}.get(p, p)


def main():
    raiz = sys.argv[1] if len(sys.argv) > 1 else '.'
    por_hex = collections.defaultdict(lambda: collections.defaultdict(list))
    cnt = collections.defaultdict(collections.Counter)
    tot = collections.Counter()
    n = 0
    for lang in ('es', 'en'):
        for f in sorted(glob.glob(os.path.join(raiz, lang, '*_p[12].md'))):
            s = open(f, encoding='utf-8', errors='replace').read()
            casa = os.path.basename(f).rsplit('_', 1)[0]
            parte = f[-5:-3]
            i = s.rfind('</svg>')
            texto, svg = (s[i + 6:], s[:i + 6]) if i >= 0 else (s, '')
            tot[(familia(casa), lang)] += 1
            words = [w for w, rx in PAL if re.search(rx, texto, re.I)]
            for w in words:
                cnt[(familia(casa), lang)][w] += 1
            if not words:
                continue
            n += 1
            hexes = {h.lower() for h in re.findall(r'#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b', svg)}
            calidos = [h for h in hexes if 20 <= hsv(h)[0] <= 65 and hsv(h)[1] >= 0.5 and hsv(h)[2] >= 0.6]
            for w in words:
                for h in calidos:
                    por_hex[h][w].append(f'{casa} {lang} {parte}')

    print('Palabras de la gama en el "Qué dibujé" (textos, de cuántos):')
    for k in sorted(cnt):
        print(f'  {k[0]:10s} {k[1]}: {tot[k]:3d} textos  ', dict(cnt[k]))
    print(f'\n{n} textos nombran la gama. Número cálido (tono 20-65°) -> palabra: casas.')
    compartidos = 0
    for h, d in sorted(por_hex.items(), key=lambda x: -sum(len(v) for v in x[1].values())):
        H, S, V = hsv(h)
        tw = f'  [Tailwind {TAILWIND_AMBER[h]}]' if h in TAILWIND_AMBER else ''
        if len(d) > 1:
            compartidos += 1
        print(f'  {h}  tono {H:3.0f}°{tw}  ' + '; '.join(f'{w}: {", ".join(c)}' for w, c in d.items()))
    print(f'\nNúmeros con más de una palabra: {compartidos} de {len(por_hex)}.')


if __name__ == '__main__':
    main()
