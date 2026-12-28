from pathlib import Path
from collections import Counter
from zipfile import ZipFile
from itertools import combinations, permutations, product
import re, json, hashlib, io, csv, gzip
here = Path(__file__).resolve().parent
root = here.parents[2]
src = root / 'agent-researches'
primary = root / 'sources/primary/markdown таблицы.md'
html=(src/'instrument_matrix.html').read_bytes()
z=ZipFile(src/'reinin_audit_reproducible.zip')
assert html==z.read('reinin_audit/audit/report/instrument_matrix.html')
rows=re.findall('<tr data-branch="(.)" data-verdict="(.*?)">(.*?)</tr>',html.decode(),re.S)
assert all(s.count('<td>')==10 for a,b,s in rows)
assert Counter(b for a,b,s in rows)==dict(core=8,limited=9,defer=4,reject=2,data=1)
print([[sum(a==x and b==y for a,b,s in rows) for y in 'core limited defer reject data'.split()] for x in 'ABCDEFGHIJ'])
