from itertools import permutations
from pathlib import Path
import re, json, sys

def lines(name):
    return next(Path('input').glob(name+'*')).read_text().splitlines()
def table(first):
    rows=[re.sub(r'[\\* ]','',s).split('|')[1:-1] for s in lines('markdown')[first-1:24 if first==6 else 43]]
    return {t:v for t,*v in rows if t}
def inv(p):
    return tuple(p.index(i) for i in range(8))
def mul(p,q):
    return tuple(p[i] for i in q)
def sign(i,x):
    return (-1)**(bin(i&x).count('1'))
def j(h,x):
    return x^int((x&6)==6)^int(sign(h,x)<0)
def prod(x,y):
    return x^y^int(bool(x&4 and y&2))
def edges(v):
    return {tuple(sorted(t)) for t in zip(v[::2],v[1::2])}
T=range(16)
H=range(0,16,2)
I=(4,12,6,14)
models=table(6)
bits={k:list(map(int,v)) for k,v in table(28).items()}
names={sum((1-b[c])*w for w,c in zip((8,4,2,1),(1,4,14,2))):k for k,b in bits.items()}
A=models['ИЛЭ']
p=[inv(tuple(A.index(a) for a in models[names[x]])) for x in T]
assert len(set(p))==16 and all(mul(p[x],p[y])==p[prod(x,y)] for x in T for y in T)
assert all(p[j(0,x)]==inv(p[x]) for x in T)
arp=lines('spisok')
def blocks(n):
    l,r=arp[n-1].split('→')
    return [A.index(a) for a in re.findall('[ЧБ][ИЛСЭ]',l)],[int(a)-1 for a in re.findall('[1-8]',r)]
