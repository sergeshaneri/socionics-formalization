"""Optional extraction from the exact PDF using PyMuPDF."""
import hashlib, sys, re
from pathlib import Path
import fitz

src, dest = map(Path, sys.argv[1:])
if hashlib.sha256(src.read_bytes()).hexdigest() != 'c2d71f1250cf4eb51732b9430f6cc5799134be3557c30cff5464004bc014107f':
    raise ValueError("Unexpected edition")
dest.mkdir(exist_ok=True)
doc = fitz.open(src)
for i in range(1,5):
    rows = []
    words = doc[i+7].get_text('words')
    for x,y,_,_,s,*_ in words:
        if not re.fullmatch(r'\([А-Я]{3}\)\uf020?',s): continue
        line = [w[4] for w in sorted(words) if abs(y-w[1])<3 and w[0]>x]
        signs = ''.join(v for v in line if v in ['+','–']).replace('–','-')
        if len(signs)==15+(i==4):
            rows.append(s[1:4]+' '+signs+(' '+line[-1] if i==3 else ''))
    assert len(rows)==16, rows
    (dest/f't{i}.txt').write_bytes(('\n'.join(rows)+'\n').encode())
