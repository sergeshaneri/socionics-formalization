from pathlib import Path
from itertools import product
import json, zipfile, xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[3]/'agent-researches'
bundle=root/'Действия_группы_ИТО_статья_схемы_проверка'
d=bundle/'socionics_actions'
fig=d/'figures'
article=d/'Статья_два_действия_группы_ИТО.md'
V=list(product((-1,1),repeat=3))
for b in (False,True):
    G=set()
    for i,j,k in product((0,1),repeat=3):
        perm=[]
        for x,y,z in V:
            if b:
                if i:x,y=y,x
                if j:x,y=-x,-y
            else:
                if i:x=-x
                if j:y=-y
            perm.append((x,y,-z if k else z))
        G.add(tuple(perm))
    assert len(G)==8
    for i,(x,y,z) in enumerate(V):
        assert {g[i] for g in G}=={v for v in V if not b or v[0]*v[1]==x*y}
svg=ET.parse(fig/'prism_orbits.svg')
assert len(svg.findall('.//{*}line'))==24
dots={(float(e.get('cx')),float(e.get('cy'))):e.get('fill').lower() for e in svg.findall('.//{*}circle') if float(e.get('r'))<6}
assert len(dots)==16
for cx in [410,1137]:
    for x,y,z in V:
        assert dots[cx+80*(x-y),540+43*(x+y)-139*((z+1)//2)]==('#b79bf0' if cx==410 or x*y==1 else '#8ddacc')
