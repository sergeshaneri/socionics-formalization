from pathlib import Path
import json, zipfile, hashlib, struct
folder = Path(__file__).resolve().parent
root = folder.parents[2]
files = {x['id']: root/x['source_files'][0]['path'] for x in json.loads((root/'catalog/registry.json').read_text(encoding='utf8'))['artifacts'] if x['source_files']}
fig = json.loads((folder/'content.json').read_text(encoding='utf8'))['figures']
base = 'tencer-minaev-audit/'
with zipfile.ZipFile(files[folder.name]) as z:
    assert z.testzip() is None
    data={n.removeprefix(base):z.read(n) for n in z.namelist()}
    assert len(data)==len(z.namelist())
def load(name): return json.loads(data[name+'.json'])
manifest=load('package-manifest')
assert len(manifest)==24
missing=[]
for v in manifest+[{**x,'path':x['archive_path']} for x in load('source-manifest')]:
    p=v['path']
    if p not in data:
        missing.append(p)
        continue
    assert len(data[p])==v['bytes'] and hashlib.sha256(data[p]).hexdigest()==v['sha256']
assert data[files['A0004'].name]==files['A0004'].read_bytes()
cat=load('catalogue')
I=load('inputs')
assert cat['input']==I
M=I['models']
T=I['type_order']
A=I['aspects']
tree=files['A0006'].parent/base
assert data=={p.relative_to(tree).as_posix():p.read_bytes() for p in tree.rglob('*') if p.is_file()}
assert len(data)==20 and len(set(missing))==5 and len(missing)==8
assert set(missing)-{'statistics.json','verify_report.py'}==set(missing[5:])
assert sum(x['path'] in missing and x['sha256'] in {hashlib.sha256(b).hexdigest() for b in data.values()} for x in manifest)==1
assert fig[1]['values']==[24,9] and fig[1]['other']==[19,6]
counts=[0,0,0]
for row in cat['source_audit']:
    target={t for t in T if I['traits'][T[cat['iota'][T.index(t)]]][row['trait']]==row['value']}
    assert len(target)==8
    for f in row['original_formulas']:
        truth={t for t in T if {M[t][j-1] for j in f['functions']}<=set(f['aspects'])}
        assert truth==target or not truth
        counts[not truth]+=1
    for f in row['mirror_corrected_formulas']:
        assert {t for t in T if all(f['aspect_mask']>>A.index(a)&1 for j,a in enumerate(M[t]) if f['function_mask']>>j&1)}==target
        counts[2]+=1
assert counts==[24,8,32]
assert fig[0]['rows']==T and fig[0]['cells']==[[M[t][j] for j in (1,5,7)] for t in T]
