from pathlib import Path
import hashlib, json, zipfile
p=Path(__file__).resolve().parent
i=json.loads((p/'index.json').read_text())
out=p/i['archive']
data=bytearray()
for s in i['segments']:
    b=(p/s['name']).read_bytes()
    assert len(b)==s['bytes']
    assert hashlib.sha256(b).hexdigest()==s['sha256']
    assert hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()==s['git_sha']
    data.extend(b)
assert len(data)==i['size'] and hashlib.sha256(data).hexdigest()==i['sha256']
out.write_bytes(data)
with zipfile.ZipFile(out) as z:
    assert len(z.namelist())==i['file_count'] and z.testzip() is None
print(out)
