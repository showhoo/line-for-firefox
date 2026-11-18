/*
 * LINE (Chrome extension 3.7.2) background script, ported to Firefox MV2.
 *
 * Differences from the original background.js:
 * - chrome.action.*        -> chrome.browserAction.*   (MV2 namespace)
 * - the system.display API -> not available in Firefox; the panel window is
 *                             centered against the last focused browser window
 *                             instead of the primary display work area.
 * - the "./cache.js" service-worker module (sticker PNG cache) is dropped:
 *   Firefox has no service workers on moz-extension origins. Stickers are
 *   simply fetched from the network every time.
 * - all async calls go through the browser.* namespace (always Promise-based
 *   in Firefox); some chrome.* APIs silently return undefined there.
 * Logic otherwise mirrors the original 1:1 (window reuse, legacy data wipe on
 * first run, toolbar icon on/off + badge color).
 */
'use strict';

const api = typeof browser !== 'undefined' ? browser : chrome;

const ICONS_ON = {
  16: 'line_logo_16x16_on.png',
  24: 'line_logo_24x24_on.png',
  32: 'line_logo_32x32_on.png',
  48: 'line_logo_48x48_on.png',
  64: 'line_logo_64x64_on.png',
  96: 'line_logo_96x96_on.png',
  128: 'line_logo_128x128_on.png',
};
const ICONS_OFF = {
  16: 'line_logo_16x16_off.png',
  24: 'line_logo_24x24_off.png',
  32: 'line_logo_32x32_off.png',
  48: 'line_logo_48x48_off.png',
  64: 'line_logo_64x64_off.png',
  96: 'line_logo_96x96_off.png',
  128: 'line_logo_128x128_off.png',
};

const mainWindowId = {
  get: async () =>
    (await api.storage.local.get('mainWindow'))?.mainWindow ?? null,
  set: async (id) => api.storage.local.set({ mainWindow: id }),
  remove: async () => api.storage.local.remove('mainWindow'),
};

const removeDatabase = (db) =>
  new Promise((resolve, reject) => {
    const req = indexedDB.deleteDatabase(db.name);
    req.onsuccess = () => resolve();
    req.onerror = (e) => reject(e);
    req.onblocked = () => reject(new Error('deleteDatabase blocked'));
  });

// Original behaviour: on first open, wipe storage + IndexedDB left over from
// the legacy (pre-3.x) extension.
const checkAndDeleteLegacyData = async () => {
  const { isOpenedBefore } = await api.storage.local.get('isOpenedBefore');
  if (isOpenedBefore) return;
  await api.storage.local.clear();
  if (typeof indexedDB.databases === 'function') {
    for (const db of await indexedDB.databases()) {
      await removeDatabase(db);
    }
  }
  await api.storage.local.set({ isOpenedBefore: true });
};

// Approximates the primary display work area (Chrome-only API) for centering.
const getCenteredPosition = async () => {
  try {
    const win = await api.windows.getLastFocused();
    if (win && typeof win.left === 'number' && typeof win.top === 'number') {
      return {
        left: Math.floor(win.left + win.width / 2 - 400),
        top: Math.floor(win.top + win.height / 2 - 290),
      };
    }
  } catch (e) {
    /* fall through to default placement */
  }
  return {};
};

chrome.browserAction.onClicked.addListener(async () => {
  const existing = await mainWindowId.get();
  if (existing) {
    let focused = false;
    try {
      const win = await api.windows.update(existing, { focused: true });
      focused = Boolean(win);
    } catch (e) {
      focused = false;
    }
    if (focused) return;
    await mainWindowId.remove();
  }

  try {
    await checkAndDeleteLegacyData();
  } catch (e) {
    console.warn('Failed to delete legacy data', e);
  }

  const position = await getCenteredPosition();
  const win = await api.windows.create({
    url: chrome.runtime.getURL('index.html'),
    focused: true,
    ...position,
    width: 800,
    height: 580,
    type: 'panel',
  });
  mainWindowId.set(win.id);
  chrome.browserAction.setIcon({ path: ICONS_ON });
  chrome.browserAction.setBadgeBackgroundColor({ color: '#b63349' });
});

chrome.windows.onRemoved.addListener(async (removedId) => {
  if ((await mainWindowId.get()) === removedId) {
    chrome.browserAction.setIcon({ path: ICONS_OFF });
    chrome.browserAction.setBadgeText({ text: '' });
    mainWindowId.remove();
  }
});
