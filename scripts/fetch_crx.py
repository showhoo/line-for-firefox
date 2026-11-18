"""Download the official LINE extension CRX from the Chrome Web Store.

Usage:
  python scripts/fetch_crx.py [-o crx/line.crx]

Standard proxy environment variables (https_proxy / https_proxy) are honored
by urllib automatically. Users behind SOCKS proxies (e.g. mainland China)
need PySocks installed for socks5:// URLs; plain http:// proxies work as-is.

Exit codes: 0 = ok, 1 = download/verify failed.
"""
import argparse
import sys
import urllib.request

CRX_ID = 'ophjlpahpchlmihnnnihgmmeilfjmjjc'  # LINE, LY Corporation
URL = (
    'https://clients2.google.com/service/update2/crx'
    '?response=redirect&acceptformat=crx2,crx3&prodversion=130.0.0.0'
    f'&x=id%3D{CRX_ID}%26uc'
)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('-o', '--output', default='crx/line.crx')
    args = ap.parse_args()

    req = urllib.request.Request(URL, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=300) as resp:
        data = resp.read()

    if data[:4] != b'Cr24':
        sys.exit(f'downloaded file is not a CRX (magic={data[:4]!r})')

    import pathlib
    out = pathlib.Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)
    print(f'{out} <- {len(data)} bytes, CRX header ok')


if __name__ == '__main__':
    main()
