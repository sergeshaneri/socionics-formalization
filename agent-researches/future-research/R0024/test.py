from build import *
import itertools
for line in open('inputs.sha256'):
 digest,path=line.split()
 assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==digest
assert len(F)==438 and len(extra)==489 and len(heads)==615
assert sum(r['layer']=='F' for r in rows)==2340
assert collections.Counter(r['code'] for r in F)==dict(P=58,E=180,B=200)
assert set(cross)==set(x['id'] for x in extra)
ids={x['id']:x for x in output}
assert len(ids)==len(output)==927
assert len(props)==len(set(p['аспект'] for p in props))==8
for p in props:
 for i in p['исходные_ID'].split():assert ids[i]['аспект']==p['аспект']
for r in F+extra:
 x=ids[r['id']]
 assert (x['аспект'],x['запись'],x['код_W0026'])==(r['aspect'],r['raw'],r.get('code',''))
 assert x['граница'] and bool(x['ссылка'])==(x['опора']!='нет опоры')
 assert x['источник'] in {a['url'] for a in read('sources')}
for p in read('core_pairs'):
 def terms(n):
  return {r[p['mode']] for r in extra if (r['layer'],r['aspect'])==(p['layer'+n],p['aspect'+n])}
 assert len(terms('1')&terms('2'))==int(p['common'])
for mode,total in zip(['raw','key','head'],[1,2,6]):
 groups=collections.defaultdict(set)
 for r in F:
  if r['code']!='B':groups[r['aspect']].add(r[mode])
 hits=set().union(*(a&b for a,b in itertools.combinations(groups.values(),2)))
 assert len(hits)==total
 print(mode,total,sorted(hits))
assert len(list(csv.DictReader(open('boundaries.csv',encoding='utf-8-sig'))))==200
assert collections.Counter(x['опора'] for x in output[:438])=={'термин':91,'сопоставление':339,'нет опоры':8}
print('OK',len(ids),'IDs,',len(read('core_pairs')),'core comparisons,',len(props),'proposals')
assert all(x['ссылка'] in {r['ссылка'] for r in refs} for x in output if x['ссылка'])
assert len({x['id'] for x in F})==438
assert all(x['код_W0026'] in {'P','E','B'} for x in output[:438])
print('All linked definitions registered')
