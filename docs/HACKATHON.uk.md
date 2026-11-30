<div align="center">

# 🛰️ Хакатон NASA Space Apps 2026

[← Назад до профілю](../README.uk.md)

**🌐** [Español](HACKATHON.md) · [English](HACKATHON.en.md) · [Português](HACKATHON.pt.md) · [Italiano](HACKATHON.it.md) · [Français](HACKATHON.fr.md) · [简体中文](HACKATHON.zh.md) · [繁體中文](HACKATHON.zh-TW.md) · [日本語](HACKATHON.ja.md) · [한국어](HACKATHON.ko.md) · [Türkçe](HACKATHON.tr.md) · [Русский](HACKATHON.ru.md) · [Tiếng Việt](HACKATHON.vi.md) · [ไทย](HACKATHON.th.md) · [Deutsch](HACKATHON.de.md) · **Українська** · [Polski](HACKATHON.pl.md) · [العربية](HACKATHON.ar.md) · [فارسی](HACKATHON.fa.md) · [Bahasa Indonesia](HACKATHON.id.md) · [Nederlands](HACKATHON.nl.md) · [हिन्दी](HACKATHON.hi.md) · [Ελληνικά](HACKATHON.el.md)

![людей у команді 6](https://img.shields.io/badge/%D0%BB%D1%8E%D0%B4%D0%B5%D0%B9%20%D1%83%20%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D1%96-6-0969da?style=for-the-badge) ![годин хакатону 25 h](https://img.shields.io/badge/%D0%B3%D0%BE%D0%B4%D0%B8%D0%BD%20%D1%85%D0%B0%D0%BA%D0%B0%D1%82%D0%BE%D0%BD%D1%83-25%20h-8250df?style=for-the-badge) ![опублікованих релізів 7](https://img.shields.io/badge/%D0%BE%D0%BF%D1%83%D0%B1%D0%BB%D1%96%D0%BA%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%85%20%D1%80%D0%B5%D0%BB%D1%96%D0%B7%D1%96%D0%B2-7-1a7f37?style=for-the-badge) ![знахідок аудиту 10](https://img.shields.io/badge/%D0%B7%D0%BD%D0%B0%D1%85%D1%96%D0%B4%D0%BE%D0%BA%20%D0%B0%D1%83%D0%B4%D0%B8%D1%82%D1%83-10-bc4c00?style=for-the-badge)

🌐 [Вебзастосунок](https://spherex-planet-x-tau.vercel.app/) · 📦 [Завантаження](https://vladimiracunadev-create.github.io/spherex-releases/) · 🏷️ [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) · 👥 [Репозиторій команди](https://github.com/mauriciovalenzuela742/SPHEREX)

</div>

> Мій внесок у NASA Space Apps Challenge 2026: завдання, продукт, як він працює, що зробив я, хронологія вихідних, технічні рішення, висновки та обмеження.

## 🎯 Завдання

Planet X and SPHEREx: створити публічний вебінструмент, що показує знімки ділянки неба з телескопа SPHEREx у часі, щоб бачити, що змінюється.

| Аспект | Подробиці |
|---|---|
| **Подія** | NASA Space Apps Challenge 2026, майданчик у Сантьяго |
| **Завдання** | Planet X and SPHEREx, просунутий рівень |
| **Дати** | субота 14 і неділя 15 листопада 2026 року |
| **Презентація** | 2 хвилини пітчу та 2 запитання |
| **Використання ШІ** | дозволено, декларація під час здачі обов’язкова |
| **Критерії журі** | вплив, креативність, достовірність, релевантність і подача |

## 🔭 Що це і чим не є

- Це переглядач: зміни помічає людина.
- Це не автоматичний детектор і не відеомодель.
- Він розрахований на будь-кого, а не лише на астрономів.
- На відміну від WiseView команда додала до блимання між датами спектральну вісь SPHEREx зі 102 смугами.

## 🌟 П’ять перевірних об’єктів

В умові завдання названо п’ять об’єктів, які стали критерієм приймання.

| Об’єкт | Тип | Що має бути видно |
|---|---|---|
| **WISE 0855−0714** | холодний коричневий карлик | рух; слабкий на одному знімку |
| **Barnard's Star** | змінний червоний карлик | рух; засвічує кадр |
| **Epsilon Indi B** | пара коричневих карликів | найпомітніший рух із п’яти |
| **RW Aurigae** | змінна зоря типу T Тельця | зміна блиску; засвічує кадр |
| **R Draconis** | довгоперіодична міріда | крива блиску |

## 🏗️ Архітектура: два шляхи

```mermaid
flowchart LR
  U["RA · Dec"] --> V["React + Aladin Lite"]
  V -->|A| H["IRSA HiPS"]
  V -->|B| B["FastAPI"]
  B --> C[("cache")]
  B --> S["IRSA SIA2"]
  B -->|PNG| V
```

- **A** — без бекенду: Aladin Lite завантажує куб HiPS SPHEREx, опублікований IRSA, з повзунком довжини хвилі та каталогами.
- **B** — з бекендом: FastAPI запитує SIA2 за позицією, отримує знімки, групує їх за смугами, віднімає зодіакальне світло, вирівнює та повертає знімки в порядку часу.

| Рішення | Причина |
|---|---|
| **Дані йдуть через бекенд** | IRSA не відповідає з CORS: браузер не може запросити ці дані напряму. |
| **Читання HTTP-діапазонами** | Повний знімок важить близько 4 МБ; діапазонами запитуються лише потрібні пікселі. |
| **Часткова відповідь** | Повна послідовність наживо надто довга: віддається готове, решта запитується. |
| **Кеш і п’ять готових полів** | Демонстрація не залежить ні від IRSA, ні від мережі в залі. |

## 👥 Команда

Шестеро людей із розділеними з першої години ролями навколо контракту API.

| Роль | Відповідальність |
|:-:|---|
| **D1** ★ | Доступ до даних (моя роль) |
| D2 | Кадри та спектр |
| V1 | Інтерфейс переглядача |
| V2 | Небо та пошук |
| C | Координація та розгортання |
| N | Тексти й контент |

<a id="mine"></a>

## 🙋 Моя частина докладно

| Відповідальність | Що входить | Посилання |
|---|---|---|
| **Доступ до даних (роль D1)** | Запити до IRSA з дисковим кешем, ендпоінт /api/epochs, повтори при помилках 502 і попередній розрахунок 5 демонстраційних полів. | `/api/epochs` |
| **Встановлювані застосунки** | Мобільний інтерфейс і PWA; настільні інсталятори на Tauri та APK для Android на Capacitor. | [#43](https://github.com/mauriciovalenzuela742/SPHEREX/pull/43) · [#44](https://github.com/mauriciovalenzuela742/SPHEREX/pull/44) |
| **Розділ завантажень** | Кнопки за платформами, визначення пристрою та інструкції встановлення на сайті. | [#84](https://github.com/mauriciovalenzuela742/SPHEREX/pull/84) |
| **Єдина версія** | Версія інсталяторів і APK береться з тегу релізу; v0.4.2 — перша узгоджена. | [#86](https://github.com/mauriciovalenzuela742/SPHEREX/pull/86) |
| **Аудит узгодженості** | Документація проти коду: 10 знахідок оформлено як issues і запущено 46 тестів бекенду. | [#71](https://github.com/mauriciovalenzuela742/SPHEREX/pull/71) · [#72–#81](https://github.com/mauriciovalenzuela742/SPHEREX/issues) |
| **Перевірна поставка** | Публічний репозиторій з копією 7 релізів, сумами SHA-256 і сторінкою завантаження. | [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) |

## 🕰️ Хронологія версій

Сім релізів вийшли в репозиторії команди під час хакатону; посилання ведуть на публічну копію.

| Версія | Час Сантьяго | Що входить |
|---|---|---|
| 🟢 | сб 14 · 10:00 | старт · субота 14, 10:00 |
| [**v0.1.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.1.0) | сб 14 · 21:48 | Лише PWA; переглядач уже був опублікований у мережі. |
| [**v0.2.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.2.0) | сб 14 · 22:13 | Перші нативні збірки: Windows, macOS, Linux та Android. |
| [**v0.3.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.0) | сб 14 · 23:47 | Стан каталогів із повтором, рухомі кандидати, готові поля та різниця між датами. |
| [**v0.3.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.1) | нд 15 · 00:24 | Спектр SPHEREx і ймовірний тип у режимі пошуку. |
| [**v0.4.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.0) | нд 15 · 06:58 | Простий вигляд і науковий режим, навчання двома мовами та відгуки публіки. |
| [**v0.4.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.1) | нд 15 · 09:51 | Аналіз Доплера й власного руху; резервний шлях, коли IRSA не відповідає. |
| [**v0.4.2**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.2) | нд 15 · 10:44 | Назва AstroTrack, розділ завантажень, новий стартовий екран і єдина версія. |
| 🔴 | нд 15 · 11:00 | термін здачі · неділя 15, 11:00 |

## 🧰 Технології за шарами

| Шар | |
|---|---|
| **Дані та бекенд** | Python 3.11 · FastAPI · pyvo (SIA2) · astropy (FITS, WCS) · numpy · scipy · pytest · ruff |
| **Переглядач** | React 18 · TypeScript · Vite · Aladin Lite 3.8.2 |
| **Встановлювані застосунки** | PWA · Tauri 2 (Windows, macOS, Linux) · Capacitor 6 (Android) |
| **Розгортання та поставка** | Vercel · GitHub Actions · GitHub Releases · GitHub Pages · SHA-256 |
| **Джерела даних** | [NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/) (`spherex_dr1`, `spherex_qr3`) · [SIMBAD](https://simbad.cds.unistra.fr/) · Gaia · [SPHEREx](https://spherex.caltech.edu/) |

## 🎤 Здача та презентація

- Двохвилинний сценарій із демо, що йде саме й пояснюється субтитрами.
- Для здачі вимагалися назва та резюме, посилання на демо, джерела даних і декларація про ШІ.
- Дослівна атрибуція місії SPHEREx в інструменті та в README.

## 🔁 Що повторити та що поліпшити

Висновки, записані в документації проєкту.

**✅ Повторити**

- Зафіксувати контракт API в першу годину, щоб працювати паралельно.
- Вимірювати до рішення: вивчення даних змінило архітектуру.
- Мати видимий план Б: готові поля та відео.

**🔧 Поліпшити**

- Тримати контракт у відповідності з кодом: аудит знайшов десять розбіжностей.
- Перевірити все розгортання до терміну: бекенд лишився на версії 0.0.1.
- Перевіряти з людьми поза темою та на справжніх пристроях.
- Від самого початку пов’язати версію інсталяторів із тегом.

## 🤖 Використання ШІ

Я використовував Claude Code як помічника в програмуванні: писати й перевіряти код частин поставки, запускати тести, скласти аналіз узгодженості та публікувати релізи; цю роботу перевірив і опублікував я.

## 🚧 Заявлені обмеження

- Переглядач, дизайн і решта бекенду — робота інших учасників команди.
- Інсталятори не підписані й не перевірялися на справжніх пристроях.
- Спектри в інструменті орієнтовні, не наукової якості.
- Тут описано мій внесок, а не результат хакатону.

## 📚 Докладна документація

Повний розбір проєкту — у репозиторії завантажень, іспанською.

- [Проєкт](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/01_PROYECTO.md)
- [Архітектура](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/02_ARQUITECTURA.md)
- [API](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/03_API.md)
- [Дані SPHEREx](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/04_DATOS_SPHEREX.md)
- [Бекенд](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/05_BACKEND.md)
- [Застосунки та релізи](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/07_APPS_NATIVAS_Y_RELEASES.md)
- [Ризики та аудит](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/09_RIESGOS_Y_AUDITORIA.md)
- [Пітч і здача](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/19_PITCH_Y_ENTREGA.md)
