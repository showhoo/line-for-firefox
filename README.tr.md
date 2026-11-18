# LINE for Firefox (gayriresmî port)

**Other languages:** [English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [ไทย](README.th.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Bahasa Indonesia](README.id.md) · [Español](README.es.md)

> **Gayriresmî port — LINE ile bağlantılı değildir.** Bu proje, **LINE'ın resmî
> Chrome eklentisini** (v3.7.2) Mozilla Firefox'ta çalıştırılabilir hâle getirir.
> LINE ve LINE logosu LY Corporation'ın ticari markalarıdır. Dağıtım içindeki
> uygulama kodunun telif hakkı LY Corporation'a aittir, tüm hakları saklıdır;
> [patches/NOTES.md](patches/NOTES.md) içinde belgelenen iki yama dışında bayt
> bayt değiştirilmeden yalnızca Firefox uyumluluğu için yeniden dağıtılır.
> Hak sahibinin kaldırma talebi durumunda proje derhal kaldırılır.

## Kurulum

- **Geçici yükleme** (herhangi bir Firefox, imzasız): Releases'tan xpi indirin →
  `about:debugging#/runtime/this-firefox` → "Load Temporary Add-on…" → xpi'yi seçin →
  araç çubuğundaki LINE simgesine tıklayın; 800×580 sohbet paneli açılır. Firefox
  yeniden başlatınca sıfırlanır (yeniden yükleyin; oturum korunur).
- **Kalıcı**: xpi'yi [addons.mozilla.org/developers](https://addons.mozilla.org/developers/)
  adresine gönderin → "On your own hosting" seçeneğiyle Mozilla imzalı xpi alın;
  ya da Nightly/ESR'de `xpinstall.signatures.required = false` yapın.

## Arayüz dilleri (11)

İngilizce/Japonca/Korece/Tayca/Basit Çince/Geleneksel Çince (resmî 6 dil) +
Rusça/Türkçe/Endonezce/İspanyolca (İspanya ve Latin Amerika) — gömülü ama
listelenmeyen 5 dil. Arayüz dili tarayıcı dilini otomatik izler; Firefox 160
üzerinde başsız (headless) testle doğrulandı.

## Resmî eklentiye göre değişiklikler

MV3→MV2 background, `chrome.action` takma adı+Promise shim'leri, LTSM origin
izin listesinde iki yama ([patches/NOTES.md](patches/NOTES.md)), çıkartma önbellek
Service Worker'ı kaldırıldı, pencere ortalama yöntemi, tema ve simgeler
(yalnızca görsel).

## Kendiniz derleyin

```bash
python scripts/fetch_crx.py -o crx/line.crx
python -I scripts/crx_extract.py crx/line.crx extracted
python -I scripts/build_port.py   extracted firefox
python -I scripts/validate.py     firefox
python -I scripts/package_xpi.py  firefox line-3.7.2-firefox.xpi
```

## Sponsor

Bu proje şu şirketin desteğiyle sponsor edilir ve sürdürülür:

**[Henan Chuangwei Railway Equipment Co., Ltd. — 河南创为铁路器材有限公司](https://www.chuangwit.com)**
🔗 https://www.chuangwit.com

Çin, Henan, Luoyang merkezli demiryolu katener (iletim hattı) ekipmanı üreticisi.

## Yasal not

- LINE uygulama kodu: © LY Corporation, tüm hakları saklıdır; yalnızca
  uyumluluk amacıyla değiştirilmeden dağıtılır.
- Bu depoya ait dosyalar (`glue/`, `patches/`, `scripts/`, `docs/`): MIT lisansı.
- "LINE" adı ve LINE logosu LY Corporation'ın markalarıdır; tanımlayıcı
  amaçla kullanılmıştır.
