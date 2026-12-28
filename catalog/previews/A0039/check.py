"""Python 3, stdlib. Run anywhere inside a checkout; no archived code imported."""
from pathlib import Path
from itertools import product
from collections import Counter
import json

if not __debug__:
    raise RuntimeError('Run without -O')
folder = Path(__file__).resolve().parent
root = folder.parents[2]
f, h = json.loads((folder/'content.json').read_text('utf-8-sig'))['figures']
source = root/'formalization/equivariant-8T9/project_sources/09-markdown-1-.md'
lines = source.read_text('utf-8-sig').replace('\\','').replace('*','').splitlines()


def row(n):
    return [s.strip() for s in lines[n-1].strip().strip('|').split('|')]


def table(start, end):
    return {k:v for k,*v in map(row, range(start,end+1)) if k}


models = table(6,24)
traits = table(28,43)
T = list(models)
P = range(8)  # zero based, ordinary function order
assert len(T)==16 and set(T)==set(traits)
assert all(len(m)==len(set(m))==8 for m in models.values())
g = {x:tuple(models[x].index(a) for a in models['ИЛЭ']) for x in T}
name = {p:x for x,p in g.items()}
assert len(name)==16
inputs = [int(s[0])-1 for s in row(72)[1:]]
rel = {k:tuple(int(v[inputs.index(i)])-1 for i in P) for k,v in table(74,89).items()}
assert len(rel)==16 and set(rel.values())==set(name)
assert [name[p] for p in rel.values()]==T


def mul(x,y):  # y first
    return name[tuple(g[x][i] for i in g[y])]


def inv(x):
    return name[tuple(g[x].index(i) for i in P)]


def bits(x,*cols):
    return tuple(1-int(traits[x][j]) for j in cols)


def text(seq):
    return ''.join(map(str,seq))


pairs = list(product(T, repeat=2))
unit = 'ИЛЭ'
S = 'СЭЭ'
R,Q = 'ИЭЭ','ЛИЭ'
assert name[rel['Родственные']]==R and name[rel['Квазитождество']]==Q
assert mul(R,Q)==name[rel['Передача Заказа']]=='ЛСЭ'
assert mul(Q,R)==name[rel['Прием Заказа']]=='ЭИЭ'
assert name[rel['Суперэго']]==S
assert inv('ЛСИ')=='ЭИИ'
order = {x:1 if x==unit else 2 if mul(x,x)==unit else 4 for x in T}
assert Counter(order.values())=={1:1,2:11,4:4}
for x,y in pairs:
    e,u,d,m,r = bits(x,1,2,4,8,14)
    assert r==u^d^m
    assert mul(x,x)==(S if d*r else unit)
    a,b,c,l,s = bits(y,1,2,4,8,14)
    assert bits(mul(x,y),1,2,4,8)==(e^a,u^b^(d*s),d^c,m^l^(d*s))
    assert mul(mul(x,y),inv(mul(y,x)))==(S if (d*s)^(c*r) else unit)

from zipfile import ZipFile
from hashlib import sha256
import csv
prefix = 'research_8t9_2026-09-29/'
with ZipFile(root/'agent-researches/2026-09-29_8T9-chetnost-funkciy-i-most-E16.zip') as z:
    assert z.testzip() is None
    manifest = json.loads(z.read(prefix+'manifest.json'))['files']
    for n,v in manifest.items():
        data = z.read(prefix+n)
        assert v==dict(bytes=len(data),sha256=sha256(data).hexdigest())
    assert z.read(prefix+'source/markdown_tables.md')==source.read_bytes()
    saved = json.loads(z.read(prefix+'results/results.json'))
    csv_rows = list(csv.DictReader(z.read(prefix+'results/traits.csv').decode().splitlines()))
code = {x:bits(x,1,14,12,4) for x in T}
assert len(set(code.values()))==16
for k,p in rel.items():
    assert tuple(saved['relation_to_coordinate'][k])==code[name[p]]
for x,y in pairs:
    E,I,J,D = code[x]
    a,b,c,d = code[y]
    assert code[mul(x,y)]==(E^a,I^b,J^c^(D*b),D^d)


def coords(v):
    return tuple(int(v[i]=='-') for i in (1,2,4))


abc = {int(k[-2])-1:coords(v) for k,v in table(62,69).items()}
aspects = {k:coords(v) for k,v in table(49,56).items()}
assert len(set(abc.values()))==8
for i in P:
    assert abc[i]==aspects[models[unit][i]]==tuple(saved['position_coordinates_A_B_C'][str(i+1)])
dim = [4,3,2,1,1,2,3,4]
delta = []
for x in T:
    E,I,J,D = code[x]
    p = g[x]
    assert sum(p[i]>p[j] for i in P for j in range(i))%2==0
    values = []
    for i,j in enumerate(p):
        A,B,C = abc[i]
        n = B^C
        assert n==i%2 and j%2==n^I
        assert dim[j]%2==dim[i]%2^E and j//4==i//4^E^I
        assert abc[j]==(A^E,B^I^J^(D*n),C^J^(D*n))
        values.append(abc[j][2]^C)
    for i,j in product(range(0,8,2),range(1,8,2)):
        assert values[i]^values[j]==D
    delta.append(list(text(values)))
assert f['mapping']==list(rel['Активация'])==list(g['ЭСЭ'])
for index,key in [(1,'irrationals_I0'),(3,'democrats_D0')]:
    K = [x for x in T if not code[x][index]]
    assert len(K)==8 and all(order[x]<=2 for x in K)
    assert all(mul(x,y) in K for x,y in product(K,repeat=2))
    orbits = sorted({tuple(sorted({g[x][i]+1 for x in K})) for i in P})
    assert list(map(list,orbits))==saved[key+'_action_orbits']
    print(key,orbits)
    if index==1:
        assert h['rows']==K and h['cells']==[[str(i+1) for i in g[x]] for x in K]
    else:
        assert orbits==[tuple(range(1,9))]
