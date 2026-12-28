from pathlib import Path
import json
p = Path(__file__).resolve().parent
s = (p.parents[2] / 'agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-04_philosophy-science-epistemology.md').read_text(encoding="utf-8-sig").splitlines()
from itertools import permutations
from math import prod
assert "8!=40320" in s[120]
f=json.loads((p/"content.json").read_text(encoding="utf8"))["figures"][0]
assert f["values"]==[8-k for k in range(8)]
assert sum(1 for _ in permutations(range(8)))==prod(f["values"])==40320
