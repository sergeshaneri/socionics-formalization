from pathlib import Path
import json
p = Path(__file__).resolve().parent
s = (p.parents[2] / 'agent-researches/vospolnenie_issledovaniy_2026-12-13/Другие_версии/Pasted markdown(1).md').read_text(encoding="utf-8-sig").splitlines()
import re
m=(p.parents[2]/"sources/primary/markdown таблицы.md").read_text(encoding="utf8").splitlines()
models={row[0]:row[1:] for line in m[5:24] if (row:=re.findall("[А-Я]+",line))}
assert len(models)==16
cycle,grid=json.loads((p/"content.json").read_text(encoding="utf8"))["figures"]
pairs=[tuple(map(int,label.split(" и "))) for label in cycle["labels"]]
assert pairs==[(3,5),(4,6),(1,7),(2,8)]
assert sorted(x for pair in pairs for x in pair)==list(range(1,9))
for v in models.values():
    assert len(set(v))==8
    for x,y in pairs: assert v[x-1][1]==v[y-1][1]
assert grid["rows"]==["ИЛЭ","ЭИЭ","СЭЭ","ЛСЭ"]
rows=[[models[t][pair[j%2]-1] for pair in pairs] for j,t in enumerate(grid["rows"])]
assert grid["cells"]==rows
assert [v[-1] for v in rows]==[v[0] for v in rows[1:]+rows[:1]]==["БЛ","ЧИ","БЭ","ЧС"]
assert 4*2*16==16*8
