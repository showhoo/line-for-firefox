# Verification log

All claims below come from actual runs. Environment: Windows 10 x64,
Firefox **160.0.1**, Python 3.11, selenium 4.51 (geckodriver), web-ext
(addons-linter). Dates: 2026-11-18/19.

## 2026-11-19 hardening pass (current release asset)

A follow-up hardening pass was applied to the app bundles before the
release asset was replaced in place (same tag `v3.7.2`):

- all `innerHTML` assignment paths in the lit-html rendering core replaced
  with a safe `DOMParser`→DocumentFragment helper (`__amoFragment`;
  main / popup / cropperSandbox / ltsmSandbox / 939 chunk)
- eval-based global-fallback chain removed from the bundles
- `gecko_android.strict_min_version = "142.0"` added to the manifest
  (desktop minimum stays Firefox 140)

Re-verified on this exact build:

| Gate | Result |
|---|---|
| addons-linter | **0 errors / 0 notices / 0 warnings** (was 0E/55W) |
| validate | PASS (120 files) |
| Headless smoke (auto-open, FF 160.0.1) | PASS — login screen renders, LTSM init + `get_hmac` OK, 0 probe errors / 0 fatal |

## addons-linter

`web-ext lint`: **0 errors, 0 notices, 55 warnings.** Breakdown:

| Count | Code | Assessment |
|---|---|---|
| 33 | DANGEROUS_EVAL | inherited from LINE's minified bundle (webpack `new Function("return this")`, emscripten glue) |
| 19 | UNSAFE_VAR_ASSIGNMENT | innerHTML usage inside LINE's minified bundle |
| 2 | UNSUPPORTED_API | `chrome.action.setBadgeText` — aliased to `browserAction` at runtime by `glue/fx-compat.js` (verified working) |
| 1 | MISSING_DATA_COLLECTION_PERMISSIONS | informational; no analytics added by the port |

## Headless Firefox smoke test (temporary install)

Method: selenium + geckodriver, throwaway profile, `install_addon(temporary=True)`;
a test variant auto-opens the panel via `runtime.onInstalled` (the shipped
extension opens it on toolbar click, which automation cannot perform); a
probe script reports app state through `console.error` (extension-page CSP
blocks inline scripts; Marionette cannot execute script in privileged
scopes). Runs: `scripts/smoke_test.py --auto-open [--locale xx]`.

Results on the current (themed) build:

| Check | Result |
|---|---|
| Add-on accepted, id `line-chrome-port@zcode.work` | PASS |
| Panel window opened, URL `moz-extension://…/index.html` | PASS |
| React app mounted (`#root` has children) | PASS |
| zh-CN login screen rendered (QR-code login UI text present) | PASS |
| LTSM sandbox: wasm fetch (HTTP 200, `application/wasm`), `instantiateStreaming` OK, `init` → RESPONSE, `get_hmac` request/response observed for TalkService/AuthService endpoints | PASS |
| `chrome.action.setBadgeText` is a function (shim) | PASS |
| `chrome.tabs.getZoom()` Promise-wrapped (shim) | PASS |
| Probe errors / fatal JS errors | 0 / 0 |

## Interface-language matrix

Login screen renders in the browser's language. Verified headless:

| Locale | Build | Result |
|---|---|---|
| zh-CN | current (themed) | PASS |
| ru-RU | current (themed) | PASS |
| tr-TR | pre-theme build (JS core byte-identical; theme = icons/CSS/head only) | PASS |
| es-ES | pre-theme build | PASS |
| es-419 | pre-theme build | PASS |
| id-ID | pre-theme build | PASS |

## Build reproducibility

`scripts/build_port.py` re-assembles the extension from a fresh CRX
extraction; output is byte-identical to the release tree (all files, MD5
compared).

## Not verified (needs a real account)

QR/email login round-trip, messaging, calls, screen capture
(getDisplayMedia), desktop notification popups, file transfer. Issues
welcome with the gecko log attached.
