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
def direct(t,x,y):return set(image(t,'ЧИ БС'))<=set(x) and set(image(t,'ЧС БИ'))<=set(y)
def inverse(t,x,y):return pre(t,'15')<=set(x.split()) and pre(t,'37')<=set(y.split())
R={t for t in M if direct(t,'1458','2367')};D='ЧИ БС ЧЛ БЭ';B='ЧЭ БЛ ЧС БИ'
T={t for t in M if inverse(t,D,B)}
assert set(M)-R=={t for t in M if direct(t,'2367','1458')}
assert set(M)-T=={t for t in M if inverse(t,B,D)}
assert T==set('ИЛЭ СЭИ ЛИЭ ЭСИ ИЭЭ СЛИ ЛСЭ ЭИИ'.split())
print(R,T,len(R&T))