def colors(l):
    return tuple(l.index(a)//2 for a in range(8))
r,s=map(colors,blocks(157))
assert tuple(map(colors,blocks(160)))==(tuple(-i%4 for i in r),s)
assert r==s
match={}
for i,start,end in [(4,122,133),(12,138,143),(14,148,152)]:
    rows=[tuple(map(edges,blocks(n))) for n in range(start,end+1) if '→' in arp[n-1]]
    for b in (1,0):
        m=len(rows)//2
        match[i,b]=rows[(1-b)*m:(2-b)*m]
def image(u,E):
    return {tuple(sorted((u[a],u[b]))) for a,b in E}
def decode(u):
    v={}
    for i in (4,12,14):
        hits=[b for b in (0,1) if all(image(u,E)==F for E,F in match[i,b])]
        v[i],=hits
    phase=s[u[0]]
    sigma,=[w for w in (-1,1) if all(s[u[a]]==(phase+w*r[a])%4 for a in range(8))]
    v[6]=(sigma+1)//2
    return ''.join(str(v[i]) for i in I),phase
def run():
    out={}
    rows=[]
    for x,u in enumerate(p):
        code,k=decode(u)
        assert code==''.join(str(bits[names[x]][c]) for c in (4,5,10,11))
        assert code==''.join(str(int(sign(i,x)>0)) for i in I)
        assert decode(inv(u))==(code,(-sign(6,x)*k)%4)
        rows.append([x,names[x],code,k,j(0,x),decode(inv(u))[1]])
    out['x_name_DPCQ_phase_inverse_inversePhase']=rows
    out['transposed_matchings']={str(i)+str(b):[next((n for n,(G,K) in enumerate(L) if (G,K)==(F,E)),None) for E,F in L] for (i,b),L in match.items()}
    tr=dict(zip('Ne Ni Te Ti Se Si Fe Fi'.split(),'ЧИ БИ ЧЛ БЛ ЧС БС ЧЭ БЭ'.split()))
    tm=lines('tencer')
    M={i:[sign(i,x) for x in T] for i in H}
    for i,n in zip((1,9,5,13,7,15,3,11),range(43,184,20)):
        l,t=tm[n-1].split('→')
        pair=''.join(re.findall('[1-8]',l))
        group={tr[a] for a in re.findall('[NTSF][ei]',t)}
        def column(pair):
            return [2*int(all(models[names[x]][int(a)-1] in group for a in pair))-1 for x in T]
        M[i]=column({13:'28',15:'46'}.get(i,pair))
        assert M[i]==[sign(i,j(0,x)) for x in T]
        out['tm'+str(i)]=[n,pair,column(pair).count(1),M[i]]
    out['products']={i:[[a,a^i] for a in range(1,16,2) if a<(a^i) and all(M[a][x]*M[a^i][x]==sign(i,x) for x in T)] for i in I}
    # Signed action via transition, scaled by two
    def B(i,k):
        return 2*int(i==k) if i%2==0 else (0 if (i^k)&9 else (-1 if (i^k)==6 else 1))
    for t in I:
        assert all(B(i^t,k)==B(i,k^t) for i in T for k in T)
    normal=[]
    for f in permutations(range(8)):
        g=inv(f)
        v=[mul(mul(f,u),g) for u in p]
        if set(v)==set(p):
            normal.append((f,[p.index(u) for u in v]))
    out['normalizer']=len(normal)
    for h in H:
        J=[j(h,x) for x in T]
        assert all(decode(p[J[x]])[0]==decode(p[x])[0] for x in T)
        assert all(J[prod(x,y)]==prod(J[y],J[x]) for x in T for y in T)
        assert all(sign(i,J[x])==M[i^(h if i%2 else 0)][x] for i in T for x in T)
        lifts=[f for f,v in normal if all(v[j(0,x)]==J[x] for x in T)]
        out['h'+str(h)]={'lifts':lifts,'phase_changes':[x for x in T if rows[x][3]!=rows[J[x]][3]],'J':J}
        detail=[]
        for f in lifts:
            assert all((image(f,F),image(f,E)) in L for L in match.values() for E,F in L)
            c=tuple(r[inv(f)[a]] for a in range(8))
            color=tuple(a%4 for a in range(8)) if h>=8 else r
            w,=[w for w in (-1,1) if all(c[a]==(c[0]+w*color[a])%4 for a in range(8))]
            assert all((color[u[a]]-color[u[0]])%4==sign(6,x)*color[a]%4 for x,u in enumerate(p) for a in range(8))
            detail.append([c,w])
        out['h'+str(h)]['transported_colors_and_sign']=detail
    # Conditional observations on both sorts, including a deliberately mismatched cycle.
    def distinguish(obs):
        return ''.join(k for i,k in zip(I,'DPCQ') if all(obs[x]!=obs[y] or sign(i,x)==sign(i,y) for x in T for y in T))
    probes=[]
    for a in range(8):
        for b in range(a+1,8):
            records=[]
            for U in (p,list(map(inv,p))):
                pairs=[(u[a],u[b]) for u in U]
                blocks2=[(s[i],s[k]) for i,k in pairs]
                records.append([distinguish(o) for o in (pairs,list(map(sorted,pairs)),blocks2,list(map(sorted,blocks2)),[(k-i)%4 for i,k in blocks2])])
            assert records[0]==records[1]
            probes.append([a,b,*records])
    out['probes']=probes
    out['mixed_cycle']=[x for x,u in enumerate(p) if all((u[a]-u[0])%4==w*r[a]%4 for w in [sign(6,x)] for a in range(8))]
    # W0016 using p rather than P: all a=q f, tau(x)=q*v(x)
    for i in I:
        groups=[[],[]]
        for f,v in normal:
            for q in T:
                if all(sign(i,prod(q,v[x]))==sign(i,q)*sign(i,x) for x in T):
                    a=mul(p[q],f)
                    for k in (0,1):
                        if k or sign(i,q)==1:
                            groups[k].append((f,a))
        out['groups'+str(i)]=list(map(len,groups))
        for h in H:
            for u in out['h'+str(h)]['lifts']:
                def conj(f):
                    return mul(mul(u,f),inv(u))
                for group in groups:
                    assert {(conj(a),conj(f)) for f,a in group}==set(group)
    return out
if __name__=='__main__':
    Path(sys.argv[1]).write_text(json.dumps(run(),ensure_ascii=False,indent=2)+'\n')
