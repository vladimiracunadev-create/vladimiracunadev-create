<div align="center">

# 🛰️ NASA Space Apps Hackathon 2026

[← Zurück zum Profil](../README.de.md)

**🌐** [Español](HACKATHON.md) · [English](HACKATHON.en.md) · [Português](HACKATHON.pt.md) · [Italiano](HACKATHON.it.md) · [Français](HACKATHON.fr.md) · [简体中文](HACKATHON.zh.md) · [繁體中文](HACKATHON.zh-TW.md) · [日本語](HACKATHON.ja.md) · [한국어](HACKATHON.ko.md) · [Türkçe](HACKATHON.tr.md) · [Русский](HACKATHON.ru.md) · [Tiếng Việt](HACKATHON.vi.md) · [ไทย](HACKATHON.th.md) · **Deutsch** · [Українська](HACKATHON.uk.md) · [Polski](HACKATHON.pl.md) · [العربية](HACKATHON.ar.md) · [فارسی](HACKATHON.fa.md) · [Bahasa Indonesia](HACKATHON.id.md) · [Nederlands](HACKATHON.nl.md) · [हिन्दी](HACKATHON.hi.md) · [Ελληνικά](HACKATHON.el.md)

![Personen im Team 6](https://img.shields.io/badge/Personen%20im%20Team-6-0969da?style=for-the-badge) ![Hackathon-Stunden 25 h](https://img.shields.io/badge/Hackathon--Stunden-25%20h-8250df?style=for-the-badge) ![veröffentlichte Releases 7](https://img.shields.io/badge/ver%C3%B6ffentlichte%20Releases-7-1a7f37?style=for-the-badge) ![Audit-Befunde 10](https://img.shields.io/badge/Audit--Befunde-10-bc4c00?style=for-the-badge)

🌐 [Webanwendung](https://spherex-planet-x-tau.vercel.app/) · 📦 [Downloads](https://vladimiracunadev-create.github.io/spherex-releases/) · 🏷️ [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) · 👥 [Team-Repository](https://github.com/mauriciovalenzuela742/SPHEREX)

</div>

> Mein Beitrag zur NASA Space Apps Challenge 2026: die Aufgabe, das Produkt, die Funktionsweise, was ich gemacht habe, der Zeitablauf des Wochenendes, die technischen Entscheidungen, die Erkenntnisse und die Grenzen.

## 🎯 Die Aufgabe

Planet X and SPHEREx: ein öffentliches Web-Werkzeug bauen, das Bilder des SPHEREx-Teleskops von einem Himmelsausschnitt über die Zeit zeigt, um Veränderungen zu sehen.

| Aspekt | Detail |
|---|---|
| **Veranstaltung** | NASA Space Apps Challenge 2026, Standort Santiago |
| **Aufgabe** | Planet X and SPHEREx, fortgeschrittenes Niveau |
| **Termine** | Samstag, 14., und Sonntag, 15. November 2026 |
| **Präsentation** | 2 Minuten Pitch und 2 Fragen |
| **KI-Einsatz** | erlaubt, mit verpflichtender Erklärung in der Abgabe |
| **Jurykriterien** | Wirkung, Kreativität, Gültigkeit, Relevanz und Präsentation |

## 🔭 Was es ist und was nicht

- Es ist ein Viewer: Veränderungen erkennt der Mensch.
- Es ist weder ein automatischer Detektor noch ein Videomodell.
- Es ist für alle gedacht, nicht nur für Astronomen.
- Gegenüber WiseView ergänzte das Team das Blinken zwischen Daten um die Spektralachse von SPHEREx mit 102 Bändern.

## 🌟 Die fünf Testobjekte

Die Aufgabenstellung nennt fünf Objekte, die als Abnahmekriterium dienten.

| Objekt | Typ | Was man sehen sollte |
|---|---|---|
| **WISE 0855−0714** | kalter Brauner Zwerg | Bewegung; in einer Einzelaufnahme schwach |
| **Barnard's Star** | veränderlicher Roter Zwerg | Bewegung; übersättigt das Bild |
| **Epsilon Indi B** | Paar Brauner Zwerge | die deutlichste Bewegung der fünf |
| **RW Aurigae** | veränderlicher T-Tauri-Stern | Helligkeitsänderung; übersättigt das Bild |
| **R Draconis** | langperiodischer Mira-Veränderlicher | Lichtkurve |

## 🏗️ Architektur: zwei Wege

```mermaid
flowchart LR
  U["RA · Dec"] --> V["React + Aladin Lite"]
  V -->|A| H["IRSA HiPS"]
  V -->|B| B["FastAPI"]
  B --> C[("cache")]
  B --> S["IRSA SIA2"]
  B -->|PNG| V
```

- **A** — ohne Backend: Aladin Lite lädt den von IRSA veröffentlichten SPHEREx-HiPS-Würfel, mit Wellenlängenregler und Katalogen.
- **B** — mit Backend: FastAPI fragt SIA2 nach Position ab, holt die Bilder, gruppiert sie nach Band, zieht Zodiakallicht ab, richtet sie aus und liefert zeitlich geordnete Bilder.

| Entscheidung | Grund |
|---|---|
| **Daten laufen über ein Backend** | IRSA antwortet nicht mit CORS: Der Browser kann diese Daten nicht direkt anfordern. |
| **Lesen per HTTP-Bereichen** | Jedes vollständige Bild wiegt etwa 4 MB; über Bereiche werden nur die nötigen Pixel geholt. |
| **Teilantwort** | Eine komplette Live-Sequenz dauert zu lange: Fertiges wird geliefert und der Rest nachgefordert. |
| **Cache und fünf vorberechnete Felder** | Die Demo hängt weder von IRSA noch vom Netz im Saal ab. |

## 👥 Das Team

Sechs Personen mit von der ersten Stunde an getrennten Rollen rund um einen API-Vertrag.

| Rolle | Verantwortung |
|:-:|---|
| **D1** ★ | Datenzugriff (meine Rolle) |
| D2 | Einzelbilder und Spektrum |
| V1 | Oberfläche des Viewers |
| V2 | Himmel und Entdeckung |
| C | Koordination und Bereitstellung |
| N | Texte und Inhalte |

<a id="mine"></a>

## 🙋 Mein Anteil im Detail

| Verantwortung | Was dazugehört | Referenz |
|---|---|---|
| **Datenzugriff (Rolle D1)** | IRSA-Abfragen mit Festplatten-Cache, Endpunkt /api/epochs, Wiederholungen bei 502-Fehlern und Vorberechnung der 5 Demofelder. | `/api/epochs` |
| **Installierbare Apps** | Mobile Oberfläche und PWA; Desktop-Installer mit Tauri und Android-APK mit Capacitor. | [#43](https://github.com/mauriciovalenzuela742/SPHEREX/pull/43) · [#44](https://github.com/mauriciovalenzuela742/SPHEREX/pull/44) |
| **Download-Ansicht** | Schaltflächen je Plattform, Geräteerkennung und Installationsanleitung im Web. | [#84](https://github.com/mauriciovalenzuela742/SPHEREX/pull/84) |
| **Eine Version** | Die Version von Installern und APK stammt aus dem Release-Tag; v0.4.2 ist die erste konsistente. | [#86](https://github.com/mauriciovalenzuela742/SPHEREX/pull/86) |
| **Kohärenz-Audit** | Dokumentation gegen Code: 10 Befunde als Issues erfasst und 46 Backend-Tests ausgeführt. | [#71](https://github.com/mauriciovalenzuela742/SPHEREX/pull/71) · [#72–#81](https://github.com/mauriciovalenzuela742/SPHEREX/issues) |
| **Überprüfbare Lieferung** | Öffentliches Repository mit Kopie der 7 Releases, SHA-256-Prüfsummen und Download-Seite. | [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) |

## 🕰️ Versionsverlauf

Die sieben Releases wurden während des Hackathons im Team-Repository veröffentlicht; die Links führen zur öffentlichen Kopie.

| Version | Ortszeit Santiago | Was dazugehört |
|---|---|---|
| 🟢 | Sa 14. · 10:00 | Start · Samstag 14., 10:00 |
| [**v0.1.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.1.0) | Sa 14. · 21:48 | Nur die PWA; der Viewer war bereits im Web veröffentlicht. |
| [**v0.2.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.2.0) | Sa 14. · 22:13 | Erste native Binärdateien: Windows, macOS, Linux und Android. |
| [**v0.3.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.0) | Sa 14. · 23:47 | Katalogstatus mit Wiederholung, bewegte Kandidaten, vorberechnete Felder und Differenz zwischen Daten. |
| [**v0.3.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.1) | So 15. · 00:24 | SPHEREx-Spektrum und wahrscheinlicher Typ im Entdeckungsmodus. |
| [**v0.4.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.0) | So 15. · 06:58 | Einfache Ansicht und Wissenschaftsmodus, Tutorial in zwei Sprachen und Publikumskommentare. |
| [**v0.4.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.1) | So 15. · 09:51 | Doppler- und Eigenbewegungsanalyse; Rückfall, wenn IRSA nicht antwortet. |
| [**v0.4.2**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.2) | So 15. · 10:44 | Name AstroTrack, Download-Ansicht, neue Startseite und eine einzige Version. |
| 🔴 | So 15. · 11:00 | Abgabeschluss · Sonntag 15., 11:00 |

## 🧰 Technologien nach Schicht

| Schicht | |
|---|---|
| **Daten und Backend** | Python 3.11 · FastAPI · pyvo (SIA2) · astropy (FITS, WCS) · numpy · scipy · pytest · ruff |
| **Viewer** | React 18 · TypeScript · Vite · Aladin Lite 3.8.2 |
| **Installierbare Apps** | PWA · Tauri 2 (Windows, macOS, Linux) · Capacitor 6 (Android) |
| **Bereitstellung und Lieferung** | Vercel · GitHub Actions · GitHub Releases · GitHub Pages · SHA-256 |
| **Datenquellen** | [NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/) (`spherex_dr1`, `spherex_qr3`) · [SIMBAD](https://simbad.cds.unistra.fr/) · Gaia · [SPHEREx](https://spherex.caltech.edu/) |

## 🎤 Abgabe und Präsentation

- Zwei-Minuten-Skript mit einer selbstlaufenden Demo, kommentiert durch Untertitel.
- Verlangt waren Name und Zusammenfassung, Demo-Link, Datenquellen und eine Erklärung zum KI-Einsatz.
- Wörtliche Nennung der SPHEREx-Mission im Werkzeug und in der README.

## 🔁 Was wiederholen, was verbessern

In der Projektdokumentation festgehaltene Erkenntnisse.

**✅ Wiederholen**

- Den API-Vertrag in der ersten Stunde festlegen, um parallel arbeiten zu können.
- Vor Entscheidungen messen: Die Datenstudie änderte die Architektur.
- Einen sichtbaren Plan B haben: vorberechnete Felder und ein Video.

**🔧 Verbessern**

- Den Vertrag mit dem Code aktuell halten: Das Audit fand zehn Abweichungen.
- Die gesamte Bereitstellung vor der Abgabe prüfen: Das Backend blieb auf Version 0.0.1.
- Mit fachfremden Personen und auf echten Geräten testen.
- Die Installer-Version von Anfang an an das Tag binden.

## 🤖 KI-Einsatz

Ich nutzte Claude Code als Programmierassistenz, um Code der Auslieferungsteile zu schreiben und zu prüfen, Tests auszuführen, die Kohärenzanalyse zu verfassen und die Releases zu veröffentlichen; diese Arbeit habe ich geprüft und veröffentlicht.

## 🚧 Angegebene Grenzen

- Viewer, Design und das übrige Backend stammen von anderen Teammitgliedern.
- Die Installer sind unsigniert und wurden nicht auf echten Geräten getestet.
- Die angezeigten Spektren sind Richtwerte, nicht wissenschaftstauglich.
- Dies beschreibt meinen Beitrag, kein Ergebnis des Hackathons.

## 📚 Ausführliche Dokumentation

Die vollständige Projektstudie liegt im Download-Repository, auf Spanisch.

- [Das Projekt](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/01_PROYECTO.md)
- [Architektur](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/02_ARQUITECTURA.md)
- [API](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/03_API.md)
- [SPHEREx-Daten](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/04_DATOS_SPHEREX.md)
- [Backend](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/05_BACKEND.md)
- [Installierbare Apps und Releases](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/07_APPS_NATIVAS_Y_RELEASES.md)
- [Risiken und Audit](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/09_RIESGOS_Y_AUDITORIA.md)
- [Pitch und Abgabe](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/19_PITCH_Y_ENTREGA.md)
