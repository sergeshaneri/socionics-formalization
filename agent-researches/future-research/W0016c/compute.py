"""Python 3.10+, standard library. Run from this directory."""
import json
from itertools import permutations, combinations
from pathlib import Path
from collections import Counter
from functools import cache

def read():
    rows = [[s.strip() for s in line.replace(r'\*','').strip().split('|')[1:-1]]
            for line in Path('input.md').read_text(encoding='utf8').splitlines() if line.startswith('|')]
    a = {r[0]:r[1:] for r in rows if len(r)==9 and len(r[0])==3 and r[0]!='ТИМ'}
    b = {r[0]:list(map(int,r[1:])) for r in rows if len(r)==17 and r[1] in ('0','1')}
    names = next(r[1:] for r in rows if len(r)==17 and r[0]=='ТИМ')
    assert set(a)==set(b) and len(a)==16 and next(iter(a))=='ИЛЭ'
    labels = a['ИЛЭ']
    models = [tuple(labels.index(z) for z in v) for v in a.values()]
    cols = list(zip(*(b[t] for t in a)))
    assert all(sum(x*y for x,y in zip(c,d))==4 for c,d in combinations(cols[1:],2))
    assert all(sum(c)==8 for c in cols[1:])
    return list(a),labels,models,names,cols

def mul(a,b):
    return tuple(a[i] for i in b)

def inv(p):
    return tuple(p.index(i) for i in range(len(p)))

def automorphisms(P):
    idx = {p:i for i,p in enumerate(P)}
    assert len(idx)==16 and all(mul(p,q) in idx for p in P for q in P)
    for f in permutations(range(8)):
        u = inv(f)
        if all(mul(mul(f,p),u) in idx for p in P):
            for q in P:
                a = mul(q,f)
                yield f+tuple(8+i for i in a),tuple(idx[mul(mul(a,p),u)] for p in P)

def profile(H):
    n = len(H[0])
    maps = [[0]*n for _ in range(n)]
    for j,g in enumerate(H):
        for x,y in enumerate(g):
            maps[x][y] |= 1<<j
    # Keep exactly the sets with strict stabilizer drop on every deletion.
    level = {(): (1<<len(H))-1}
    witnesses, counts, sizes = {},Counter(),[]
    while level:
        sizes.append(len(level))
        nxt = {}
        for S,h in level.items():
            for x in range(S[-1]+1 if S else 0,n):
                T = S+(x,)
                parents = [T[:i]+T[i+1:] for i in range(len(T))]
                k = h & maps[x][x]
                if all(U in level and level[U]!=k for U in parents):
                    nxt[T] = k
        for S,h in nxt.items():
            drops = [level[S[:i]+S[i+1:]] for i in range(len(S))]
            for x,row in enumerate(maps):
                if x in S: continue
                for y,m in enumerate(row):
                    if m and not m&h and all(m&d for d in drops):
                        f = sum(z<8 for z in S+(x,))
                        key = f'{f},{len(S)+1-f}'
                        counts[key]+=1
                        witnesses.setdefault(key,[list(S)+[x],list(S)+[y]])
        level = nxt
    return dict(order=len(H),RC=max([2]+[len(w[0]) for w in witnesses.values()]),
                independent=sizes,counts=dict(counts),examples=witnesses)

def compute():
    types,labels,P,names,C = read()
    I = [P.index(inv(p)) for p in P]
    A = list(automorphisms(P))
    @cache
    def run(H):
        return profile(H)
    out = dict(types=types,points=list(range(1,9))+labels,inversion=I,
               full=run(tuple(g for g,t in A)),rows=[])
    for j in range(1,16):
        for sys,c in [('R',C[j]),('TM',tuple(C[j][i] for i in I))]:
            r = dict(system=sys,j=j,source_column=names[j],pole=[types[i] for i,z in enumerate(c) if z])
            for mode in ['fixed','unordered']:
                H = tuple(g for g,t in A if mul(c,t)==c or
                          (mode=='unordered' and all(c[i]!=c[v] for i,v in enumerate(t))))
                r[mode] = run(H)
            out['rows'].append(r)
    return out

if __name__=='__main__':
    print(json.dumps(compute(),ensure_ascii=False,indent=2))
