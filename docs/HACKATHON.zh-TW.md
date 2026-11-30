<div align="center">

# 🛰️ NASA Space Apps 2026 駭客松

[← 返回檔案](../README.zh-TW.md)

**🌐** [Español](HACKATHON.md) · [English](HACKATHON.en.md) · [Português](HACKATHON.pt.md) · [Italiano](HACKATHON.it.md) · [Français](HACKATHON.fr.md) · [简体中文](HACKATHON.zh.md) · **繁體中文** · [日本語](HACKATHON.ja.md) · [한국어](HACKATHON.ko.md) · [Türkçe](HACKATHON.tr.md) · [Русский](HACKATHON.ru.md) · [Tiếng Việt](HACKATHON.vi.md) · [ไทย](HACKATHON.th.md) · [Deutsch](HACKATHON.de.md) · [Українська](HACKATHON.uk.md) · [Polski](HACKATHON.pl.md) · [العربية](HACKATHON.ar.md) · [فارسی](HACKATHON.fa.md) · [Bahasa Indonesia](HACKATHON.id.md) · [Nederlands](HACKATHON.nl.md) · [हिन्दी](HACKATHON.hi.md) · [Ελληνικά](HACKATHON.el.md)

![名團隊成員 6](https://img.shields.io/badge/%E5%90%8D%E5%9C%98%E9%9A%8A%E6%88%90%E5%93%A1-6-0969da?style=for-the-badge) ![小時駭客松 25 h](https://img.shields.io/badge/%E5%B0%8F%E6%99%82%E9%A7%AD%E5%AE%A2%E6%9D%BE-25%20h-8250df?style=for-the-badge) ![個釋出版本 7](https://img.shields.io/badge/%E5%80%8B%E9%87%8B%E5%87%BA%E7%89%88%E6%9C%AC-7-1a7f37?style=for-the-badge) ![項審計發現 10](https://img.shields.io/badge/%E9%A0%85%E5%AF%A9%E8%A8%88%E7%99%BC%E7%8F%BE-10-bc4c00?style=for-the-badge)

🌐 [網頁應用](https://spherex-planet-x-tau.vercel.app/) · 📦 [下載](https://vladimiracunadev-create.github.io/spherex-releases/) · 🏷️ [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) · 👥 [團隊倉庫](https://github.com/mauriciovalenzuela742/SPHEREX)

</div>

> 我在 NASA Space Apps Challenge 2026 中的貢獻：賽題、產品、工作原理、我做了什麼、週末時間線、技術決策、經驗教訓與限制。

## 🎯 賽題

Planet X and SPHEREx：製作一個公開網頁工具，按時間展示 SPHEREx 望遠鏡拍攝的某片天區影象，以便看出發生了什麼變化。

| 專案 | 詳情 |
|---|---|
| **活動** | NASA Space Apps Challenge 2026 聖地亞哥賽區 |
| **賽題** | Planet X and SPHEREx，高階難度 |
| **日期** | 2026 年 11 月 14 日（週六）和 15 日（週日） |
| **展示** | 2 分鐘路演加 2 個提問 |
| **AI 使用** | 允許使用，提交時必須宣告 |
| **評審標準** | 影響力、創意、有效性、相關性和呈現 |

## 🔭 它是什麼、不是什麼

- 它是檢視器：發現變化的是人。
- 它不是自動檢測器，也不是影片模型。
- 面向所有人，而不僅是天文學家。
- 相較 WiseView，團隊在不同日期的閃爍比對之上增加了 SPHEREx 的 102 波段光譜軸。

## 🌟 五個測試天體

賽題點名了五個天體，作為驗收標準。

| 天體 | 型別 | 應看到的現象 |
|---|---|---|
| **WISE 0855−0714** | 低溫褐矮星 | 有移動；單次曝光中很暗 |
| **Barnard's Star** | 變光紅矮星 | 有移動；影象飽和 |
| **Epsilon Indi B** | 褐矮星對 | 五者中移動最明顯 |
| **RW Aurigae** | 金牛座 T 型變星 | 亮度變化；影象飽和 |
| **R Draconis** | 長週期芻藁型變星 | 光變曲線 |

## 🏗️ 架構：兩條通道

```mermaid
flowchart LR
  U["RA · Dec"] --> V["React + Aladin Lite"]
  V -->|A| H["IRSA HiPS"]
  V -->|B| B["FastAPI"]
  B --> C[("cache")]
  B --> S["IRSA SIA2"]
  B -->|PNG| V
```

- **A** — 無後端：Aladin Lite 載入 IRSA 釋出的 SPHEREx HiPS 立方體，帶波長滑塊和星表。
- **B** — 有後端：FastAPI 按位置查詢 SIA2，獲取影象並按波段分組、扣除黃道光、對齊，返回按時間排序的影象。

| 決策 | 原因 |
|---|---|
| **資料經由後端** | IRSA 響應不帶 CORS：瀏覽器無法直接請求這些資料。 |
| **HTTP 範圍讀取** | 每幅完整影象約 4 MB；範圍讀取只請求所需畫素。 |
| **部分返回** | 實時生成完整序列耗時過長：先交付已就緒部分，再請求其餘。 |
| **快取與五個預計算天區** | 演示不依賴 IRSA，也不依賴現場網路。 |

## 👥 團隊

六人從第一個小時起分工明確，圍繞一份 API 契約協作。

| 角色 | 職責 |
|:-:|---|
| **D1** ★ | 資料訪問（我的角色） |
| D2 | 影象幀與光譜 |
| V1 | 檢視器介面 |
| V2 | 星空與發現 |
| C | 協調與部署 |
| N | 文案與內容 |

<a id="mine"></a>

## 🙋 我的部分詳述

| 職責 | 包含內容 | 引用 |
|---|---|---|
| **資料訪問（D1 角色）** | 帶磁碟快取的 IRSA 查詢、/api/epochs 介面、502 錯誤重試，以及 5 個演示天區的預計算。 | `/api/epochs` |
| **可安裝應用** | 移動端介面與 PWA；Tauri 桌面安裝包和 Capacitor 安卓 APK。 | [#43](https://github.com/mauriciovalenzuela742/SPHEREX/pull/43) · [#44](https://github.com/mauriciovalenzuela742/SPHEREX/pull/44) |
| **下載頁面** | 按平臺提供按鈕、識別裝置，並在網頁上給出安裝說明。 | [#84](https://github.com/mauriciovalenzuela742/SPHEREX/pull/84) |
| **統一版本號** | 安裝包與 APK 的版本來自發布標籤；v0.4.2 是首個一致的版本。 | [#86](https://github.com/mauriciovalenzuela742/SPHEREX/pull/86) |
| **一致性審計** | 對照文件與程式碼：10 項發現登記為 issue，並執行了 46 項後端測試。 | [#71](https://github.com/mauriciovalenzuela742/SPHEREX/pull/71) · [#72–#81](https://github.com/mauriciovalenzuela742/SPHEREX/issues) |
| **可核驗的交付** | 公開倉庫儲存 7 個版本的副本、SHA-256 校驗值和下載頁面。 | [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) |

## 🕰️ 版本時間線

七個版本在駭客松期間釋出於團隊倉庫；連結指向公開副本。

| 版本 | 聖地亞哥時間 | 包含內容 |
|---|---|---|
| 🟢 | 14 日週六 · 10:00 | 開始 · 14 日週六 10:00 |
| [**v0.1.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.1.0) | 14 日週六 · 21:48 | 僅 PWA；檢視器此前已在網頁上線。 |
| [**v0.2.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.2.0) | 14 日週六 · 22:13 | 首批原生程式：Windows、macOS、Linux 和 Android。 |
| [**v0.3.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.0) | 14 日週六 · 23:47 | 星表狀態與重試、移動候選體、預計算天區和日期相減。 |
| [**v0.3.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.1) | 15 日週日 · 00:24 | 發現模式中的 SPHEREx 光譜和可能型別。 |
| [**v0.4.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.0) | 15 日週日 · 06:58 | 簡易檢視與科學模式、雙語教程和觀眾評論。 |
| [**v0.4.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.1) | 15 日週日 · 09:51 | 多普勒與自行分析；IRSA 無響應時的備用方案。 |
| [**v0.4.2**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.2) | 15 日週日 · 10:44 | 定名 AstroTrack、下載頁面、全新首頁和統一版本號。 |
| 🔴 | 15 日週日 · 11:00 | 提交截止 · 15 日週日 11:00 |

## 🧰 分層技術

| 層 | |
|---|---|
| **資料與後端** | Python 3.11 · FastAPI · pyvo (SIA2) · astropy (FITS, WCS) · numpy · scipy · pytest · ruff |
| **檢視器** | React 18 · TypeScript · Vite · Aladin Lite 3.8.2 |
| **可安裝應用** | PWA · Tauri 2 (Windows, macOS, Linux) · Capacitor 6 (Android) |
| **部署與交付** | Vercel · GitHub Actions · GitHub Releases · GitHub Pages · SHA-256 |
| **資料來源** | [NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/) (`spherex_dr1`, `spherex_qr3`) · [SIMBAD](https://simbad.cds.unistra.fr/) · Gaia · [SPHEREx](https://spherex.caltech.edu/) |

## 🎤 提交與展示

- 兩分鐘指令碼，演示自動播放並用字幕解說。
- 提交要求：名稱與摘要、演示連結、資料來源和 AI 使用宣告。
- 在工具和 README 中逐字標註 SPHEREx 任務來源。

## 🔁 值得保持與需要改進

專案文件中記錄的經驗。

**✅ 保持**

- 第一個小時就敲定 API 契約，便於並行開發。
- 先測量再決定：資料研究改變了架構。
- 準備看得見的備選方案：預計算天區和影片。

**🔧 改進**

- 讓契約與程式碼保持同步：審計發現十處差異。
- 截止前核對完整部署：後端仍停留在 0.0.1 版。
- 找圈外人並在真機上測試。
- 從一開始就把安裝包版本繫結到標籤。

## 🤖 AI 使用

我把 Claude Code 當作程式設計助手，用於編寫和審查交付部分的程式碼、執行測試、起草一致性分析和釋出版本；這些工作由我稽核併發布。

## 🚧 宣告的限制

- 檢視器、設計和其餘後端是其他隊員的工作。
- 安裝包未簽名，也未在真機上測試。
- 工具顯示的光譜僅供參考，達不到科研級別。
- 此處描述的是我的貢獻，並非駭客松成績。

## 📚 深入文件

專案的完整研究文件在下載倉庫中（西班牙語）。

- [專案](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/01_PROYECTO.md)
- [架構](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/02_ARQUITECTURA.md)
- [API](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/03_API.md)
- [SPHEREx 資料](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/04_DATOS_SPHEREX.md)
- [後端](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/05_BACKEND.md)
- [可安裝應用與版本](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/07_APPS_NATIVAS_Y_RELEASES.md)
- [風險與審計](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/09_RIESGOS_Y_AUDITORIA.md)
- [路演與提交](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/19_PITCH_Y_ENTREGA.md)
