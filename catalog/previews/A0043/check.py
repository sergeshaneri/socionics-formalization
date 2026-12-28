from pathlib import Path
import json,re,zipfile,itertools,struct,zlib
from collections import Counter
root=Path(__file__).resolve().parents[3]
paths={int(x['id'][1:]):root/x['source_files'][0]['path'] for x in json.loads((root/'catalog/registry.json').read_bytes())['artifacts'] if x['id'].startswith('A') and x['source_files']}
rows=[re.findall('[А-ЯЁ]+|[01]',l) for l in (root/'sources/primary/markdown таблицы.md').read_text('utf8').splitlines() if l.startswith('|')]
M={x[0]:x[1:] for x in rows if len(x)==9 and len(x[0])==3 and len(x[1])==2}
T={x[0]:list(map(int,x[1:])) for x in rows if len(x)==17 and x[0] in M and set(x[1:])<={'0','1'}}
assert len(M)==len(T)==16
def pos(t,a):return M[t].index(a)+1
def image(t,aa):return {pos(t,a) for a in aa.split()}
a=json.loads((root/'audits/dichotomy-source-audit.json').read_bytes())
source=(root/'sources/primary/formuly-dihotomij-arp.md').read_text('utf8').splitlines()
for key,counts in [('baseline',(45,32,5)),('current',(48,34,0))]:
 rows=a[key]['rows'];c=Counter(x['matched_pole'] for x in rows);assert (c['+'],c['-'],c['MISMATCH'])==counts
 for x in rows:
    if x['line'] not in [528,594,673,679,686]:continue
    if key=='current':assert source[x['line']-1].strip()==x['text'].strip()
    left,right=x['text'].split('→');aa=re.findall('[ЧБ][ИЛСЭ] [ЧБ][ИЛСЭ]',left);ff=re.findall('[1-8] [1-8]',right)
    hits=[i for i,t in enumerate(M) if {frozenset(image(t,p)) for p in aa}=={frozenset(map(int,p.split())) for p in ff}]
    assert hits==x['support'];print(key,x['line'],hits)
