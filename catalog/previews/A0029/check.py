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
f=archive(29); new=json.loads(f['results-new.json'])
assert f[paths[28].name]==paths[28].read_bytes() and all(b[n]==f[n] for n in ['results.json','source-tables.md'])
grid=[re.findall('[А-Я]{3}',s) for s in f['stimulus-source.md'].decode().splitlines() if s.startswith('|') and len(re.findall('[А-Я]{3}',s))==4][:4]
assert grid==new['coordinate_grid']
xy={x:(i,j) for i,row in enumerate(grid) for j,x in enumerate(row)}
assert set(xy)==set(models) and len(new['rules'])==4
for rule in new['rules']:
    choices=[]; signs=[]; e=rule['eps']
    for tr in rule['transitions']:
        x=tr['from'];y=succ[x];e=coords[x][0];i,j=xy[x];u,v=xy[y];delta=(v-j)%4
        assert tr['to']==y and (u-i)%4==e%4 and tr['quadra_step']==e and tr['stimulus_step_mod4']==delta in (0,2)
        m,=[seq[x,t][-1] for t in (1,-1) if seq[x,t][-1]['layer']==1]
        assert m['aspect']==tr['mental_over_aspect'] and m['sign']==tr['mental_sign']==-e==tr['crossing_plus_rule'] and tr['crossing_mental_rule']==1
        choices.append([0] if delta==0 else [-2,2]);signs.append(-e)
    assert rule['mental_exponent']==len(signs)==4 and rule['plus_exponent']==sum(signs)
    lifts={tuple(w):(e,sum(w)//4) for w in itertools.product(*choices)}
    assert len(lifts)==4 and lifts=={tuple(a['stimulus_steps']):tuple(a['winding']) for a in rule['minimal_coordinate_lifts']}
print('OK',len(seen),len(words))
