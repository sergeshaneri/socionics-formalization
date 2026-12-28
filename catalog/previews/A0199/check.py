from pathlib import Path
import json, zipfile, hashlib, struct
folder = Path(__file__).resolve().parent
root = folder.parents[2]
files = {x['id']: root/x['source_files'][0]['path'] for x in json.loads((root/'catalog/registry.json').read_text(encoding='utf8'))['artifacts'] if x['source_files']}
fig = json.loads((folder/'content.json').read_text(encoding='utf8'))['figures']
base = 'tencer-minaev-audit/'
doc = files['A0004'].read_text(encoding='utf8')
rows = doc.split('## Приложение B.')[1].split('## Приложение C.')[0].splitlines()[4:20]
M = {t: a for t,*a in (s.strip('|').replace(' ','').split('|') for s in rows)}
assert len(M)==16 and all(len(set(a))==8 for a in M.values())
assert hashlib.sha256(files['A0199'].read_bytes()).hexdigest()=='0a9dffde93a0310ef06f4abfcb4322b2f73ab2b929e90508e6a11eac3f27c3a6'
with zipfile.ZipFile(files['A0198']) as z:
    assert files['A0199'].read_bytes()!=z.read(base+files['A0199'].name)
S=set('БС БЛ ЧЛ ЧС'.split())
pos='ИЛЭ ЭСЭ ЛСИ СЛЭ ЭСИ ИЛИ СЛИ ЛСЭ'.split()
assert [t for t,a in M.items() if a[1] in S]==pos
assert fig[1]['rows']==list(M) and fig[1]['cells']==[[a[j] for j in [1,3,5,7]] for a in M.values()]
for label,old,new,right in fig[0]['rows']:
    def matches(pair): return [t for t,a in M.items() if {a[int(i)-1] for i in pair.split(', ')}<=set(right.split())]
    assert not matches(old)
    assert matches(new)==([t for t in M if t not in pos] if label=='2-explicit' else pos)
