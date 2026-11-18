"""Scan bundles for unicode-escaped (\\uXXXX) text by script range.

Usage: python -I locale_scan.py <root with .js files>
"""
import re
import sys
from pathlib import Path

RANGES = {
    'cjk': [r'\\u4e[0-9a-f]{2}', r'\\u4f[0-9a-f]{2}', r'\\u5[0-9a-f]{2}',
            r'\\u6[0-9a-f]{2}', r'\\u7[0-9a-f]{2}', r'\\u8[0-9a-f]{2}',
            r'\\u9[0-9a-f]{2}'],
    'kana': [r'\\u30[4-9a-f][0-9a-f]'],
    'hangul': [r'\\ua[c-f][0-9a-f]{2}', r'\\u[bcd][0-6][0-9a-f]{2}'],
    'thai': [r'\\u0e[0-9a-f]{2}'],
    'cyrillic': [r'\\u04[0-9a-f]{2}'],
    'turkish': [r'\\u0130', r'\\u0131', r'\\u015f', r'\\u015e',
                r'\\u011f', r'\\u011e'],
    'spanish': [r'\\u00f1', r'\\u00d1', r'\\u00bf', r'\\u00a1'],
}


def count(s):
    out = {}
    for name, pats in RANGES.items():
        n = 0
        for p in pats:
            n += len(re.findall(p, s))
        out[name] = n
    return out


root = Path(sys.argv[1])
for f in sorted(root.rglob('*.js')):
    s = f.read_text(encoding='utf-8', errors='replace')
    c = count(s)
    if any(c.values()):
        print(f.name, c)
