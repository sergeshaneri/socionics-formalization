from pathlib import Path
import json, re
root=Path(__file__).resolve().parents[3]
lines=(root/'sources/primary/markdown таблицы.md').read_text(encoding='utf8').splitlines()
def row(n):
    return [s.strip() for s in lines[n-1].replace(chr(92),'').replace('*','').split('|')[1:-1]]
M={t:m for t,*m in map(row,range(6,25)) if t}
T={t:[None,*map(int,v)] for t,*v in map(row,range(28,44))}
assert len(M)==16 and M.keys()==T.keys()
def carrier(start):
    return {k if start==49 else int(re.search('[0-9]',k)[0]):[None,*[int(x=='+') for x in v]] for k,*v in map(row,range(start,start+8))}
I,F=carrier(49),carrier(62)
def bits(v,*cols):return [v[i] for i in cols]
for t,m in M.items():
    s=''.join(x[1] for x in m[:4]); assert all(m[i][1]==m[k][1] for i,k in enumerate([6,7,4,5]))
    assert len(set(s))==4
    direct=s in 'ИЛСЭИЛСЭ'; reverse=s in 'ИЭСЛИЭСЛ'
    d=set(s[:2]) in [{'И','Л'},{'С','Э'}]; n=s[0] in 'ИС'
    assert direct!=reverse and [d,n,direct]==bits(T[t],5,15,11) and direct==(d==n)
assert sum(v[11] for v in T.values())==8
assert M['ИЛЭ'][:4]=='ЧИ БЛ ЧС БЭ'.split() and M['ЛИИ'][:4]=='БЛ ЧИ БЭ ЧС'.split()
