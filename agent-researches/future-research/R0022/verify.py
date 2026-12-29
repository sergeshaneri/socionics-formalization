from pathlib import Path
import csv,hashlib,collections
D=Path(__file__).resolve().parent
def read(n):
 with (D/(n+'.csv')).open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
b,c,g,s,a=map(read,['baseline_en0','R0022_coverage','R0022_gaps','R0022_sources','checks'])
assert len(c)==len(a)==len(b)==len(set(r['pair'] for r in c))==55
assert [(r['pair'],r['code']) for r in b if r['en']=='0']==[(r['pair'],r['code']) for r in c]
assert len(g)==33 and g==[r for r in c if not r['author_pair']]
assert len(s)==len(set(r['url'] for r in s))==len(set(r['id'] for r in s))==93
assert collections.Counter(r['category'] for r in s)==dict(pair_editorial=55,pair_author=22,author_example=1,testimony_unconfirmed_typing=1,general=12,method=2)
assert len({r[k] for r in a for k in ['masked_clicks_sha256','masked_grinds_sha256']})==110
sources={x['id']:x for x in s}
for r,w in zip(c,a):
 assert r['pair']==w['pair'] and w['http']=='200'
 assert sources[r['editorial']]['title'].startswith(w['expected_title_start'])
 assert r['reverse']=={'S+':'S-','B+':'B-'}.get(r['code'],r['code'])
 for k in ['editorial','author_pair','translated_example','case_only']:
  if r[k]:assert sources[r[k]]['pair']==r['pair'] and sources[r[k]]['code']==r['code']
 for lang in ['RU','EN']:
  t=(D/('R0022_'+lang+'.md')).read_text(encoding='utf-8')
  assert r['description_'+lang.lower()] in t and r['editorial_url'] in t and r['author_url'] in t
for line in (D/'SHA256SUMS').read_text().splitlines():
 h,n=line.split('  ');assert hashlib.sha256((D/n).read_bytes()).hexdigest()==h,n
print('PASS | 55 pairs | 22 second accounts | 33 gaps | 93 URLs | 110 distinct masked sections | SHA-256')
