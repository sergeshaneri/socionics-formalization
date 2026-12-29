"""Offline build. Python 3.10+. No experimental data or network."""
from pathlib import Path
import json, csv, re, hashlib, io
from urllib.parse import urlsplit
from itertools import permutations,combinations
from collections import Counter
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED
ROOT=Path(__file__).resolve().parent
def read(name):return (ROOT/name).read_text(encoding='utf8')
def save(name,txt):(ROOT/name).write_bytes(txt.encode('utf8'))
def js(name,obj):save(name,json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def tab(name):
    rows=[line.split('|') for line in read(name+'.txt').splitlines() if line]
    assert all(len(row)==len(rows[0]) and all(row) for row in rows)
    return [dict(zip(rows[0],row)) for row in rows[1:]]
def export(name,rows):
    buf=io.StringIO(newline='')
    w=csv.DictWriter(buf,fieldnames=list(rows[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    assert list(csv.DictReader(io.StringIO(buf.getvalue())))==rows
    save(name+'.csv',buf.getvalue())
def col(n,s):return tuple((-1)**((s & i).bit_count()%2) for i in range(n))
def check_algebra():
    for n in [8,16]:
        cols=[col(n,k) for k in range(n)]
        assert len(set(cols))==n
        for j,a in enumerate(cols):
            for k,b in enumerate(cols):
                prod=tuple(x*y for x,y in zip(a,b))
                assert prod==cols[j^k] and sum(prod)==n*int(j==k)
                assert sum(x!=y for x,y in zip(a,b))==(n//2 if j!=k else 0)
        # Integer identity for generic fixed profiles, no author data.
        y=tuple((j*j+7*j+3)%17 for j in range(n))
        beta=[sum(u*v for u,v in zip(a,y)) for a in cols]
        assert all(sum(a[i]*b for a,b in zip(cols,beta))==n*y[i] for i in range(n))
    masks=[tuple(i for i in range(8) if col(8,s)[i]==1) for s in range(1,8)]
    def partition(p,m):
        b=sum(1<<p[i] for i in m)
        return min(b,b^255)
    systems=Counter(tuple(sorted(partition(p,m) for m in masks)) for p in permutations(range(8)))
    assert len(systems)==30 and set(systems.values())=={1344}
    assert len({b for z in systems for b in z})==35
    assert Counter(x^y for x,y in combinations(range(8),2))==Counter({i:4 for i in range(1,8)})
    # Synthetic orthogonal axes. Equal weights yield the degenerate simplex.
    for weights in [list(range(1,8)),[1]*7]:
        d={}
        for x,y in combinations(range(8),2):
            a=sum((w*(col(8,s)[x]-col(8,s)[y]))**2 for s,w in enumerate(weights,1))
            b=4*sum(w*w for s,w in enumerate(weights,1) if col(8,s)[x^y]==-1)
            assert a==b==d.setdefault(x^y,b)
        if len(set(weights))==1:assert set(d.values())=={16}
    return 'H8 H16 OK, 35 splits, 30 systems x 1344, 7 differences x 4 pairs, synthetic identities OK'
def build():
    records=json.loads(read('sources.json'))
    ref={x['id']:x for x in records}
    assert len(records)==len(ref)==104
    assert len(set(x['url'] for x in records))==len(records)
    for x in records:
        assert all(x[f] for f in ('id','authors','year','title','access_checked','scope'))
        for f in ['url','additional_link']:
            link=x[f]
            if link:assert urlsplit(link).scheme=='https' and urlsplit(link).netloc and ' ' not in link,link
        if x['doi']: assert re.fullmatch(r'10\.\d{4,9}/\S+',x['doi'])
    export('sources',records)
    rows=tab('matrix')
    poles=tab('poles')
    assert len(set(r['ID'] for r in rows))==len(rows)==35 and len(poles)==15
    for name,values in [('methods',rows),('poles',poles),('search',tab('search'))]:
        export(name,values)
        if name!='search':js(name+'.json',values)
    def cite(key):
        return '['+key+']('+ref[key]['url']+')'
    def render(group,field):
        lines=['|'+'|'.join(group[0])+'|','|'+'---|'*len(group[0])]
        for record in group:
            values=[' '.join(cite(k) for k in x.split()) if c==field else x for c,x in record.items()]
            lines.append('|'+'|'.join(values)+'|')
        return '\n'.join(lines)
    bib=[]
    def category(x):
        if x['kind']=='материал сайта':return 'Исходные страницы сайта'
        if x['kind']=='документация':return 'Техническая документация'
        return 'Русскоязычные публикации и ресурсы' if x['language']=='ru' else 'Англоязычные публикации и ресурсы'
    groups=sorted(set(map(category,records)))
    for title in groups:
        bib.append('### '+title)
        for x in sorted([r for r in records if category(r)==title],key=lambda r:r['authors']):
            b='**['+x['id']+']** '+x['authors']+' ('+x['year']+'). ['+x['title']+']('+x['url']+').'
            if x['doi']:b+=' [DOI '+x['doi']+'](https://doi.org/'+x['doi']+').'
            if x['additional_link']:b+=' [Дополнительный доступ]('+x['additional_link']+').'
            b+=' '+x['access_checked']+'. '+x['scope'].rstrip('.')+'.'
            bib.append(b)
    s=re.sub(r'@([a-z0-9]+)',lambda m:cite(m[1]),read('report.in.md'))
    s=s.replace('{{N}}',str(len(records))).replace('{{SITE}}',str(sum(r['kind']=='материал сайта' for r in records)))
    s=s.replace('{{MATRIX}}',render(rows,'Источник')).replace('{{POLES}}',render(poles,'Опора')).replace('{{BIB}}','\n\n'.join(bib))
    assert not re.search(r'\{\{[A-Z]+\}\}|@[a-z]',s)
    assert s.count('$$')%2==0 and all(l.count('$')%2==0 for l in s.splitlines())
    for section in s.split('\n\n'):
        lines=section.strip().splitlines()
        if lines and lines[0].startswith('|'):
            assert len({l.count('|') for l in lines})==1,[(l.count('|'), l[:55]) for l in lines]
    assert all('**['+k+']**' in s for k in ref)
    # Compare the printed plus sides of the chosen code to generated columns.
    labels='ЧИ БС ЧЭ БЛ ЧЛ БЭ ЧС БИ'.split()
    for j in range(1,8):
        plus=' '.join(x for x,t in zip(labels,col(8,j)) if t==1)
        minus=' '.join(x for x,t in zip(labels,col(8,j)) if t==-1)
        assert '|'+plus+'|'+minus+'|' in s
    save('Fields-RU-01.md',s)
    algebra=check_algebra()
    result=f'{len(records)} sources, {len(rows)} tests, {len(poles)} pole pairs, {len(tab("search"))} search routes. Reference keys, tables, CSV roundtrip, signs and URL syntax OK.\n{algebra}\n'
    save('checks.txt',result)
    names=['README.md','build.py','report.in.md','matrix.txt','search.txt','poles.txt','sources.json','sources.csv','methods.json','methods.csv','poles.csv','poles.json','search.csv','Fields-RU-01.md','checks.txt','protocol.md']
    def data(path):return (ROOT/path).read_bytes()
    save('SHA256SUMS',''.join(hashlib.sha256(data(p)).hexdigest()+'  '+p+'\n' for p in sorted(names)))
    names+=['SHA256SUMS']
    archive=ROOT/'Fields-RU-01.zip'
    with ZipFile(archive,'w') as z:
        for p in sorted(names):
            z.writestr(ZipInfo(p,(2026,12,29,0,0,0)),data(p),compress_type=ZIP_DEFLATED)
    with ZipFile(archive) as z:
        assert z.testzip() is None and set(z.namelist())==set(names)
        assert all(z.read(p)==data(p) for p in names)
    print(result,len(names),'files OK')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run without -O to enable checks')
    build()
