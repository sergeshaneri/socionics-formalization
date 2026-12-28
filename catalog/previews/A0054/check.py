from pathlib import Path
from zipfile import ZipFile
import json, re, xml.etree.ElementTree as ET
P = Path(__file__).resolve().parent
R = P.parents[2]
S = (R/'sources/primary/markdown таблицы.md').read_bytes()
with ZipFile(R/'agent-researches/pc-rz-additional-tacts.zip') as z:
    n = '2026-09-30-pc-rz-additional-tacts.md'
    assert z.read(n) == (R/'agent-researches'/n).read_bytes()
    assert z.read('source-tables.md') == S
    ref = json.loads(z.read('results.json'))
rows = [[x.strip() for x in line.split('|')[1:-1]] for line in re.sub(r'[\\*]', '', S.decode('utf-8-sig')).splitlines()[:43]]
col = rows[25].index('Правые')
bits = {r[0]:int(r[col]) for r in rows[27:] if r}
A = ['ЧИ БС','ЧЭ БЛ','ЧС БИ','ЧЛ БЭ']
F = [{i,i+4} for i in range(1,5)]
I = range(4)
out = []
for row in rows[5:24]:
    if not any(row): continue
    t = row[0]
    assert len(set(row[1:])) == 8
    q = [F.index({row.index(x) for x in a.split()}) for a in A]
    k,e = q[0],2*bits[t]-1
    for i in I:
        assert {row[j] for j in F[(k+e*i)%4]} == set(A[i].split())
        assert q[(q.index(i)+1)%4] == (i+e)%4
    out.append(dict(type=t,q=q,k=k,epsilon=e,pole='процесс' if e==1 else 'результат'))
assert len(out)==len(bits)==16 and out==ref
s='₀₁₂₃'
def svg(i):return ET.parse(P/f'figure-{i}.svg')
def labels(i):return [x.text for x in svg(i).iterfind('.//{*}text')]
a=labels(1); b=labels(2)[4:]; arrows=list(svg(1).iterfind('.//{*}g'))
for h,t in enumerate(['ЭИЭ','ЛИЭ']):
    r=next(x for x in out if x['type']==t)
    assert a[10*h:10*h+2]==[t+'   ·   '+r['pole'],'k = 3'] and r['k']==3
    for i,j in enumerate(r['q']):
        u=10*h+2+2*i
        assert a[u:u+2]==['A'+s[i]+'   '+A[i].replace(' ',' · '),'F'+s[j]+'   '+str(sorted(F[j])).replace('[','{').replace(']','}')]
        assert arrows[h*4+i].get('transform','').endswith(f'rotate({90*i+180*h})')
for k in I:
    assert b[6*k:6*k+2]==[str(k),f'F{s[k]}   {{{k+1}, {k+5}}}']
    for h,e in enumerate([1,-1]):
        group=[r for r in out if (r['k'],r['epsilon'])==(k,e)]
        assert len(group)==2
        j=6*k+2+2*h
        assert b[j]==' · '.join(r['type'] for r in group)
        for r in group: assert b[j+1]==' → '.join('F'+s[i] for i in r['q']+[k])
print('OK: 16 models, 64 images, 64 conjugacy checks, 8 arrows, 8 phase/sign classes, archive match')
