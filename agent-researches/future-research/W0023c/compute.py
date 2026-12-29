from itertools import combinations
from pathlib import Path
import re
X=range(16)
pairs=list(combinations(X,2))
top=(1<<120)-1
def part(v):
    return sum(1<<k for k,(i,j) in enumerate(pairs) if v[i]==v[j])
def closure(S):
    A={top}
    for p in sorted(S):
        A |= {p&q for q in A}
    return A-{0,top}
lines=Path('models.md').read_text().replace('\\','').replace('*','').splitlines()
def table(lines):
    return {a:b for s in lines if s.startswith('|') for a,*b in [[x.strip() for x in s.split('|')[1:-1]]] if a}
M=table(lines[5:24])
B=table(lines[27:43])
assert len(M)==16 and M.keys()==B.keys()
R={part([B[t][j] for t in M]) for j in range(1,16)}
base=[tuple(int(B[t][j]) for t in M) for j in [1,14,4]]
def linear(cols):
    return {part([sum(c[i] for c in ss)%2 for i in X]) for k in range(1,len(cols)+1) for ss in combinations(cols,k)}
C=linear(base)
assert C<=R and len(C)==7
codes=dict(zip('Ne Si Fe Ti Te Fi Se Ni'.split(),'ЧИ БС ЧЭ БЛ ЧЛ БЭ ЧС БИ'.split()))
T=set(C)
for s in Path('tm.md').read_text().splitlines():
    if s.strip() not in ("**1-alpha**","**1-gamma**"): continue
    idx=Path('tm.md').read_text().splitlines().index(s)
    rules=[]
    for line in Path('tm.md').read_text().splitlines()[idx+1:idx+3]:
        pos,aspects=re.findall(r'\*\*([^*]+)\*\*',line)
        rules.append(tuple({v[int(i)-1] for i in pos.split()} <= {codes[a] for a in aspects.split()} for v in M.values()))
    assert rules[0]==rules[1] and sum(rules[0])==8,(s,rules)
    T.add(part(rules[0]))
    if '1-alpha' in s: fourth=rules[0]
T=linear(base+[fourth])
assert len(T)==15
P=[tuple(v.index(a) for a in M['ИЛЭ']) for v in M.values()]
mul=[[P.index(tuple(p[i] for i in q)) for q in P] for p in P]
G=set()
for k in (2,4,8):
    for h in combinations(range(1,16),k-1):
        H=(0,)+h
        if all(mul[i][j] in H for i in H for j in H):
            G.add(part([min(mul[i][j] for j in H) for i in X]))
R,T=closure(R),closure(T)
def chains(S):
    upper={x:[y for y in S if x!=y and x&y==x] for x in S}
    L=[[(x,) for x in sorted(S)]]
    while L[-1]:
        L.append([a+(y,) for a in L[-1] for y in upper[a[-1]]])
    return L[:-1]
cases={'R':R,'T':T,'G':G,'RT':R|T,'RG':R|G,'TG':T|G,'RTG':R|T|G,'R&T':R&T,'R&G':R&G,'T&G':T&G,'R&T&G':R&T&G}
def rank(cols):
    piv={}
    for x in cols:
        while x:
            k=x.bit_length()
            if k not in piv:
                piv[k]=x
                break
            x ^= piv[k]
    return len(piv)
def boundary(L,i):
    ix={s:j for j,s in enumerate(L[i-1])}
    return [sum(1<<ix[f] for f in combinations(s,i) if f in ix) for s in L[i]]
def stats(L):
    f=list(map(len,L))
    r=[0]+[rank(boundary(L,i)) for i in range(1,len(L))]+[0]
    b=[n-r[i]-r[i+1] for i,n in enumerate(f)]
    return f,r[1:-1],b,sum(f[::2])-sum(f[1::2])
def report():
    for name,S in cases.items():
        L=chains(S)
        print(name,stats(L))
        if S!=closure(S):
            K=chains(closure(S))
            print(name+'+',stats(K))
            print(name+' rel',stats([[s for s in l if any(x not in S for x in s)] for l in K]))
if __name__=='__main__': report()
