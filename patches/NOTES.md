# Patches applied to the official bundle

Everything under `static/` is byte-identical to the official Chrome
extension CRX (v3.7.2) **except** the two surgical patches below. They are
applied by `patches/patch_ltsm_origin.py`, which verifies each original
pattern occurs exactly once and refuses to patch otherwise (so a future
LINE version with changed code fails loudly instead of silently).

## 1. LTSM origin allowlist (JS side)

- File: `static/js/ltsmSandbox.js`
- Original: `"null"!==window.origin?window.origin:window.location.origin`
- Patched: `"chrome-extension://ophjlpahpchlmihnnnihgmmeilfjmjjc"`

The LTSM secure key store (WebAssembly) validates the extension origin
against a hardcoded allowlist of LINE's official Chrome extension origins.
Firefox extension origins are `moz-extension://<uuid>`, so the sandbox
`init` command failed with `Invalid origin` and the whole app hung on the
splash screen. The patch substitutes LINE's **own official extension
origin** constant, so the shipped token-lookup path stays exactly the code
path LINE wrote for its own extension.

## 2. Origin string fed to the wasm license validator

- File: `static/js/ltsmSandbox.js`
- Original: `w:function(){var e=window.location.origin,t=`
- Patched: `w:function(){var e="chrome-extension://ophjlpahpchlmihnnnihgmmeilfjmjjc",t=`

The emscripten import `w` hands `window.location.origin` to the license
validator inside the wasm module — same allowlist, same rationale.

Both patches substitute the same constant (LINE's official extension
origin) and nothing else. No keys, no tokens, no validation logic touched.

## Non-patch differences (port glue, files originate in this repo)

- MV3 background service worker -> MV2 event page (`fx-background.js`)
- `chrome.action.*` -> `chrome.browserAction` alias plus Promise shims
  (`fx-compat.js`). Firefox's `chrome.*` namespace returns `undefined`
  instead of a Promise for some APIs when called without a callback
  (e.g. `chrome.tabs.getZoom()`), which crashed the app at module init.
- `chrome.system.display` centering -> center against the last focused
  browser window (API does not exist in Firefox)
- Sticker cache service worker (`cache.js`) dropped - moz-extension pages
  have no service workers; stickers load from the network
- Manifest `sandbox` key dropped - sandbox pages run as ordinary extension
  pages under Firefox (WASM loads fine, MIME `application/wasm` verified)
- Compat shim `<script>` injected into `popup.html`, `ltsmSandbox.html`,
  `cropperSandbox.html` before the app bundles (`patches/inject_shim.py`)
- UI theme (`fx-interface.css`), icons (`glue/icons/`), page head favicon -
  cosmetic only
