from pathlib import Path
import hashlib,json,zipfile
p=Path(__file__).resolve().parent
i=json.loads((p/'index.json').read_text())
out=p/i['archive']
with out.open('wb') as f:
    for s in i['segments']:
        b=(p/s['name']).read_bytes()
        assert len(b)==s['bytes']
        assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==s['git_sha']
        f.write(b)
assert out.stat().st_size==i['bytes']
assert hashlib.sha256(out.read_bytes()).hexdigest()==i['sha256']
with zipfile.ZipFile(out) as z:
    assert z.testzip() is None and len(z.namelist())==i['file_count']
print(out)
