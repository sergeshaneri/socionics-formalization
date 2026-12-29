from pathlib import Path
import hashlib,zipfile
files=sorted([p for p in Path('.').iterdir() if p.suffix in {'.csv','.json','.md','.py','.txt'} and p.is_file()])
Path('SHA256SUMS').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in files))
with zipfile.ZipFile('../R0023.zip','w') as z:
 for p in files+[Path('SHA256SUMS')]:
  z.writestr(zipfile.ZipInfo(p.name,(2026,12,29,0,0,0)),p.read_bytes(),zipfile.ZIP_DEFLATED)
