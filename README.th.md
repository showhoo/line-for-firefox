# LINE for Firefox (พอร์ตอย่างไม่เป็นทางการ)

**Other languages:** [English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [ไทย](README.th.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Bahasa Indonesia](README.id.md) · [Español](README.es.md)

> **พอร์ตอย่างไม่เป็นทางการ — ไม่มีส่วนเกี่ยวข้องกับ LINE** โครงการนี้ทำให้ **ส่วนขยาย Chrome อย่างเป็นทางการของ LINE** (v3.7.2) ทำงานบน Mozilla Firefox ได้ LINE และโลโก้ LINE เป็นเครื่องหมายการค้าของ LY Corporation โค้ดแอปพลิเคชันในผลงานเผยแพร่มีลิขสิทธิ์เป็นของ LY Corporation ทั้งหมด เผยแพร่ซ้ำแบบไม่แก้ไขแม้แต่ไบต์ (ยกเว้นแพตช์ 2 จุดตามที่บันทึกใน [patches/NOTES.md](patches/NOTES.md)) เพื่อการทำงานร่วมกับ Firefox เท่านั้น หากเจ้าของสิทธิ์ร้องขอให้ถอดออกจะดำเนินการทันที

## การติดตั้ง

- **โหลดชั่วคราว** (Firefox ทุกรุ่น ไม่ต้องลงนาม): ดาวน์โหลด xpi จาก Releases →
  เปิด `about:debugging#/runtime/this-firefox` → "Load Temporary Add-on…" → เลือกไฟล์ xpi →
  คลิกไอคอน LINE บนแถบเครื่องมือเพื่อเปิดแผงแชทขนาด 800×580 จะหายไปเมื่อรีสตาร์ท Firefox
  (โหลดใหม่ได้เลย สถานะการเข้าสู่ระบบยังอยู่)
- **แบบถาวร**: ส่ง xpi ไปที่ [addons.mozilla.org/developers](https://addons.mozilla.org/developers/)
  เลือก "On your own hosting" เพื่อรับ xpi ที่ Mozilla ลงนามแล้ว หรือใช้ Nightly/ESR
  ตั้ง `xpinstall.signatures.required = false` ใน about:config

## ภาษาอินเทอร์เฟซ (11 ภาษา)

อังกฤษ/ญี่ปุ่น/เกาหลี/ไทย/จีนตัวเต็ม/จีนตัวย่อ (ทางการ 6 ภาษา) + รัสเซีย/ตุรกี/อินโดนีเซีย/สเปน
(สเปนและลาตินอเมริกา) อีก 5 ภาษาที่ฝังมาแต่ไม่ได้ระบุไว้ ภาษาจะตามภาษาของเบราว์เซอร์อัตโนมัติ
ทดสอบการสลับภาษาบน Firefox 160 แบบ headless แล้วทั้งหมด

## สิ่งที่เปลี่ยนจากส่วนขยายต้นฉบับ

MV3→MV2 background, `chrome.action` alias+Promise shim, แพตช์ LTSM origin allowlist 2 จุด
(ดู [patches/NOTES.md](patches/NOTES.md)), ลบ Service Worker แคชสติกเกอร์, วิธีจัดกึ่งกลางหน้าต่าง,
ธีมและไอคอน (เฉพาะด้านภาพ)

## สร้างเอง

```bash
python scripts/fetch_crx.py -o crx/line.crx
python -I scripts/crx_extract.py crx/line.crx extracted
python -I scripts/build_port.py   extracted firefox
python -I scripts/validate.py     firefox
python -I scripts/package_xpi.py  firefox line-3.7.2-firefox.xpi
```

## ผู้สนับสนุน

โครงการนี้ได้รับการสนับสนุนและดูแลโดย:

**[หูหนาน ชวางเวย์ อุปกรณ์ทางรถไฟ จำกัด — Henan Chuangwei Railway Equipment Co., Ltd.](https://www.chuangwit.com)**
🔗 https://www.chuangwit.com

ผู้ผลิตอุปกรณ์ระบบติดต่อไฟฟ้า (OCS) ทางรถไฟ ตั้งอยู่ที่เมืองลั่วหยาง มณฑลเหอหนาน ประเทศจีน

## ข้อความด้านกฎหมาย

- โค้ดแอปพลิเคชัน LINE: © LY Corporation สงวนสิทธิ์ทุกประการ เผยแพร่ซ้ำเพื่อการทำงานร่วมกันเท่านั้น
- ไฟล์ของที่เก็บนี้เอง (`glue/`, `patches/`, `scripts/`, `docs/`): MIT License
- ชื่อ "LINE" และโลโก้ LINE เป็นเครื่องหมายการค้าของ LY Corporation ใช้ในเชิงบรรยาย
