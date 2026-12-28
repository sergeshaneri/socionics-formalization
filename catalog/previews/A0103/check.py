from pathlib import Path
import re,json,itertools as it
root=Path(__file__).resolve().parents[3]
text=(root/'sources/primary/markdown таблицы.md').read_text('utf8')
M={}
for line in text.splitlines():
    a=re.findall('[А-ЯЁ]{2,3}',line)
    if len(a)==9 and len(a[0])==3 and len(set(a[1:]))==8:
        M.setdefault(a[0],a[1:])
    if len(M)==16: break
assert len(M)==16 and all(set(m)==set(M['ИЛЭ']) for m in M.values())
def image(t,A):return ''.join(sorted(str(M[t].index(a)+1) for a in A.split()))
def pre(t,k):return {M[t][int(i)-1] for i in k}
def hits(k,E):return {t for t in M if pre(t,k)<=set(E.split())}
R=set('ИЛЭ СЭИ ИЭЭ СЛИ'.split());T=set('ИЛЭ СЭИ СЛЭ ИЭИ'.split())
for e in ['ЧИ БС БЛ ЧЛ','ЧИ БС ЧЭ БЭ']:
    assert hits('15',e)==hits('37',' '.join(set(M['ИЛЭ'])-set(e.split())))==R
for c in ['1267','2356']:
    assert {t for t in M if set(image(t,'ЧЭ БЛ'))<=set(c)}==T
    assert {t for t in M if not set(image(t,'ЧЛ БЭ'))&set(c)}==T
print(R&T)
