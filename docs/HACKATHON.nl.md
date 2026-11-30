<div align="center">

# 🛰️ NASA Space Apps Hackathon 2026

[← Terug naar het profiel](../README.nl.md)

**🌐** [Español](HACKATHON.md) · [English](HACKATHON.en.md) · [Português](HACKATHON.pt.md) · [Italiano](HACKATHON.it.md) · [Français](HACKATHON.fr.md) · [简体中文](HACKATHON.zh.md) · [繁體中文](HACKATHON.zh-TW.md) · [日本語](HACKATHON.ja.md) · [한국어](HACKATHON.ko.md) · [Türkçe](HACKATHON.tr.md) · [Русский](HACKATHON.ru.md) · [Tiếng Việt](HACKATHON.vi.md) · [ไทย](HACKATHON.th.md) · [Deutsch](HACKATHON.de.md) · [Українська](HACKATHON.uk.md) · [Polski](HACKATHON.pl.md) · [العربية](HACKATHON.ar.md) · [فارسی](HACKATHON.fa.md) · [Bahasa Indonesia](HACKATHON.id.md) · **Nederlands** · [हिन्दी](HACKATHON.hi.md) · [Ελληνικά](HACKATHON.el.md)

![mensen in het team 6](https://img.shields.io/badge/mensen%20in%20het%20team-6-0969da?style=for-the-badge) ![uren hackathon 25 h](https://img.shields.io/badge/uren%20hackathon-25%20h-8250df?style=for-the-badge) ![gepubliceerde releases 7](https://img.shields.io/badge/gepubliceerde%20releases-7-1a7f37?style=for-the-badge) ![auditbevindingen 10](https://img.shields.io/badge/auditbevindingen-10-bc4c00?style=for-the-badge)

🌐 [Webapplicatie](https://spherex-planet-x-tau.vercel.app/) · 📦 [Downloads](https://vladimiracunadev-create.github.io/spherex-releases/) · 🏷️ [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) · 👥 [Teamrepository](https://github.com/mauriciovalenzuela742/SPHEREX)

</div>

> Mijn bijdrage aan de NASA Space Apps Challenge 2026: de uitdaging, het product, de werking, wat ik deed, de tijdlijn van het weekend, de technische keuzes, de lessen en de grenzen.

## 🎯 De uitdaging

Planet X and SPHEREx: bouw een openbare webtool die beelden van de SPHEREx-telescoop van een stukje hemel door de tijd toont, om te zien wat verandert.

| Aspect | Detail |
|---|---|
| **Evenement** | NASA Space Apps Challenge 2026, locatie Santiago |
| **Uitdaging** | Planet X and SPHEREx, gevorderd niveau |
| **Data** | zaterdag 14 en zondag 15 november 2026 |
| **Presentatie** | pitch van 2 minuten en 2 vragen |
| **Gebruik van AI** | toegestaan, met verplichte verklaring bij de inzending |
| **Jurycriteria** | impact, creativiteit, validiteit, relevantie en presentatie |

## 🔭 Wat het is en niet is

- Het is een viewer: de mens ontdekt de veranderingen.
- Het is geen automatische detector of videomodel.
- Het is voor iedereen bedoeld, niet alleen voor astronomen.
- Vergeleken met WiseView voegde het team aan het knipperen tussen data de spectrale as van SPHEREx toe, met 102 banden.

## 🌟 De vijf testobjecten

De opdracht noemt vijf objecten, die als acceptatiecriterium dienden.

| Object | Type | Wat je moet zien |
|---|---|---|
| **WISE 0855−0714** | koude bruine dwerg | beweging; zwak in één opname |
| **Barnard's Star** | veranderlijke rode dwerg | beweging; verzadigt het beeld |
| **Epsilon Indi B** | paar bruine dwergen | de duidelijkste beweging van de vijf |
| **RW Aurigae** | veranderlijke T Tauri-ster | helderheidsverandering; verzadigt het beeld |
| **R Draconis** | Mira-veranderlijke met lange periode | lichtkromme |

## 🏗️ Architectuur: twee routes

```mermaid
flowchart LR
  U["RA · Dec"] --> V["React + Aladin Lite"]
  V -->|A| H["IRSA HiPS"]
  V -->|B| B["FastAPI"]
  B --> C[("cache")]
  B --> S["IRSA SIA2"]
  B -->|PNG| V
```

- **A** — zonder backend: Aladin Lite laadt de door IRSA gepubliceerde SPHEREx-HiPS-kubus, met golflengteschuif en catalogi.
- **B** — met backend: FastAPI bevraagt SIA2 op positie, haalt de beelden op, groepeert ze per band, trekt zodiakaal licht af, lijnt ze uit en levert op tijd geordende beelden.

| Keuze | Reden |
|---|---|
| **Data loopt via een backend** | IRSA antwoordt niet met CORS: de browser kan die data niet rechtstreeks opvragen. |
| **Lezen met HTTP-bereiken** | Elk volledig beeld weegt ongeveer 4 MB; met bereiken worden alleen de nodige pixels opgehaald. |
| **Gedeeltelijk antwoord** | Een volledige live reeks duurt te lang: wat klaar is wordt geleverd en de rest opgevraagd. |
| **Cache en vijf voorberekende velden** | De demo hangt niet af van IRSA of het netwerk in de zaal. |

## 👥 Het team

Zes mensen met vanaf het eerste uur gescheiden rollen, rond een API-contract.

| Rol | Verantwoordelijkheid |
|:-:|---|
| **D1** ★ | Datatoegang (mijn rol) |
| D2 | Frames en spectrum |
| V1 | Interface van de viewer |
| V2 | Hemel en ontdekking |
| C | Coördinatie en uitrol |
| N | Teksten en inhoud |

<a id="mine"></a>

## 🙋 Mijn deel in detail

| Verantwoordelijkheid | Wat erbij hoort | Verwijzing |
|---|---|---|
| **Datatoegang (rol D1)** | IRSA-bevragingen met schijfcache, endpoint /api/epochs, herhaalpogingen bij 502-fouten en voorberekening van de 5 demovelden. | `/api/epochs` |
| **Installeerbare apps** | Mobiele interface en PWA; desktopinstallers met Tauri en Android-APK met Capacitor. | [#43](https://github.com/mauriciovalenzuela742/SPHEREX/pull/43) · [#44](https://github.com/mauriciovalenzuela742/SPHEREX/pull/44) |
| **Downloadweergave** | Knoppen per platform, apparaatdetectie en installatie-uitleg op het web. | [#84](https://github.com/mauriciovalenzuela742/SPHEREX/pull/84) |
| **Eén versie** | De versie van installers en APK komt uit de releasetag; v0.4.2 is de eerste consistente. | [#86](https://github.com/mauriciovalenzuela742/SPHEREX/pull/86) |
| **Coherentie-audit** | Documentatie tegenover code: 10 bevindingen als issues vastgelegd en 46 backendtests uitgevoerd. | [#71](https://github.com/mauriciovalenzuela742/SPHEREX/pull/71) · [#72–#81](https://github.com/mauriciovalenzuela742/SPHEREX/issues) |
| **Controleerbare oplevering** | Openbare repository met een kopie van de 7 releases, SHA-256-controlesommen en een downloadpagina. | [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) |

## 🕰️ Versietijdlijn

De zeven releases zijn tijdens de hackathon in de teamrepository gepubliceerd; de links verwijzen naar de openbare kopie.

| Versie | Tijd in Santiago | Wat erbij hoort |
|---|---|---|
| 🟢 | za 14 · 10:00 | start · zaterdag 14, 10:00 |
| [**v0.1.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.1.0) | za 14 · 21:48 | Alleen de PWA; de viewer stond al op het web. |
| [**v0.2.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.2.0) | za 14 · 22:13 | Eerste native binaries: Windows, macOS, Linux en Android. |
| [**v0.3.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.0) | za 14 · 23:47 | Catalogusstatus met opnieuw proberen, bewegende kandidaten, voorberekende velden en verschil tussen data. |
| [**v0.3.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.1) | zo 15 · 00:24 | SPHEREx-spectrum en waarschijnlijk type in ontdekmodus. |
| [**v0.4.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.0) | zo 15 · 06:58 | Eenvoudige weergave en wetenschapsmodus, handleiding in twee talen en publieksreacties. |
| [**v0.4.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.1) | zo 15 · 09:51 | Analyse van Doppler en eigenbeweging; terugval als IRSA niet antwoordt. |
| [**v0.4.2**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.2) | zo 15 · 10:44 | Naam AstroTrack, downloadweergave, nieuw startscherm en één versie. |
| 🔴 | zo 15 · 11:00 | inleverdeadline · zondag 15, 11:00 |

## 🧰 Technologieën per laag

| Laag | |
|---|---|
| **Data en backend** | Python 3.11 · FastAPI · pyvo (SIA2) · astropy (FITS, WCS) · numpy · scipy · pytest · ruff |
| **Viewer** | React 18 · TypeScript · Vite · Aladin Lite 3.8.2 |
| **Installeerbare apps** | PWA · Tauri 2 (Windows, macOS, Linux) · Capacitor 6 (Android) |
| **Uitrol en oplevering** | Vercel · GitHub Actions · GitHub Releases · GitHub Pages · SHA-256 |
| **Databronnen** | [NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/) (`spherex_dr1`, `spherex_qr3`) · [SIMBAD](https://simbad.cds.unistra.fr/) · Gaia · [SPHEREx](https://spherex.caltech.edu/) |

## 🎤 Inzending en presentatie

- Script van twee minuten met een demo die zelf draait en met ondertitels wordt verteld.
- De inzending vroeg naam en samenvatting, demolink, databronnen en een verklaring over AI-gebruik.
- Letterlijke vermelding van de SPHEREx-missie in de tool en in de README.

## 🔁 Wat herhalen en wat verbeteren

Lessen die in de projectdocumentatie zijn vastgelegd.

**✅ Herhalen**

- Het API-contract in het eerste uur vastleggen om parallel te werken.
- Meten vóór beslissen: de datastudie veranderde de architectuur.
- Een zichtbaar plan B hebben: voorberekende velden en een video.

**🔧 Verbeteren**

- Het contract gelijk houden met de code: de audit vond tien verschillen.
- De volledige uitrol vóór de deadline controleren: de backend bleef op versie 0.0.1.
- Testen met buitenstaanders en op echte apparaten.
- De installerversie vanaf het begin aan de tag koppelen.

## 🤖 Gebruik van AI

Ik gebruikte Claude Code als programmeerassistent om code voor de opleveringsonderdelen te schrijven en te controleren, tests uit te voeren, de coherentieanalyse op te stellen en de releases te publiceren; dat werk heb ik gecontroleerd en gepubliceerd.

## 🚧 Vermelde grenzen

- Viewer, ontwerp en de rest van de backend zijn werk van andere teamleden.
- De installers zijn niet ondertekend en niet op echte apparaten getest.
- De getoonde spectra zijn indicatief, niet van wetenschappelijke kwaliteit.
- Dit beschrijft mijn bijdrage, geen resultaat van de hackathon.

## 📚 Verdiepende documentatie

De volledige projectstudie staat in de downloadrepository, in het Spaans.

- [Het project](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/01_PROYECTO.md)
- [Architectuur](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/02_ARQUITECTURA.md)
- [API](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/03_API.md)
- [SPHEREx-data](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/04_DATOS_SPHEREX.md)
- [Backend](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/05_BACKEND.md)
- [Installeerbare apps en releases](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/07_APPS_NATIVAS_Y_RELEASES.md)
- [Risico's en audit](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/09_RIESGOS_Y_AUDITORIA.md)
- [Pitch en inzending](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/19_PITCH_Y_ENTREGA.md)
