from pathlib import Path
import csv, json, hashlib, zipfile
from collections import Counter
here = Path(__file__).resolve().parent
root = here.parents[2]
files = {r['id']:root/r['source_files'][0]['path'] for r in json.loads((root/'catalog/registry.json').read_text(encoding='utf8'))['artifacts'] if r['source_files']}
z = zipfile.ZipFile(files['A0112'])
assert z.testzip() is None
manifest = next(n for n in z.namelist() if n.endswith(('CHECKSUMS.json','MANIFEST.json')))
prefix = manifest.rpartition('/')[0] + ('/' if '/' in manifest else '')
def data(name): return json.loads(z.read(prefix+name))
m = json.loads(z.read(manifest))
assert set(z.namelist()) == {prefix+n for n in m}|{manifest}
for name, entry in m.items():
    raw = z.read(prefix+name)
    if isinstance(entry,dict):
        assert len(raw)==entry['bytes']
        entry=entry['sha256']
    assert hashlib.sha256(raw).hexdigest()==entry
assert z.read(prefix+files['A0027'].name)==files['A0027'].read_bytes()
rows=[[c.strip(' *'+chr(92)) for c in l.strip().strip('|').split('|')] for l in z.read(prefix+'inputs/tables.md').decode().splitlines() if l.startswith('|')]
rows=[r for r in rows if r[0]]
def table(width):
    start=next(i for i,r in enumerate(rows) if len(r)==width and r[0]=='ИЛЭ')
    return dict((r[0],r[1:]) for r in rows[start:start+16])
bits={k:list(map(int,v)) for k,v in table(17).items()}
T=range(16)
assert list(bits.values())==data('results/matrix.json')['positive_bits']==[[1-(i&j).bit_count()%2 for j in T] for i in T]
def ann(u):return [i for i,b in enumerate(bits.values()) if all(b[j] for j in u)]
systems={r['number']:r for r in data('results/tetrachotomies.json')}
assert {tuple(r['indices']) for r in systems.values()}=={tuple(sorted({0,i,j,i^j})) for i in T for j in T if 0<i<j}
for n,r in systems.items():
    s=systems[r['dual']]
    assert s['dual']==n and ann(r['indices'])==s['indices']==r['annihilator']
    assert {tuple(sorted(x^i for i in s['indices'])) for x in T}==set(map(tuple,r['cosets']))
    assert [[len(set(x)&set(y)) for y in r['cosets']] for x in s['cosets']]==r['intersection_matrix']
    assert len(set(s['indices'])&set(r['indices']))==2**r['radical_dimension']
assert Counter(r['radical_dimension'] for r in systems.values())=={0:20,1:12,2:3}
assert [n for n,r in systems.items() if n==r['dual']]==[18,26,29]
raw=data('results/docx_extraction.json')
assert len(raw)==34 and sorted(r['number'] for r in raw if ann(r['green'])!=r['blue'])==[21,23]
assert systems[24]['dual']==9 and systems[1]['dual']==20
print('35 planes, raw exceptions 21 and 23')
