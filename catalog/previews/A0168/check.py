from pathlib import Path
import json
p = Path(__file__).resolve().parent
s = (p.parents[2] / 'agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-11_philosophy-science-epistemology.md').read_text(encoding="utf-8-sig").splitlines()
assert "p/¬p" in s[32]
starts = [{True, False}, {True}]
assert [w & {True} for w in starts] == [{True}, {True}]
assert [all(w) for w in starts] == [False, True]
