"""Headless Firefox smoke test for the LINE Firefox port.

Usage:
  python -I smoke_test.py <abs path to xpi> [--auto-open]

--auto-open : the xpi must be the TEST variant (auto-opens index.html on
              install, carries a probe that reports via document.title +
              console.error). Verifies: window opened via moz-extension://,
              probe state (React mounted, chrome.action alias, promise shim),
              and zero probe-reported errors.
              Without the flag only install + background boot are checked.
"""
import json
import os
import re
import pathlib
import sys
import tempfile
import time

from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service

# Windows console may be GBK; probe bodyText can be any script
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

XPI = sys.argv[1]
AUTO_OPEN = '--auto-open' in sys.argv
LOCALE = None
if '--locale' in sys.argv:
    LOCALE = sys.argv[sys.argv.index('--locale') + 1]
EXT_ID = 'line-chrome-port@zcode.work'
FIREFOX = os.environ.get('FIREFOX_BIN', r'C:\Program Files\Mozilla Firefox\firefox.exe')

workdir = tempfile.mkdtemp(prefix='ff-line-smoke-')
profile = os.path.join(workdir, 'profile')
os.makedirs(profile)
gecko_log = os.path.join(workdir, 'gecko.log')

opts = Options()
opts.binary_location = FIREFOX
opts.add_argument('-headless')
opts.add_argument('-profile')
opts.add_argument(profile)
opts.add_argument('-new-instance')
opts.set_preference('browser.shell.checkDefaultBrowser', False)
opts.set_preference('browser.aboutwelcome.enabled', False)
opts.set_preference('browser.startup.page', 0)
if LOCALE:
    # navigator.language / Accept-Language follow these in Firefox
    opts.set_preference('intl.locale.requested', LOCALE)
    opts.set_preference('intl.accept_languages', LOCALE + ',' + LOCALE.split('-')[0])
# pipe console API calls from content AND chrome contexts to stdout -> gecko log
opts.set_preference('devtools.console.stdout.content', True)
opts.set_preference('devtools.console.stdout.chrome', True)

failures = []
service = Service(log_output=gecko_log)
driver = webdriver.Firefox(options=opts, service=service)


def read_log_lines():
    if not os.path.exists(gecko_log):
        return []
    return pathlib.Path(gecko_log).read_text(
        encoding='utf-8', errors='replace').splitlines()


try:
    # snapshot BEFORE install: onInstalled -> windows.create can beat us back
    start_handles = set(driver.window_handles)

    print('firefox session up, installing add-on ...')
    installed_id = driver.install_addon(XPI, temporary=True)
    print('installed add-on id:', installed_id)
    if installed_id != EXT_ID:
        failures.append(f'unexpected add-on id: {installed_id}')

    if AUTO_OPEN:
        app_window = None
        for _ in range(30):
            time.sleep(1)
            handles = set(driver.window_handles) - start_handles
            if handles:
                app_window = handles.pop()
                break
        if not app_window:
            failures.append('auto-open window never appeared (background create failed?)')
        else:
            driver.switch_to.window(app_window)
            print('app window url:', driver.current_url)
            if not driver.current_url.startswith('moz-extension://'):
                failures.append(f'app window url not moz-extension: {driver.current_url}')
            elif 'index.html' not in driver.current_url:
                failures.append(f'app window did not load index.html: {driver.current_url}')

            # probe reports via console.error ("SMOKE STATE {...}") which
            # Marionette forwards into the gecko log; title reads are blocked
            # in privileged scopes. Fires at load + 15s.
            smoke_state = None
            for _ in range(45):
                time.sleep(1)
                for line in read_log_lines():
                    if 'SMOKE STATE ' in line:
                        raw = line.split('SMOKE STATE ', 1)[1].strip()
                        # gecko log wraps console output in quotes with escaped
                        # inner quotes: console.error: "SMOKE STATE {\"a\":1}"
                        if raw.endswith('"'):
                            raw = raw[:-1]
                        raw = raw.replace('\\"', '"')
                        # Firefox console escapes Latin-1 chars as \xNN
                        raw = re.sub(
                            r'\\x([0-9a-fA-F]{2})',
                            lambda m: chr(int(m.group(1), 16)), raw)
                        try:
                            smoke_state = json.loads(raw)
                            break
                        except json.JSONDecodeError:
                            print('probe line not JSON:', line[:200])
                if smoke_state:
                    break
            print('== probe state ==')
            if smoke_state is None:
                failures.append('probe never reported (app page may have crashed before load)')
            else:
                for k, v in smoke_state.items():
                    print(f'  {k}: {v}')
                if smoke_state.get('rootChildren', 0) <= 0:
                    failures.append(f"React root empty (rootChildren={smoke_state.get('rootChildren')})")
                if not str(smoke_state.get('bodyText', '')).strip():
                    failures.append('body has no visible text - app did not render')
                if smoke_state.get('extId') != EXT_ID:
                    failures.append(f"chrome.runtime.id mismatch: {smoke_state.get('extId')}")
                if not smoke_state.get('hasChromeAction'):
                    failures.append('chrome.action alias missing - shim not loaded')
                if smoke_state.get('setBadgeTextType') != 'function':
                    failures.append('chrome.action.setBadgeText not a function')
                if smoke_state.get('getZoomPromise') not in ('object', 'function'):
                    failures.append(
                        f"chrome.tabs.getZoom() does not return a promise: "
                        f"{smoke_state.get('getZoomPromise')}")
    else:
        time.sleep(8)
finally:
    driver.quit()

print('== geckodriver log: extension-related lines ==')
probe_errors = []
ext_errors = []
for line in read_log_lines():
    if 'SMOKE ' in line:
        tag = line.split('SMOKE ', 1)[1][:4]
        print('  ' + line[:300])
        if tag in ('ERR ', 'REJ '):
            probe_errors.append(line)
    elif 'moz-extension' in line and any(
            t in line for t in ('error', 'Error', 'Uncaught', 'exception', 'Exception')):
        ext_errors.append(line)
        print('  ' + line[:300])
if probe_errors:
    failures.append(f'{len(probe_errors)} probe-reported page errors (SMOKE ERR/REJ)')
fatal = [l for l in ext_errors if 'Uncaught' in l or 'JavaScript error' in l]
if fatal:
    failures.append(f'{len(fatal)} fatal JS errors on extension pages')
print(f'  ({len(probe_errors)} probe errors, {len(ext_errors)} error-ish moz-extension lines, {len(fatal)} fatal)')
print('full gecko log:', gecko_log)

print()
if failures:
    print('SMOKE RESULT: FAIL')
    for f in failures:
        print('  -', f)
    sys.exit(1)
print('SMOKE RESULT: PASS')
