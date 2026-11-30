<div align="center">

# 🛰️ Hackathon NASA Space Apps 2026

[← Powrót do profilu](../README.pl.md)

**🌐** [Español](HACKATHON.md) · [English](HACKATHON.en.md) · [Português](HACKATHON.pt.md) · [Italiano](HACKATHON.it.md) · [Français](HACKATHON.fr.md) · [简体中文](HACKATHON.zh.md) · [繁體中文](HACKATHON.zh-TW.md) · [日本語](HACKATHON.ja.md) · [한국어](HACKATHON.ko.md) · [Türkçe](HACKATHON.tr.md) · [Русский](HACKATHON.ru.md) · [Tiếng Việt](HACKATHON.vi.md) · [ไทย](HACKATHON.th.md) · [Deutsch](HACKATHON.de.md) · [Українська](HACKATHON.uk.md) · **Polski** · [العربية](HACKATHON.ar.md) · [فارسی](HACKATHON.fa.md) · [Bahasa Indonesia](HACKATHON.id.md) · [Nederlands](HACKATHON.nl.md) · [हिन्दी](HACKATHON.hi.md) · [Ελληνικά](HACKATHON.el.md)

![osób w zespole 6](https://img.shields.io/badge/os%C3%B3b%20w%20zespole-6-0969da?style=for-the-badge) ![godzin hackathonu 25 h](https://img.shields.io/badge/godzin%20hackathonu-25%20h-8250df?style=for-the-badge) ![opublikowanych wydań 7](https://img.shields.io/badge/opublikowanych%20wyda%C5%84-7-1a7f37?style=for-the-badge) ![ustaleń audytu 10](https://img.shields.io/badge/ustale%C5%84%20audytu-10-bc4c00?style=for-the-badge)

🌐 [Aplikacja WWW](https://spherex-planet-x-tau.vercel.app/) · 📦 [Pobieranie](https://vladimiracunadev-create.github.io/spherex-releases/) · 🏷️ [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) · 👥 [Repozytorium zespołu](https://github.com/mauriciovalenzuela742/SPHEREX)

</div>

> Mój wkład w NASA Space Apps Challenge 2026: wyzwanie, produkt, jego działanie, co zrobiłem, przebieg weekendu, decyzje techniczne, wnioski i ograniczenia.

## 🎯 Wyzwanie

Planet X and SPHEREx: stworzyć publiczne narzędzie WWW pokazujące obrazy fragmentu nieba z teleskopu SPHEREx w czasie, aby zobaczyć, co się zmienia.

| Aspekt | Szczegóły |
|---|---|
| **Wydarzenie** | NASA Space Apps Challenge 2026, Santiago |
| **Wyzwanie** | Planet X and SPHEREx, poziom zaawansowany |
| **Daty** | sobota 14 i niedziela 15 listopada 2026 |
| **Prezentacja** | 2 minuty prezentacji i 2 pytania |
| **Użycie AI** | dozwolone, z obowiązkową deklaracją przy oddaniu |
| **Kryteria jury** | wpływ, kreatywność, poprawność, trafność i prezentacja |

## 🔭 Czym jest, a czym nie

- To przeglądarka: zmiany wykrywa człowiek.
- Nie jest automatycznym detektorem ani modelem wideo.
- Powstała dla każdego, nie tylko dla astronomów.
- Względem WiseView zespół dodał do migania między datami oś widmową SPHEREx ze 102 pasmami.

## 🌟 Pięć obiektów testowych

Treść wyzwania wymienia pięć obiektów, które posłużyły za kryterium akceptacji.

| Obiekt | Typ | Co powinno być widać |
|---|---|---|
| **WISE 0855−0714** | chłodny brązowy karzeł | ruch; słaby na pojedynczej ekspozycji |
| **Barnard's Star** | zmienny czerwony karzeł | ruch; przesyca obraz |
| **Epsilon Indi B** | para brązowych karłów | najwyraźniejszy ruch z całej piątki |
| **RW Aurigae** | gwiazda zmienna T Tauri | zmiana jasności; przesyca obraz |
| **R Draconis** | długookresowa mirydy | krzywa blasku |

## 🏗️ Architektura: dwie ścieżki

```mermaid
flowchart LR
  U["RA · Dec"] --> V["React + Aladin Lite"]
  V -->|A| H["IRSA HiPS"]
  V -->|B| B["FastAPI"]
  B --> C[("cache")]
  B --> S["IRSA SIA2"]
  B -->|PNG| V
```

- **A** — bez backendu: Aladin Lite wczytuje kostkę HiPS SPHEREx z IRSA, z suwakiem długości fali i katalogami.
- **B** — z backendem: FastAPI odpytuje SIA2 według pozycji, pobiera obrazy, grupuje je według pasm, odejmuje światło zodiakalne, wyrównuje i zwraca obrazy uporządkowane w czasie.

| Decyzja | Powód |
|---|---|
| **Dane idą przez backend** | IRSA nie odpowiada z CORS: przeglądarka nie może pobrać tych danych bezpośrednio. |
| **Odczyt zakresami HTTP** | Pełny obraz waży około 4 MB; zakresami pobiera się tylko potrzebne piksele. |
| **Odpowiedź częściowa** | Pełna sekwencja na żywo trwa za długo: oddaje się to, co gotowe, i dopytuje o resztę. |
| **Pamięć podręczna i pięć gotowych pól** | Demo nie zależy ani od IRSA, ani od sieci na sali. |

## 👥 Zespół

Sześć osób z rolami rozdzielonymi od pierwszej godziny, wokół kontraktu API.

| Rola | Odpowiedzialność |
|:-:|---|
| **D1** ★ | Dostęp do danych (moja rola) |
| D2 | Klatki i widmo |
| V1 | Interfejs przeglądarki |
| V2 | Niebo i odkrywanie |
| C | Koordynacja i wdrożenie |
| N | Teksty i treści |

<a id="mine"></a>

## 🙋 Moja część szczegółowo

| Odpowiedzialność | Co obejmuje | Odniesienie |
|---|---|---|
| **Dostęp do danych (rola D1)** | Zapytania do IRSA z pamięcią na dysku, endpoint /api/epochs, ponawianie przy błędach 502 i wstępne obliczenie 5 pól demonstracyjnych. | `/api/epochs` |
| **Instalowalne aplikacje** | Interfejs mobilny i PWA; instalatory desktopowe w Tauri i APK dla Androida w Capacitor. | [#43](https://github.com/mauriciovalenzuela742/SPHEREX/pull/43) · [#44](https://github.com/mauriciovalenzuela742/SPHEREX/pull/44) |
| **Widok pobierania** | Przyciski dla platform, wykrywanie urządzenia i instrukcje instalacji w sieci. | [#84](https://github.com/mauriciovalenzuela742/SPHEREX/pull/84) |
| **Jedna wersja** | Wersja instalatorów i APK pochodzi z tagu wydania; v0.4.2 to pierwsza spójna. | [#86](https://github.com/mauriciovalenzuela742/SPHEREX/pull/86) |
| **Audyt spójności** | Dokumentacja wobec kodu: 10 ustaleń zgłoszonych jako issue i 46 uruchomionych testów backendu. | [#71](https://github.com/mauriciovalenzuela742/SPHEREX/pull/71) · [#72–#81](https://github.com/mauriciovalenzuela742/SPHEREX/issues) |
| **Weryfikowalne dostarczenie** | Publiczne repozytorium z kopią 7 wydań, sumami SHA-256 i stroną pobierania. | [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) |

## 🕰️ Oś czasu wersji

Siedem wydań opublikowano w repozytorium zespołu podczas hackathonu; linki prowadzą do publicznej kopii.

| Wersja | Czas Santiago | Co obejmuje |
|---|---|---|
| 🟢 | sob. 14 · 10:00 | start · sobota 14, 10:00 |
| [**v0.1.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.1.0) | sob. 14 · 21:48 | Tylko PWA; przeglądarka była już opublikowana w sieci. |
| [**v0.2.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.2.0) | sob. 14 · 22:13 | Pierwsze natywne pliki: Windows, macOS, Linux i Android. |
| [**v0.3.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.0) | sob. 14 · 23:47 | Stan katalogów z ponawianiem, ruchomi kandydaci, gotowe pola i różnica między datami. |
| [**v0.3.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.1) | niedz. 15 · 00:24 | Widmo SPHEREx i prawdopodobny typ w trybie odkrywania. |
| [**v0.4.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.0) | niedz. 15 · 06:58 | Widok prosty i tryb naukowy, samouczek w dwóch językach i komentarze publiczności. |
| [**v0.4.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.1) | niedz. 15 · 09:51 | Analiza Dopplera i ruchu własnego; zapas, gdy IRSA nie odpowiada. |
| [**v0.4.2**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.2) | niedz. 15 · 10:44 | Nazwa AstroTrack, widok pobierania, nowy ekran startowy i jedna wersja. |
| 🔴 | niedz. 15 · 11:00 | termin oddania · niedziela 15, 11:00 |

## 🧰 Technologie według warstw

| Warstwa | |
|---|---|
| **Dane i backend** | Python 3.11 · FastAPI · pyvo (SIA2) · astropy (FITS, WCS) · numpy · scipy · pytest · ruff |
| **Przeglądarka** | React 18 · TypeScript · Vite · Aladin Lite 3.8.2 |
| **Instalowalne aplikacje** | PWA · Tauri 2 (Windows, macOS, Linux) · Capacitor 6 (Android) |
| **Wdrożenie i dostarczenie** | Vercel · GitHub Actions · GitHub Releases · GitHub Pages · SHA-256 |
| **Źródła danych** | [NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/) (`spherex_dr1`, `spherex_qr3`) · [SIMBAD](https://simbad.cds.unistra.fr/) · Gaia · [SPHEREx](https://spherex.caltech.edu/) |

## 🎤 Oddanie i prezentacja

- Dwuminutowy scenariusz z demem działającym samodzielnie i opisanym napisami.
- Wymagano nazwy i streszczenia, linku do dema, źródeł danych i deklaracji użycia AI.
- Dosłowne przypisanie misji SPHEREx w narzędziu i w README.

## 🔁 Co powtórzyć, co poprawić

Wnioski zapisane w dokumentacji projektu.

**✅ Powtórzyć**

- Ustalić kontrakt API w pierwszej godzinie, aby pracować równolegle.
- Mierzyć przed decyzją: badanie danych zmieniło architekturę.
- Mieć widoczny plan B: gotowe pola i film.

**🔧 Poprawić**

- Utrzymywać kontrakt zgodny z kodem: audyt znalazł dziesięć różnic.
- Sprawdzić całe wdrożenie przed terminem: backend został w wersji 0.0.1.
- Testować z osobami spoza tematu i na prawdziwych urządzeniach.
- Od początku powiązać wersję instalatorów z tagiem.

## 🤖 Użycie AI

Korzystałem z Claude Code jako asystenta programowania: do pisania i przeglądu kodu części dostawczych, uruchamiania testów, opracowania analizy spójności i publikacji wydań; tę pracę sam sprawdziłem i opublikowałem.

## 🚧 Zadeklarowane ograniczenia

- Przeglądarka, projekt i reszta backendu to praca innych członków zespołu.
- Instalatory nie są podpisane ani testowane na prawdziwym sprzęcie.
- Widma pokazywane przez narzędzie są orientacyjne, nie naukowej jakości.
- To opis mojego wkładu, a nie wynik hackathonu.

## 📚 Pogłębiona dokumentacja

Pełne opracowanie projektu znajduje się w repozytorium pobrań, po hiszpańsku.

- [Projekt](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/01_PROYECTO.md)
- [Architektura](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/02_ARQUITECTURA.md)
- [API](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/03_API.md)
- [Dane SPHEREx](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/04_DATOS_SPHEREX.md)
- [Backend](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/05_BACKEND.md)
- [Aplikacje i wydania](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/07_APPS_NATIVAS_Y_RELEASES.md)
- [Ryzyka i audyt](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/09_RIESGOS_Y_AUDITORIA.md)
- [Prezentacja i oddanie](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/19_PITCH_Y_ENTREGA.md)
