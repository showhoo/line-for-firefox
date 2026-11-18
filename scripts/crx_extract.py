"""Strip CRX3 header and extract the embedded zip archive.

Usage: python -I crx_extract.py <file.crx> <out_dir>
"""
import io
import struct
import sys
import zipfile


def main():
    crx_path, out_dir = sys.argv[1], sys.argv[2]
    with open(crx_path, 'rb') as f:
        data = f.read()
    magic = data[:4]
    if magic != b'Cr24':
        sys.exit(f'not a CRX file: magic={magic!r}')
    version, header_len = struct.unpack('<II', data[4:12])
    print(f'crx version={version} header_len={header_len} total={len(data)}')
    zip_start = 12 + header_len
    zip_bytes = data[zip_start:]
    assert zip_bytes[:2] == b'PK', f'no zip at offset {zip_start}: {zip_bytes[:8]!r}'
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        bad = zf.testzip()
        if bad:
            sys.exit(f'corrupt member: {bad}')
        names = zf.namelist()
        print(f'{len(names)} entries')
        zf.extractall(out_dir)
        print(f'extracted to {out_dir}')


if __name__ == '__main__':
    main()
