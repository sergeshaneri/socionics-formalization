from pathlib import Path
import json
p = Path(__file__).resolve().parent
s = (p.parents[2] / 'agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-20_semantics-semiotics-socionics.md').read_text(encoding="utf-8-sig").splitlines()
from itertools import product
assert "R_b" in s[19]
f=json.loads((p/"content.json").read_text(encoding="utf8"))["figures"][0]
for row,values in zip(f["rows"], f["cells"], strict=True):
    x,y=map(int,row)
    assert values==[str(y*(1-x)),str(x*(1-x))]
assert set(f["rows"])=={"00","01","10","11"}
