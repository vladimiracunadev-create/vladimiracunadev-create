<div align="center">

# 🛰️ هکاتون NASA Space Apps 2026

[← بازگشت به پروفایل](../README.fa.md)

**🌐** [Español](HACKATHON.md) · [English](HACKATHON.en.md) · [Português](HACKATHON.pt.md) · [Italiano](HACKATHON.it.md) · [Français](HACKATHON.fr.md) · [简体中文](HACKATHON.zh.md) · [繁體中文](HACKATHON.zh-TW.md) · [日本語](HACKATHON.ja.md) · [한국어](HACKATHON.ko.md) · [Türkçe](HACKATHON.tr.md) · [Русский](HACKATHON.ru.md) · [Tiếng Việt](HACKATHON.vi.md) · [ไทย](HACKATHON.th.md) · [Deutsch](HACKATHON.de.md) · [Українська](HACKATHON.uk.md) · [Polski](HACKATHON.pl.md) · [العربية](HACKATHON.ar.md) · **فارسی** · [Bahasa Indonesia](HACKATHON.id.md) · [Nederlands](HACKATHON.nl.md) · [हिन्दी](HACKATHON.hi.md) · [Ελληνικά](HACKATHON.el.md)

![نفر در تیم 6](https://img.shields.io/badge/%D9%86%D9%81%D8%B1%20%D8%AF%D8%B1%20%D8%AA%DB%8C%D9%85-6-0969da?style=for-the-badge) ![ساعت هکاتون 25 h](https://img.shields.io/badge/%D8%B3%D8%A7%D8%B9%D8%AA%20%D9%87%DA%A9%D8%A7%D8%AA%D9%88%D9%86-25%20h-8250df?style=for-the-badge) ![انتشار 7](https://img.shields.io/badge/%D8%A7%D9%86%D8%AA%D8%B4%D8%A7%D8%B1-7-1a7f37?style=for-the-badge) ![یافتهٔ ممیزی 10](https://img.shields.io/badge/%DB%8C%D8%A7%D9%81%D8%AA%D9%87%D9%94%20%D9%85%D9%85%DB%8C%D8%B2%DB%8C-10-bc4c00?style=for-the-badge)

🌐 [برنامهٔ وب](https://spherex-planet-x-tau.vercel.app/) · 📦 [دانلودها](https://vladimiracunadev-create.github.io/spherex-releases/) · 🏷️ [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) · 👥 [مخزن تیم](https://github.com/mauriciovalenzuela742/SPHEREX)

</div>

> سهم من در NASA Space Apps Challenge 2026: چالش، محصول، شیوهٔ کار آن، آنچه من انجام دادم، گاه‌شمار آخر هفته، تصمیم‌های فنی، آموخته‌ها و محدودیت‌ها.

## 🎯 چالش

Planet X and SPHEREx: ساخت ابزاری وب و همگانی که تصویرهای تلسکوپ SPHEREx از تکه‌ای از آسمان را در گذر زمان نشان دهد تا دیده شود چه چیزی تغییر می‌کند.

| جنبه | جزئیات |
|---|---|
| **رویداد** | NASA Space Apps Challenge 2026، محل سانتیاگو |
| **چالش** | Planet X and SPHEREx، سطح پیشرفته |
| **تاریخ** | شنبه ۱۴ و یکشنبه ۱۵ نوامبر ۲۰۲۶ |
| **ارائه** | ۲ دقیقه ارائه و ۲ پرسش |
| **استفاده از هوش مصنوعی** | مجاز، با اعلام اجباری هنگام تحویل |
| **معیار داوری** | اثرگذاری، خلاقیت، درستی، ارتباط و ارائه |

## 🔭 چه هست و چه نیست

- یک نمایشگر است: این انسان است که تغییرها را می‌یابد.
- آشکارساز خودکار یا مدل ویدئویی نیست.
- برای همه طراحی شده، نه فقط اخترشناسان.
- در مقایسه با WiseView، تیم محور طیفی ۱۰۲ باندی SPHEREx را به مقایسهٔ چشمک‌زن تاریخ‌ها افزود.

## 🌟 پنج جرم آزمایشی

متن چالش پنج جرم را نام می‌برد که معیار پذیرش بودند.

| جرم | نوع | آنچه باید دیده شود |
|---|---|---|
| **WISE 0855−0714** | کوتولهٔ قهوه‌ای سرد | حرکت؛ در یک نوردهی کم‌نور |
| **Barnard's Star** | کوتولهٔ سرخ متغیر | حرکت؛ تصویر را اشباع می‌کند |
| **Epsilon Indi B** | جفت کوتولهٔ قهوه‌ای | آشکارترین حرکت در میان پنج جرم |
| **RW Aurigae** | ستارهٔ متغیر T Tauri | تغییر درخشندگی؛ تصویر را اشباع می‌کند |
| **R Draconis** | متغیر میرا با دورهٔ بلند | منحنی نوری |

## 🏗️ معماری: دو مسیر

```mermaid
flowchart LR
  U["RA · Dec"] --> V["React + Aladin Lite"]
  V -->|A| H["IRSA HiPS"]
  V -->|B| B["FastAPI"]
  B --> C[("cache")]
  B --> S["IRSA SIA2"]
  B -->|PNG| V
```

- **A** — بدون سرور: Aladin Lite مکعب HiPS منتشرشدهٔ SPHEREx در IRSA را با لغزندهٔ طول موج و فهرست‌ها بارگذاری می‌کند.
- **B** — با سرور: FastAPI بر پایهٔ موقعیت از SIA2 پرس‌وجو می‌کند، تصویرها را می‌گیرد، باندبندی و نور منطقه‌البروجی را کم و تراز می‌کند و به ترتیب زمان برمی‌گرداند.

| تصمیم | دلیل |
|---|---|
| **داده از سرور می‌گذرد** | IRSA با CORS پاسخ نمی‌دهد: مرورگر نمی‌تواند داده را مستقیم بخواهد. |
| **خواندن بازه‌ای HTTP** | هر تصویر کامل حدود ۴ مگابایت است؛ با بازه فقط پیکسل‌های لازم خواسته می‌شود. |
| **پاسخ بخشی** | دنبالهٔ کامل زنده بسیار طول می‌کشد: آنچه آماده است تحویل و باقی درخواست می‌شود. |
| **حافظهٔ نهان و پنج میدان آماده** | نمایش به IRSA یا شبکهٔ سالن وابسته نیست. |

## 👥 تیم

شش نفر با نقش‌های جدا از ساعت نخست، پیرامون یک قرارداد API.

| نقش | مسئولیت |
|:-:|---|
| **D1** ★ | دسترسی به داده (نقش من) |
| D2 | فریم‌ها و طیف |
| V1 | رابط نمایشگر |
| V2 | آسمان و کشف |
| C | هماهنگی و استقرار |
| N | متن و محتوا |

<a id="mine"></a>

## 🙋 سهم من با جزئیات

| مسئولیت | شامل چه چیزی است | ارجاع |
|---|---|---|
| **دسترسی به داده (نقش D1)** | پرس‌وجوی IRSA با حافظهٔ نهان، نقطهٔ /api/epochs، تلاش دوباره در خطای 502 و پیش‌محاسبهٔ ۵ میدان نمایشی. | `/api/epochs` |
| **اپ‌های نصب‌شدنی** | رابط موبایل و PWA؛ نصب‌کننده‌های رومیزی با Tauri و فایل APK اندروید با Capacitor. | [#43](https://github.com/mauriciovalenzuela742/SPHEREX/pull/43) · [#44](https://github.com/mauriciovalenzuela742/SPHEREX/pull/44) |
| **صفحهٔ دانلودها** | دکمه برای هر سکو، تشخیص دستگاه و راهنمای نصب در وب. | [#84](https://github.com/mauriciovalenzuela742/SPHEREX/pull/84) |
| **نسخهٔ یکتا** | شمارهٔ نسخهٔ نصب‌کننده‌ها و APK از برچسب انتشار می‌آید؛ v0.4.2 نخستین نسخهٔ سازگار است. | [#86](https://github.com/mauriciovalenzuela742/SPHEREX/pull/86) |
| **ممیزی هم‌خوانی** | مستندات در برابر کد: ۱۰ یافته به صورت issue ثبت و ۴۶ آزمون سرور اجرا شد. | [#71](https://github.com/mauriciovalenzuela742/SPHEREX/pull/71) · [#72–#81](https://github.com/mauriciovalenzuela742/SPHEREX/issues) |
| **تحویل قابل راستی‌آزمایی** | مخزن عمومی با رونوشت ۷ انتشار، جمع‌های SHA-256 و صفحهٔ دانلود. | [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) |

## 🕰️ گاه‌شمار نسخه‌ها

هفت انتشار هنگام هکاتون در مخزن تیم منتشر شد؛ پیوندها به رونوشت عمومی می‌روند.

| نسخه | وقت سانتیاگو | شامل چه چیزی است |
|---|---|---|
| 🟢 | شنبه ۱۴ · 10:00 | آغاز · شنبه ۱۴، 10:00 |
| [**v0.1.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.1.0) | شنبه ۱۴ · 21:48 | فقط PWA؛ نمایشگر پیش‌تر در وب منتشر شده بود. |
| [**v0.2.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.2.0) | شنبه ۱۴ · 22:13 | نخستین باینری‌های بومی: Windows، macOS، Linux و Android. |
| [**v0.3.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.0) | شنبه ۱۴ · 23:47 | وضعیت فهرست‌ها با تلاش دوباره، نامزدهای متحرک، میدان‌های آماده و تفاضل تاریخ‌ها. |
| [**v0.3.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.1) | یکشنبه ۱۵ · 00:24 | طیف SPHEREx و نوع محتمل در حالت کشف. |
| [**v0.4.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.0) | یکشنبه ۱۵ · 06:58 | نمای ساده و حالت علمی، آموزش دوزبانه و نظر مخاطبان. |
| [**v0.4.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.1) | یکشنبه ۱۵ · 09:51 | تحلیل دوپلر و حرکت خاص؛ پشتیبان هنگام پاسخ‌ندادن IRSA. |
| [**v0.4.2**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.2) | یکشنبه ۱۵ · 10:44 | نام AstroTrack، صفحهٔ دانلودها، صفحهٔ آغازین تازه و نسخهٔ یکتا. |
| 🔴 | یکشنبه ۱۵ · 11:00 | مهلت تحویل · یکشنبه ۱۵، 11:00 |

## 🧰 فناوری‌ها بر پایهٔ لایه

| لایه | |
|---|---|
| **داده و سرور** | Python 3.11 · FastAPI · pyvo (SIA2) · astropy (FITS, WCS) · numpy · scipy · pytest · ruff |
| **نمایشگر** | React 18 · TypeScript · Vite · Aladin Lite 3.8.2 |
| **اپ‌های نصب‌شدنی** | PWA · Tauri 2 (Windows, macOS, Linux) · Capacitor 6 (Android) |
| **استقرار و تحویل** | Vercel · GitHub Actions · GitHub Releases · GitHub Pages · SHA-256 |
| **منابع داده** | [NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/) (`spherex_dr1`, `spherex_qr3`) · [SIMBAD](https://simbad.cds.unistra.fr/) · Gaia · [SPHEREx](https://spherex.caltech.edu/) |

## 🎤 تحویل و ارائه

- متن دو دقیقه‌ای با نمایشی که خودکار اجرا و با زیرنویس روایت می‌شود.
- تحویل نام و چکیده، پیوند نمایش، منابع داده و اعلام استفاده از هوش مصنوعی می‌خواست.
- انتساب عینی مأموریت SPHEREx در ابزار و README.

## 🔁 چه تکرار و چه بهتر شود

آموخته‌های ثبت‌شده در مستندات پروژه.

**✅ تکرار**

- تثبیت قرارداد API در ساعت نخست برای کار موازی.
- سنجش پیش از تصمیم: بررسی داده معماری را تغییر داد.
- داشتن طرح جایگزین آشکار: میدان‌های آماده و ویدئو.

**🔧 بهبود**

- هم‌خوان نگه‌داشتن قرارداد با کد: ممیزی ده تفاوت یافت.
- بررسی کامل استقرار پیش از مهلت: سرور روی نسخهٔ 0.0.1 ماند.
- آزمودن با افراد بیرون از موضوع و روی دستگاه واقعی.
- پیوند نسخهٔ نصب‌کننده‌ها به برچسب از آغاز.

## 🤖 استفاده از هوش مصنوعی

از Claude Code به عنوان دستیار برنامه‌نویسی برای نوشتن و بازبینی کد بخش‌های تحویلی، اجرای آزمون‌ها، تدوین تحلیل هم‌خوانی و انتشار نسخه‌ها استفاده کردم؛ آن کار را خودم بازبینی و منتشر کردم.

## 🚧 محدودیت‌های اعلام‌شده

- نمایشگر، طراحی و باقی سرور کار اعضای دیگر تیم است.
- نصب‌کننده‌ها امضا نشده‌اند و روی دستگاه واقعی آزموده نشده‌اند.
- طیف‌های ابزار نشان‌دهنده‌اند و کیفیت علمی ندارند.
- این شرح سهم من است، نه نتیجهٔ هکاتون.

## 📚 مستندات ژرف

بررسی کامل پروژه در مخزن دانلودها است، به اسپانیایی.

- [پروژه](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/01_PROYECTO.md)
- [معماری](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/02_ARQUITECTURA.md)
- [API](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/03_API.md)
- [داده‌های SPHEREx](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/04_DATOS_SPHEREX.md)
- [سرور](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/05_BACKEND.md)
- [اپ‌ها و انتشارها](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/07_APPS_NATIVAS_Y_RELEASES.md)
- [خطرها و ممیزی](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/09_RIESGOS_Y_AUDITORIA.md)
- [ارائه و تحویل](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/19_PITCH_Y_ENTREGA.md)
