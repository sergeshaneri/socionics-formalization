from compute import *
import hashlib
assert __debug__
assert hashlib.sha256(Path('audit.md').read_bytes()).hexdigest()=='3c0b26984aef197ab78ced20c9ffcdcc07ae0834e56f758fa67897b646ac649e'
poles=re.findall(r'^\| \+ \| ([^|]+) \|',Path('audit.md').read_text(),re.M)
assert len(poles)==15 and closure({part([t in s.split(', ') for t in M]) for s in poles})==T
assert R==closure(linear(base+[tuple(int(B[t][8]) for t in M)]))
assert len(set(P))==16 and len(G)==33 and G<=R|T
for x in G:
    for row in mul:
        assert all(((x>>k)&1)==((x>>pairs.index(tuple(sorted((row[i],row[j])))))&1) for k,(i,j) in enumerate(pairs))
p=[0,1,12,13,4,5,2,3,6,7,10,11,8,9,14,15]
def swap(a):
    return sum(1<<pairs.index(tuple(sorted((p[i],p[j])))) for k,(i,j) in enumerate(pairs) if a>>k&1)
for A,D in [(R,T),(T,R),(G,G)]:
    assert {swap(x) for x in A}==D
def mobius(S):
    m={0:1}
    for y in sorted(S|{top},key=int.bit_count):
        m[y]=-sum(v for x,v in m.items() if x&y==x)
    return 1+m[top]
def check(L,chi):
    f,r,b,e=stats(L)
    assert e==chi==sum((-1)**i*v for i,v in enumerate(b))
    prev={}
    for i,level in enumerate(L):
        index={a:j for j,a in enumerate(level)}
        if not i:
            prev={a:set() for a in level}
            continue
        rows={a:set() for a in prev}
        cur={}
        for a,j in index.items():
            cur[a]={a[:h]+a[h+1:] for h in range(i+1)} & prev.keys()
            d=set()
            for u in cur[a]:
                rows[u].add(j)
                d ^= prev[u]
            assert not d
        piv={}
        for z in reversed(list(rows.values())):
            while z:
                k=min(z)
                if k not in piv:
                    piv[k]=z
                    break
                z ^= piv[k]
        assert len(piv)==r[i-1]
        prev=cur
seen=set()
for name,S in cases.items():
    for A in [S,closure(S)]:
        if frozenset(A) in seen: continue
        seen.add(frozenset(A))
        assert not {0,top}&A and not any(all(x&y in (x,y) for y in A) for x in A)
        check(chains(A),mobius(A))
    if S!=closure(S):
        K=chains(closure(S))
        check([[a for a in level if not set(a)<=S] for level in K],mobius(closure(S))-mobius(S))
print('OK',len(seen),'distinct posets, relative complexes, ranks, d^2, Euler, permutation and tables')
assert R&T==R&T&G
def maxima(S):
    return {p for p in S if not any(p!=q and p&q==p for q in S)}
assert maxima(R|G)==maxima(R) and maxima(T|G)==maxima(T)
for A in (G,R&T,R&G,T&G):
    assert all(x>>9&1 for x in maxima(A))
assert pairs[9]==(0,10)
