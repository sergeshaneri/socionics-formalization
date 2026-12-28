from pathlib import Path
from collections import Counter
from zipfile import ZipFile
from itertools import combinations, permutations, product
import re, json, hashlib, io, csv, gzip
here = Path(__file__).resolve().parent
root = here.parents[2]
src = root / 'agent-researches'
primary = root / 'sources/primary/markdown таблицы.md'
text=primary.read_text(encoding='utf8')

I = 'ЧИ БС ЧЭ БЛ ЧЛ БЭ ЧС БИ'.split()
M, B, A, F = {}, {}, {}, {}
for line in text.replace('\\','').replace('*','').splitlines():
    if not line.startswith('|'): continue
    t,*v = [x.strip() for x in line.split('|')[1:-1]]
    if len(v)==8 and set(v)==set(I): M[t]={a:v.index(a)+1 for a in I}
    if len(v)==16 and set(v)<={'0','1'} and t in M: B[t]=list(map(int,v))
    if len(v)==8 and set(v)<={'+','-'}:
        if t in I: A[t]=v
        elif '(' in t: F[int(t.split('(')[1][0])]=v
assert len(M)==len(B)==16 and len(A)==len(F)==8
z=ZipFile(src/'reinin_audit_reproducible.zip'); prefix='reinin_audit/'
nested=ZipFile(io.BytesIO(z.read(prefix+'project_sources/01-socion-partitions-2026-10-12.zip')))
for ar,pre,fn in [(z,prefix,'MANIFEST.json'),(nested,'','PACKAGE-SHA256.json')]:
    assert ar.testzip() is None
    entries=json.loads(ar.read(pre+fn))['files']
    for e in entries:
        data=ar.read(pre+e['path']);assert len(data)==e['bytes'] and hashlib.sha256(data).hexdigest()==e['sha256']
    print(fn,len(entries))
core=prefix+'audit/core_results/'
tab=json.loads(z.read(core+'primary_tables.json'));assert I==tab['aspect_order'] and tab['type_codes']==B and tab['models']=={t:list(m.values()) for t,m in M.items()}
seen=set();hist=Counter()
for line in gzip.decompress(z.read(core+'all_bijections.jsonl.gz')).splitlines():
    x=json.loads(line);f=tuple(x['images']);seen.add(f);b=x['polarities_m2_to_m16'];assert len(b)==15
    hist[b[0]]+=1
    if all(c!=None for c in b):assert list(f) in tab['models'].values()
assert seen==set(permutations(range(1,9)));print(hist)
lang=json.loads(nested.read('calculation/inclusion-language.json'));assert lang['aspect_mask_order']==I and lang['function_mask_order']==list(range(1,9))
ts=lang['support_mask_order'];assert set(ts)==set(M)
images={a:[sum(1<<(M[t][x]-1) for i,x in enumerate(I) if a>>i&1) for t in ts] for a in range(1,255)}
support=set();pairs=set()
for line in gzip.decompress(nested.read('calculation/inclusions.jsonl.gz')).splitlines():
    x=json.loads(line);a=x['aspect_mask'];f=x['function_mask'];pairs.add((a,f))
    s=sum(1<<j for j,m in enumerate(images[a]) if not m&~f);assert s==x['support_mask'];support.add(s)
assert pairs==set(product(range(1,255),repeat=2));print(len(pairs),len(support))
summary=json.loads(nested.read('calculation/summary.json'))
for k in [1,2,3]:
    classes=set()
    for indices in combinations(range(1,16),k):
        parts={}
        for j,t in enumerate(ts):
            key=tuple(B[t][i] for i in indices);parts[key]=parts.get(key,0)|(1<<j)
        if len(parts)==2**k:classes.update(parts.values())
    h=Counter()
    for target in classes:
        allowed=[s for s in support if s&target==target]
        h['1' if target in support else '2' if any(a&b==target for a,b in combinations(allowed,2)) else 'impossible']+=1
        if target not in support and not any(a&b==target for a,b in combinations(allowed,2)):
            cap=65535
            for s in allowed:cap&=s
            assert cap!=target
    print(k,h);assert h==summary['inclusion_minima'][str(k)]
