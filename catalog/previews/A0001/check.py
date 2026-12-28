from pathlib import Path
import re,json
from itertools import product
here=Path(__file__).resolve().parent
root=here.parents[2]
fig=json.loads((here/'content.json').read_text('utf8'))['figures']
v=list(product('01',repeat=3))
p=[(a+b,a+c) for a,b,c in v]
assert len(set(p))==8
assert fig[0]['cells']==[[str(p.count((a,b))) for b in fig[0]['cols']] for a in fig[0]['rows']]
assert {p.count(x) for x in p}=={1} and {sum(x==a for x,y in p) for a,b in p}=={2}
assert fig[1]['values']==[1,2]

print(here.name, 'OK')
