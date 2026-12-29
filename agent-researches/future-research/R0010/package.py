import tempfile,subprocess,sys,zipfile,hashlib
from pathlib import Path
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
files=sorted(p for p in Path('.').iterdir() if p.suffix in ('.json','.md','.py','.csv'))
assert len(files)==21
manifest=Path('SHA256SUMS.txt')
manifest.write_bytes(''.join(sha(p)+'  '+p.name+'\n' for p in files).encode())
files.append(manifest)
archive=Path('R0010.zip')
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED) as z:
 for p in files:z.write(p,p.name)
with tempfile.TemporaryDirectory(dir='.') as d,zipfile.ZipFile(archive) as z:
 assert z.testzip() is None and z.namelist()==[p.name for p in files]
 z.extractall(d)
 for p in files:assert (Path(d)/p.name).read_bytes()==p.read_bytes()
 r=subprocess.run([sys.executable,'verify.py'],cwd=d,capture_output=True,text=True)
 if r.returncode:raise RuntimeError(r.stderr)
 msg=r.stdout+f'PASS CRC, extraction and byte comparison of {len(files)} files\n'
Path('R0010.zip.sha256').write_bytes((sha(archive)+'  R0010.zip\n').encode())
for p in [archive,manifest,Path('terms.csv'),Path('objects.csv'),Path('REPORT.ru.md'),Path('REPORT.en.md')]:
 msg+=sha(p)+'  '+p.name+'\n'
Path('verification.txt').write_bytes(msg.encode())
print(msg)

