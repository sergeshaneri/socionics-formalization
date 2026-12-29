from calculate import *
from collections import Counter
data=json.loads(Path(sys.argv[1]).read_text())
assert data['normalizer']==64 and not data['mixed_cycle']
assert [data['groups'+str(i)] for i in I]==[[512,1024],[256,512],[512,1024],[256,512]]
assert all(len(pairs)==4 for pairs in data['products'].values())
assert [data['tm'+str(i)][2] for i in range(1,16,2)]==[8]*6+[0,0]
assert all(data['transposed_matchings'][str(i)+str(b)]==[n^(1-b) for n in range(4 if i==4 else 2)] for i in (4,12,14) for b in (0,1))
for h,count,w in zip(H,[4,4,4,12,8,8,8,8],[1,-1,-1,1,-1,1,1,-1]):
    d=data['h'+str(h)]
    assert len(d['phase_changes'])==count
    assert len(d['lifts'])==4
    for f,(c,t) in zip(d['lifts'],d['transported_colors_and_sign']):
        assert w==t and (c[0]==c[6])==(h<8)
        for x in T:
            assert mul(p[d['J'][x]],f)==mul(f,inv(p[x]))
            assert (decode(p[d['J'][x]])[1]-decode(p[x])[1])%4==2*(x in d['phase_changes'])
for a,b,v,z in data['probes']:
    expected=['DPCQ','DP' if A[a][0]==A[b][0] else 'DQ','DC','D','C']
    assert v==z==(expected if (r[a]-r[b])%2 else ['']*5)
assert Counter(row[2] for row in data['x_name_DPCQ_phase_inverse_inversePhase'])==Counter({format(n,'04b'):2 for n in range(16) if bin(n).count('1')%2==0})
print('R0020 OK')
