# Lee el volcado de kaikki.org (Wiktionary en inglés, entradas en español) por stdin
# y guarda solo las palabras de cinco letras, con su categoría y si son forma flexiva.
# La palabra de la entrada se busca con el patrón  "word": "...", "lang": "Spanish"
# (las listas de derivados y relacionados también traen "word" y van antes).
import sys, json, re
pal = re.compile(r'"word": "([^"]+)", "lang": "Spanish"')
cinco = re.compile(r'^[a-záéíóúüñ]{5}$')
out = open('cinco.jsonl', 'w', encoding='utf-8')
n = 0; k = 0; sin = 0
for line in sys.stdin:
    n += 1
    m = pal.search(line)
    if not m:
        sin += 1
        continue
    w = m.group(1)
    if not cinco.match(w): continue
    try:
        d = json.loads(line)
    except Exception:
        continue
    if d.get('word') != w: continue
    tags = set(); glosas = []
    for s in d.get('senses', []):
        for t in s.get('tags', []): tags.add(t)
        if 'form_of' in s: tags.add('form-of')
        g = s.get('glosses') or s.get('raw_glosses')
        if g: glosas.append(g[0][:120])
    out.write(json.dumps({'w': w, 'pos': d.get('pos'), 'tags': sorted(tags), 'g': glosas[:3]}, ensure_ascii=False) + '\n')
    k += 1
out.close()
sys.stderr.write(f'lineas {n}, sin patron {sin}, cinco letras {k}\n')
