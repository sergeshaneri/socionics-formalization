import ast,csv,hashlib,json,sys,tempfile,subprocess,shutil
from pathlib import Path
import numpy as np
assert __debug__
for line in Path('SHA256SUMS').read_text().splitlines():
    digest,file=line.split('  ')
    assert hashlib.sha256(Path(file).read_bytes()).hexdigest()==digest,file
with tempfile.TemporaryDirectory() as d:
    for name in ['study.py','group.csv','input.json']:
        shutil.copy(name,d)
    subprocess.run([sys.executable,'study.py'],cwd=d,stdout=subprocess.DEVNULL,check=True)
    for name in Path().glob('*.csv'):
        assert name.read_bytes()==(Path(d)/name).read_bytes()
raw=Path('primary.md').read_text().splitlines()
def table(a,b):
    return [[x.strip(' *') for x in s.replace(chr(92),'').split('|')[1:-1]]
            for s in raw[a-1:b] if s.startswith('|') and s.split('|')[1].strip()]
data=json.load(open('input.json'))
assert data['models']==table(6,24) and data['signs']==table(49,56)
def read(s):return list(csv.DictReader(open(s+'.csv')))
g=read('group')
for name,*bits in table(28,43):
    i=sum((bits[k]=='0')<<j for j,k in enumerate([1,4,14,2]))
    assert g[i]['name']==name
M=read('map')
S={v['id']:ast.literal_eval(v['blocks']) for v in read('systems')}
assert all(S['R'+v['R']]==ast.literal_eval(v['X']) for v in M)
def basis(b,n):
    return np.array([[int(i in o)/np.sqrt(len(o)) for o in b] for i in range(n)])
for name,total in [('regular',595),('X',595),('mixed',465)]:
    rows=read(name)
    assert len(rows)==total
    for v in rows:
        n,p,q,d,m,z=map(int,[v[x] for x in ['dim','p','q','angle0','angle45','angle90']])
        U,V=[basis(S[x] if name=='mixed' else ast.literal_eval(M[int(x)][name]),n) for x in (v['P'],v['Q'])]
        P,Q=U@U.T,V@V.T
        def check(a,b):
            np.testing.assert_allclose(a,b,rtol=0,atol=1e-12)
        check(np.linalg.svd(U.T@V,compute_uv=False),[1]*d+[2**-.5]*m+[0]*z)
        check(np.linalg.eigvalsh(P@Q@P),[0]*int(v['PQP_zero'])+[.5]*m+[1]*d)
        check(np.linalg.eigvalsh(1j*(P@Q-Q@P)),[-.5]*m+[0]*int(v['comm_zero'])+[.5]*m)
    print(name,total,'OK')
