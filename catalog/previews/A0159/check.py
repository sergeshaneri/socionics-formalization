from pathlib import Path
import json
p = Path(__file__).resolve().parent
s = (p.parents[2] / 'agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-04_semantics-semiotics-socionics.md').read_text(encoding="utf-8-sig").splitlines()
import re
a,b,R = [list(map(int,re.findall('[01]',line))) for line in s[70:73]]
assert len(R)==4 and a==[1,0] and b==[0,1]
def pair(x,y):
    return sum(x[i]*R[2*i+j]*y[j] for i in range(2) for j in range(2))
f=json.loads((p/"content.json").read_text(encoding="utf8"))["figures"][0]
assert [[str(pair(x,y)) for y in (a,b)] for x in (a,b)]==f["cells"]
assert (pair(a,b),pair(b,a))==(1,0)
assert '221' in s[26]
