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

code = {x:bits(x,1,4,14,2) for x in T}
M = list(product(range(2),repeat=4))


def val(mask,x):
    return sum(i*j for i,j in zip(mask,code[x]))%2


assert {tuple(val(m,x) for x in T) for m in M}==set(zip(*(bits(x,*range(16)) for x in T)))
orbits = set()
for m in M:
    a,b,c,q = m
    orb = set()
    for y in T:
        e,d,r,z = code[y]
        assert code[inv(y)]==(e,d,r,z^(d*r))
        left,right = (a,b,c^(q*d),q),(a,b^(q*r),c,q)
        moved = (a,right[1],left[2],q)
        for x in T:
            assert val(m,mul(inv(y),x))==val(m,inv(y))^val(left,x)
            assert val(m,mul(x,inv(y)))==val(m,inv(y))^val(right,x)
            assert val(m,mul(mul(inv(y),x),y))==val(moved,x)
        orb.add(moved)
        if q and (d,r)==(1,0):
            assert f['targets'][f['mapping'][f['labels'].index(text(m))]]==text(moved)
        if q and b==c==0:
            assert h['cells'][a][h['cols'].index(text((d,r)))]==text(moved)
    orbits.add(frozenset(orb))
assert sorted(map(len,orbits))==[1]*8+[4,4]
classes = {frozenset(mul(mul(inv(y),x),y) for y in T) for x in T}
assert len(classes)==len(orbits)==10
print(len(classes), sorted(map(len,orbits)))
