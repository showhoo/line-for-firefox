"""Package the firefox/ extension directory into an .xpi (zip) archive.

Usage: python -I package_xpi.py <ext_root> <out_xpi>
"""
import sys
import zipfile
from pathlib import Path

root = Path(sys.argv[1])
out = Path(sys.argv[2])

files = sorted(p for p in root.rglob('*') if p.is_file())
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
    for p in files:
        zf.write(p, p.relative_to(root).as_posix())

# verify in a fresh read-mode handle (testzip inside a write handle is bogus)
with zipfile.ZipFile(out) as zf:
    bad = zf.testzip()
    if bad:
        sys.exit(f'corrupt zip member: {bad}')
    names = set(zf.namelist())
    for p in files:
        rel = p.relative_to(root).as_posix()
        if zf.read(rel) != p.read_bytes():
            sys.exit(f'content mismatch after zip: {rel}')
print(f'{out} <- {len(files)} files, {out.stat().st_size} bytes, {len(names)} verified byte-identical')
