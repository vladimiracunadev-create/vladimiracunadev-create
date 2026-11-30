<div align="center">

# 🛰️ Хакатон NASA Space Apps 2026

[← Назад к профилю](../README.ru.md)

**🌐** [Español](HACKATHON.md) · [English](HACKATHON.en.md) · [Português](HACKATHON.pt.md) · [Italiano](HACKATHON.it.md) · [Français](HACKATHON.fr.md) · [简体中文](HACKATHON.zh.md) · [繁體中文](HACKATHON.zh-TW.md) · [日本語](HACKATHON.ja.md) · [한국어](HACKATHON.ko.md) · [Türkçe](HACKATHON.tr.md) · **Русский** · [Tiếng Việt](HACKATHON.vi.md) · [ไทย](HACKATHON.th.md) · [Deutsch](HACKATHON.de.md) · [Українська](HACKATHON.uk.md) · [Polski](HACKATHON.pl.md) · [العربية](HACKATHON.ar.md) · [فارسی](HACKATHON.fa.md) · [Bahasa Indonesia](HACKATHON.id.md) · [Nederlands](HACKATHON.nl.md) · [हिन्दी](HACKATHON.hi.md) · [Ελληνικά](HACKATHON.el.md)

![человек в команде 6](https://img.shields.io/badge/%D1%87%D0%B5%D0%BB%D0%BE%D0%B2%D0%B5%D0%BA%20%D0%B2%20%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%B5-6-0969da?style=for-the-badge) ![часов хакатона 25 h](https://img.shields.io/badge/%D1%87%D0%B0%D1%81%D0%BE%D0%B2%20%D1%85%D0%B0%D0%BA%D0%B0%D1%82%D0%BE%D0%BD%D0%B0-25%20h-8250df?style=for-the-badge) ![опубликованных релизов 7](https://img.shields.io/badge/%D0%BE%D0%BF%D1%83%D0%B1%D0%BB%D0%B8%D0%BA%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%20%D1%80%D0%B5%D0%BB%D0%B8%D0%B7%D0%BE%D0%B2-7-1a7f37?style=for-the-badge) ![находок аудита 10](https://img.shields.io/badge/%D0%BD%D0%B0%D1%85%D0%BE%D0%B4%D0%BE%D0%BA%20%D0%B0%D1%83%D0%B4%D0%B8%D1%82%D0%B0-10-bc4c00?style=for-the-badge)

🌐 [Веб-приложение](https://spherex-planet-x-tau.vercel.app/) · 📦 [Загрузки](https://vladimiracunadev-create.github.io/spherex-releases/) · 🏷️ [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) · 👥 [Репозиторий команды](https://github.com/mauriciovalenzuela742/SPHEREX)

</div>

> Мой вклад в NASA Space Apps Challenge 2026: задача, продукт, как он работает, что сделал я, хронология выходных, технические решения, выводы и ограничения.

## 🎯 Задача

Planet X and SPHEREx: создать публичный веб-инструмент, показывающий снимки участка неба с телескопа SPHEREx во времени, чтобы видеть, что меняется.

| Аспект | Подробности |
|---|---|
| **Событие** | NASA Space Apps Challenge 2026, площадка в Сантьяго |
| **Задача** | Planet X and SPHEREx, продвинутый уровень |
| **Даты** | суббота 14 и воскресенье 15 ноября 2026 года |
| **Презентация** | 2 минуты питча и 2 вопроса |
| **Использование ИИ** | разрешено, декларация при сдаче обязательна |
| **Критерии жюри** | влияние, креативность, достоверность, релевантность и подача |

## 🔭 Что это и чем не является

- Это просмотрщик: изменения замечает человек.
- Это не автоматический детектор и не видеомодель.
- Он рассчитан на любого, а не только на астрономов.
- В отличие от WiseView команда добавила к миганию между датами спектральную ось SPHEREx из 102 полос.

## 🌟 Пять проверочных объектов

В условии задачи названы пять объектов, ставших критерием приёмки.

| Объект | Тип | Что должно быть видно |
|---|---|---|
| **WISE 0855−0714** | холодный коричневый карлик | движение; слаб на одном снимке |
| **Barnard's Star** | переменный красный карлик | движение; засвечивает кадр |
| **Epsilon Indi B** | пара коричневых карликов | самое заметное движение из пяти |
| **RW Aurigae** | переменная звезда типа T Тельца | изменение блеска; засвечивает кадр |
| **R Draconis** | долгопериодическая мирида | кривая блеска |

## 🏗️ Архитектура: два пути

```mermaid
flowchart LR
  U["RA · Dec"] --> V["React + Aladin Lite"]
  V -->|A| H["IRSA HiPS"]
  V -->|B| B["FastAPI"]
  B --> C[("cache")]
  B --> S["IRSA SIA2"]
  B -->|PNG| V
```

- **A** — без бэкенда: Aladin Lite загружает куб HiPS SPHEREx, опубликованный IRSA, с ползунком длины волны и каталогами.
- **B** — с бэкендом: FastAPI запрашивает SIA2 по позиции, получает снимки, группирует их по полосам, вычитает зодиакальный свет, выравнивает и возвращает снимки по порядку во времени.

| Решение | Причина |
|---|---|
| **Данные идут через бэкенд** | IRSA не отвечает с CORS: браузер не может запросить эти данные напрямую. |
| **Чтение HTTP-диапазонами** | Полный снимок весит около 4 МБ; диапазонами запрашиваются только нужные пиксели. |
| **Частичный ответ** | Полная последовательность «вживую» слишком долгая: отдаётся готовое, остальное запрашивается. |
| **Кэш и пять готовых полей** | Демонстрация не зависит ни от IRSA, ни от сети в зале. |

## 👥 Команда

Шесть человек с разделёнными с первого часа ролями вокруг контракта API.

| Роль | Ответственность |
|:-:|---|
| **D1** ★ | Доступ к данным (моя роль) |
| D2 | Кадры и спектр |
| V1 | Интерфейс просмотрщика |
| V2 | Небо и поиск |
| C | Координация и развёртывание |
| N | Тексты и контент |

<a id="mine"></a>

## 🙋 Моя часть подробно

| Ответственность | Что входит | Ссылка |
|---|---|---|
| **Доступ к данным (роль D1)** | Запросы к IRSA с дисковым кэшем, эндпоинт /api/epochs, повторы при ошибках 502 и предрасчёт 5 демонстрационных полей. | `/api/epochs` |
| **Устанавливаемые приложения** | Мобильный интерфейс и PWA; настольные установщики на Tauri и APK для Android на Capacitor. | [#43](https://github.com/mauriciovalenzuela742/SPHEREX/pull/43) · [#44](https://github.com/mauriciovalenzuela742/SPHEREX/pull/44) |
| **Раздел загрузок** | Кнопки по платформам, определение устройства и инструкции по установке на сайте. | [#84](https://github.com/mauriciovalenzuela742/SPHEREX/pull/84) |
| **Единая версия** | Версия установщиков и APK берётся из тега релиза; v0.4.2 — первая согласованная. | [#86](https://github.com/mauriciovalenzuela742/SPHEREX/pull/86) |
| **Аудит согласованности** | Документация против кода: 10 находок оформлены как issues и запущены 46 тестов бэкенда. | [#71](https://github.com/mauriciovalenzuela742/SPHEREX/pull/71) · [#72–#81](https://github.com/mauriciovalenzuela742/SPHEREX/issues) |
| **Проверяемая поставка** | Публичный репозиторий с копией 7 релизов, суммами SHA-256 и страницей загрузки. | [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) |

## 🕰️ Хронология версий

Семь релизов вышли в репозитории команды во время хакатона; ссылки ведут на публичную копию.

| Версия | Время Сантьяго | Что входит |
|---|---|---|
| 🟢 | сб 14 · 10:00 | старт · суббота 14, 10:00 |
| [**v0.1.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.1.0) | сб 14 · 21:48 | Только PWA; просмотрщик уже был опубликован в сети. |
| [**v0.2.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.2.0) | сб 14 · 22:13 | Первые нативные сборки: Windows, macOS, Linux и Android. |
| [**v0.3.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.0) | сб 14 · 23:47 | Состояние каталогов с повтором, движущиеся кандидаты, готовые поля и разность между датами. |
| [**v0.3.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.1) | вс 15 · 00:24 | Спектр SPHEREx и вероятный тип в режиме поиска. |
| [**v0.4.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.0) | вс 15 · 06:58 | Простой вид и научный режим, обучение на двух языках и отзывы публики. |
| [**v0.4.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.1) | вс 15 · 09:51 | Анализ Доплера и собственного движения; запасной путь, если IRSA не отвечает. |
| [**v0.4.2**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.2) | вс 15 · 10:44 | Название AstroTrack, раздел загрузок, новый стартовый экран и единая версия. |
| 🔴 | вс 15 · 11:00 | срок сдачи · воскресенье 15, 11:00 |

## 🧰 Технологии по слоям

| Слой | |
|---|---|
| **Данные и бэкенд** | Python 3.11 · FastAPI · pyvo (SIA2) · astropy (FITS, WCS) · numpy · scipy · pytest · ruff |
| **Просмотрщик** | React 18 · TypeScript · Vite · Aladin Lite 3.8.2 |
| **Устанавливаемые приложения** | PWA · Tauri 2 (Windows, macOS, Linux) · Capacitor 6 (Android) |
| **Развёртывание и поставка** | Vercel · GitHub Actions · GitHub Releases · GitHub Pages · SHA-256 |
| **Источники данных** | [NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/) (`spherex_dr1`, `spherex_qr3`) · [SIMBAD](https://simbad.cds.unistra.fr/) · Gaia · [SPHEREx](https://spherex.caltech.edu/) |

## 🎤 Сдача и презентация

- Двухминутный сценарий с демо, которое идёт само и поясняется субтитрами.
- Для сдачи требовались название и резюме, ссылка на демо, источники данных и декларация об ИИ.
- Дословная атрибуция миссии SPHEREx в инструменте и в README.

## 🔁 Что повторить и что улучшить

Выводы, записанные в документации проекта.

**✅ Повторить**

- Зафиксировать контракт API в первый час, чтобы работать параллельно.
- Измерять до решения: изучение данных изменило архитектуру.
- Иметь видимый план Б: готовые поля и видео.

**🔧 Улучшить**

- Держать контракт в соответствии с кодом: аудит нашёл десять расхождений.
- Проверить всё развёртывание до срока: бэкенд остался на версии 0.0.1.
- Проверять с людьми вне темы и на реальных устройствах.
- С самого начала связать версию установщиков с тегом.

## 🤖 Использование ИИ

Я использовал Claude Code как помощника в программировании: писать и проверять код частей поставки, запускать тесты, составить анализ согласованности и публиковать релизы; эту работу проверил и опубликовал я.

## 🚧 Заявленные ограничения

- Просмотрщик, дизайн и остальной бэкенд — работа других участников команды.
- Установщики не подписаны и не проверялись на реальных устройствах.
- Спектры в инструменте ориентировочные, не научного качества.
- Здесь описан мой вклад, а не результат хакатона.

## 📚 Подробная документация

Полный разбор проекта — в репозитории загрузок, на испанском.

- [Проект](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/01_PROYECTO.md)
- [Архитектура](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/02_ARQUITECTURA.md)
- [API](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/03_API.md)
- [Данные SPHEREx](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/04_DATOS_SPHEREX.md)
- [Бэкенд](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/05_BACKEND.md)
- [Приложения и релизы](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/07_APPS_NATIVAS_Y_RELEASES.md)
- [Риски и аудит](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/09_RIESGOS_Y_AUDITORIA.md)
- [Питч и сдача](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/19_PITCH_Y_ENTREGA.md)
