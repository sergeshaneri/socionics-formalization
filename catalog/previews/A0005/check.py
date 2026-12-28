from pathlib import Path
import json, zipfile, hashlib, struct
folder = Path(__file__).resolve().parent
root = folder.parents[2]
files = {x['id']: root/x['source_files'][0]['path'] for x in json.loads((root/'catalog/registry.json').read_text(encoding='utf8'))['artifacts'] if x['source_files']}
fig = json.loads((folder/'content.json').read_text(encoding='utf8'))['figures']
base = 'tencer-minaev-audit/'
b = files['A0005'].read_bytes()
f = files['A0006'].read_bytes()
assert not zipfile.is_zipfile(files['A0005']) and len(b)==4590395
with zipfile.ZipFile(files['A0006']) as z:
    p=z.start_dir
    assert p==4310154 and f[:p]==b[:p] and z.testzip() is None and len(z.namelist())==20
assert b[p:p+4]==b'PK\x03\x04' and f[p:p+4]==b'PK\x01\x02'
assert [b.count(b'PK'+bytes(t)) for t in [(3,4),(1,2),(5,6)]]==[21,0,0]
n,e=struct.unpack_from('<HH',b,p+26)
assert b[p+30:p+30+n].endswith(b'6a83d91047714bdba4669fd6bda48e71')
assert len(b)-p-30-n-e==280137
assert fig[0]['values']==[21,0,0] and fig[0]['other']==[20,20,1]
assert [f.count(b'PK'+bytes(t)) for t in [(3,4),(1,2),(5,6)]]==fig[0]['other']
