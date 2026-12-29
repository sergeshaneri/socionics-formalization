from compute import *

assert __debug__
saved = json.loads(Path('result.json').read_text(encoding='utf8'))
assert compute()==saved
types,labels,P,names,C = read()
A=list(automorphisms(P))
assert len(A)==len(set(g for g,t in A))==1024
for g,t in A:
    for i,p in enumerate(P):
        assert all(g[8+p[f]]==8+P[t[i]][g[f]] for f in range(8))
assert len({tuple(r['pole']) for r in saved['rows']})==23

def verify(h,H):
    assert len(H)==h['order'] and h['RC']==4
    for key,(a,b) in h['examples'].items():
        assert len(a) in (2,4)
        assert tuple(map(int,key.split(',')))==(sum(x<8 for x in a),sum(x>=8 for x in a))
        mismatches = [{i for i,x in enumerate(a) if g[x]!=b[i]} for g in H]
        assert all(mismatches) and all({i} in mismatches for i in range(len(a)))
    assert '2,2' in h['examples']

verify(saved['full'],[g for g,t in A])
for r in saved['rows']:
    pole=set(map(types.index,r['pole']))
    for mode in ('fixed','unordered'):
        H=[]
        for g,t in A:
            image={t[i] for i in pole}
            if image==pole or (mode=='unordered' and image.isdisjoint(pole)):
                H.append(g)
        verify(r[mode],H)

# Independent enumeration for arity four on the full group.
# Canonicalize restrictions of permutations by fixing the first three entries.
def direct(H):
    cnt=Counter()
    for S in combinations(range(16),3):
        blocks=[[g for g in H if all(g[z]==z for z in S if z!=i)] for i in S]
        joint=[g for g in blocks[0] if g[S[0]]==S[0]]
        for x in set(range(16))-set(S):
            possible=set.intersection(*[{g[x] for g in block} for block in blocks])
            for y in possible-{g[x] for g in joint}:
                f=sum(z<8 for z in S+(x,))
                cnt[f'{f},{4-f}']+=1
    return dict(cnt)
assert direct([g for g,t in A])=={'4,0':64,'0,4':64,'2,2':2304}
print('OK: 1024 automorphisms, 60 stabilizer runs, all certificates and direct arity-4 count')
for r in saved['rows']:
    j=r['j']
    for mode in ('fixed','unordered'):
        c=r[mode]['counts']
        mixed=j in (2,3,6,7,8,9,12,13)
        assert c.get('4,0',0)==c.get('0,4',0)==(0 if mixed else 64)
        assert c['2,2']==((1280 if mixed else 256 if j in (1,15) else 768 if j in (5,11) else 2304 if j==14 else 2816) if mode=='fixed' else (1536 if mixed else 256 if j in (1,5,11,15) else 2304))
        if mixed:
            assert (c['2,0'],c['0,2'])==((360,72) if r['system']=='R' else (72,360))
for H,expected in [([g for g,t in A],[4,4,4,4,0]),
                   ([g for g,t in A if mul(C[3],t)==C[3]],[1,1,1,2,0])]:
    assert [sum(all(g[x]==y for i,(x,y) in enumerate(zip([0,1,8,9],[0,1,8,13])) if i!=k)
                for g in H) for k in range(5)]==expected
print('OK: report table and example')
