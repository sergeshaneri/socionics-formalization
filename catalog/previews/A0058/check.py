from pathlib import Path
import ast, csv, json, zipfile
from itertools import combinations, product
from collections import Counter
here = Path(__file__).resolve().parent
fig = json.loads((here/'content.json').read_text('utf8'))['figures']
z = zipfile.ZipFile(here.parents[2]/'agent-researches'/'2026-10-01_8T9-four-corefree-actions.zip')
assert z.testzip() is None
def text(name):
    return z.read(next(k for k in z.namelist() if k.endswith(name))).decode('utf-8-sig')
def rows(name):
    return list(csv.DictReader(text(name+'.csv').splitlines()))
X = range(8)
def mul(g,h):
    return tuple(g[x] for x in h)
r = rows('intertype_permutations')
G = [tuple(int(t[str(j+1)])-1 for j in X) for t in r]
e = tuple(X)
assert len(set(G)) == 16 and all(mul(g,h) in G for g in G for h in G)
A=rows('action_summary'); B=rows('character_action_incidence')
assert len(A)==4 and len(B)==7
for j,t in enumerate(A):
    h=next(x for x in r if x['relation']==t['stabilizer_rep'])
    for i,b in enumerate(B):
        chi=b['character'].split('+')
        ok=sum(int(h[x]) for x in chi)%2==0
        assert ok==(str(j+1) in b['incident_variants'])==(fig[1]['cells'][i][j]=='1')
    if j==1:
        u=[int(x)-1 for x in t['conjugator_to_standard_one_line'].split()]
        assert u==fig[0]['mapping']
        import re
        for row in rows('action_generators'):
            if row['variant']!='2': continue
            g=list(X)
            for x,y in re.findall(r'[(](\d) (\d)[)]',row['permutation']):
                a,b=int(x)-1,int(y)-1; g[a],g[b]=b,a
            assert any(mul(u,g)==mul(h,u) for h in G)
