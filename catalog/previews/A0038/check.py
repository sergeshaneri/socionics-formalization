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
import ast
with ZipFile(root/'agent-researches/2026-09-29-fraktal-H16-8T9-vychisleniya.zip') as z:
    assert z.testzip() is None
    for line in z.read('README.md').decode().split('SHA-256:')[1].strip().splitlines():
        digest,path = line.split()
        assert sha256(z.read(path)).hexdigest()==digest
    assert z.read('project_sources/'+source.name)==source.read_bytes()
    results = z.read('2026-09-29-fractal-8T9-results.txt').decode()
    rows = results.split('Reconstruction from four coordinate traits:')[1].strip().splitlines()
    assert len(rows)==16
    for x,line in zip(T,rows):
        label,signs,images = line.split(maxsplit=2)
        assert label==x and signs==''.join('+-'[i] for i in bits(x,1,2,4,8))
        assert ast.literal_eval(images)==tuple(i+1 for i in g[x])
assert f['mapping']==list(g['ЛСЭ']) and mul('ЛСЭ','ЛСЭ')==S
assert h['values']==[list(order.values()).count(i) for i in (1,2,4)]
print(Counter(order.values()))
