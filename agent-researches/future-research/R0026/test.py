from tempfile import TemporaryDirectory
import subprocess,sys,csv
from pathlib import Path
if not __debug__: raise RuntimeError
with TemporaryDirectory() as fresh:
    subprocess.run([sys.executable,'run.py',fresh],check=True)
    for f in Path('results').glob('*.csv'):
        assert f.read_bytes()==(Path(fresh)/f.name).read_bytes()
def read(name):
    with open('results/'+name+'.csv') as f: return list(csv.reader(f))[1:]
c=[int(row[2]) for row in read('bridge')]
P={int(h):[c[int(row[c.index(i)])] for i in range(16)] for h,*row in read('permutations')}
assert set(P)==set(range(0,16,2))
for h,p in P.items():
    t=((h&2)<<1)|((h&4)>>1)
    for x in range(16):
        assert (P[h&8][x^t]^t^int(t==6))==p[x]
    lifts={tuple(p[x^u] for x in range(16)) for u in range(16)}
    assert len(lifts)==16
    assert {tuple(f[x]^f[0] for x in range(16)) for f in lifts}=={tuple(P[h^k]) for k in (0,2,4,6)}
for h,fx,g,s,a,d,k,b,w in map(lambda row:map(int,row),read('actions')):
    assert (g,d)==(17,64)
    assert (s,a,k,b,w)==((17,65,54,0,138) if h<8 else (15,63,56,2,144))
    assert k==54+b
print('OK')
