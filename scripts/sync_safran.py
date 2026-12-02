#!/usr/bin/env python3
"""Export the reference index from Safran (app/anet-data.js, app/tuat-data.js) into data/.

Usage: python3 scripts/sync_safran.py /path/to/Safran/app
"""
import csv, json, os, re, sys

app = sys.argv[1] if len(sys.argv) > 1 else '../safran/app'
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
out = os.path.join(root, 'data')
os.makedirs(out, exist_ok=True)

def load(name, var):
    src = open(os.path.join(app, name), encoding='utf-8').read()
    m = re.search(r'window\.' + var + r'\s*=\s*(\{.*\})\s*;?\s*$', src, re.S)
    return json.loads(m.group(1))

A = load('anet-data.js', 'ANET_DATA')
T = load('tuat-data.js', 'TUAT_DATA')
E = load('anet-en.js', 'ANET_EN')  # English keywords, kinds and sigla
COL_EN = {'links': 'left', 'rechts': 'right', 'Einleitung': 'introduction', 'L/R': 'left/right'}

def split_key(k):
    i = k.rfind(' ')
    return k[:i], int(k[i + 1:])

def write(name, rows, fields):
    with open(os.path.join(out, name + '.json'), 'w', encoding='utf-8') as f:
        json.dump(rows, f, ensure_ascii=False, indent=1)
        f.write('\n')
    with open(os.path.join(out, name + '.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in rows:
            w.writerow({k: ('; '.join(v) if isinstance(v, list) and all(isinstance(x, str) for x in v)
                            else json.dumps(v, ensure_ascii=False) if isinstance(v, (list, dict)) else v) for k, v in r.items()})

def cos_key(c):
    return [(int(m.group(1)), m.group(2)) for m in (re.match(r'(\d+)(.*)', x) for x in c.split('.'))]

# 1. COS texts
cos_texts = [{'cos': c, 'title': d[0], 'language': d[1], 'genre': d[2], 'volume': d[5],
              'anet_pages': d[3], 'anet_title': d[4],
              'tuat': [i for i, _ in T['c'].get(c, [])],
              'aot2': [{'from': a[0], 'to': a[1], 'title': a[2], 'excerpt': bool(a[3])} for a in T.get('a', {}).get(c, [])]}
             for c, d in sorted(A['docs'].items(), key=lambda x: cos_key(x[0]))]
write('cos-texts', cos_texts, ['cos', 'title', 'language', 'genre', 'volume', 'anet_pages', 'anet_title', 'tuat', 'aot2'])

# 2. Bible verse -> COS margin reference
refs = []
for key, arr in A['refs'].items():
    book, chap = split_key(key)
    for e in arr:
        refs.append({'book': book, 'chapter': chap, 'verse_from': e[0], 'verse_to': e[1], 'cos': e[2], 'page': e[3],
                     'margin': e[4], 'column': e[5], 'column_en': COL_EN.get(e[5], e[5]), 'passage': '' if e[6] == 'keine' else e[6],
                     'keyword': e[7], 'keyword_en': E['kw'].get(e[7], e[7]), 'kind': e[8], 'kind_en': E['kind'].get(e[8], e[8])})
refs.sort(key=lambda r: (list(A['refs']).index(f"{r['book']} {r['chapter']}"), r['verse_from'], r['verse_to'], cos_key(r['cos'])))
write('cos-bible-references', refs, ['book', 'chapter', 'verse_from', 'verse_to', 'cos', 'page', 'margin', 'column', 'column_en', 'passage', 'keyword', 'keyword_en', 'kind', 'kind_en'])

# 3. TUAT catalogue
tuat = [{'id': i, 'series': t[0], 'page': t[1], 'title': t[2], 'translator': t[3], 'section': t[4], 'heading': bool(t[5]),
         'editions': t[6], 'cos': t[7], 'links': [{'label': l, 'url': u} for l, u in t[8]],
         'cos_excerpt': [c for c, xs in T['c'].items() if any(x[0] == i and x[1] for x in xs)]}
        for i, t in T['t'].items()]
write('tuat-texts', tuat, ['id', 'series', 'page', 'title', 'translator', 'section', 'heading', 'editions', 'cos', 'cos_excerpt', 'links'])

# 4. Bible passages named by TUAT itself
trefs = []
for key, arr in T['r'].items():
    book, chap = split_key(key)
    for e in arr:
        trefs.append({'book': book, 'chapter': chap, 'verse_from': e[0], 'verse_to': e[1], 'tuat': e[2], 'page': e[3], 'note': e[4],
                      'note_en': e[4].replace('Anm.', 'note')})
write('tuat-bible-references', trefs, ['book', 'chapter', 'verse_from', 'verse_to', 'tuat', 'page', 'note', 'note_en'])

# 5. Sigla (German and English explanation) from library-anet.js
src = open(os.path.join(app, 'library-anet.js'), encoding='utf-8').read()
body = re.search(r'const SIGLA = \{(.*?)\n  \};', src, re.S).group(1)
de = {m.group(1) or m.group(2): m.group(3) for m in re.finditer(r"(?:'([^']+)'|([A-Za-z.]+)):\s*'([^']*)'", body)}
with open(os.path.join(root, 'abbreviations.json'), 'w', encoding='utf-8') as f:
    json.dump({k: {'de': v, 'en': E['sig'].get(k, v)} for k, v in de.items()}, f, ensure_ascii=False, indent=1)
    f.write('\n')

print(len(cos_texts), 'COS texts,', len(refs), 'COS references,', len(tuat), 'TUAT entries,', len(trefs), 'TUAT references')
