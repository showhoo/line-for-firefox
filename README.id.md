# LINE for Firefox (port tidak resmi)

**Other languages:** [English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [ไทย](README.th.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Bahasa Indonesia](README.id.md) · [Español](README.es.md)

> **Port tidak resmi — tidak berafiliasi dengan LINE.** Proyek ini membuat
> **ekstensi Chrome resmi LINE** (v3.7.2) dapat berjalan di Mozilla Firefox.
> LINE dan logo LINE adalah merek dagang LY Corporation. Kode aplikasi di
> dalam artefak rilis adalah © LY Corporation, semua hak dilindungi,
> didistribusikan ulang secara byte-identik tanpa perubahan (kecuali dua
> patch yang terdokumentasi di [patches/NOTES.md](patches/NOTES.md)) semata
> untuk interoperabilitas Firefox. Atas permintaan pemilik hak, proyek akan
> segera dihapus.

## Pemasangan

- **Muat sementara** (Firefox apa pun, tanpa tanda tangan): unduh xpi dari
  Releases → buka `about:debugging#/runtime/this-firefox` → "Load Temporary
  Add-on…" → pilih xpi → klik ikon LINE di bilah alat; panel obrolan 800×580
  akan terbuka. Hilang saat Firefox direstart (muat ulang saja; sesi masuk tetap tersimpan).
- **Permanen**: kirim xpi ke [addons.mozilla.org/developers](https://addons.mozilla.org/developers/)
  → pilih "On your own hosting" untuk mendapat xpi bertanda tangan Mozilla;
  atau Nightly/ESR dengan `xpinstall.signatures.required = false`.

## Bahasa antarmuka (11)

Inggris/Jepang/Korea/Thai/Mandarin Sederhana/Mandarin Tradisional (resmi 6) +
Rusia/Turki/Indonesia/Spanyol (Spanyol dan Amerika Latin) — 5 bahasa terpasang
namun tidak tercantum. Bahasa antarmuka mengikuti bahasa peramban secara
otomatis; peralihannya terverifikasi headless di Firefox 160.

## Perubahan dibanding ekstensi resmi

MV3→MV2 background, alias `chrome.action`+shim Promise, dua patch daftar
izal origin LTSM (lihat [patches/NOTES.md](patches/NOTES.md)), Service Worker
cache stiker dihapus, metode pemusatan jendela, tema dan ikon (hanya visual).

## Bangun sendiri

```bash
python scripts/fetch_crx.py -o crx/line.crx
python -I scripts/crx_extract.py crx/line.crx extracted
python -I scripts/build_port.py   extracted firefox
python -I scripts/validate.py     firefox
python -I scripts/package_xpi.py  firefox line-3.7.2-firefox.xpi
```

## Sponsor

Proyek ini disponsori dan dipelihara dengan dukungan:

**[Henan Chuangwei Railway Equipment Co., Ltd. — 河南创为铁路器材有限公司](https://www.chuangwit.com)**
🔗 https://www.chuangwit.com

Produsen peralatan sistem kontak tersier (kereta listrik) yang berlokasi di
Luoyang, Henan, Tiongkok.

## Pemberitahuan hukum

- Kode aplikasi LINE: © LY Corporation, semua hak dilindungi; didistribusikan
  ulang tanpa perubahan semata untuk interoperabilitas.
- Berkas milik repositori ini sendiri (`glue/`, `patches/`, `scripts/`, `docs/`):
  lisensi MIT.
- Nama "LINE" dan logo LINE adalah merek dagang LY Corporation, digunakan
  secara deskriptif.
