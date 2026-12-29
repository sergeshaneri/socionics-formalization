from itertools import permutations, combinations
from pathlib import Path
from collections import Counter
import csv,re,hashlib
from functools import lru_cache
assert __debug__
out=Path('results')
out.mkdir(exist_ok=True)
def write(name,head,rows):
    with (out/(name+'.csv')).open('w',newline='',encoding='utf8') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(head.split())
        w.writerows(rows)
T=range(16)
E={0,1,8,9}
def dot(a,b):return (a&b).bit_count()%2
def q(x):return int(x&6==6)
J=[x^q(x) for x in T]
src=Path('input/source.md').read_bytes()
assert hashlib.sha256(src).hexdigest()=='216b43d2a5c8d9bdda889c2e0e7fb6a06ca61e5a9ab32f5cd1c2f5a180136ae1'
lines=src.decode().splitlines()
def table(i):
    return {k:v for k,*v in (re.sub(r'[\\* ]','',s).split('|')[1:-1] for s in lines[i:24 if i==5 else 43] if "|" in s)}
models=table(5)
bits=table(27)
names={sum((b[i]=='0')<<k for k,i in enumerate((2,14,4,1))):n for n,b in bits.items()}
P=[tuple(models['ИЛЭ'].index(a) for a in models[names[x]]) for x in T]
assert len(set(P))==16
assert all(tuple(P[x][i] for i in P[J[x]])==tuple(range(8)) for x in T)
R=[[dot(a,x) for a in T] for x in T]
M=[R[J[x]] for x in T]
C=[next(a for a in T if all(R[x][a]==int(bits[names[x]][i]=='0') for x in T)) for i in T]
assert sorted(C)==list(T)
def enc(l):return ''.join(format(x,'x') for x in l)
write('matrix','x name J P Rminus Mminus',[(x,names[x],J[x],enc(P[x]),enc(R[x]),enc(M[x])) for x in T])
print('source masks',C)
def span(b):
    s=[0]
    for v in b:s += [x^v for x in s]
    return tuple(s)
B=[b for b in permutations(range(1,16),4) if len(set(span(b)))==16]
assert len(B)==20160
def dual(b):return tuple(next(a for a in T if [dot(a,x) for x in b]==[int(i==j) for j in range(4)]) for i in range(4))
G=[span(b) for b in B if b[0]==1 and all(q(x)==q(y) for x,y in enumerate(span(b)))]
assert len(G)==64
write('group','g dual',[(enc(g),enc(span(dual((g[1],g[2],g[4],g[8]))))) for g in G])
def flag(b):return tuple(tuple(sorted(span(b[:i]))) for i in range(1,5))
def code(F):return '-'.join(map(enc,F[:3]))
def cos(U):return tuple(sorted({tuple(sorted(x^u for u in U)) for x in T}))
def shift(c):return tuple(sorted(J[x] for x in c))
@lru_cache(None)
def level(U):
    A=cos(U)
    L=tuple(sorted(map(shift,A)))
    same=all(x^y in L[0] for x in L[0] for y in L[0]) and all(tuple(sorted(x^c[0] for x in c))==L[0] for c in L)
    assert same==(1 in U or set(U)<=E)
    assert same==(A==L)
    good=sum(len({tuple(M[x][a]^M[c[0]][a] for x in c) for a in T})==len(U) for c in A)
    assert (good==len(A))==(1 in U or len({x&6 for x in U})<=2)
    return int(same),good
flags=sorted({flag(b) for b in B})
assert len(flags)==315
fid={f:i for i,f in enumerate(flags)}
O={}
for f in flags:
    orb={fid[tuple(tuple(sorted(g[x] for x in U)) for U in f)] for g in G}
    O[fid[f]]=min(orb),len(orb)
assert all(O[o]==(o,s) for o,s in O.values())
@lru_cache(None)
def test(U,W):
    A=cos(U)
    def works(H,c):
        rows=[tuple(H[x][a] for a in W) for x in c]
        return len(set(rows))==len(c)
    assert all(works(R,c) for c in A)
    good=sum(works(M,c) for c in A)
    exact=sum(all(R[x][a]==M[x][a] for x in c for a in W) for c in A)
    return good,exact
@lru_cache(None)
def step(W,v):
    bad=sum(any(M[x][a]!=M[x^v][a] for a in W) for x in T)
    assert all(R[x][a]==R[x^v][a] for x in T for a in W)
    assert bad==(0 if v in E or all(a%2==0 for a in W) else 8)
    return bad
def rep(b):return min(tuple(g[x] for x in b) for g in G)
rows=[]
cnt=Counter()
stats=Counter()
for b in B:
    w=dual(b)
    F,D=flag(b),flag(w)
    mask=span(b).index(1)
    assert mask==sum((a%2)<<i for i,a in enumerate(w))
    ok=all(x in E or a%2==0 for x,a in zip(b,w))
    tests=[test(u,d) for u,d in zip(F,D)]
    assert ok==all(h==16//len(u) for (h,_),u in zip(tests,F))
    bad=[step(d,v) for d,v in zip(((0,),)+D,b)]
    common=all(level(u)[0] for u in F)
    assert (not any(bad))<=ok
    i=fid[F]
    cnt[i]+=ok
    stats[common,ok,not any(bad)]+=1
    rows.append((enc(b),enc(w),i,fid[D],enc(rep(b)),mask,int(ok),int(common),enc(h for h,e in tests),enc(e for h,e in tests),enc(bad)))
assert set(Counter(r[4] for r in rows).values())=={64}
assert all(fid[flag(dual(b))]>=0 for b in B)
assert len({r[2:4] for r in rows})==20160
write('pairs','basis dual F W orbit mask compatible common TMgood exact bad',rows)
write('flags','id chain orbit size stabilizer commonLevels fullTM compatiblePairs',[(i,code(f),*O[i],64//O[i][1],enc(level(u)[0] for u in f),enc(level(u)[1] for u in f),cnt[i]) for i,f in enumerate(flags)])
print(stats,Counter(cnt.values()),len(set(O.values())))
print(Counter((s,cnt[i],all(level(u)[0] for u in flags[i])) for i,(o,s) in O.items() if i==o))
print(Counter(r[10] for r in rows if r[6]), Counter(r[9] for r in rows if r[6]))
print('all full',sum(all(level(u)[1]==16//len(u) for u in f) for f in flags))
