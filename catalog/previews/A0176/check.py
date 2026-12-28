from pathlib import Path
import json, zipfile
folder = Path(__file__).resolve().parent
root = folder.parents[2]
paths = {x['id']: root/x['source_files'][0]['path'] for x in json.loads((root/'catalog/registry.json').read_text('utf8'))['artifacts'] if x['id'] in ('A0071','A0187','A0196','A0197','A0220')}
raw = paths['A0220'].read_bytes()
if folder.name in ('A0071','A0197'):
    assert paths['A0071'].read_bytes()==paths['A0197'].read_bytes()
if folder.name=='A0187':
    with zipfile.ZipFile(paths['A0187']) as z:
        assert z.testzip() is None and z.read('source_tables.md')==raw
        for ext,k in [('md','A0196'),('pdf','A0197')]:
            member=next(n for n in z.namelist() if 'E8_' in n and n.endswith('.'+ext))
            assert (z.read(member)==paths[k].read_bytes()) == (ext=='md')
rows=[[v.strip() for v in l.strip().strip('|').split('|')] for l in raw.decode().replace('\\','').replace('*','').splitlines() if l.startswith('|')]
M={u:v for u,*v in rows if len(v)==8 and v[0] in ('ЧИ','БС','ЧЭ','БЛ','ЧЛ','БЭ','ЧС','БИ')}
T={u:list(map(int,v)) for u,*v in rows if len(v)==16 and v[0]=='1'}
F='12345678'
order=''.join(v[0] for u,*vs in rows if u=='ИТО' for v in vs)
assert order=='15628437'
P={u:''.join(v[order.index(i)] for i in F) for u,*v in rows if len(v)==8 and sorted(v)==list(F)}
G=set(P.values())
A={u:''.join(str(v.index(i)+1) for i in M['ИЛЭ']) for u,v in M.items()}
assert len(G)==len(A)==len(T)==16 and set(A.values())==G
assert A['ЭИЭ']==P['Прием Заказа']=='85674123'
def mul(g,h): return ''.join(g[int(i)-1] for i in h)
def img(g,B): return ''.join(sorted(mul(g,B)))
e,d,m,s,r,b,t=[P[u] for u in ('Тождество','Дуальность','Зеркальные','Суперэго','Родственные','Деловые','Передача Контроля')]
assert (d,m,s,r,b,t)==('56781234','21436587','34127856','14325876','32147658','23416785')
assert mul(m,r)==t and mul(r,m)=='41238567' and mul(t,t)==s
assert {mul(g,h) for g in G for h in G}==G
D,I=[{mul(x,mul(y,z)) for x in (e,d) for y in (e,s) for z in (e,w)} for w in (m,r)]
for H,col in [(D,4),(I,14)]:
    assert len(H)==8 and all(mul(g,g)==e and mul(g,h) in H for g in H for h in H)
    for u,h in A.items():
        assert {mul(g,h) for g in H}=={A[v] for v in T if T[u][col]==T[v][col]}
for i in F:
    B='1357' if i in '1357' else '2468'
    assert {mul(g,i) for g in D}==set(F) and {mul(g,i) for g in I}==set(B)
    assert {g for g in G if mul(g,i)==i}=={e,r if i in '1357' else b}
assert D&I=={g for g in G if all(mul(g,h)==mul(h,g) for h in G)}=={e,d,s,mul(d,s)}
for u,g in A.items():
    assert T[u][10]==(T[u][4]==T[u][14])==((int(g[1])-int(g[0]))%4==1)
    for v,h in A.items():
        k=mul(h,''.join(str(g.index(i)+1) for i in F))
        for B,c in [('1234',15),('1357',14),('1368',1)]:
            assert img(k,B)==(B if T[u][c]==T[v][c] else ''.join(i for i in F if i not in B))
print(folder.name,'OK')
