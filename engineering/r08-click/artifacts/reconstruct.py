"""Reconstruct exact r08 archive from committed binary chunks and verify each SHA-256."""
from pathlib import Path
import hashlib, json, zipfile
p = Path(__file__).resolve().parent
index = json.loads((p / "index.json").read_text())
out = p / index["archive"]
chunks = []
for part in index["parts"]:
    data = (p / part["path"]).read_bytes()
    if len(data) != part["bytes"] or hashlib.sha256(data).hexdigest() != part["sha256"]:
        raise ValueError("Invalid chunk: " + part["path"])
    chunks.append(data)
data = b"".join(chunks)
if len(data) != index["size"] or hashlib.sha256(data).hexdigest() != index["sha256"]:
    raise ValueError("Archive verification failed")
out.write_bytes(data)
with zipfile.ZipFile(out) as z:
    if z.testzip() is not None or len(z.namelist()) != index["files"]:
        raise ValueError("ZIP integrity/count check failed")
print(out)
