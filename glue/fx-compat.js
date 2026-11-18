/*
 * Compatibility shim for running the LINE Chrome extension bundle (MV3)
 * inside Firefox (MV2). Loaded synchronously (no defer) from every extension
 * HTML page, before the app bundles execute.
 */
(function () {
  'use strict';
  if (typeof chrome === 'undefined') return;

  // MV3 uses chrome.action.*, Firefox MV2 only has chrome.browserAction.
  // main.js calls chrome.action.setBadgeText inside a React useEffect; without
  // the alias that throws and takes the whole UI down.
  if (!chrome.action && chrome.browserAction) {
    try {
      chrome.action = chrome.browserAction;
    } catch (e) {
      /* assignment failed; nothing else we can do */
    }
  }

  // Some chrome.* APIs in Firefox do not return a Promise when called without
  // a callback (tabs.getZoom() returns undefined -> main.js crashes with
  // "can't access property then"). Route callback-less calls through the
  // browser.* namespace, which always returns Promises; keep original
  // behaviour when a callback is passed.
  if (typeof browser !== 'undefined') {
    var wrap = function (chromeObj, browserObj, names) {
      names.forEach(function (name) {
        var orig = chromeObj && chromeObj[name];
        var prom = browserObj && browserObj[name];
        if (typeof orig !== 'function' || typeof prom !== 'function') return;
        try {
          chromeObj[name] = function () {
            var args = Array.prototype.slice.call(arguments);
            if (args.length && typeof args[args.length - 1] === 'function') {
              return orig.apply(this, args);
            }
            try {
              return prom.apply(browserObj, args);
            } catch (e) {
              return orig.apply(this, args);
            }
          };
        } catch (e) {
          /* some namespaces are read-only; skip */
        }
      });
    };
    try {
      wrap(chrome.tabs, browser.tabs, ['getZoom', 'setZoom', 'get', 'getCurrent']);
      wrap(chrome.windows, browser.windows,
        ['create', 'update', 'get', 'getAll', 'getCurrent', 'getLastFocused']);
      wrap(chrome.storage && chrome.storage.local, browser.storage && browser.storage.local,
        ['get', 'set', 'remove', 'clear']);
      wrap(chrome.cookies, browser.cookies,
        ['get', 'getAll', 'set', 'remove']);
      wrap(chrome.notifications, browser.notifications,
        ['create', 'clear', 'update', 'getAll']);
    } catch (e) {
      /* namespaces may be undefined if permissions change; skip */
    }
  }

  // Firefox extension pages expose no ServiceWorker API. The app's unload
  // handler dereferences navigator.serviceWorker.controller unconditionally;
  // stub it so that no-ops instead of throwing.
  if (!('serviceWorker' in navigator)) {
    try {
      Object.defineProperty(navigator, 'serviceWorker', {
        configurable: true,
        value: {
          controller: null,
          ready: Promise.resolve({ active: null }),
          register: function () {
            return Promise.reject(
              new Error('service workers are unavailable on moz-extension origins')
            );
          },
          getRegistration: function () {
            return Promise.resolve(undefined);
          },
          getRegistrations: function () {
            return Promise.resolve([]);
          },
          addEventListener: function () {},
          removeEventListener: function () {},
        },
      });
    } catch (e) {
      /* ignore */
    }
  }
})();
