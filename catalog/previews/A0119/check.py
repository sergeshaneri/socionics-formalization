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
def mul(p,q):return tuple(p[i-1] for i in q)
def close(S):
    while True:
        U=S|{mul(p,q) for p in S for q in S}
        if U==S:return S
        S=U
def trans(t,b):return tuple(M[t].index(a)+1 for a in M[b])
p=trans('ЭИЭ','ИЛЭ');S={trans(t,'ИЛЭ') for t in 'ИЛЭ ЭИЭ ЛИЭ ИЭЭ'.split()}
assert {s[0] for s in S}=={1,8} and {s[0] for s in close(S)}=={1,3,6,8}
assert p[0]==8 and p[7]==3
print(p,len(close(S)))
