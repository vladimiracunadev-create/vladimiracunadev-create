<div align="center">

# 🛰️ NASA Space Apps 해커톤 2026

[← 프로필로 돌아가기](../README.ko.md)

**🌐** [Español](HACKATHON.md) · [English](HACKATHON.en.md) · [Português](HACKATHON.pt.md) · [Italiano](HACKATHON.it.md) · [Français](HACKATHON.fr.md) · [简体中文](HACKATHON.zh.md) · [繁體中文](HACKATHON.zh-TW.md) · [日本語](HACKATHON.ja.md) · **한국어** · [Türkçe](HACKATHON.tr.md) · [Русский](HACKATHON.ru.md) · [Tiếng Việt](HACKATHON.vi.md) · [ไทย](HACKATHON.th.md) · [Deutsch](HACKATHON.de.md) · [Українська](HACKATHON.uk.md) · [Polski](HACKATHON.pl.md) · [العربية](HACKATHON.ar.md) · [فارسی](HACKATHON.fa.md) · [Bahasa Indonesia](HACKATHON.id.md) · [Nederlands](HACKATHON.nl.md) · [हिन्दी](HACKATHON.hi.md) · [Ελληνικά](HACKATHON.el.md)

![명의 팀 6](https://img.shields.io/badge/%EB%AA%85%EC%9D%98%20%ED%8C%80-6-0969da?style=for-the-badge) ![시간의 해커톤 25 h](https://img.shields.io/badge/%EC%8B%9C%EA%B0%84%EC%9D%98%20%ED%95%B4%EC%BB%A4%ED%86%A4-25%20h-8250df?style=for-the-badge) ![개의 릴리스 7](https://img.shields.io/badge/%EA%B0%9C%EC%9D%98%20%EB%A6%B4%EB%A6%AC%EC%8A%A4-7-1a7f37?style=for-the-badge) ![건의 감사 지적 10](https://img.shields.io/badge/%EA%B1%B4%EC%9D%98%20%EA%B0%90%EC%82%AC%20%EC%A7%80%EC%A0%81-10-bc4c00?style=for-the-badge)

🌐 [웹 앱](https://spherex-planet-x-tau.vercel.app/) · 📦 [다운로드](https://vladimiracunadev-create.github.io/spherex-releases/) · 🏷️ [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) · 👥 [팀 저장소](https://github.com/mauriciovalenzuela742/SPHEREX)

</div>

> NASA Space Apps Challenge 2026에서의 기여: 과제, 제품, 작동 방식, 내가 한 일, 주말 타임라인, 기술 결정, 배운 점, 한계.

## 🎯 과제

Planet X and SPHEREx: SPHEREx 망원경이 찍은 하늘 한 부분의 영상을 시간 순으로 보여 주어 무엇이 바뀌는지 확인하는 공개 웹 도구 만들기.

| 항목 | 내용 |
|---|---|
| **행사** | NASA Space Apps Challenge 2026 산티아고 행사장 |
| **과제** | Planet X and SPHEREx, 고급 |
| **일자** | 2026년 11월 14일(토)·15일(일) |
| **발표** | 2분 발표와 질문 2개 |
| **AI 사용** | 허용, 제출 시 신고 필수 |
| **심사 기준** | 영향력, 창의성, 타당성, 관련성, 발표 |

## 🔭 무엇이고 무엇이 아닌가

- 뷰어입니다. 변화를 찾는 것은 사람입니다.
- 자동 탐지기도 영상 모델도 아닙니다.
- 천문학자만이 아니라 누구나 쓰도록 설계했습니다.
- WiseView와 비교해 팀은 날짜 간 깜박임 비교에 SPHEREx의 102개 밴드 분광 축을 더했습니다.

## 🌟 다섯 개의 시험 천체

과제 설명이 다섯 천체를 지정했고, 이를 인수 기준으로 삼았습니다.

| 천체 | 유형 | 보여야 하는 것 |
|---|---|---|
| **WISE 0855−0714** | 차가운 갈색왜성 | 이동; 단일 노출에서 어두움 |
| **Barnard's Star** | 변광 적색왜성 | 이동; 영상 포화 |
| **Epsilon Indi B** | 갈색왜성 쌍 | 다섯 중 가장 뚜렷한 이동 |
| **RW Aurigae** | 황소자리 T형 변광성 | 밝기 변화; 영상 포화 |
| **R Draconis** | 장주기 미라형 변광성 | 광도 곡선 |

## 🏗️ 아키텍처: 두 경로

```mermaid
flowchart LR
  U["RA · Dec"] --> V["React + Aladin Lite"]
  V -->|A| H["IRSA HiPS"]
  V -->|B| B["FastAPI"]
  B --> C[("cache")]
  B --> S["IRSA SIA2"]
  B -->|PNG| V
```

- **A** — 백엔드 없음: Aladin Lite가 IRSA가 공개한 SPHEREx HiPS 큐브를 파장 슬라이더·카탈로그와 함께 불러옵니다.
- **B** — 백엔드 있음: FastAPI가 위치로 SIA2를 조회해 영상을 받아 밴드별로 묶고 황도광을 빼고 정렬해 시간 순 영상을 돌려줍니다.

| 결정 | 이유 |
|---|---|
| **데이터는 백엔드를 거침** | IRSA는 CORS로 응답하지 않아 브라우저가 직접 요청할 수 없습니다. |
| **HTTP 범위 읽기** | 전체 영상은 약 4MB여서 범위로 필요한 픽셀만 요청합니다. |
| **부분 응답** | 전체 시퀀스를 실시간으로 만들면 너무 오래 걸려 준비된 것부터 주고 나머지를 요청합니다. |
| **캐시와 사전 계산 5개 영역** | 데모가 IRSA나 행사장 네트워크에 의존하지 않습니다. |

## 👥 팀

첫 시간부터 역할을 나눈 여섯 명이 API 계약을 중심으로 작업했습니다.

| 역할 | 책임 |
|:-:|---|
| **D1** ★ | 데이터 접근 (내 역할) |
| D2 | 프레임과 스펙트럼 |
| V1 | 뷰어 화면 |
| V2 | 하늘과 발견 |
| C | 조율과 배포 |
| N | 문구와 콘텐츠 |

<a id="mine"></a>

## 🙋 내 담당 상세

| 책임 | 포함 내용 | 참조 |
|---|---|---|
| **데이터 접근 (역할 D1)** | 디스크 캐시가 있는 IRSA 조회, /api/epochs 엔드포인트, 502 오류 재시도, 데모 5개 영역 사전 계산. | `/api/epochs` |
| **설치형 앱** | 모바일 화면과 PWA; Tauri 데스크톱 설치 파일과 Capacitor 안드로이드 APK. | [#43](https://github.com/mauriciovalenzuela742/SPHEREX/pull/43) · [#44](https://github.com/mauriciovalenzuela742/SPHEREX/pull/44) |
| **다운로드 화면** | 플랫폼별 버튼, 기기 감지, 웹의 설치 안내. | [#84](https://github.com/mauriciovalenzuela742/SPHEREX/pull/84) |
| **단일 버전** | 설치 파일과 APK의 버전은 릴리스 태그에서 가져옵니다. v0.4.2가 첫 일관 버전. | [#86](https://github.com/mauriciovalenzuela742/SPHEREX/pull/86) |
| **일관성 감사** | 문서와 코드 대조: 10건을 issue로 등록하고 백엔드 테스트 46개 실행. | [#71](https://github.com/mauriciovalenzuela742/SPHEREX/pull/71) · [#72–#81](https://github.com/mauriciovalenzuela742/SPHEREX/issues) |
| **검증 가능한 전달** | 7개 릴리스 사본, SHA-256 합계, 다운로드 페이지를 둔 공개 저장소. | [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) |

## 🕰️ 버전 타임라인

일곱 개 릴리스는 해커톤 중 팀 저장소에 게시되었으며, 링크는 공개 사본입니다.

| 버전 | 산티아고 시간 | 포함 내용 |
|---|---|---|
| 🟢 | 14일(토) · 10:00 | 시작 · 14일(토) 10:00 |
| [**v0.1.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.1.0) | 14일(토) · 21:48 | PWA만; 뷰어는 이미 웹에 게시됨. |
| [**v0.2.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.2.0) | 14일(토) · 22:13 | 첫 네이티브 바이너리: Windows, macOS, Linux, Android. |
| [**v0.3.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.0) | 14일(토) · 23:47 | 카탈로그 상태와 재시도, 이동 후보, 사전 계산 영역, 날짜 간 차감. |
| [**v0.3.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.1) | 15일(일) · 00:24 | 발견 모드의 SPHEREx 스펙트럼과 추정 유형. |
| [**v0.4.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.0) | 15일(일) · 06:58 | 간단 보기와 과학 모드, 두 언어 튜토리얼, 관객 의견. |
| [**v0.4.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.1) | 15일(일) · 09:51 | 도플러와 고유 운동 분석; IRSA 무응답 시 예비책. |
| [**v0.4.2**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.2) | 15일(일) · 10:44 | AstroTrack 이름, 다운로드 화면, 새 첫 화면, 단일 버전. |
| 🔴 | 15일(일) · 11:00 | 제출 마감 · 15일(일) 11:00 |

## 🧰 계층별 기술

| 계층 | |
|---|---|
| **데이터와 백엔드** | Python 3.11 · FastAPI · pyvo (SIA2) · astropy (FITS, WCS) · numpy · scipy · pytest · ruff |
| **뷰어** | React 18 · TypeScript · Vite · Aladin Lite 3.8.2 |
| **설치형 앱** | PWA · Tauri 2 (Windows, macOS, Linux) · Capacitor 6 (Android) |
| **배포와 전달** | Vercel · GitHub Actions · GitHub Releases · GitHub Pages · SHA-256 |
| **데이터 출처** | [NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/) (`spherex_dr1`, `spherex_qr3`) · [SIMBAD](https://simbad.cds.unistra.fr/) · Gaia · [SPHEREx](https://spherex.caltech.edu/) |

## 🎤 제출과 발표

- 스스로 실행되고 자막으로 설명하는 데모가 담긴 2분 대본.
- 제출 항목: 이름과 요약, 데모 링크, 데이터 출처, AI 사용 신고.
- 도구와 README에 SPHEREx 임무 출처를 원문 그대로 표기.

## 🔁 이어 갈 점과 고칠 점

프로젝트 문서에 기록한 배움입니다.

**✅ 이어 갈 점**

- 병렬 작업을 위해 첫 시간에 API 계약을 확정.
- 결정 전에 측정: 데이터 조사가 아키텍처를 바꿈.
- 보이는 대안 준비: 사전 계산 영역과 영상.

**🔧 고칠 점**

- 계약을 코드에 맞춰 유지: 감사에서 10건의 차이 발견.
- 마감 전 전체 배포 확인: 백엔드가 0.0.1에 머묾.
- 분야 밖 사람과 실기기로 시험.
- 처음부터 설치 파일 버전을 태그에 연결.

## 🤖 AI 사용

전달 부분 코드의 작성과 검토, 테스트 실행, 일관성 분석 작성, 릴리스 게시에 Claude Code를 프로그래밍 보조로 사용했으며, 그 작업은 내가 검토하고 게시했습니다.

## 🚧 명시한 한계

- 뷰어, 디자인, 나머지 백엔드는 다른 팀원의 작업입니다.
- 설치 파일은 서명되지 않았고 실기기에서 시험하지 않았습니다.
- 도구가 보여 주는 스펙트럼은 참고용이며 과학 연구 수준이 아닙니다.
- 이는 내 기여를 설명하며 해커톤 성적이 아닙니다.

## 📚 심화 문서

프로젝트의 전체 분석은 다운로드 저장소에 있습니다(스페인어).

- [프로젝트](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/01_PROYECTO.md)
- [아키텍처](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/02_ARQUITECTURA.md)
- [API](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/03_API.md)
- [SPHEREx 데이터](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/04_DATOS_SPHEREX.md)
- [백엔드](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/05_BACKEND.md)
- [설치형 앱과 릴리스](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/07_APPS_NATIVAS_Y_RELEASES.md)
- [위험과 감사](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/09_RIESGOS_Y_AUDITORIA.md)
- [발표와 제출](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/19_PITCH_Y_ENTREGA.md)
