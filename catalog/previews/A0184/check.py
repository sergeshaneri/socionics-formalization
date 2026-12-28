from pathlib import Path
import json,re,zipfile,itertools,struct,zlib
from collections import Counter
root=Path(__file__).resolve().parents[3]
paths={int(x['id'][1:]):root/x['source_files'][0]['path'] for x in json.loads((root/'catalog/registry.json').read_bytes())['artifacts'] if x['id'].startswith('A') and x['source_files']}
rows=[re.findall('[А-ЯЁ]+|[01]',l) for l in (root/'sources/primary/markdown таблицы.md').read_text('utf8').splitlines() if l.startswith('|')]
M={x[0]:x[1:] for x in rows if len(x)==9 and len(x[0])==3 and len(x[1])==2}
T={x[0]:list(map(int,x[1:])) for x in rows if len(x)==17 and x[0] in M and set(x[1:])<={'0','1'}}
assert len(M)==len(T)==16
def pos(t,a):return M[t].index(a)+1
def image(t,aa):return {pos(t,a) for a in aa.split()}
with zipfile.ZipFile(paths[184]) as z:
 assert z.testzip() is None and 'invariants-audit/catalogue.json' not in z.namelist()
 def get(n):return z.read('invariants-audit/'+n)
 d=json.loads(get('inputs.json'));st=json.loads(get('statistics.json'))
 assert M==d['models'] and T==d['traits']
 assert get('catalogue.md')==paths[208].read_bytes() and get('formal-description.md').decode().splitlines()==paths[47].read_text('utf8').splitlines()
 pairs={t:[pos(t,'ЧИ'),pos(t,'БЛ')] for t in M};assert pairs==st['canonical_base_pairs'] and len(set(map(tuple,pairs.values())))==16
 print(st['tetrad'])
