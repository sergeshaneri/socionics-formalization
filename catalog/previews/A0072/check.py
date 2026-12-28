from pathlib import Path
import json,zipfile,re,csv,itertools as it
root=Path(__file__).resolve().parents[3]
files={a['id']:root/a['source_files'][0]['path'] for a in json.loads((root/'catalog/registry.json').read_bytes())['artifacts'] if a['id'] in ('A0191','A0193','A0177')}
z=zipfile.ZipFile(files['A0193'])
rows=z.read('sources/09-markdown-1-.md').decode('utf8').splitlines()
M={re.findall('[А-Я]{3}',l)[0]:re.findall(r'\b[ЧБ][ИЭСЛ]\b',l) for l in rows[5:24] if re.search("[А-Я]{3}",l)}
B={re.findall('[А-Я]{3}',l)[0]:list(map(int,re.findall('[01]',l))) for l in rows[27:43]}
assert len(M)==len(B)==16
G={t:tuple(m.index(a)+1 for a in M['ИЛЭ']) for t,m in M.items()}
H=[{1,7},{2,8},{3,5},{4,6}]
for t,m in M.items():
    q=[H.index({m.index(c+a)+1 for c in 'ЧБ'}) for a in 'ИЛСЭ']
    k=q[0]; e=int((q[1]-k)%4==3)
    assert q==[(k+(-1)**e*i)%4 for i in range(4)]
    assert [B[t][j] for j in (14,4,10)]==[1-k%2,1-(k+e)%2,1-e]
    if t=='ЭСЭ': assert q==[3,2,1,0]
print('16 squares')
