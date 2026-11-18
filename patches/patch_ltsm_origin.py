"""Patch the LTSM sandbox bundle so its embedded origin allowlist accepts
Firefox.

The LINE LTSM (secure key storage wasm) only initialises when the extension
origin is one of two hardcoded chrome-extension:// origins. Under Firefox the
origin is moz-extension://<uuid>, so the INIT command fails with
"Invalid origin" and the whole app stalls on the splash screen.

Two surgical replacements in static/js/ltsmSandbox.js:
1. the JS-side allowlist key lookup  (origin ternary -> official LINE origin)
2. the wasm import "w" that feeds location.origin to the license validator

Each pattern must occur exactly once; the script refuses to patch otherwise.

Usage: python -I patch_ltsm_origin.py <path to ltsmSandbox.js>
"""
import sys
from pathlib import Path

path = Path(sys.argv[1])
src = path.read_text(encoding='utf-8')

LINE_EXT_ORIGIN = 'chrome-extension://ophjlpahpchlmihnnnihgmmeilfjmjjc'

PATCHES = [
    # JS allowlist key: force the official LINE extension origin
    ('"null"!==window.origin?window.origin:window.location.origin',
     f'"{LINE_EXT_ORIGIN}"'),
    # wasm import w(): origin string handed to the license validator inside wasm
    ('w:function(){var e=window.location.origin,t=',
     f'w:function(){{var e="{LINE_EXT_ORIGIN}",t='),
]

for old, new in PATCHES:
    n = src.count(old)
    if n != 1:
        sys.exit(f'REFUSING: pattern occurs {n}x (expected 1): {old[:60]}...')
    if new in src and old not in src:
        print(f'already patched: {old[:50]}...')
        continue
    src = src.replace(old, new)
    print(f'patched: {old[:58]}...')

# final sanity: patched markers present, no leftover ternary
assert src.count(f'var e="{LINE_EXT_ORIGIN}",t=') == 1
assert '"null"!==window.origin' not in src
path.write_text(src, encoding='utf-8')
print(f'OK -> {path}')
