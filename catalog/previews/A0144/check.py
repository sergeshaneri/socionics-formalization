from pathlib import Path
import json
p = Path(__file__).resolve().parent
s = (p.parents[2] / 'agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-20_philosophy-science-epistemology.md').read_text(encoding="utf-8-sig").splitlines()
from itertools import product
assert "инженер" in s[42]
f = json.loads((p/"content.json").read_text(encoding="utf8"))["figures"][0]
w = list(product(range(2),repeat=2))
assert f["rows"] == [str(x)+str(y) for x,y in w]
assert f["cells"] == [["1",str(y),str(x*y)] for x,y in w]
assert [sum(map(int,c)) for c in zip(*f["cells"])] == [4,2,1]
