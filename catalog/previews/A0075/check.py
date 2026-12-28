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
def xyz(v):return tuple(int(v[i]=='-') for i in [1,6,3])
lookup={xyz(v):j for j,v in F.items()}
for t,m in M.items():
    v,n,u,l=[B[t][i-1] for i in [2,15,4,8]]
    for a in I:
        x,y,z=xyz(A[a]);assert m[a]==lookup[x^1^v,y^1^n,z^1^u^(y&(u^l))]
counts=Counter();solutions=set()
for f in permutations(range(1,9)):
    H=[{int(A[a][i]!=F[j][i]) for a,j in zip(I,f)} for i in [1,6]]
    counts[len(H[0])==1 and next(iter(H[0])) or (2 if len(H[0])==2 else 0)]+=1
    if all(len(h)==1 for h in H) and all(len({A[a][3]==F[j][3] for a,j in zip(I,f) if A[a][6]==s})==1 for s in '+-'):solutions.add(f)
assert solutions=={tuple(m.values()) for m in M.values()}
assert counts=={0:576,1:576,2:39168}
print(counts,len(solutions),M['ЭИЭ'],B['ЭИЭ'])
