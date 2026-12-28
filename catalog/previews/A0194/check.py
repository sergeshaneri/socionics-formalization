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
def bits(l): return [int(c=='+') for c in re.findall('[+-]',l)]
I={re.search('[ЧБ][ИЭСЛ]',l)[0]:bits(l) for l in rows[48:56]}
F={int(re.search('[1-8]',l)[0]):bits(l) for l in rows[61:69]}
for D,target in [(I,{'ЧИ','БС','БЛ','ЧЛ'}),(F,{1,2,5,8})]:
    assert {a for a,v in D.items() if v[2]==(v[1] or v[6])}==target
    assert all({a for a,v in D.items() if (b+x*v[1]+y*v[6]+d*v[2])%2}!=target for b,x,y,d in it.product(range(2),repeat=4))
print('phi OK')
