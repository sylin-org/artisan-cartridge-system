"""Reconstruct and validate the exact r07 engineering artifact ZIP."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
p = Path(__file__).resolve().parent
name = 'ACS_r07_transformation.zip'
parts = [p / f'{name}.part{i:02d}' for i in range(11)]
data = b''.join(f.read_bytes() for f in parts)
assert len(data) == 8202820, 'Incorrect archive length'
assert sha256(data).hexdigest() == '93c7549e40022424172640a6cd668977ca5a7636f4622429217b75f59cbefb24', 'Archive checksum mismatch'
out = p / name
out.write_bytes(data)
with ZipFile(out) as z:
    assert z.testzip() is None, 'Invalid ZIP'
    print(f'{out}: verified {len(z.namelist())} entries')
