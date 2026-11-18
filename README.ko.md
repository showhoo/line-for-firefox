# LINE for Firefox(비공식 포트)

**Other languages:** [English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [ไทย](README.th.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Bahasa Indonesia](README.id.md) · [Español](README.es.md)

> **비공식 포트 — LINE과 무관합니다.** 이 프로젝트는 **LINE 공식 Chrome 확장**(v3.7.2)을 Mozilla Firefox에서 실행 가능하게 만든 것입니다. LINE 및 LINE 로고는 LY Corporation의 상표입니다. 릴리스 아티팩트에 포함된 애플리케이션 코드의 저작권은 LY Corporation에 있으며, [patches/NOTES.md](patches/NOTES.md)에 기록된 2곳의 패치를 제외하고 바이트 단위로 무수정 그대로, Firefox 상호운용성을 위해서만 재배포됩니다. 권리자의 삭제 요청 시 즉시 조치합니다.

## 설치

- **임시 로드**(서명 불필요, 모든 Firefox): Releases에서 xpi 다운로드 →
  `about:debugging#/runtime/this-firefox` → 「임시 부가 기능 로드…」→ xpi 선택 →
  도구 모음의 LINE 아이콘 클릭 시 800×580 채팅 패널이 열립니다. Firefox 재시작 시 해제되며
  다시 로드하면 됩니다(로그인 상태는 유지).
- **영구 설치**: [addons.mozilla.org/developers](https://addons.mozilla.org/developers/)에 xpi를 제출하고
  「On your own hosting」을 선택해 Mozilla 서명 xpi를 받으면 한 번 설치로 영구 사용 가능.
  Nightly/ESR에서는 `xpinstall.signatures.required = false`로도 가능.

## UI 언어(11개)

영어/일본어/한국어/태국어/중국어 간체/번체(공식 6개) + 러시아어/터키어/인도네시아어/스페인어
(스페인·라틴아메리카) 5개 내장. 브라우저 언어를 자동 따르며 Firefox 160에서 전환을
헤드리스 검증했습니다.

## 공식 확장 대비 변경 사항

MV3→MV2 백그라운드, `chrome.action` 별칭+Promise 심, LTSM 오리진 허용목록 2곳 패치
([patches/NOTES.md](patches/NOTES.md) 참조), 스티커 캐시 Service Worker 제거,
창 중앙 배치 방식 변경, 테마와 아이콘(외관만).

## 직접 빌드

```bash
python scripts/fetch_crx.py -o crx/line.crx
python -I scripts/crx_extract.py crx/line.crx extracted
python -I scripts/build_port.py   extracted firefox
python -I scripts/validate.py     firefox
python -I scripts/package_xpi.py  firefox line-3.7.2-firefox.xpi
```

## 스폰서

이 프로젝트는 다음 기업의 후원으로 유지·관리됩니다:

**[허난 창웨이 철도기기 유한공사 — Henan Chuangwei Railway Equipment Co., Ltd.](https://www.chuangwit.com)**
🔗 https://www.chuangwit.com

중국 허난성 뤄양시 소재 철도 전차선(가공전차선) 기자재 제조업체.

## 법적 고지

- LINE 애플리케이션 코드: © LY Corporation, 모든 권리 보유, 상호운용성을 위한 무수정 재배포에 한함.
- 이 저장소 자체 파일(`glue/`, `patches/`, `scripts/`, `docs/`): MIT 라이선스.
- "LINE" 명칭과 로고는 LY Corporation의 상표로, 설명적 용도로 사용됩니다.
