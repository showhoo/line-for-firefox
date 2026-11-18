"""Inject <script src="/fx-compat.js"></script> before each app bundle <script>
tag in every extension HTML page. Idempotent.

Usage: python -I inject_shim.py <ext_root>
"""
import re
import sys
from pathlib import Path

root = Path(sys.argv[1])
SHIM = '<script src="/fx-compat.js"></script>'

for html in sorted(root.glob('*.html')):
    src = html.read_text(encoding='utf-8')
    if '/fx-compat.js' in src:
        print(f'{html.name}: already patched, skipped')
        continue
    patched, n = re.subn(
        r'(?=<script\b[^>]*\bsrc=)', SHIM, src, count=1
    )
    if n == 0:
        print(f'{html.name}: NO <script src> found, NOT patched')
        continue
    html.write_text(patched, encoding='utf-8')
    print(f'{html.name}: injected before first script tag')
