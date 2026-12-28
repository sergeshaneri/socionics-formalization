from pathlib import Path
import re
import xml.etree.ElementTree as ET
p=Path(__file__).resolve().parent
lines=(p.parents[2]/"agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-27_fractal-psychology-dynamics.md").read_text(encoding="utf-8").splitlines()
step=int(re.search(r"(\d+) мс/отсчёт",lines[38])[1])
n,points=map(int,re.findall(r"\d+",lines[39])[:2])
assert n==10 and step*points==250000 and "250 с" in (p/'figure-1.svg').read_text(encoding='utf-8')
v=re.findall(r'−?0,\d+',lines[42]);assert len(v)==4
root=ET.parse(p/'figure-2.svg');bars=root.findall('.//{*}line');assert len(bars)==4
assert [t.text for t in root.findall('.//{*}text') if ',' in t.text]==v
for bar,num in zip(bars,v):
    assert float(bar.get('x2'))-float(bar.get('x1'))==500*float(num.replace('−','-').replace(',','.'))
print(n,points,step,v)
