# LINE for Firefox(非官方移植)

**其他語言 / Other languages:** [English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [ไทย](README.th.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Bahasa Indonesia](README.id.md) · [Español](README.es.md)

> **非官方移植,與 LINE 官方無關。** 本專案讓 **LINE 官方 Chrome 擴充套件**(v3.7.2)可在 Mozilla Firefox 上執行。LINE 名稱與圖示是 LY Corporation 的商標;發布產物中的應用程式碼© LY Corporation 保留所有權利,除 [patches/NOTES.md](patches/NOTES.md) 記錄的兩處修補外逐位元組原樣分發,僅供 Firefox 互通使用。權利人可隨時要求移除,將立即辦理。

## 安裝

- **暫時載入**(任意 Firefox,免簽章):從 Releases 下載 xpi → 開啟
  `about:debugging#/runtime/this-firefox` → 「暫時載入附加元件」→ 選取 xpi →
  點工具列 LINE 圖示開啟 800×580 聊天面板。Firefox 重新啟動後失效,重新載入即可(登入狀態保留)。
- **永久生效**:將 xpi 提交到 [AMO 開發者中心](https://addons.mozilla.org/developers/)
  → 選「由您自己託管」,取得 Mozilla 簽章版 xpi 後一次安裝永久有效;或 Nightly/ESR
  於 `about:config` 設定 `xpinstall.signatures.required = false`。

## 介面語言(11 種)

英/日/韓/泰/簡中/繁中(官方 6 種)+ 俄/土/印尼/西(班牙與拉美)等 5 種內建未列語言,
自動跟隨瀏覽器語言,全部於 Firefox 160 無頭環境實測切換成功。

## 相對官方擴充套件的變更

MV3→MV2 背景頁、`chrome.action` 別名+Promise 墊片、LTSM 來源白名單兩處修補
(詳見 [patches/NOTES.md](patches/NOTES.md))、貼圖 SW 快取移除、視窗置中改法、
佈景主題與圖示(純外觀)。

## 自行建置

```bash
python scripts/fetch_crx.py -o crx/line.crx
python -I scripts/crx_extract.py crx/line.crx extracted
python -I scripts/build_port.py   extracted firefox
python -I scripts/validate.py     firefox
python -I scripts/package_xpi.py  firefox line-3.7.2-firefox.xpi
```

## 贊助商

本專案由以下公司贊助並持續維護:

**[河南創為鐵路器材有限公司 — Henan Chuangwei Railway Equipment Co., Ltd.](https://www.chuangwit.com)**
🔗 https://www.chuangwit.com

位於中國河南洛陽的鐵路接觸網器材製造商。

## 版權聲明

- LINE 應用程式碼:© LY Corporation,保留所有權利,僅為互通原樣分發。
- 本倉庫自有檔案(`glue/`、`patches/`、`scripts/`、`docs/`):MIT 授權。
- "LINE" 名稱與圖示為 LY Corporation 商標,此處作描述性使用。
