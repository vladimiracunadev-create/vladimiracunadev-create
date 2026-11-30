<div align="center">

# 🛰️ NASA Space Apps 2026 黑客松

[← 返回档案](../README.zh.md)

**🌐** [Español](HACKATHON.md) · [English](HACKATHON.en.md) · [Português](HACKATHON.pt.md) · [Italiano](HACKATHON.it.md) · [Français](HACKATHON.fr.md) · **简体中文** · [繁體中文](HACKATHON.zh-TW.md) · [日本語](HACKATHON.ja.md) · [한국어](HACKATHON.ko.md) · [Türkçe](HACKATHON.tr.md) · [Русский](HACKATHON.ru.md) · [Tiếng Việt](HACKATHON.vi.md) · [ไทย](HACKATHON.th.md) · [Deutsch](HACKATHON.de.md) · [Українська](HACKATHON.uk.md) · [Polski](HACKATHON.pl.md) · [العربية](HACKATHON.ar.md) · [فارسی](HACKATHON.fa.md) · [Bahasa Indonesia](HACKATHON.id.md) · [Nederlands](HACKATHON.nl.md) · [हिन्दी](HACKATHON.hi.md) · [Ελληνικά](HACKATHON.el.md)

![名团队成员 6](https://img.shields.io/badge/%E5%90%8D%E5%9B%A2%E9%98%9F%E6%88%90%E5%91%98-6-0969da?style=for-the-badge) ![小时黑客松 25 h](https://img.shields.io/badge/%E5%B0%8F%E6%97%B6%E9%BB%91%E5%AE%A2%E6%9D%BE-25%20h-8250df?style=for-the-badge) ![个发布版本 7](https://img.shields.io/badge/%E4%B8%AA%E5%8F%91%E5%B8%83%E7%89%88%E6%9C%AC-7-1a7f37?style=for-the-badge) ![项审计发现 10](https://img.shields.io/badge/%E9%A1%B9%E5%AE%A1%E8%AE%A1%E5%8F%91%E7%8E%B0-10-bc4c00?style=for-the-badge)

🌐 [网页应用](https://spherex-planet-x-tau.vercel.app/) · 📦 [下载](https://vladimiracunadev-create.github.io/spherex-releases/) · 🏷️ [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) · 👥 [团队仓库](https://github.com/mauriciovalenzuela742/SPHEREX)

</div>

> 我在 NASA Space Apps Challenge 2026 中的贡献：赛题、产品、工作原理、我做了什么、周末时间线、技术决策、经验教训与限制。

## 🎯 赛题

Planet X and SPHEREx：制作一个公开网页工具，按时间展示 SPHEREx 望远镜拍摄的某片天区图像，以便看出发生了什么变化。

| 项目 | 详情 |
|---|---|
| **活动** | NASA Space Apps Challenge 2026 圣地亚哥赛区 |
| **赛题** | Planet X and SPHEREx，高级难度 |
| **日期** | 2026 年 11 月 14 日（周六）和 15 日（周日） |
| **展示** | 2 分钟路演加 2 个提问 |
| **AI 使用** | 允许使用，提交时必须声明 |
| **评审标准** | 影响力、创意、有效性、相关性和呈现 |

## 🔭 它是什么、不是什么

- 它是查看器：发现变化的是人。
- 它不是自动检测器，也不是视频模型。
- 面向所有人，而不仅是天文学家。
- 相较 WiseView，团队在不同日期的闪烁比对之上增加了 SPHEREx 的 102 波段光谱轴。

## 🌟 五个测试天体

赛题点名了五个天体，作为验收标准。

| 天体 | 类型 | 应看到的现象 |
|---|---|---|
| **WISE 0855−0714** | 低温褐矮星 | 有移动；单次曝光中很暗 |
| **Barnard's Star** | 变光红矮星 | 有移动；图像饱和 |
| **Epsilon Indi B** | 褐矮星对 | 五者中移动最明显 |
| **RW Aurigae** | 金牛座 T 型变星 | 亮度变化；图像饱和 |
| **R Draconis** | 长周期刍藁型变星 | 光变曲线 |

## 🏗️ 架构：两条通道

```mermaid
flowchart LR
  U["RA · Dec"] --> V["React + Aladin Lite"]
  V -->|A| H["IRSA HiPS"]
  V -->|B| B["FastAPI"]
  B --> C[("cache")]
  B --> S["IRSA SIA2"]
  B -->|PNG| V
```

- **A** — 无后端：Aladin Lite 加载 IRSA 发布的 SPHEREx HiPS 立方体，带波长滑块和星表。
- **B** — 有后端：FastAPI 按位置查询 SIA2，获取图像并按波段分组、扣除黄道光、对齐，返回按时间排序的图像。

| 决策 | 原因 |
|---|---|
| **数据经由后端** | IRSA 响应不带 CORS：浏览器无法直接请求这些数据。 |
| **HTTP 范围读取** | 每幅完整图像约 4 MB；范围读取只请求所需像素。 |
| **部分返回** | 实时生成完整序列耗时过长：先交付已就绪部分，再请求其余。 |
| **缓存与五个预计算天区** | 演示不依赖 IRSA，也不依赖现场网络。 |

## 👥 团队

六人从第一个小时起分工明确，围绕一份 API 契约协作。

| 角色 | 职责 |
|:-:|---|
| **D1** ★ | 数据访问（我的角色） |
| D2 | 图像帧与光谱 |
| V1 | 查看器界面 |
| V2 | 星空与发现 |
| C | 协调与部署 |
| N | 文案与内容 |

<a id="mine"></a>

## 🙋 我的部分详述

| 职责 | 包含内容 | 引用 |
|---|---|---|
| **数据访问（D1 角色）** | 带磁盘缓存的 IRSA 查询、/api/epochs 接口、502 错误重试，以及 5 个演示天区的预计算。 | `/api/epochs` |
| **可安装应用** | 移动端界面与 PWA；Tauri 桌面安装包和 Capacitor 安卓 APK。 | [#43](https://github.com/mauriciovalenzuela742/SPHEREX/pull/43) · [#44](https://github.com/mauriciovalenzuela742/SPHEREX/pull/44) |
| **下载页面** | 按平台提供按钮、识别设备，并在网页上给出安装说明。 | [#84](https://github.com/mauriciovalenzuela742/SPHEREX/pull/84) |
| **统一版本号** | 安装包与 APK 的版本来自发布标签；v0.4.2 是首个一致的版本。 | [#86](https://github.com/mauriciovalenzuela742/SPHEREX/pull/86) |
| **一致性审计** | 对照文档与代码：10 项发现登记为 issue，并运行了 46 项后端测试。 | [#71](https://github.com/mauriciovalenzuela742/SPHEREX/pull/71) · [#72–#81](https://github.com/mauriciovalenzuela742/SPHEREX/issues) |
| **可核验的交付** | 公开仓库保存 7 个版本的副本、SHA-256 校验值和下载页面。 | [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) |

## 🕰️ 版本时间线

七个版本在黑客松期间发布于团队仓库；链接指向公开副本。

| 版本 | 圣地亚哥时间 | 包含内容 |
|---|---|---|
| 🟢 | 14 日周六 · 10:00 | 开始 · 14 日周六 10:00 |
| [**v0.1.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.1.0) | 14 日周六 · 21:48 | 仅 PWA；查看器此前已在网页上线。 |
| [**v0.2.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.2.0) | 14 日周六 · 22:13 | 首批原生程序：Windows、macOS、Linux 和 Android。 |
| [**v0.3.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.0) | 14 日周六 · 23:47 | 星表状态与重试、移动候选体、预计算天区和日期相减。 |
| [**v0.3.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.1) | 15 日周日 · 00:24 | 发现模式中的 SPHEREx 光谱和可能类型。 |
| [**v0.4.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.0) | 15 日周日 · 06:58 | 简易视图与科学模式、双语教程和观众评论。 |
| [**v0.4.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.1) | 15 日周日 · 09:51 | 多普勒与自行分析；IRSA 无响应时的备用方案。 |
| [**v0.4.2**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.2) | 15 日周日 · 10:44 | 定名 AstroTrack、下载页面、全新首页和统一版本号。 |
| 🔴 | 15 日周日 · 11:00 | 提交截止 · 15 日周日 11:00 |

## 🧰 分层技术

| 层 | |
|---|---|
| **数据与后端** | Python 3.11 · FastAPI · pyvo (SIA2) · astropy (FITS, WCS) · numpy · scipy · pytest · ruff |
| **查看器** | React 18 · TypeScript · Vite · Aladin Lite 3.8.2 |
| **可安装应用** | PWA · Tauri 2 (Windows, macOS, Linux) · Capacitor 6 (Android) |
| **部署与交付** | Vercel · GitHub Actions · GitHub Releases · GitHub Pages · SHA-256 |
| **数据来源** | [NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/) (`spherex_dr1`, `spherex_qr3`) · [SIMBAD](https://simbad.cds.unistra.fr/) · Gaia · [SPHEREx](https://spherex.caltech.edu/) |

## 🎤 提交与展示

- 两分钟脚本，演示自动播放并用字幕解说。
- 提交要求：名称与摘要、演示链接、数据来源和 AI 使用声明。
- 在工具和 README 中逐字标注 SPHEREx 任务来源。

## 🔁 值得保持与需要改进

项目文档中记录的经验。

**✅ 保持**

- 第一个小时就敲定 API 契约，便于并行开发。
- 先测量再决定：数据研究改变了架构。
- 准备看得见的备选方案：预计算天区和视频。

**🔧 改进**

- 让契约与代码保持同步：审计发现十处差异。
- 截止前核对完整部署：后端仍停留在 0.0.1 版。
- 找圈外人并在真机上测试。
- 从一开始就把安装包版本绑定到标签。

## 🤖 AI 使用

我把 Claude Code 当作编程助手，用于编写和审查交付部分的代码、运行测试、起草一致性分析和发布版本；这些工作由我审核并发布。

## 🚧 声明的限制

- 查看器、设计和其余后端是其他队员的工作。
- 安装包未签名，也未在真机上测试。
- 工具显示的光谱仅供参考，达不到科研级别。
- 此处描述的是我的贡献，并非黑客松成绩。

## 📚 深入文档

项目的完整研究文档在下载仓库中（西班牙语）。

- [项目](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/01_PROYECTO.md)
- [架构](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/02_ARQUITECTURA.md)
- [API](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/03_API.md)
- [SPHEREx 数据](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/04_DATOS_SPHEREX.md)
- [后端](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/05_BACKEND.md)
- [可安装应用与版本](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/07_APPS_NATIVAS_Y_RELEASES.md)
- [风险与审计](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/09_RIESGOS_Y_AUDITORIA.md)
- [路演与提交](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/19_PITCH_Y_ENTREGA.md)
