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
assert not missing and len(data)==25
with zipfile.ZipFile(files['A0006']) as old:
    assert len(old.namelist())==20 and all(data[n[len(base):]]==old.read(n) for n in old.namelist())
src={x['uploaded_name']:data[x['archive_path']] for x in load('source-manifest')}
assert not src['formuly-dihotomij-arp.md'] and 'Октохотомии' in src['tencer-minaev-and-reinin-dichotomies-formulae.md'].decode()[:80]
assert fig[0]['cells']==[['+' if a[0] in ('ЧИ','БС','ЧЛ','БЭ') else '−','+' if a[1] in ('ЧИ','БС','ЧЭ','БЛ') else '−'] for a in (M[t] for t in T)]
assert [t for t,c in zip(T,fig[0]['cells']) if c==['+','+']]==['ИЛЭ','СЭИ','ЛСЭ','ЭИИ']
images=[[sum(1<<A.index(a) for j,a in enumerate(M[t]) if k>>j&1) for t in T] for k in range(256)]
def test(im,s): return sum(1<<j for j,v in enumerate(im) if v&s==v)
possible={test(im,s) for im in images for s in range(256)}
assert len(cat['classes'])==290
for i,kind in enumerate(['dichotomy','tetrad','pair']):
    counts=[0,0,0]
    for c in cat['classes']:
        if c['kind']!=kind: continue
        q=sum(1<<T.index(t) for t in c['types'])
        assert q==c['mask']
        closure=65535
        for j in range(8):
            allowed={M[t][j] for t in c['types']}
            closure &= sum(1<<k for k,t in enumerate(T) if M[t][j] in allowed)
        assert closure==c['inclusion_closure']
        if q in possible: counts[0]+=1
        elif closure!=q: counts[2]+=1
        else:
            a,b=c['inclusion_witness']
            assert test(images[a[0]],a[1]) & test(images[b[0]],b[1])==q
            counts[1]+=1
    assert counts==[load('statistics')[kind][k] for k in ('single_inclusion','two_inclusions','inclusion_impossible')]
    assert counts==list(map(int,fig[1]['rows'][i][1:]))
