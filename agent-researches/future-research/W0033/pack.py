"""Rebuild report archive from this directory. No timestamps from disk."""
import hashlib,zipfile,subprocess,sys
from pathlib import Path
subprocess.run([sys.executable,'test.py'],check=True)
paths=sorted([Path(n) for n in ('W0033.md','audit.py','extract.py','test.py','pack.py')]+list(Path('data').glob('*'))+list(Path('out').glob('*.csv')))
def sums(files):
 return ''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+(str(p) if p.parent!=Path('..') else p.name)+'\n' for p in files)
manifest=Path('SHA256SUMS')
manifest.write_bytes(sums(paths).encode())
archive=Path('../W0033.zip')
with zipfile.ZipFile(archive,'w') as z:
 for p in paths+[manifest]:
  z.writestr(zipfile.ZipInfo('W0033/'+p.as_posix()),p.read_bytes())
Path('../W0033.sha256').write_bytes(sums([Path('W0033.md'),archive]).encode())
