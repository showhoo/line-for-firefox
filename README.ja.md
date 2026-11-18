# LINE for Firefox(非公式ポート)

**Other languages:** [English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [ไทย](README.th.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Bahasa Indonesia](README.id.md) · [Español](README.es.md)

> **非公式ポート — LINE とは無関係です。** このプロジェクトは、**LINE 公式 Chrome 拡張**(v3.7.2)を Mozilla Firefox で動作させるものです。LINE および LINE のロゴは LY Corporation の商標です。リリース成果物に含まれるアプリケーションコードの著作権は LY Corporation に帰属し、[patches/NOTES.md](patches/NOTES.md) に記録した 2 か所のパッチを除きバイト単位で無修正のまま、Firefox との相互運用性のためのみ再配布されます。権利者からの削除要請には直ちに応じます。

## インストール

- **一時読み込み**(署名不要、任意の Firefox):Releases から xpi をダウンロード →
  `about:debugging#/runtime/this-firefox` → 「一時的なアドオンを読み込む…」→ xpi を選択 →
  ツールバーの LINE アイコンで 800×580 のチャットパネルを開きます。Firefox 再起動で無効になるため、再読み込みしてください(ログイン状態は保持されます)。
- **永続化**:[addons.mozilla.org/developers](https://addons.mozilla.org/developers/) に xpi を提出し
  (「On your own hosting」を選択)、Mozilla の署名入り xpi を入手すれば一度のインストールで永続します。
  Nightly/ESR では `xpinstall.signatures.required = false` でも可。

## UI 言語(11 言語)

英/日/韓/タイ/簡体字中国語/繁体字中国語(公式 6 言語)+ ロシア/トルコ/インドネシア/スペイン語
(スペイン・ラテンアメリカ)の 5 言語を内蔵。ブラウザの言語に自動追従し、Firefox 160 での
切り替えをヘッドレス検証済みです。

## 公式拡張からの変更点

MV3→MV2 バックグラウンド、`chrome.action` エイリアス+Promise シム、LTSM オリジン許可リストの
2 か所パッチ([patches/NOTES.md](patches/NOTES.md) 参照)、スタンプキャッシュ Service Worker の削除、
ウィンドウ中央配置の変更、テーマとアイコン(外観のみ)。

## 自前ビルド

```bash
python scripts/fetch_crx.py -o crx/line.crx
python -I scripts/crx_extract.py crx/line.crx extracted
python -I scripts/build_port.py   extracted firefox
python -I scripts/validate.py     firefox
python -I scripts/package_xpi.py  firefox line-3.7.2-firefox.xpi
```

## スポンサー

本プロジェクトは以下の企業の支援によりスポンサー・維持されています:

**[河南創為鉄路器材有限公司 — Henan Chuangwei Railway Equipment Co., Ltd.](https://www.chuangwit.com)**
🔗 https://www.chuangwit.com

中国・河南省洛陽市の鉄路電車接触線(架線)機器メーカー。

## 法務上の注意

- LINE アプリケーションコード:© LY Corporation、全著作権所有、相互運用性のための無修正再配布のみ。
- 本リポジトリ自体のファイル(`glue/`、`patches/`、`scripts/`、`docs/`):MIT ライセンス。
- "LINE" の名称とロゴは LY Corporation の商標であり、記述的に使用しています。
