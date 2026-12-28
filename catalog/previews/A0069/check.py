from pathlib import Path
from zipfile import ZipFile
from itertools import permutations,product
from ast import literal_eval
import csv,json,re,xml.etree.ElementTree as ET
D=Path(__file__).resolve().parent
root=D.parents[2]
p=root/'agent-researches/8T9_orbitals_association_scheme.md'
z=ZipFile(p.with_name(p.stem+'_computations.zip'))
assert p.read_bytes()==z.read(p.name)
def rows(name):return list(csv.DictReader(z.read(name+'.csv').decode('utf-8-sig').splitlines()))
def labels(n,key):return [e.text for e in ET.parse(D/f'figure-{n}.svg').iter() if e.get('class')==key]
X=range(8); K=range(6)
table=(root/'sources/primary/markdown таблицы.md').read_text('utf-8-sig').split('Существование')[0]
# Выделяем только отдельные обозначения аспектов.
models=[re.findall(r'\b[ЧБ][ИЛСЭ]\b',s) for s in table.splitlines() if len(re.findall(r'\b[ЧБ][ИЛСЭ]\b',s))==8]
assert len(models)==16 and all(set(m)==set(models[0]) for m in models)
G={tuple(m.index(a) for a in models[0]) for m in models}
assert len(G)==16 and all(tuple(g[h[i]] for i in X) in G for g in G for h in G)
R=[{(g[0],g[j]) for g in G} for j in (0,1,2,4,5,6)]
C={pair:k for k,S in enumerate(R) for pair in S}
assert len(C)==sum(map(len,R))==64
names='I A O V AV OV'.split()
assert labels(1,'pair')==[names[C[x,y]] for x in X for y in X]
assert labels(1,'target')==[names[k]+'   →   '+', '.join(str(y+1) for y in X if C[0,y]==k) for k in (0,3,1,4,2,5)]
for k,row in enumerate(rows('orbitals')):
    assert names[k]==row['short'] and R[k]=={(a-1,b-1) for a,b in literal_eval(row['ordered_pairs'])}
    assert list(csv.reader(z.read(f'adjacency_R{k}.csv').decode('utf-8-sig').splitlines()))==[[str(int(C[x,y]==k)) for y in X] for x in X]
N=json.loads(z.read('intersection_numbers.json'))
for i,j,k in product(K,repeat=3):
    assert {sum(C[x,t]==i and C[t,y]==j for t in X) for x,y in R[k]}=={N[f'R{i}*R{j}'].get(f'R{k}',0)}
P=[list(map(int,re.findall('-?[0-9]+',s))) for s in p.read_text('utf8').split('begin{pmatrix}')[1].split('end{pmatrix}')[0].splitlines() if '&' in s]
assert labels(2,'head')==names and [int(t.replace('−','-')) for t in labels(2,'eig')]==sum(P,[])
for i,j in product(K,repeat=2):assert sum(P[i][k]*P[k][j] for k in K)==8*(i==j)
counts=[0]*6
for u in ([1]*4,[1,0,-1,0],[0,1,0,-1],[1,-1,1,-1]):
    for s in (1,-1):
        v=u+[s*a for a in u]
        i,=[i for i in K if all(sum(v[y] for y in X if C[x,y]==j)==P[i][j]*v[x] for x in X for j in K)]
        counts[i]+=1
assert counts==list(map(int,labels(2,'mult')))
blocks=set()
for mask in range(1,31):
    B={tuple(y+1 for y in X if not C[x,y] or mask>>(C[x,y]-1)&1) for x in X}
    if sum(map(len,B))==8:blocks.add(tuple(sorted(B)))
assert blocks=={tuple(map(tuple,json.loads(a['blocks']))) for a in rows('block_systems')}
assert {g for g in permutations(X) if all(C[g[x],g[y]]==C[x,y] for x,y in C)}==G
print(len(G),list(map(len,R)),counts,len(blocks),'OK')
