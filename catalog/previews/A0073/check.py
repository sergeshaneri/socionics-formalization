from pathlib import Path
from collections import Counter
from zipfile import ZipFile
from itertools import combinations, permutations, product
import re, json, hashlib, io, csv, gzip
here = Path(__file__).resolve().parent
root = here.parents[2]
src = root / 'agent-researches'
primary = root / 'sources/primary/markdown таблицы.md'
z=ZipFile(src/'arp4-proverka-i-ispravleniya.zip')
assert z.testzip() is None
text=z.read('source-tables.md').decode()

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
report=json.loads(z.read('verification.json'))
assert hashlib.sha256(z.read('source-tables.md')).hexdigest()==report['source_sha256']
def image(m,s):return {frozenset(m[a] for a in pair) for pair in s.split()}
pos={str(j):j for j in range(1,9)}
for row in report['results']:
    t=row['type'];m=M[t];b=B[t]
    for k,name,col in [(5,'Dm',0),(6,'Poz',1),(12,'Kves',7)]:
        old=all((A[i][c]==A[j][c])==(F[m[i]][c]==F[m[j]][c]) for i,j in combinations(I,2) if A[i][col]==A[j][col] for c in range(1,8))
        assert old==row['old_'+name]==b[4] and b[k-1]==row[name]
    for k,s,h in [(5,'12 34 56 78','14 23 58 67'),(5,'16 25 38 47','18 27 36 45'),(6,'18 25 36 47','16 27 38 45'),(12,'12 34 58 67','14 23 56 78')]:
        transfer={str(M['ИЛЭ'][a]):m[a] for a in I}
        for x,y in [(s,h),(h,s)]:assert image(transfer,x)==image(pos,x if b[k-1] else y)
    blocks=[{1,7},{2,8},{3,5},{4,6}]
    seq=[blocks.index({m['Ч'+a],m['Б'+a]}) for a in 'ИЛСЭ']
    assert seq==[(row['phase']+(2*b[10]-1)*i)%4 for i in range(4)]==[j-1 for j in row['macro_to_tact']]
    if t=='СЭИ':print(m,seq)
for k in [5,11]:assert sum(b[4]!=b[k] for b in B.values())==8
