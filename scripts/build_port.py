"""Assemble the Firefox (MV2) extension directory from an official-CRX
extraction, reproducing the release artifact byte for byte.

Usage:
  python -I scripts/build_port.py <extracted_dir> <out_dir>

Repo layout assumed (paths resolved from this script's location):
  glue/       manifest.json, index.html, fx-background.js, fx-compat.js,
              fx-interface.css, icons/*.png, media/fx-line-mark.svg
  patches/    inject_shim.py, patch_ltsm_origin.py

Pipeline:
  1. copy <extracted_dir> -> <out_dir>, strip Chrome-only pieces
  2. overlay glue files (MV2 manifest, port background, compat shim,
     theme CSS, icons)
  3. inject the compat shim <script> into the remaining HTML pages
  4. apply the LTSM origin patch to static/js/ltsmSandbox.js
"""
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    if len(sys.argv) != 3:
        sys.exit('usage: build_port.py <extracted_dir> <out_dir>')
    extracted, out = Path(sys.argv[1]), Path(sys.argv[2])

    if out.exists():
        shutil.rmtree(out)
    shutil.copytree(extracted, out)

    # 1. strip Chrome-only pieces
    for name in ('background.js', 'cache.js', 'manifest.json',
                 'manifest_whale.json'):
        p = out / name
        if p.exists():
            p.unlink()
    meta = out / '_metadata'
    if meta.exists():
        shutil.rmtree(meta)

    # 2. glue overlay
    glue = ROOT / 'glue'
    shutil.copy2(glue / 'manifest.json', out / 'manifest.json')
    shutil.copy2(glue / 'index.html', out / 'index.html')
    shutil.copy2(glue / 'fx-background.js', out / 'fx-background.js')
    shutil.copy2(glue / 'fx-compat.js', out / 'fx-compat.js')
    shutil.copy2(glue / 'fx-interface.css',
                 out / 'static' / 'css' / 'fx-interface.css')
    shutil.copy2(glue / 'media' / 'fx-line-mark.svg',
                 out / 'static' / 'media' / 'fx-line-mark.svg')
    for icon in sorted((glue / 'icons').glob('*.png')):
        shutil.copy2(icon, out / icon.name)

    # 3. compat shim into popup / ltsm / cropper HTML pages
    #    (glue index.html already carries it; inject_shim is idempotent)
    subprocess.run([sys.executable, '-I',
                    str(ROOT / 'patches' / 'inject_shim.py'), str(out)],
                   check=True)

    # 4. LTSM origin patch
    subprocess.run([sys.executable, '-I',
                    str(ROOT / 'patches' / 'patch_ltsm_origin.py'),
                    str(out / 'static' / 'js' / 'ltsmSandbox.js')],
                   check=True)

    n = sum(1 for p in out.rglob('*') if p.is_file())
    print(f'assembled {n} files -> {out}')


if __name__ == '__main__':
    main()
