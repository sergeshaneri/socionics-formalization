from pathlib import Path
import json, re
root=Path(__file__).resolve().parents[3]
lines=(root/'sources/primary/markdown таблицы.md').read_text(encoding='utf8').splitlines()
def row(n):
    return [s.strip() for s in lines[n-1].replace(chr(92),'').replace('*','').split('|')[1:-1]]
M={t:m for t,*m in map(row,range(6,25)) if t}
T={t:[None,*map(int,v)] for t,*v in map(row,range(28,44))}
assert len(M)==16 and M.keys()==T.keys()
def carrier(start):
    return {k if start==49 else int(re.search('[0-9]',k)[0]):[None,*[int(x=='+') for x in v]] for k,*v in map(row,range(start,start+8))}
I,F=carrier(49),carrier(62)
def bits(v,*cols):return [v[i] for i in cols]
import gzip,hashlib,itertools
u=root/'audits/jung-basis-construction'
def get(n):return json.loads((u/(n+'.json')).read_bytes())
for n,h in get('manifest').items():
    b=(u/n).read_bytes();assert len(b)==h['bytes'] and hashlib.sha256(b).hexdigest()==h['sha256']
a=get('inputs');s=get('summary');order=s['aspect_order']
assert a['aspects']=={k:bits(v,2,7,4) for k,v in I.items()}
assert a['functions']=={str(k):bits(v,2,7,4) for k,v in F.items()}
lookup={tuple(bits(v,2,7,4)):k for k,v in F.items()}
constructed={}
for v,n,i,l in itertools.product(range(2),repeat=4):
    constructed[v,n,i,l]=[lookup[x==v,y==n,z==(i if y else l)] for x,y,z in [a['aspects'][k] for k in order]]
seen=set();ok={}
with gzip.open(u/'candidates.jsonl.gz') as stream:
    for line in stream:
        rec=json.loads(line);p=tuple(rec['images']);assert sorted(p)==list(range(1,9)) and p not in seen;seen.add(p)
        m=dict(zip(order,p));profile=[]
        for c,domain in [(2,order),(7,order),(4,[k for k in order if I[k][7]]),(4,[k for k in order if not I[k][7]])]:
            pos={f for f in F if F[f][c]}
            group=[{m[k] for k in domain if I[k][c]==b} for b in [0,1]]
            if group[1]<=pos and group[0].isdisjoint(pos):profile.append(1)
            elif group[0]<=pos and group[1].isdisjoint(pos):profile.append(0)
            else:break
        assert rec['profile']==(profile if len(profile)==4 else None)
        if len(profile)==4:
            assert tuple(profile) not in ok;ok[tuple(profile)]=list(p)
assert len(seen)==s['examined']==40320 and len(ok)==s['accepted']==16
assert constructed==ok=={tuple(d['profile']):d['images'] for d in s['profiles'] if d['solutions']==1}
for t,m in M.items():assert constructed[tuple(bits(T[t],2,15,4,8))]==[m.index(k)+1 for k in order]
