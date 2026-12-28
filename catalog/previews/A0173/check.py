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
assert M['ИЛЭ'][:2]==['ЧИ','БЛ']
assert [bits(v,4,5,7) for v in (I['ЧИ'],I['БЛ'],F[1],F[2])]==[[1,1,1],[1,1,0]]*2
assert all((v[4]==v[5])==v[8] for v in I.values())
assert bits(I['ЧС'],4,5)==[0,0]
