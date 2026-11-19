"""Ensure the GitHub repo exists, create a Release and upload the .xpi asset.

Usage:
  python -I scripts/publish_release.py <xpi_path> <tag> [release_title]

Reads the GitHub token from Git Credential Manager via
`git credential fill` - the token is never printed or written to disk.
Runs against api.github.com / uploads.github.com over HTTPS.

Exit codes: 0 = ok (or already existed), 1 = failure.
"""
import json
import subprocess
import sys
import urllib.request
from pathlib import Path

OWNER = 'showhoo'
REPO = 'line-for-firefox'
TOPICS = ['firefox', 'firefox-extension', 'line', 'mv2', 'unofficial', 'port']
DESCRIPTION = ('Unofficial Firefox port of LINE\'s official Chrome extension '
               '(MV2). Not affiliated with LINE or LY Corporation.')
HOMEPAGE = 'https://www.chuangwit.com'
API = 'https://api.github.com'


def gh_token():
    # 1) GH_TOKEN env (exported from the key vault runner), 2) GCM fallback
    import os
    env = os.environ.get('GH_TOKEN')
    if env:
        return env
    p = subprocess.run(['git', 'credential', 'fill'],
                       input='protocol=https\nhost=github.com\n\n',
                       capture_output=True, text=True,
                       cwd=str(Path(__file__).resolve().parent))
    for line in p.stdout.splitlines():
        if line.startswith('password='):
            return line.split('=', 1)[1]
    sys.exit('no GitHub token (set GH_TOKEN or fix credential manager)')


def call(method, url, token, payload=None, raw=None, content_type=None):
    data = None
    headers = {'Authorization': f'Bearer {token}',
               'User-Agent': 'line-for-firefox-publish'}
    if payload is not None:
        data = json.dumps(payload).encode('utf-8')
        headers['Content-Type'] = 'application/json'
    if raw is not None:
        data = raw
        headers['Content-Type'] = content_type
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            body = r.read()
            return r.status, (json.loads(body) if body else {})
    except urllib.error.HTTPError as e:
        body = e.read()
        try:
            return e.code, json.loads(body)
        except json.JSONDecodeError:
            return e.code, {}


def main():
    xpi, tag = Path(sys.argv[1]), sys.argv[2]
    title = sys.argv[3] if len(sys.argv) > 3 else tag
    tok = gh_token()

    # 1. ensure repo
    code, d = call('GET', f'{API}/repos/{OWNER}/{REPO}', tok)
    if code == 200:
        print('repo exists:', d['html_url'])
    else:
        code, d = call('POST', f'{API}/user/repos', tok, payload={
            'name': REPO, 'private': False, 'has_wiki': False,
            'has_projects': False, 'has_discussions': False,
            'description': DESCRIPTION})
        if code not in (200, 201):
            sys.exit(f'repo create failed: {code} {d}')
        print('repo created:', d['html_url'])

    # 2. topics + homepage (sponsor site, shown next to the About title)
    call('PUT', f'{API}/repos/{OWNER}/{REPO}/topics', tok,
         payload={'names': TOPICS})
    call('PATCH', f'{API}/repos/{OWNER}/{REPO}', tok,
         payload={'homepage': HOMEPAGE})

    # 3. ensure release
    code, d = call('GET', f'{API}/repos/{OWNER}/{REPO}/releases/tags/{tag}', tok)
    if code == 200:
        rel = d
        print('release exists:', rel['html_url'])
    else:
        body = (f'Firefox MV2 port of LINE\'s official Chrome extension '
                f'3.7.2.\n\n'
                '## Install (temporary, no signing)\n'
                '`about:debugging#/runtime/this-firefox` -> Load Temporary '
                'Add-on... -> pick the .xpi. For a permanent install, '
                'self-sign once at addons.mozilla.org ("On your own '
                'hosting") - see the README.\n\n'
                '## Notes\n'
                '- Unofficial port; not affiliated with LINE or LY '
                'Corporation (see README legal notice).\n'
                '- 11 UI languages; headless-verified on Firefox 160 '
                '(docs/VERIFICATION.md).')
        code, rel = call('POST', f'{API}/repos/{OWNER}/{REPO}/releases', tok,
                         payload={'tag_name': tag, 'name': title,
                                  'body': body})
        if code not in (200, 201):
            sys.exit(f'release create failed: {code} {rel}')
        print('release created:', rel['html_url'])

    # 4. upload asset (replace if present)
    asset_name = xpi.name
    for a in rel.get('assets', []):
        if a['name'] == asset_name:
            call('DELETE', f"{API}/repos/{OWNER}/{REPO}/releases/assets/"
                           f"{a['id']}", tok)
            print('existing asset deleted, re-uploading')
    up = rel['upload_url'].split('{')[0] + f'?name={asset_name}'
    code, d = call('POST', up, tok, raw=xpi.read_bytes(),
                   content_type='application/octet-stream')
    if code not in (200, 201):
        sys.exit(f'asset upload failed: {code} {d}')
    print(f'asset uploaded: {d.get("browser_download_url")} '
          f'({d.get("size")} bytes)')
    print('DONE')


if __name__ == '__main__':
    main()
