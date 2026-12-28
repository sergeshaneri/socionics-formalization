from pathlib import Path
import re,json,itertools as it
root=Path(__file__).resolve().parents[3]
text=(root/'sources/primary/markdown таблицы.md').read_text('utf8')
M={}
for line in text.splitlines():
    a=re.findall('[А-ЯЁ]{2,3}',line)
    if len(a)==9 and len(a[0])==3 and len(set(a[1:]))==8:
        M.setdefault(a[0],a[1:])
    if len(M)==16: break
assert len(M)==16 and all(set(m)==set(M['ИЛЭ']) for m in M.values())
def image(t,A):return ''.join(sorted(str(M[t].index(a)+1) for a in A.split()))
def pre(t,k):return {M[t][int(i)-1] for i in k}
def hits(k,E):return {t for t in M if pre(t,k)<=set(E.split())}
import zipfile,csv,hashlib
z=zipfile.ZipFile(root/'agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip')
def data(n):return z.read('2026-09-28-classification-status/'+n)
rows=list(csv.DictReader(data('results/all_140_tetrads.csv').decode().splitlines()))
assert len(rows)==140
GN=set()
for s in ['ЧИ ЧЭ БЛ БИ','ЧИ ЧЛ БЭ БИ','ЧИ БС БЛ ЧЛ','ЧИ БС ЧЭ БЭ']:
    GN.update([frozenset(s.split()),frozenset(set(M['ИЛЭ'])-set(s.split()))])
from collections import defaultdict
F=defaultdict(list)
for E in it.combinations(M['ИЛЭ'],4):
    for K in it.combinations('12345678',2):
        Q=frozenset(hits(K,' '.join(E)))
        if len(Q)==4:F[Q].append((''.join(K),frozenset(E)))
report=(root/'agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-06_35-tetrahotoimij_GN_TM_proverka.md').read_text('utf8')
counts={int(i):(int(g),int(n)) for i,g,n in re.findall(r'(?m)^\| (\d+) \| [^|]+\| [^|]+\| (\d+) \| (\d+) \|',report)}
assert len(counts)==35
for row in rows:
    q=frozenset(row['types'].split('; ')); fs=[(k,E) for k,E in F[q] if len(set.intersection(*(set(image(t," ".join(E))) for t in q)))==2]; i=int(row['number'])
    assert (sum(E in GN for k,E in fs),len(fs))==counts[i],(i,len(fs),counts[i])
    for k,E in fs:assert set.intersection(*(set(image(t,' '.join(E))) for t in q))==set(k)
print([i for i,(g,n) in counts.items() if g],sum(n>0 for g,n in counts.values()))
