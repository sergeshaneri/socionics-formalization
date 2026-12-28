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
from collections import Counter
assert Counter((len(l & {1,2,3}),len(l & set(range(1,8)))) for l in L.values())=={(3,3):1,(1,3):6,(1,1):12,(0,1):16}
print([sorted(l) for l in L.values() if l<=set(range(1,8))])
