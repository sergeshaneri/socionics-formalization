from itertools import combinations
for n in [6,16]:
 S={0}
 for i in range(n-1):S|={x^(1<<i) for x in S}
 assert len(S)==2**(n-1)
for subset in combinations(range(15),14):
 assert len({tuple(k==i for i in subset) for k in range(16)})==15
assert len({tuple(k==i for i in range(15)) for k in range(16)})==16
assert [sum((x&k).bit_count()%2 for x in range(16)) for k in range(1,16)]==[8]*15
