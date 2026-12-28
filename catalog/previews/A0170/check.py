from pathlib import Path
import re,json
here=Path(__file__).resolve().parent
root=here.parents[2]
def lines(p):return p.read_text(encoding='utf8').splitlines()
M={}
for line in lines(root/'sources/primary/markdown таблицы.md')[5:24]:
    a=re.findall('[А-Я]+',line)
    if len(a)==9:M[a[0]]=dict(zip(a[1:],'12345678'))
assert len(M)==16 and all(set(m)==set(M['ИЛЭ']) for m in M.values())
file=root/'agent-researches/vospolnenie_issledovaniy_2026-12-13'/'4-svezhak.md'
S=['']+lines(file)
def test(i,m):
    a,b=S[i].split('→')
    x=re.findall('[ЧБ][ИЛЭС]',a.split('|')[0]); y=re.findall('[1-8]',b.split('**')[1] if 'мерность' in b else b.split('|')[0])
    assert x and y,i
    if '~' in a or '>' in a:
        assert len(x)==len(y)==8,i
        def pairs(z):return [set(z[j:j+2]) for j in range(0,8,2)]
        u,v=pairs([m[t] for t in x]),pairs(y)
        if '~' in a:return all(p in v for p in u)
        return any(u==v[j:]+v[:j] for j in range(4))
    return {m[t] for t in x}<=set(y)
def block(start,end):
    wanted=set(re.findall('[А-Я]{3}',S[start]))
    rows=[i for i in range(start+1,end) if '→' in S[i]]
    hits=set(M)
    for i in rows:hits&={t for t,m in M.items() if test(i,m)}
    print(start,len(rows),sorted(hits),wanted==hits)
    assert hits==wanted
    return len(rows)
heads=[i for i,s in enumerate(S) if re.match(r'^[0-9]+\. ',s)]
assert len(heads)==35
for g in [[47,55,61,67,72],[1099,1108,1117,1126,1134],[1986,1999]]:
    for i,j in zip(g,g[1:]):block(i,j)
print([sum(test(i,m) for m in M.values()) for i in (48,1100,1988,1992,1996)])
F=json.loads((here/'content.json').read_text(encoding='utf8'))['figures']
for j in [0,2]:
    f=F[j]
    for t,row in zip(f['rows'],f['cells']):
        actual=[''.join(sorted(M[t][x] for x in col.split('·'))) for col in f['cols']]
        assert actual==row,(t,actual)
f=F[1]
assert [M['СЭИ'][x] for x in f['labels']]==[f['targets'][j] for j in f['mapping']]
