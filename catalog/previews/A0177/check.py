from pathlib import Path
import json,zipfile,re,csv,itertools as it
root=Path(__file__).resolve().parents[3]
files={a['id']:root/a['source_files'][0]['path'] for a in json.loads((root/'catalog/registry.json').read_bytes())['artifacts'] if a['id'] in ('A0191','A0193','A0177')}
z=zipfile.ZipFile(files['A0177'])
def records(n):return list(csv.DictReader(z.read('cullinane_socionics_computations/outputs/'+n+'.csv').decode('utf-8-sig').splitlines()))
def sets(n,k):return {j:frozenset(map(int,row[k].split())) for j,row in enumerate(records(n),1)}
L=sets('pg32_lines_35_tetrachotomies','point_ids')
V=set(range(1,16))
assert set(L.values())=={frozenset((a,b,a^b)) for a,b in it.combinations(V,2)}
S=sets('pg32_spreads_56','line_ids');P=sets('pg32_packings_240','spread_ids')
for source,out,n in [(L,S,5),(S,P,7)]:
    total=set.union(*(set(b) for b in source.values()))
    assert len(set(out.values()))==len(out)
    assert all(len(b)==n and set().union(*(source[j] for j in b))==total for b in out.values())
print(len(S),len(P),[sorted(L[j]) for j in sorted(S[1])],sorted(P[1]))
T={l for l,r in zip(L.values(),records('pg32_lines_35_tetrachotomies')) if r['traits'] in {s['traits'] for s in records('subgroup_tetrachotomies_15')}}
assert len(T)==15
scores=[]
for mask in range(64):
    pairs=[p for k,p in enumerate(it.combinations(range(4),2)) if mask>>k&1]
    def B(x,y):return sum(((x>>i & y>>j)^(x>>j & y>>i))&1 for i,j in pairs)%2
    if all(any(B(x,y) for y in (1,2,4,8)) for x in V):
        scores.append(sum(not B(*sorted(l)[:2]) for l in T))
print(len(scores),max(scores),scores.count(15))
