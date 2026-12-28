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
assert all(set(m)==set(I) for m in M.values())
assert [M['ИЛЭ'].index(k)+1 for k in I]==[1,5,6,2,8,4,3,7]
g=[M['СЭИ'].index(k)+1 for k in M['ИЛЭ']]
assert g==[5,6,7,8,1,2,3,4] and [g[k-1] for k in g]==list(range(1,9))
