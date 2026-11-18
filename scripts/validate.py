"""Static validation of the Firefox port directory.

Usage: python -I validate.py <ext_root>
"""
import json
import re
import sys
from pathlib import Path

root = Path(sys.argv[1])
errors, warnings = [], []

# 1. manifest
manifest = json.loads((root / 'manifest.json').read_text(encoding='utf-8'))
if manifest.get('manifest_version') != 2:
    errors.append('manifest_version != 2')
if 'update_url' in manifest:
    warnings.append('update_url still present')
gecko = manifest.get('browser_specific_settings', {}).get('gecko', {})
if not re.match(r'^[^@\s]+@[^@\s]+$', gecko.get('id', '')):
    errors.append('missing/invalid gecko id')
if 'system.display' in manifest.get('permissions', []):
    errors.append('system.display permission kept (breaks Firefox install)')

# 2. referenced files exist
for icon in manifest.get('icons', {}).values():
    if not (root / icon).exists():
        errors.append(f'icon missing: {icon}')
for icon in manifest.get('browser_action', {}).get('default_icon', {}).values():
    if not (root / icon).exists():
        errors.append(f'action icon missing: {icon}')
for script in manifest.get('background', {}).get('scripts', []):
    if not (root / script).exists():
        errors.append(f'background script missing: {script}')

# 3. html-referenced assets exist (src=/href= with leading /)
for html in root.glob('*.html'):
    src = html.read_text(encoding='utf-8')
    for m in re.finditer(r'(?:src|href)="(/[^"]+)"', src):
        target = root / m.group(1).lstrip('/')
        if not target.exists():
            errors.append(f'{html.name} references missing {m.group(1)}')
    if '/fx-compat.js' not in src:
        errors.append(f'{html.name} missing shim include')

# 4. no Chrome-only leftovers
for js in root.glob('*.js'):
    text = js.read_text(encoding='utf-8')
    if re.search(r'chrome\.system\.display', text):
        errors.append(f'{js.name} still calls system.display')
    if 'chrome.action.onClicked' in text and js.name.startswith('fx-'):
        errors.append(f'{js.name} uses chrome.action instead of browserAction')

# 5. Chrome-only leftovers must be gone
for leftover in ('_metadata', 'background.js', 'cache.js'):
    if (root / leftover).exists():
        errors.append(f'Chrome-only leftover present: {leftover}')

print('== inventory check ==')
have = {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
print(f'files in port: {len(have)}')
print(f'checks: {"PASS" if not errors else "FAIL"}')
for e in errors:
    print(f'  ERROR: {e}')
for w in warnings:
    print(f'  WARN: {w}')
sys.exit(1 if errors else 0)
