# LINE for Firefox

**Read this in:** [English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [ไทย](README.th.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Bahasa Indonesia](README.id.md) · [Español](README.es.md)

> **Unofficial port — not affiliated with LINE.** This project makes **LINE's
> official Chrome extension** (v3.7.2) runnable in Mozilla Firefox.
> LINE and the LINE logo are trademarks of LY Corporation. All application
> code inside the release artifact is © LY Corporation, all rights reserved,
> redistributed byte-identical and unmodified (except the two documented
> patches in [patches/NOTES.md](patches/NOTES.md)) solely for Firefox
> interoperability. This repository itself contains no LINE code — only the
> port glue, patches, theme and build pipeline. Rights holders may request
> removal at any time; requests are honored immediately.

Firefox (Manifest V2) port of the official
[LINE Chrome extension](https://chromewebstore.google.com/detail/line/ophjlpahpchlmihnnnihgmmeilfjmjjc).

## Install

### Temporary load — any Firefox, no signing

1. Download `line-3.7.2-firefox.xpi` from **Releases**.
2. Open `about:debugging#/runtime/this-firefox` → **Load Temporary Add-on…**
3. Pick the `.xpi`, then click the LINE icon in the toolbar — an 800×580
   chat panel opens.

Temporary loads reset when Firefox restarts (load again; the login state
persists in extension storage, no re-scan needed).

### Permanent options

- **Self-sign once**: submit the `.xpi` at
  [addons.mozilla.org/developers](https://addons.mozilla.org/developers/)
  → *Submit a New Add-on* → **On your own hosting**. You get a permanently
  signed `.xpi` back.
- **Nightly / Dev. Edition / ESR**: set `xpinstall.signatures.required`
  to `false` in `about:config`.

## Interface languages (11)

The UI follows the browser language automatically.

| Official | Hidden (bundled, unlisted) |
|---|---|
| English, 日本語, 한국어, ไทย, 简体中文, 繁體中文 | Русский, Türkçe, Bahasa Indonesia, Español (ES), Español (LatAm) |

All eleven verified to switch in Firefox 160 (see
[docs/VERIFICATION.md](docs/VERIFICATION.md)).

## What the port changes vs. the official extension

- MV3 background service worker → MV2 event page (`glue/fx-background.js`)
- `chrome.action` → `browserAction` alias + Promise shims
  (`glue/fx-compat.js`)
- LTSM (E2EE key store) origin allowlist — two surgical patches, see
  [patches/NOTES.md](patches/NOTES.md)
- Sticker cache service worker dropped (no SW on `moz-extension://`;
  stickers load from the network)
- Window centering via last focused browser window (`system.display` is
  Chrome-only)
- Custom UI theme + icons (cosmetic)

## Build it yourself

Python 3.8+, standard library only. Firefox + `pip install selenium` needed
only for the optional smoke test.

```bash
python scripts/fetch_crx.py -o crx/line.crx            # behind a proxy: set https_proxy first
python -I scripts/crx_extract.py crx/line.crx extracted
python -I scripts/build_port.py   extracted firefox
python -I scripts/validate.py     firefox
python -I scripts/package_xpi.py  firefox line-3.7.2-firefox.xpi
```

Optional headless verification (Linux/macOS: point `FIREFOX_BIN` at your
Firefox binary):

```bash
pip install selenium
python -I scripts/make_test_variant.py firefox build/firefox-test
python -I scripts/package_xpi.py build/firefox-test build/line-test.xpi
python -I scripts/smoke_test.py "$(pwd)/build/line-test.xpi" --auto-open
```

## Verification

See [docs/VERIFICATION.md](docs/VERIFICATION.md). Headline: addons-linter
0 errors; Firefox 160 headless smoke — install, panel window, app boot to
the login screen, LTSM E2EE init + API request signing all PASS, zero
console errors. Not yet verified with a real account: messaging, calls,
screen capture, desktop notifications.

## Legal notice

- **LINE application code** (everything under `static/`, `_locales/` in the
  built artifact): © LY Corporation, all rights reserved. No license is
  granted; redistributed for interoperability only.
- **This repository's own files** (`glue/`, `patches/`, `scripts/`, `docs/`):
  MIT License — you may reuse them freely, with no warranty.
- The name "LINE" and the LINE logo belong to LY Corporation and are used
  here descriptively, to indicate what the ported extension is for.

## Sponsor

This project is sponsored and maintained with the support of:

**[Tiwa Labs (tiwa.si / 提瓦智能)](https://tiwa.si/)**
🔗 https://tiwa.si

Independent research and engineering studio building browser extensions,
AI tooling, and open technical references.

<p>
  <a href="https://tiwa.si/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://tiwa.si/assets/brand/badge-maintained-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="https://tiwa.si/assets/brand/badge-maintained-light.svg">
      <img alt="Maintained by tiwa.si" src="https://tiwa.si/assets/brand/badge-maintained-dark.svg" height="28">
    </picture>
  </a>
</p>
