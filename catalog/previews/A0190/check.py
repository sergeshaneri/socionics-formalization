from pathlib import Path
from collections import Counter
from zipfile import ZipFile
from itertools import combinations, permutations, product
import re, json, hashlib, io, csv, gzip
here = Path(__file__).resolve().parent
root = here.parents[2]
src = root / 'agent-researches'
primary = root / 'sources/primary/markdown таблицы.md'
text=primary.read_text(encoding='utf8')

I = 'ЧИ БС ЧЭ БЛ ЧЛ БЭ ЧС БИ'.split()
M, B, A, F = {}, {}, {}, {}
for line in text.replace('\\','').replace('*','').splitlines():
    if not line.startswith('|'): continue
    t,*v = [x.strip() for x in line.split('|')[1:-1]]
    if len(v)==8 and set(v)==set(I): M[t]={a:v.index(a)+1 for a in I}
    if len(v)==16 and set(v)<={'0','1'} and t in M: B[t]=list(map(int,v))
    if len(v)==8 and set(v)<={'+','-'}:
        if t in I: A[t]=v
        elif '(' in t: F[int(t.split('(')[1][0])]=v
assert len(M)==len(B)==16 and len(A)==len(F)==8
g={t:tuple(I.index(next(a for a in I if M['ИЛЭ'][a]==M[t][b])) for b in I) for t in M}
lookup={v:t for t,v in g.items()}
def code(t):return [1-B[t][k-1] for k in (2,15,5,3)]
bad=Counter()
for t,u in product(M,repeat=2):
    v=lookup[tuple(g[t][j] for j in g[u])]
    if t==u=='ЭИЭ': assert v=='СЭЭ';print(g[t],code(t),code(v))
    c=[x^y for x,y in zip(code(t),code(u))]; c[3]^=code(t)[2]&code(u)[1]
    assert code(v)==c
    for k in range(1,16):bad[k+1]+=B[v][k]!=(B[t][k]==B[u][k])
print(bad)
assert Counter(bad.values())=={0:7,64:8}
