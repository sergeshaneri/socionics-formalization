from pathlib import Path
import json,zipfile,re,csv,itertools as it
root=Path(__file__).resolve().parents[3]
files={a['id']:root/a['source_files'][0]['path'] for a in json.loads((root/'catalog/registry.json').read_bytes())['artifacts'] if a['id'] in ('A0191','A0193','A0177')}
z=zipfile.ZipFile(files['A0177'])
def records(n):return list(csv.DictReader(z.read('cullinane_socionics_computations/outputs/'+n+'.csv').decode('utf8').splitlines()))
def sets(n,k):return {j:frozenset(map(int,row[k].split())) for j,row in enumerate(records(n),1)}
L=sets('pg32_lines_35_tetrachotomies','point_ids')
V=set(range(1,16))
assert set(L.values())=={frozenset((a,b,a^b)) for a,b in it.combinations(V,2)}
planes={frozenset(x for x in V if (x&a).bit_count()%2==0) for a in V}
for family in [{frozenset([x]) for x in V},set(L.values()),planes]:
    def fix(a):return {b for b in family if {x^a if x&8 else x for x in b}==b}
    print(len(fix(2)),len(fix(4)),len(fix(2)&fix(4)))
for x in range(8,16):print(x,x^2,x^4)
