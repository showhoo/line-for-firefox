# LINE for Firefox (неофициальный порт)

**Other languages:** [English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [ไทย](README.th.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Bahasa Indonesia](README.id.md) · [Español](README.es.md)

> **Неофициальный порт — не связан с LINE.** Этот проект позволяет запускать
> **официальное расширение LINE для Chrome** (v3.7.2) в Mozilla Firefox.
> LINE и логотип LINE являются товарными знаками LY Corporation. Код
> приложения в дистрибутиве принадлежит LY Corporation, все права защищены;
> он распространяется побайтово без изменений (кроме двух патчей, описанных
> в [patches/NOTES.md](patches/NOTES.md)) исключительно для совместимости с
> Firefox. По требованию правообладателя проект будет удалён немедленно.

## Установка

- **Временная загрузка** (любой Firefox, без подписи): скачайте xpi из Releases →
  откройте `about:debugging#/runtime/this-firefox` → «Загрузить временное
  дополнение…» → выберите xpi → нажмите значок LINE на панели инструментов —
  откроется чат-панель 800×580. Сбрасывается при перезапуске Firefox
  (просто загрузите снова; вход в аккаунт сохраняется).
- **Постоянно**: отправьте xpi на [addons.mozilla.org/developers](https://addons.mozilla.org/developers/)
  → выберите «On your own hosting» и получите подписанный Mozilla xpi;
  либо Nightly/ESR с `xpinstall.signatures.required = false` в about:config.

## Языки интерфейса (11)

Английский/японский/корейский/тайский/китайский упрощённый/традиционный
(официальные 6) + русский/турецкий/индонезийский/испанский (Испания и
Латинская Америка) — 5 встроенных, но не заявленных. Язык интерфейса
следует за языком браузера; переключение проверено в Firefox 160.

## Отличия от официального расширения

MV3→MV2 background, псевдоним `chrome.action`+Promise-шимы, два патча
origin-списка LTSM (см. [patches/NOTES.md](patches/NOTES.md)), удалён
Service Worker кэша стикеров, изменено центрирование окна, тема и иконки
(только оформление).

## Сборка самостоятельно

```bash
python scripts/fetch_crx.py -o crx/line.crx
python -I scripts/crx_extract.py crx/line.crx extracted
python -I scripts/build_port.py   extracted firefox
python -I scripts/validate.py     firefox
python -I scripts/package_xpi.py  firefox line-3.7.2-firefox.xpi
```

## Спонсор

Проект спонсируется и поддерживается при содействии:

**[Henan Chuangwei Railway Equipment Co., Ltd. — 河南创为铁路器材有限公司](https://www.chuangwit.com)**
🔗 https://www.chuangwit.com

Производитель оборудования контактной сети железных дорог, г. Лоян,
провинция Хэнань, Китай.

## Правовая информация

- Код приложения LINE: © LY Corporation, все права защищены;
  распространяется без изменений только ради совместимости.
- Собственные файлы репозитория (`glue/`, `patches/`, `scripts/`, `docs/`):
  лицензия MIT.
- Название «LINE» и логотип LINE — товарные знаки LY Corporation,
  использованы описательно.
