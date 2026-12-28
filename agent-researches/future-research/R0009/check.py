"""Python 3.10+. Run with --write to rebuild, without arguments to compare."""
import json,sys,csv,io
from pathlib import Path
from itertools import product
from collections import Counter
from hashlib import sha256
if not __debug__: raise RuntimeError("Run without -O")
root=Path(__file__).resolve().parent
D=json.loads((root/'input.json').read_bytes())
M=D['models']
C=D['codes']
Q=range(8)
V=list(product(Q,range(2)))
def B(u,v): return ((u>>1)&1)&v
def mul(x,y):
    u,t=x; v,s=y
    return u^v,t^s^B(u,v)
def inv(x):
    u,t=x
    return u,t^B(u,u)
def comp(p,r): return tuple(p[i] for i in r)
def rev(p): return tuple(p.index(i) for i in range(8))
def table(name,rows):
    out=io.StringIO()
    csv.writer(out,lineterminator='\n').writerows(rows)
    path=root/name
    data=out.getvalue().encode()
    if sys.argv[1:]==['--write']: path.write_bytes(data)
    else: assert path.read_bytes()==data,name
names={}
g={}
ids={}
for k,m in M.items():
    e,n,l,q=C[k]
    x=(4*e+2*(n^l)+q,n)
    names[x]=k
    p=g[x]=tuple(m.index(a) for a in M['ИЛЭ'])
    i=ids[x]=D['relations'][k]['id']
    assert D['coordinates'][str(i)]==[e,e^n,e^n^q,n^l]
    assert D['images'][i]==[j+1 for j in p]
    assert D['A9'][k]==[''.join(map(str,C[k])),m,[j+1 for j in rev(p)]]
assert set(g)==set(V) and len(set(g.values()))==16
back={p:x for x,p in g.items()}
def direct(x,y):return back[comp(g[x],g[y])]
for x,y in product(V,repeat=2):
    assert direct(x,y)==mul(x,y)
    assert D['products'][ids[x]][ids[y]]==ids[mul(x,y)]
    assert g[inv(x)]==rev(g[x])
    assert inv(mul(x,y))==mul(inv(y),inv(x))
bases=[['origin','point','u_edq','t','right_id','left_id','A9_id','right_images']]
for z in V:
    a,h=z
    for x in V:
        u,t=x[0]^a,x[1]^h
        r=direct(x,inv(z)); l=direct(inv(z),x)
        assert r==(u,t^B(u,a)) and l==(u,t^B(a,u))
        assert comp(rev(g[z]),g[x])==g[l]
        assert comp(g[z],rev(g[x]))==g[inv(r)]
        bases.append([names[z],names[x],format(u,'03b'),t,ids[r],ids[l],ids[inv(r)],''.join(str(j+1) for j in g[r])])
        for y in V:
            v,s=y[0]^a,y[1]^h
            assert direct(r,y)==(a^u^v,h^t^s^B(u,v))
            assert direct(r,inv(direct(y,inv(z))))==direct(x,inv(y))
table('bases.csv',bases)
def val(f,u):return (f>>u)&1
def mask(fn):return sum(fn(u)<<u for u in Q)
def move(f,a,left=False):
    return mask(lambda u:val(f,u^a)^val(f,a)^(B(a,u) if left else B(u,a)))
def coc(f):
    return tuple(B(u,v)^val(f,u)^val(f,v)^val(f,u^v) for u,v in product(Q,repeat=2))
F=range(0,256,2)
K={f:coc(f) for f in F}
assert len(set(K.values()))==16
for c in set(K.values()):
    def b(i,j):return c[8*i+j]
    for i,j,k in product(Q,repeat=3):
        assert b(i,j)^b(i^j,k)==b(j,k)^b(i,j^k)
        assert b(i,i)==B(i,i) and b(i,j)^b(j,i)==B(i,j)^B(j,i)
rows=[['f','origin','R','L','class_min_mask','cocycle_rows']]
orb=[['f','cubic','R_min','R_size','L_min','L_size','joint_min','joint_size','tables']]
for f in F:
    cubic=f.bit_count()%2
    R={move(f,a) for a in Q}
    L={move(f,a,True) for a in Q}
    J={move(h,b,True) for h in R for b in Q}
    cs={K[h] for h in J}
    assert len(cs)==(8 if cubic else 1)
    orb.append([f,cubic,min(R),len(R),min(L),len(L),min(J),len(J),len(cs)])
    for z in V:
        a,h=z
        r,l=move(f,a),move(f,a,True)
        assert K[r]==K[l]
        rows.append([f,names[z],r,l,min(j for j in F if K[j]==K[r]),''.join(map(str,K[r]))])
        def point(u):return a^u,h^val(f,a^u)^val(f,a)
        for u in Q:
            assert direct(point(u),inv(z))==(u,val(r,u))
            assert direct(inv(z),point(u))==(u,val(l,u))
            assert move(r,u)==move(f,a^u)
            assert move(l,u,True)==move(f,a^u,True)
            assert move(r,u,True)==move(move(f,u,True),a)
            for v in Q:
                p=direct(direct(point(u),inv(z)),point(v))
                assert p[0]==point(u^v)[0]
                assert p[1]^point(u^v)[1]==K[r][8*u+v]
                det=B(u,v)^B(v,u)
                det=((a>>2)*det)^((u>>2)*(B(a,v)^B(v,a)))^((v>>2)*(B(a,u)^B(u,a)))
                assert K[r][8*u+v]^K[f][8*u+v]==cubic*det
table('sections.csv',rows)
table('orbits.csv',orb)
for i in [2,4,6]:
    print(orb[0][i],Counter(row[i+1] for row in orb[1:] if row[0]==row[i]))
if len(sys.argv)==1 and (root/'SHA256SUMS').exists():
    for line in (root/'SHA256SUMS').read_text().splitlines():
        digest,name=line.split('  ')
        assert sha256((root/name).read_bytes()).hexdigest()==digest,name
print('OK: 16 origins, 128 sections, 131072 products')
