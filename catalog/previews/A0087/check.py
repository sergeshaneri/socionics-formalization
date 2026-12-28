from pathlib import Path
from collections import Counter
from zipfile import ZipFile
from itertools import combinations, permutations, product
import re, json, hashlib, io, csv, gzip
here = Path(__file__).resolve().parent
root = here.parents[2]
src = root / 'agent-researches'
primary = root / 'sources/primary/markdown таблицы.md'
z=ZipFile(src/'socio_class_invariants_verification.zip')
assert z.testzip() is None
text=z.read('markdown таблицы(1).md').decode()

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
profiles=Counter()
for k in range(1,16):
    def counts(bit,*aspects):
        return Counter(tuple(m[a] for a in aspects) for t,m in M.items() if B[t][k]==bit)
    hist=Counter(counts(1,a)[j,] for a in I for j in range(1,9))
    pairs=[(a,b) for a,b in combinations(I,2) if counts(0,a,b)!=counts(1,a,b)]
    profiles[hist[0],hist[1],hist[2],len(pairs)]+=1
    if k==4:
        print(pairs,counts(1,'ЧИ','БЛ'),counts(0,'ЧИ','БЛ'))
        assert all(counts(1,a)==counts(0,a) for a in I)
print(profiles)
assert profiles=={(32,0,32,28):3,(16,32,16,22):8,(0,64,0,16):4}
