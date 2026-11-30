<div align="center">

# 🛰️ NASA Space Apps Hackathon 2026

[← Back to profile](../README.en.md)

**🌐** [Español](HACKATHON.md) · **English** · [Português](HACKATHON.pt.md) · [Italiano](HACKATHON.it.md) · [Français](HACKATHON.fr.md) · [简体中文](HACKATHON.zh.md) · [繁體中文](HACKATHON.zh-TW.md) · [日本語](HACKATHON.ja.md) · [한국어](HACKATHON.ko.md) · [Türkçe](HACKATHON.tr.md) · [Русский](HACKATHON.ru.md) · [Tiếng Việt](HACKATHON.vi.md) · [ไทย](HACKATHON.th.md) · [Deutsch](HACKATHON.de.md) · [Українська](HACKATHON.uk.md) · [Polski](HACKATHON.pl.md) · [العربية](HACKATHON.ar.md) · [فارسی](HACKATHON.fa.md) · [Bahasa Indonesia](HACKATHON.id.md) · [Nederlands](HACKATHON.nl.md) · [हिन्दी](HACKATHON.hi.md) · [Ελληνικά](HACKATHON.el.md)

![people in the team 6](https://img.shields.io/badge/people%20in%20the%20team-6-0969da?style=for-the-badge) ![hackathon hours 25 h](https://img.shields.io/badge/hackathon%20hours-25%20h-8250df?style=for-the-badge) ![published releases 7](https://img.shields.io/badge/published%20releases-7-1a7f37?style=for-the-badge) ![audit findings 10](https://img.shields.io/badge/audit%20findings-10-bc4c00?style=for-the-badge)

🌐 [Web application](https://spherex-planet-x-tau.vercel.app/) · 📦 [Downloads](https://vladimiracunadev-create.github.io/spherex-releases/) · 🏷️ [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) · 👥 [Team repository](https://github.com/mauriciovalenzuela742/SPHEREX)

</div>

> My contribution to the NASA Space Apps Challenge 2026: the challenge, the product, how it works, what I did, the weekend timeline, the technical decisions, the lessons learned and the limits.

## 🎯 The challenge

Planet X and SPHEREx: build a public web tool that shows images from the SPHEREx telescope of a patch of sky over time, to see what changes.

| Aspect | Detail |
|---|---|
| **Event** | NASA Space Apps Challenge 2026, Santiago site |
| **Challenge** | Planet X and SPHEREx, advanced level |
| **Dates** | Saturday 14 and Sunday 15 November 2026 |
| **Presentation** | 2-minute pitch and 2 questions |
| **Use of AI** | allowed, with a mandatory declaration in the submission |
| **Judging criteria** | impact, creativity, validity, relevance and presentation |

## 🔭 What it is and what it is not

- It is a viewer: the person is the one who detects changes.
- It is not an automatic detector or a video model.
- It is designed for anyone, not only astronomers.
- Compared with WiseView, the team added the SPHEREx spectral axis, with 102 bands, to blinking between dates.

## 🌟 The five test objects

The challenge statement names five objects, which served as the acceptance criterion.

| Object | Type | What you should see |
|---|---|---|
| **WISE 0855−0714** | cold brown dwarf | motion; faint in a single exposure |
| **Barnard's Star** | variable red dwarf | motion; saturates the image |
| **Epsilon Indi B** | pair of brown dwarfs | the clearest motion of the five |
| **RW Aurigae** | T Tauri variable star | brightness change; saturates the image |
| **R Draconis** | long-period Mira variable | light curve |

## 🏗️ Architecture: two paths

```mermaid
flowchart LR
  U["RA · Dec"] --> V["React + Aladin Lite"]
  V -->|A| H["IRSA HiPS"]
  V -->|B| B["FastAPI"]
  B --> C[("cache")]
  B --> S["IRSA SIA2"]
  B -->|PNG| V
```

- **A** — no backend: Aladin Lite loads the SPHEREx HiPS cube published by IRSA, with a wavelength slider and catalogues.
- **B** — with backend: FastAPI queries SIA2 by position, fetches the images, groups them by band, subtracts zodiacal light, aligns them and returns images ordered in time.

| Decision | Reason |
|---|---|
| **Data goes through a backend** | IRSA does not answer with CORS: the browser cannot request that data directly. |
| **HTTP range reads** | Each full image weighs about 4 MB; ranges fetch only the pixels needed. |
| **Partial response** | A full live sequence takes too long: what is ready is delivered and the rest is requested. |
| **Cache and five precomputed fields** | The demo depends neither on IRSA nor on the venue's network. |

## 👥 The team

Six people with roles separated from the first hour, around an API contract.

| Role | Responsibility |
|:-:|---|
| **D1** ★ | Data access (my role) |
| D2 | Frames and spectrum |
| V1 | Viewer interface |
| V2 | Sky and discovery |
| C | Coordination and deployment |
| N | Texts and content |

<a id="mine"></a>

## 🙋 My part, in detail

| Responsibility | What it includes | Reference |
|---|---|---|
| **Data access (role D1)** | IRSA queries with disk cache, the /api/epochs endpoint, retries on 502 errors and precomputation of the 5 demo fields. | `/api/epochs` |
| **Installable apps** | Mobile interface and PWA; desktop installers with Tauri and Android APK with Capacitor. | [#43](https://github.com/mauriciovalenzuela742/SPHEREX/pull/43) · [#44](https://github.com/mauriciovalenzuela742/SPHEREX/pull/44) |
| **Downloads view** | Buttons per platform, device detection and installation instructions on the web. | [#84](https://github.com/mauriciovalenzuela742/SPHEREX/pull/84) |
| **Single version** | The version of installers and APK comes from the release tag; v0.4.2 is the first consistent one. | [#86](https://github.com/mauriciovalenzuela742/SPHEREX/pull/86) |
| **Coherence audit** | Documentation against code: 10 findings filed as issues and 46 backend tests executed. | [#71](https://github.com/mauriciovalenzuela742/SPHEREX/pull/71) · [#72–#81](https://github.com/mauriciovalenzuela742/SPHEREX/issues) |
| **Verifiable delivery** | Public repository with a copy of the 7 releases, SHA-256 checksums and a download page. | [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) |

## 🕰️ Version timeline

The seven releases were published in the team repository during the hackathon; the links point to the public copy.

| Version | Santiago time | What it includes |
|---|---|---|
| 🟢 | Sat 14 · 10:00 | start · Saturday 14, 10:00 |
| [**v0.1.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.1.0) | Sat 14 · 21:48 | PWA only; the viewer was already published on the web. |
| [**v0.2.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.2.0) | Sat 14 · 22:13 | First native binaries: Windows, macOS, Linux and Android. |
| [**v0.3.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.0) | Sat 14 · 23:47 | Catalogue status with retry, moving candidates, precomputed fields and subtraction between dates. |
| [**v0.3.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.1) | Sun 15 · 00:24 | SPHEREx spectrum and likely type in discovery mode. |
| [**v0.4.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.0) | Sun 15 · 06:58 | Simple view and science mode, tutorial in two languages and public comments. |
| [**v0.4.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.1) | Sun 15 · 09:51 | Doppler and proper-motion analysis; fallback when IRSA does not answer. |
| [**v0.4.2**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.2) | Sun 15 · 10:44 | AstroTrack name, Downloads view, new landing screen and single version. |
| 🔴 | Sun 15 · 11:00 | submission deadline · Sunday 15, 11:00 |

## 🧰 Technologies by layer

| Layer | |
|---|---|
| **Data and backend** | Python 3.11 · FastAPI · pyvo (SIA2) · astropy (FITS, WCS) · numpy · scipy · pytest · ruff |
| **Viewer** | React 18 · TypeScript · Vite · Aladin Lite 3.8.2 |
| **Installable apps** | PWA · Tauri 2 (Windows, macOS, Linux) · Capacitor 6 (Android) |
| **Deployment and delivery** | Vercel · GitHub Actions · GitHub Releases · GitHub Pages · SHA-256 |
| **Data sources** | [NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/) (`spherex_dr1`, `spherex_qr3`) · [SIMBAD](https://simbad.cds.unistra.fr/) · Gaia · [SPHEREx](https://spherex.caltech.edu/) |

## 🎤 Submission and presentation

- Two-minute script with a demo that runs by itself and is narrated with captions.
- The submission asked for name and summary, demo link, data sources and an AI use declaration.
- Literal attribution of the SPHEREx mission in the tool and in the README.

## 🔁 What to repeat and what to improve

Lessons recorded in the project documentation.

**✅ Repeat**

- Fix the API contract in the first hour so people can work in parallel.
- Measure before deciding: the data study changed the architecture.
- Keep a visible plan B: precomputed fields and a video.

**🔧 Improve**

- Keep the contract up to date with the code: the audit found ten differences.
- Check the full deployment before the deadline: the backend stayed at version 0.0.1.
- Test with people outside the subject and on real devices.
- Tie the installer version to the tag from the start.

## 🤖 Use of AI

I used Claude Code as a programming assistant to write and review code for the delivery pieces, run tests, draft the coherence analysis and publish the releases; I reviewed and published that work.

## 🚧 Declared limits

- The viewer, the design and the rest of the backend are the work of other team members.
- The installers are unsigned and were not tested on real devices.
- The spectra shown by the tool are indicative, not science grade.
- This describes my contribution, not a hackathon result.

## 📚 In-depth documentation

The full study of the project is in the downloads repository, in Spanish.

- [The project](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/01_PROYECTO.md)
- [Architecture](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/02_ARQUITECTURA.md)
- [API](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/03_API.md)
- [SPHEREx data](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/04_DATOS_SPHEREX.md)
- [Backend](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/05_BACKEND.md)
- [Installable apps and releases](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/07_APPS_NATIVAS_Y_RELEASES.md)
- [Risks and audit](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/09_RIESGOS_Y_AUDITORIA.md)
- [Pitch and submission](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/19_PITCH_Y_ENTREGA.md)
