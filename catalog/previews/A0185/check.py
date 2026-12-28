from pathlib import Path
import json,re,zipfile,itertools,struct,zlib
from collections import Counter
root=Path(__file__).resolve().parents[3]
paths={int(x['id'][1:]):root/x['source_files'][0]['path'] for x in json.loads((root/'catalog/registry.json').read_bytes())['artifacts'] if x['id'].startswith('A') and x['source_files']}
assert not zipfile.is_zipfile(paths[185])
b=paths[185].read_bytes();p=0
with zipfile.ZipFile(paths[184]) as z:
 for i in range(7):
    sig,v,f,m,tm,d,c,n,u,l,e=struct.unpack_from('<I5H3I2H',b,p)
    assert sig==0x04034b50 and m==8 and not f&8
    name=b[p+30:p+30+l].decode();p+=30+l+e
    raw=b[p:p+n];p+=n
    print(name,n,len(raw))
    if i==6:
        assert name.endswith('/catalogue.json') and n==0
        raw=b[p:];print(len(raw),c,u)
        dec=zlib.decompressobj(-15);dec.decompress(raw,64000000);assert not dec.eof
    else:
        data=zlib.decompress(raw,-15);assert len(data)==u and zlib.crc32(data)==c and data==z.read(name)
