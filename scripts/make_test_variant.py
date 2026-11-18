"""Build a TEST variant of the port for headless smoke testing:

1. fx-background.js: auto-open the panel window on install (replaces the
   toolbar click, which Marionette cannot perform).
2. fx-smoke-probe.js + <script src> in index.html: reports app state and
   errors via console.error (picked up in the gecko log through the
   devtools.console.stdout prefs). Inline <script> is NOT an option - the
   extension CSP blocks it - so probes must be external files.
3. fx-smoke-ltsm.js + <script src> in ltsmSandbox.html: CSP/wasm diagnostics
   for the LTSM sandbox (its INIT fails on Firefox).

The shipped XPI stays untouched.

Usage: python -I make_test_variant.py <src_root> <out_test_root>
"""
import shutil
import sys
from pathlib import Path

src, dst = Path(sys.argv[1]), Path(sys.argv[2])
if dst.exists():
    shutil.rmtree(dst)
shutil.copytree(src, dst)

# 1. auto-open on install
bg = dst / 'fx-background.js'
extra = """

// *** TEST BUILD ONLY - smoke: auto-open panel after install ***
chrome.runtime.onInstalled.addListener(() => {
  const api = typeof browser !== 'undefined' ? browser : chrome;
  api.windows.create({
    url: chrome.runtime.getURL('index.html'),
    type: 'panel',
    width: 800,
    height: 580,
  });
});
"""
bg.write_text(bg.read_text(encoding='utf-8') + extra, encoding='utf-8')

# 2. index.html probe (external file - CSP blocks inline scripts)
probe_js = '''/* TEST BUILD ONLY - smoke probe */
(function () {
  function report(tag, payload) {
    try { console.error('SMOKE ' + tag + ' ' + JSON.stringify(payload)); } catch (e) {}
  }
  window.addEventListener('error', function (e) {
    report('ERR', { m: e.message, f: e.filename, l: e.lineno });
  });
  window.addEventListener('unhandledrejection', function (e) {
    report('REJ', { m: String(e.reason).slice(0, 300) });
  });
  // all sandbox-protocol messages the parent page receives (capture phase,
  // registered before main.js): shows RESPONSE/ERROR payloads
  window.addEventListener('message', function (e) {
    var d = e.data;
    if (d && typeof d === 'object' && d.sandboxId) {
      report('MSG-IN', d);
    }
  }, true);
  window.addEventListener('load', function () {
    setTimeout(function () {
      var r = document.getElementById('root'), m = document.getElementById('modal-root');
      var s = {
        href: location.href,
        rootChildren: r ? r.children.length : -1,
        modalChildren: m ? m.children.length : -1,
        bodyText: (document.body.innerText || '').replace(/\\s+/g, ' ').slice(0, 260),
        hasChromeAction: (typeof chrome !== 'undefined') && !!chrome.action,
        setBadgeTextType: (typeof chrome !== 'undefined' && chrome.action)
          ? typeof chrome.action.setBadgeText : 'none',
        getZoomPromise: (typeof chrome !== 'undefined' && chrome.tabs && chrome.tabs.getZoom)
          ? typeof chrome.tabs.getZoom().then : 'none',
        extId: (typeof chrome !== 'undefined' && chrome.runtime) ? chrome.runtime.id : null,
        swInNavigator: ('serviceWorker' in navigator)
      };
      report('STATE', s);
    }, 15000);
  });
})();
'''
(dst / 'fx-smoke-probe.js').write_text(probe_js, encoding='utf-8')
index = dst / 'index.html'
index.write_text(
    index.read_text(encoding='utf-8').replace(
        '</body>', '<script src="/fx-smoke-probe.js"></script></body>'),
    encoding='utf-8')

