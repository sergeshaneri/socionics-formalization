"""Cross-check by Gram matrices and the Cartesian product of both flag sets."""
from pathlib import Path
from functools import lru_cache
from collections import Counter
import csv, subprocess, sys, tempfile, shutil
assert __debug__
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
    shutil.copytree(root/'input',Path(tmp)/'input')
    subprocess.run([sys.executable,root/'run.py'],cwd=tmp,check=True)
    for p in (root/'results').glob('*.csv'):
        assert p.read_bytes()==(Path(tmp)/'results'/p.name).read_bytes()
def read(file):
    with open(root/'results'/(file+'.csv')) as f:return list(csv.DictReader(f))
def dec(s):return tuple(int(x,16) for x in s)
T=tuple(range(16))
matrix=read('matrix')
R,M=[[[1-2*v for v in dec(row[k])] for row in matrix] for k in ('Rminus','Mminus')]
groups=read('group')
G=[dec(r['g']) for r in groups]
assert len(set(G))==64 and all(tuple(g[x] for x in h) in G for g in G for h in G)
for g,r in zip(G,groups):
    d=dec(r['dual'])
    assert all(H[g[x]][d[a]]==H[x][a] for H in (R,M) for x in T for a in T)
flags=read('flags')
F=[tuple(map(dec,r['chain'].split('-')))+(T,) for r in flags]
assert len(set(F))==315
for i,f in enumerate(F):
    prev={0}
    for k,U in enumerate(f,1):
        assert len(set(U))==2**k and prev<set(U) and all(x^y in U for x in U for y in U)
        prev=set(U)
    orb={F.index(tuple(tuple(sorted(g[x] for x in U)) for U in f)) for g in G}
    assert [min(orb),len(orb),64//len(orb)]==[int(flags[i][j]) for j in ('orbit','size','stabilizer')]
@lru_cache(None)
def gram(U,W):
    blocks={tuple(sorted(x^u for u in U)) for x in T}
    def ok(H,c):
        return all(sum(H[x][a]*H[y][a] for a in W)==0 for x in c for y in c if x<y)
    return (all(ok(R,c) for c in blocks), sum(ok(M,c) for c in blocks),
            sum(all(R[x][a]==M[x][a] for x in c for a in W) for c in blocks))
pairs=read('pairs')
A={(int(r['F']),int(r['W'])):r for r in pairs}
assert len(A)==len(pairs)==20160
by={r['basis']:r for r in pairs}
assert len(by)==len(A)
for i,f in enumerate(F):
    for j,w in enumerate(F):
        z=[gram(u,v) for u,v in zip(f,w)]
        assert all(t[0] for t in z)==((i,j) in A)
        if (i,j) not in A:continue
        r=A[i,j]
        assert dec(r['TMgood'])==tuple(t[1] for t in z)
        assert dec(r['exact'])==tuple(t[2] for t in z)
        assert int(r['compatible'])==(r['TMgood']=='8421')
        assert int(r['common'])==(flags[i]['commonLevels']=='1111')
        rev=by[r['basis'][::-1]]
        assert (r['bad']=='0000')==bool(int(rev['common']))
        assert r['compatible']==rev['compatible']
        b=dec(r['basis'])
        assert min(tuple(g[x] for x in b) for g in G)==dec(r['orbit'])
        for k,(v,d) in enumerate(zip(b,dec(r['dual']))):
            assert v in f[k] and d in w[k] and all(R[x][d]==(-1 if x==v else 1) for x in b)
            assert dec(r['bad'])[k]==sum(any(M[x][a]!=M[v^x][a] for a in (w[k-1] if k else (0,))) for x in T)
counts=Counter(int(r['F']) for r in pairs if r['compatible']=='1')
assert [counts[i] for i in range(315)]==[int(r['compatiblePairs']) for r in flags]
assert sum(counts.values())==6528
assert len(set(r['orbit'] for r in flags))==24
assert len(set(r['orbit'] for r in pairs if r['compatible']=='1'))==102
print('PASS: regenerated CSV, 64 actions, 315 flags, 99225 pairs, Gram tests, reversal, signs')
