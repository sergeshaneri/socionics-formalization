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
rows=[[c.strip() for c in l.replace('\\','').replace('*','').split('|')[1:-1]] for l in (d/'source_tables.md').read_text('utf8').splitlines() if l.startswith('|')]
def table(title,n):
    return {r[0]:r[1:] for r in rows if len(r)==n+1 and r[0] and r[0]!=title and not r[0].startswith(':') and (title=='ИТО' or (len(r[0])==3 and (n==16 or r[1] in ('ЧИ','БИ','ЧЛ','БЛ','ЧС','БС','ЧЭ','БЭ')))) and (title!='ИТО' or r[1].isdigit())}
M=table('ТИМ',8); T=table('ТИМ',16); I=table('ИТО',8)
assert len(M)==len(T)==len(I)==16
F=tuple(range(1,9))
order=[int(c[0]) for c in next(r for r in rows if r[0]=='ИТО')[1:]]
G={tuple(int(row[order.index(i)]) for i in F):name for name,row in I.items()}
P={t:tuple(m.index(a)+1 for a in M['ИЛЭ']) for t,m in M.items()}
assert set(P.values())==set(G) and len(G)==16
def mul(g,h):return tuple(g[i-1] for i in h)
assert all(mul(g,h) in G for g in G for h in G)
J=json.loads((d/'verification_result.json').read_text('utf8'))
assert J['G_order']==16 and J['types_and_relations']=={t:G[g] for t,g in P.items()}
assert sorted(G[g] for g in G if g[0]==1)==J['K_Stab1']
assert G[mul(P['ЭСЭ'],mul(P['ИЭЭ'],P['ЭСЭ']))]=='Деловые'
labels=list(ET.parse(fig/'socionics_group_actions.svg').getroot().itertext())
assert [s for s in labels if s.isdigit()][-16:]==list('1234567813572468')
for key,col in [('H_D',4),('H_I',14)]:
    S=J['subgroups'][key]; H={P[t] for t in T if T[t][col]=='1'}
    assert len(H)==8 and sorted(G[g] for g in H)==S['elements']
    assert all(mul(g,g)==F and mul(g,h)==mul(h,g) in H for g in H for h in H)
    B={frozenset(mul(h,g) for h in H) for g in G}
    assert sorted(map(len,B))==S['type_orbit_sizes']==[8,8]
    assert sorted(t for t in P if P[t] in H)==S['positive_types']
    for j in (0,1):
        names=[t for t in P if (P[t] in H)==(j==0)]
        start=(0 if col==4 else 16)+8*j
        assert names==[s for s in labels if s in P][start:start+8]
    O=sorted({tuple(sorted({h[i] for h in H})) for i in range(8)})
    assert list(map(list,O))==S['function_orbits']
    assert sorted(G[g] for g in H if g[0]==1)==S['Stab1']
    assert [sorted(G[g] for g in H if all(g[i-1]==i for i in o)) for o in O]==S['kernels_on_orbits']
    assert all(tuple(sorted(g[i-1] for i in o)) in O for g in G for o in O)
for f in json.loads(Path(__file__).with_name('content.json').read_text('utf8'))['figures']:
    if f['kind']=='matrix':assert f['cells']==[list(map(str,P[n])) for n in f['rows']]
    if f['kind']=='permutation':assert f['mapping']==[i-1 for i in P[f['right']]]
with zipfile.ZipFile(bundle.with_suffix('.zip')) as z:
    assert z.testzip() is None
    members=[i for i in z.infolist() if not i.is_dir()]
    assert len(members)==10
    for i in members:
        name=i.filename if i.flag_bits&2048 else i.filename.encode('cp437').decode('utf8')
        assert z.read(i)==(bundle/name).read_bytes()
