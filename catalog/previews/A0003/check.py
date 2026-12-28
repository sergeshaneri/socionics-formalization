from pathlib import Path
import re,json
from itertools import product
here=Path(__file__).resolve().parent
root=here.parents[2]
fig=json.loads((here/'content.json').read_text('utf8'))['figures']
def models(s):
    d={}
    for l in s.splitlines():
        v=re.findall('[А-Я]{2,3}',l)
        if len(v)==9 and len(v[0])==3 and all(len(a)==2 for a in v[1:]):d[v[0]]=v[1:]
    assert len(d)==16
    return {t:tuple(v.index(a)+1 for a in d['ИЛЭ']) for t,v in d.items()}
m=models((root/'sources/primary/markdown таблицы.md').read_text('utf8'))
G=list(m.values())
def mul(a,b):return tuple(a[i-1] for i in b)
assert len(set(G))==16 and all(mul(a,b) in G for a,b in product(G,repeat=2))
def close(s):
    s=set(s)
    while True:
        u=s|{mul(a,b) for a,b in product(s,repeat=2)}
        if u==s:return u
        s=u
from zipfile import ZipFile
from hashlib import sha256
z=ZipFile(root/'agent-researches/2026-09-28-tetrad-classification.zip')
assert z.testzip() is None
def get(k):return z.read('2026-09-28-tetrad-classification/'+k)
def obj(k):return json.loads(get(k))
h=obj('CHECKSUMS.json')
assert len(h)+1==len(z.namelist())
assert all(sha256(get(n)).hexdigest()==s for n,s in h.items())
assert models(get('data/09-markdown-1-.md').decode('utf8'))==m
v=fig[0]
assert v['cells']==[[str(m[t][j]) for j in [1,5,7,3]] for t in v['rows']]
assert {t for t,g in m.items() if {g[1],g[5]}=={1,5} and {g[7],g[3]}=={3,7}}==set(v['rows'])
blocks=[{1,7},{2,8},{3,5},{4,6}]
def cycle(g):
    return [set(g[m['ИЛЭ'].index(['ЧИ','БЛ','ЧС','БЭ','БС','ЧЭ','БИ','ЧЛ'].index(a)+1)] for a in pair.split()) for pair in fig[1]['labels']]
pole={t for t,g in m.items() if cycle(g) in [blocks[j:]+blocks[:j] for j in range(4)]}
assert pole==set('ЭСЭ ЛИИ СЛЭ ИЭИ ЛИЭ ЭСИ ИЭЭ СЛИ'.split())
assert {t for t in pole for g in [m[t]] if {g[7],g[3]}<={1,4,5,8} and {g[1],g[5]}<={2,3,6,7} and {g[6],g[2]}<={1,2,5,6} and {g[0],g[4]}<={3,4,7,8}}==set('СЛЭ ИЭИ ЛИЭ ЭСИ'.split())
assert cycle(m['СЛЭ'])[0]=={3,5}
s=obj('results/corrected_formula_audit.json')['summary']
assert [s['kinds'][k] for k in ['inclusion','partition','oriented_cycle']]==fig[2]['values']
b={r['id']:set(r['types']) for r in obj('results/tetrads.json')}
c={r['tetrad']:set(r['accepted_types']) for r in obj('results/corrected_formula_audit_conjunctions.json')}
assert len(b)==140 and b==c

print(here.name, 'OK')
