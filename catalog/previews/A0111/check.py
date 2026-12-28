from pathlib import Path
from hashlib import sha256
import json, re, zipfile, itertools
root=Path(__file__).resolve().parents[3]
paths={int(x['id'][1:]):root/x['source_files'][0]['path'] for x in json.loads((root/'catalog/registry.json').read_text('utf8'))['artifacts'] if x['id'] in 'A0024 A0025 A0026 A0028 A0029 A0111 A0200'.split()}
def archive(k):
    with zipfile.ZipFile(paths[k]) as z:
        assert z.testzip() is None
        files={Path(n).name:z.read(n) for n in z.namelist()}
        sums={s.split()[1]:s.split()[0] for s in files['SHA256SUMS.txt'].decode().splitlines()}
        assert sums=={n:sha256(b).hexdigest() for n,b in files.items() if n!='SHA256SUMS.txt'}
        return files
b=archive(111)
d=json.loads(b['results.json'])
rows=[re.findall('[А-Я]+|[01]',l) for l in b['source-tables.md'].decode().splitlines() if l.startswith('|')]
models={r[0]:r[1:] for r in rows if len(r)==9 and len(r[0])==3 and r[0]!='ТИМ' and not r[1].isdigit()}
traits={r[0]:r[1:] for r in rows if len(r)==17 and r[0] in models}
assert len(models)==len(traits)==16
steps=[(3,5),(4,6),(1,7),(2,8)]
seq={}; coords={}
for x,row in models.items():
    c='СЭИЛ'.index(row[2][1]); e,q=[2*int(traits[x][j])-1 for j in [10,11]]
    coords[x]=(e,q,c)
    assert d['coordinates'][x]==dict(eps=e,q=q,c=c)
    for tau in [1,-1]:
        seg=[]
        for h,pair in enumerate(steps):
            pos,=[j for j in pair if (row[j-1] in ['ЧС','БЭ','ЧИ','БЛ'])==(tau==1)]
            a=row[pos-1]; s=q if a[0]=='Ч' else -q; l=1 if pos<=4 else -1
            assert 'СЭИЛ'.index(a[1])==(c+e*h)%4 and s==q*tau*(-1)**(c+h) and l==e*q*tau*(-1)**c
            seg.append(dict(aspect=a,sign=s,layer=l,position=pos))
        seq[x,tau]=seg
succ={}
for x,(e,q,c) in coords.items():
    for key,n in [('aspect',4),('aspect_sign',2),('aspect_layer',2),('aspect_sign_layer',1)]:
        got=[]
        for y in models:
            pairs=[(seq[x,t][-1],seq[y,t][0]) for t in (1,-1)]
            if all(u['aspect']==v['aspect'] and ('sign' not in key or u['sign']==v['sign']) and ('layer' not in key or u['layer']!=v['layer']) for u,v in pairs):got.append(y)
        assert len(got)==n and got==d['candidates'][x][key]
    succ[x],=got
    assert coords[succ[x]]==(e,q,(c-e)%4)
assert len(set(coords.values()))==16
seen=set(); words=[]
for obj in d['sequences']:
    r=obj['ring']; t=obj['tau']; assert len(set(r))==4 and [succ[x] for x in r]==r[1:]+r[:1]
    assert obj['segments']==[seq[x,t] for x in r]
    seen.update((x,t,h) for x in r for h in range(4))
    words.append([v['aspect']+('+' if v['sign']==1 else '−') for x in r for v in seq[x,t]])
assert len(seen)==128 and len(words)==8
P={x:tuple(row.index(a) for a in models['ИЛЭ']) for x,row in models.items()}
def mul(a,b):return tuple(a[j] for j in b)
O=P['ЭИЭ']; R=P['ЛИИ']; K=P['ИЛИ']; I=P['ИЛЭ']
assert {mul(a,b) for a in P.values() for b in P.values()}==set(P.values())
assert mul(R,R)==mul(K,K)==mul(mul(O,O),mul(O,O))==I and mul(O,O)!=I
assert mul(mul(R,O),R)==mul(O,mul(O,O)) and all(mul(K,p)==mul(p,K) for p in P.values())
right={}
for x,p in P.items():
    assert mul(O,p)==P[succ[x]]
    y,=[y for y in P if mul(p,O)==P[y]]
    if y!=succ[x]:right[x]=[succ[x],y]
assert len(right)==8 and right==d['right_mismatches']
assert b[paths[25].name]==paths[200].read_bytes()
old,new=[paths[k].read_text('utf8').splitlines() for k in (25,200)]
assert len(old)==len(new)==497 and [i for i,(x,y) in enumerate(zip(old,new),1) if x!=y]==list(range(385,394))
assert all([s.strip() for s in x.split('|')]==[s.strip() for s in y.split('|')] for i,(x,y) in enumerate(zip(old,new),1) if i!=386)
assert paths[25].with_suffix('.pdf').read_bytes()!=b[paths[25].with_suffix('.pdf').name]
assert sorted({sum(w) for w in itertools.product((-1,1),repeat=4)})==[-4,-2,0,2,4]
print('OK',len(seen),len(words))