# 3. ltsmSandbox.html diagnostics (external file)
ltsm_js = '''/* TEST BUILD ONLY - ltsm diagnostics */
(function () {
  // mirror console.log/warn/info into console.error so the gecko log
  // (which only forwards console.error) captures emscripten printErr output
  ['log', 'warn', 'info'].forEach(function (m) {
    var orig = console[m] && console[m].bind(console);
    console[m] = function () {
      try {
        console.error('SMOKE C-' + m + ' ' + Array.prototype.join.call(arguments, ' '));
      } catch (e) {}
      if (orig) orig.apply(console, arguments);
    };
  });
  window.addEventListener('error', function (e) {
    console.error('SMOKE LTSM-ERR ' + e.message + ' @' + (e.filename || '') + ':' + (e.lineno || 0));
  });
  window.addEventListener('unhandledrejection', function (e) {
    console.error('SMOKE LTSM-REJ ' + String(e.reason).slice(0, 300));
  });
  WebAssembly.compile(new Uint8Array([0, 97, 115, 109, 1, 0, 0, 0])).then(
    function () { console.error('SMOKE WASM-CSP-OK'); },
    function (e) { console.error('SMOKE WASM-CSP-BLOCKED ' + e); });
  // wasm fetch tracing
  var of = window.fetch;
  window.fetch = function (u) {
    if (String(u).indexOf('.wasm') >= 0) {
      console.error('SMOKE FETCH ' + String(u));
      return of.apply(this, arguments).then(function (r) {
        console.error('SMOKE FETCH-OK status=' + r.status + ' ct=' +
          (r.headers && r.headers.get('content-type')));
        return r;
      }, function (e) { console.error('SMOKE FETCH-FAIL ' + e); throw e; });
    }
    return of.apply(this, arguments);
  };
  // direct probe of the wasm asset
  of.call(window, '/static/js/ltsm.wasm').then(function (r) {
    console.error('SMOKE DIRECT-WASM status=' + r.status + ' ct=' +
      (r.headers && r.headers.get('content-type')));
  }, function (e) { console.error('SMOKE DIRECT-WASM-FAIL ' + e); });
  var ois = WebAssembly.instantiateStreaming;
  WebAssembly.instantiateStreaming = function () {
    console.error('SMOKE STREAM-CALLED');
    return ois.apply(this, arguments).then(
      function (r) {
        console.error('SMOKE WASM-STREAM-OK');
        try {
          var ex = r && r.instance && r.instance.exports;
          if (ex) {
            Object.keys(ex).forEach(function (k) {
              var f = ex[k];
              if (typeof f === 'function') {
                ex[k] = function () {
                  try { return f.apply(this, arguments); }
                  catch (err) {
                    console.error('SMOKE EXPORT-TRAP ' + k + ': ' + err);
                    throw err;
                  }
                };
              }
            });
            console.error('SMOKE EXPORTS-WRAPPED n=' + Object.keys(ex).length);
          }
        } catch (e) { console.error('SMOKE EXPORT-WRAP-FAIL ' + e); }
        return r;
      },
      function (e) { console.error('SMOKE WASM-STREAM-FAIL ' + e); throw e; });
  };
  var oi = WebAssembly.instantiate;
  WebAssembly.instantiate = function () {
    return oi.apply(this, arguments).then(
      function (r) { console.error('SMOKE WASM-INSTANTIATE-OK'); return r; },
      function (e) { console.error('SMOKE WASM-INSTANTIATE-FAIL ' + e); throw e; });
  };
  var OM = WebAssembly.Module;
  WebAssembly.Module = function (buf) {
    console.error('SMOKE WASM-MODULE-NEW');
    var m = Reflect.construct(OM, [buf]);
    console.error('SMOKE WASM-MODULE-OK');
    return m;
  };
  // outgoing sandbox protocol messages (both own window and parent)
  var op = window.postMessage.bind(window);
  window.postMessage = function (msg) {
    try {
      if (msg && typeof msg === 'object' && msg.sandboxId) {
        console.error('SMOKE MSG-OUT ' + JSON.stringify(msg).slice(0, 500));
      }
    } catch (e) {}
    return op.apply(window, arguments);
  };
  try {
    var opp = window.parent.postMessage.bind(window.parent);
    window.parent.postMessage = function (msg) {
      try {
        if (msg && typeof msg === 'object' && msg.sandboxId) {
          console.error('SMOKE MSG-TO-PARENT ' + JSON.stringify(msg).slice(0, 600));
        }
      } catch (e) {}
      return opp.apply(window.parent, arguments);
    };
  } catch (e) { console.error('SMOKE PARENT-HOOK-FAIL ' + e); }
  // incoming sandbox-protocol messages seen by the sandbox page
  window.addEventListener('message', function (e) {
    var d = e.data;
    if (d && typeof d === 'object' && d.sandboxId) {
      console.error('SMOKE LTSM-MSG-IN ' + JSON.stringify(d).slice(0, 300));
    }
  }, true);
})();
'''
(dst / 'fx-smoke-ltsm.js').write_text(ltsm_js, encoding='utf-8')
ltsm = dst / 'ltsmSandbox.html'
ltsm.write_text(
    ltsm.read_text(encoding='utf-8').replace(
        '</body>', '<script src="/fx-smoke-ltsm.js"></script></body>'),
    encoding='utf-8')
print(f'test variant at {dst} (auto-open + external probes)')
