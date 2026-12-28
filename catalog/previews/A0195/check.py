from pathlib import Path
import json,re
root=Path(__file__).resolve().parents[3]
primary=root/'sources/primary'
raw=(primary/'markdown таблицы.md').read_text('utf8').replace('*','').replace(chr(92),'').splitlines()
def rows(start):
    for line in raw[start-1:start+(18 if start==6 else 15)]:
        name,*v=map(str.strip,line.strip().strip('|').split('|'))
        if name:yield name,v
M=dict(rows(6))
T=dict(rows(28))
assert len(M)==len(T)==16 and all(sorted(v)==sorted(M['ИЛЭ']) for v in M.values())
fig=json.loads(Path(__file__).with_name('content.json').read_text('utf8'))['figures']
p=root/'agent-researches/vospolnenie_issledovaniy_2026-12-13/tencer-minaev-and-reinin-dichotomies-formulae.md'
assert p.read_bytes()==(primary/p.name).read_bytes()
A=dict(zip('Ne Ni Se Si Te Ti Fe Fi'.split(),'ЧИ БИ ЧС БС ЧЛ БЛ ЧЭ БЭ'.split()))
rules=[re.findall(r'\*\*([^*]+)\*\*',l) for l in p.read_text('utf8').splitlines() if '→' in l]
assert len(rules)==64
def test(pair,m):
    a,b=[v.split() for v in pair]
    assert len(a)==2 and len(b)==4
    if a[0].isdigit():return {m[int(j)-1] for j in a}<={A[x] for x in b}
    return {m.index(A[x])+1 for x in a}<={int(j) for j in b}
for i,col in enumerate([3,4,7,8,9,10,13,14]):
    for j in range(4):
        hit={k for k,m in M.items() if all(test(v,m) for v in rules[8*i+2*j:8*i+2*j+2])}
        expected={k for k,v in T.items() if int(v[col-1])==1-j%2}
        assert len(expected)==8
        assert str(len(hit^expected))==fig[1]['cells'][i][j]
        if j>=2:assert len(hit)==(0 if col in (8,10) else 8)
assert fig[0]['targets']==M['ИЛЭ'] and fig[0]['mapping']==list(range(8))

print("A0195 OK")
