# LINE for Firefox (port no oficial)

**Other languages:** [English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [ไทย](README.th.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Bahasa Indonesia](README.id.md) · [Español](README.es.md)

> **Port no oficial — sin afiliación con LINE.** Este proyecto hace que la
> **extensión Chrome oficial de LINE** (v3.7.2) funcione en Mozilla Firefox.
> LINE y el logotipo de LINE son marcas registradas de LY Corporation. El
> código de la aplicación incluido en el artefacto de publicación es
> © LY Corporation, todos los derechos reservados; se redistribuye byte a
> byte sin modificaciones (salvo los dos parches documentados en
> [patches/NOTES.md](patches/NOTES.md)) únicamente por interoperabilidad con
> Firefox. Ante cualquier solicitud del titular de los derechos, el proyecto
> se retirará de inmediato.

## Instalación

- **Carga temporal** (cualquier Firefox, sin firma): descarga el xpi desde
  Releases → abre `about:debugging#/runtime/this-firefox` → «Cargar
  complemento temporal…» → selecciona el xpi → pulsa el icono de LINE en la
  barra de herramientas; se abrirá un panel de chat de 800×580. Se restablece
  al reiniciar Firefox (vuelve a cargarlo; la sesión se conserva).
- **Permanente**: envía el xpi a [addons.mozilla.org/developers](https://addons.mozilla.org/developers/)
  → elige «On your own hosting» y obtén el xpi firmado por Mozilla; o usa
  Nightly/ESR con `xpinstall.signatures.required = false`.

## Idiomas de la interfaz (11)

Inglés/japonés/coreano/tailandés/chino simplificado/chino tradicional
(oficiales, 6) + ruso/turco/indonesio/español (España y Latinoamérica) —
5 idiomas incluidos pero no anunciados. La interfaz sigue el idioma del
navegador automáticamente; conmutación verificada sin interfaz (headless)
en Firefox 160.

## Cambios respecto a la extensión oficial

Background MV3→MV2, alias de `chrome.action`+shims de Promise, dos parches
en la lista de orígenes de LTSM (véase [patches/NOTES.md](patches/NOTES.md)),
eliminación del Service Worker de caché de stickers, método de centrado de
ventana, tema e iconos (solo estética).

## Compílalo tú mismo

```bash
python scripts/fetch_crx.py -o crx/line.crx
python -I scripts/crx_extract.py crx/line.crx extracted
python -I scripts/build_port.py   extracted firefox
python -I scripts/validate.py     firefox
python -I scripts/package_xpi.py  firefox line-3.7.2-firefox.xpi
```

## Patrocinador

Este proyecto está patrocinado y se mantiene con el apoyo de:

**[Henan Chuangwei Railway Equipment Co., Ltd. — 河南创为铁路器材有限公司](https://www.chuangwit.com)**
🔗 https://www.chuangwit.com

Fabricante de equipos de sistema de contacto (catenaria) ferroviaria con
sede en Luoyang, Henan, China.

## Aviso legal

- Código de la aplicación LINE: © LY Corporation, todos los derechos
  reservados; redistribuido sin modificaciones solo por interoperabilidad.
- Archivos propios de este repositorio (`glue/`, `patches/`, `scripts/`,
  `docs/`): licencia MIT.
- El nombre «LINE» y el logotipo de LINE son marcas de LY Corporation,
  utilizados de forma descriptiva.
