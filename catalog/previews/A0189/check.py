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
file=root/'agent-researches/vospolnenie_issledovaniy_2026-12-13'/'oktohotomii.md'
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
    bad={55,57,*range(69,73),*range(99,103),*range(129,133)}
    assert {(i,t) for i in rows for t in wanted if not test(i,M[t])}=={(i,t) for i in rows if i in bad for t in wanted}
    assert hits==(set() if bad.intersection(rows) else wanted)
    return len(rows)
assert file.read_bytes()==(root/'sources/primary'/file.name).read_bytes()
for lo,hi in [(23,143),(1190,1340),(923,933),(2091,2114)]:
    g=[i for i in range(lo,hi) if '—' in S[i] and len(re.findall('[А-Я]{3}',S[i]))==2]+[hi]
    print(sum(block(i,j) for i,j in zip(g,g[1:])))
f,c,p=json.loads((here/'content.json').read_text(encoding='utf8'))['figures']
for j,col in enumerate(f['cols']):
    a,b=S[54+j].split('→')
    assert re.findall('[ЧБ][ИЛЭС]',a)==col.split('·') and ''.join(re.findall('[1-8]',b))==f['cells'][0][j]
    for t,row in zip(f['rows'][1:],f['cells'][1:]):assert ''.join(sorted(M[t][x] for x in col.split('·')))==row[j]
for t,order in [('ИЛЭ','ИЛСЭ'),('СЭИ','СЭИЛ')]:
    assert [ ''.join(sorted(M[t][x+y] for x in 'ЧБ')) for y in order]==[v[-2:] for v in c['labels']]
assert [M['ЛИЭ'][x] for x in M['ИЛЭ']]==[p['targets'][i] for i in p['mapping']]
