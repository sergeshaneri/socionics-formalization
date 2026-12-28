from pathlib import Path
import json
p = Path(__file__).resolve().parent
s = (p.parents[2] / 'agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-06_philosophy-science-epistemology.md').read_text(encoding="utf-8-sig").splitlines()
assert "двух миров" in s[14]
worlds = {1: True, 2: False}
assert not all(worlds.values())
assert [w for w in worlds if worlds[w]] == [1]
