# LINE for Firefox(非官方移植)

**其他语言 / Other languages:** [English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [ไทย](README.th.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Bahasa Indonesia](README.id.md) · [Español](README.es.md)

> **非官方移植,与 LINE 官方无关。** 本项目让 **LINE 官方 Chrome 扩展**
> (v3.7.2)可以在 Mozilla Firefox 中运行。LINE 名称与图标是 LY Corporation
> 的商标。发布产物中的应用代码版权归 LY Corporation 所有,保留全部权利,
> 除 [patches/NOTES.md](patches/NOTES.md) 记录的两处补丁外逐字节原样分发,
> 仅用于 Firefox 互操作。本仓库本身不含 LINE 代码——只有移植胶水、补丁、
> 主题和构建管线。权利人可随时要求移除,将立即执行。

对应官方扩展:[LINE - Chrome Web Store](https://chromewebstore.google.com/detail/line/ophjlpahpchlmihnnnihgmmeilfjmjjc)。

完整中文说明见英文 [README.md](README.md),结构一致。要点:

## 安装

- **临时加载**(任意 Firefox,免签名):从 Releases 下载 xpi →
  `about:debugging#/runtime/this-firefox` → 「临时载入附加组件」→
  选 xpi → 点工具栏 LINE 图标打开 800×580 聊天面板。
  Firefox 重启后失效,重新加载即可(登录态保留,不用重扫码)。
- **永久生效**:把 xpi 提交到 [AMO 开发者中心](https://addons.mozilla.org/developers/)
  → 选「由您自己托管」,Mozilla 签名后下载回签好名的 xpi,一次安装永久有效;
  或 Nightly/ESR 在 `about:config` 设 `xpinstall.signatures.required = false`。

## 界面语言(11 种)

官方 6 种(英/日/韩/泰/简中/繁中)+ 内嵌未列 5 种(俄/土/印尼/西两变体),
跟随浏览器语言自动切换,全部在 Firefox 160 实测验证。

## 相对官方扩展改了什么

MV3→MV2 后台、`chrome.action` 别名+Promise 垫片、LTSM 源白名单两处补丁
(详见 [patches/NOTES.md](patches/NOTES.md))、贴图 SW 缓存移除、
窗口居中改法、换肤+图标(纯外观)。

## 自行构建

```bash
python scripts/fetch_crx.py -o crx/line.crx            # 国内:先设 https_proxy
python -I scripts/crx_extract.py crx/line.crx extracted
python -I scripts/build_port.py   extracted firefox
python -I scripts/validate.py     firefox
python -I scripts/package_xpi.py  firefox line-3.7.2-firefox.xpi
```

## 版权声明

- LINE 应用代码:© LY Corporation,保留所有权利,仅为互操作原样分发。
- 本仓库自有文件(`glue/`、`patches/`、`scripts/`、`docs/`):MIT 许可。
- "LINE" 名称与图标为 LY Corporation 商标,此处作描述性使用。

## 赞助商

本项目由以下公司赞助并持续维护:

**[河南创为铁路器材有限公司](https://www.chuangwit.com)**
🔗 https://www.chuangwit.com

位于中国河南洛阳的铁路接触网器材制造商(本扩展的移植与维护由其支持)。
