<div align="center">

# 🛰️ هاكاثون NASA Space Apps 2026

[← العودة إلى الملف الشخصي](../README.ar.md)

**🌐** [Español](HACKATHON.md) · [English](HACKATHON.en.md) · [Português](HACKATHON.pt.md) · [Italiano](HACKATHON.it.md) · [Français](HACKATHON.fr.md) · [简体中文](HACKATHON.zh.md) · [繁體中文](HACKATHON.zh-TW.md) · [日本語](HACKATHON.ja.md) · [한국어](HACKATHON.ko.md) · [Türkçe](HACKATHON.tr.md) · [Русский](HACKATHON.ru.md) · [Tiếng Việt](HACKATHON.vi.md) · [ไทย](HACKATHON.th.md) · [Deutsch](HACKATHON.de.md) · [Українська](HACKATHON.uk.md) · [Polski](HACKATHON.pl.md) · **العربية** · [فارسی](HACKATHON.fa.md) · [Bahasa Indonesia](HACKATHON.id.md) · [Nederlands](HACKATHON.nl.md) · [हिन्दी](HACKATHON.hi.md) · [Ελληνικά](HACKATHON.el.md)

![أشخاص في الفريق 6](https://img.shields.io/badge/%D8%A3%D8%B4%D8%AE%D8%A7%D8%B5%20%D9%81%D9%8A%20%D8%A7%D9%84%D9%81%D8%B1%D9%8A%D9%82-6-0969da?style=for-the-badge) ![ساعة هاكاثون 25 h](https://img.shields.io/badge/%D8%B3%D8%A7%D8%B9%D8%A9%20%D9%87%D8%A7%D9%83%D8%A7%D8%AB%D9%88%D9%86-25%20h-8250df?style=for-the-badge) ![إصدارات منشورة 7](https://img.shields.io/badge/%D8%A5%D8%B5%D8%AF%D8%A7%D8%B1%D8%A7%D8%AA%20%D9%85%D9%86%D8%B4%D9%88%D8%B1%D8%A9-7-1a7f37?style=for-the-badge) ![ملاحظات تدقيق 10](https://img.shields.io/badge/%D9%85%D9%84%D8%A7%D8%AD%D8%B8%D8%A7%D8%AA%20%D8%AA%D8%AF%D9%82%D9%8A%D9%82-10-bc4c00?style=for-the-badge)

🌐 [تطبيق الويب](https://spherex-planet-x-tau.vercel.app/) · 📦 [التنزيلات](https://vladimiracunadev-create.github.io/spherex-releases/) · 🏷️ [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) · 👥 [مستودع الفريق](https://github.com/mauriciovalenzuela742/SPHEREX)

</div>

> مساهمتي في NASA Space Apps Challenge 2026: التحدي والمنتج وطريقة عمله وما أنجزته وتسلسل عطلة نهاية الأسبوع والقرارات التقنية والدروس والحدود.

## 🎯 التحدي

Planet X and SPHEREx: بناء أداة ويب عامة تعرض صور تلسكوب SPHEREx لرقعة من السماء عبر الزمن لرؤية ما يتغير.

| الجانب | التفاصيل |
|---|---|
| **الحدث** | NASA Space Apps Challenge 2026، موقع سانتياغو |
| **التحدي** | Planet X and SPHEREx، مستوى متقدم |
| **التاريخ** | السبت 14 والأحد 15 نوفمبر 2026 |
| **العرض** | دقيقتان للعرض وسؤالان |
| **استخدام الذكاء الاصطناعي** | مسموح مع إعلان إلزامي عند التسليم |
| **معايير التحكيم** | الأثر والإبداع والصحة والصلة وجودة العرض |

## 🔭 ما هو وما ليس هو

- إنه عارض: الإنسان هو من يكتشف التغيّرات.
- ليس كاشفاً آلياً ولا نموذج فيديو.
- صُمم لأي شخص وليس للفلكيين وحدهم.
- مقارنة بـ WiseView أضاف الفريق إلى التبديل بين التواريخ المحور الطيفي لـ SPHEREx بـ102 نطاقاً.

## 🌟 أجرام الاختبار الخمسة

يسمّي نص التحدي خمسة أجرام استُخدمت معياراً للقبول.

| الجرم | النوع | المتوقع رؤيته |
|---|---|---|
| **WISE 0855−0714** | قزم بني بارد | حركة؛ خافت في تعريض واحد |
| **Barnard's Star** | قزم أحمر متغير | حركة؛ يشبع الصورة |
| **Epsilon Indi B** | زوج من الأقزام البنية | أوضح حركة بين الخمسة |
| **RW Aurigae** | نجم متغير من نوع T Tauri | تغيّر في السطوع؛ يشبع الصورة |
| **R Draconis** | متغير ميرا طويل الدورة | منحنى ضوئي |

## 🏗️ البنية: مساران

```mermaid
flowchart LR
  U["RA · Dec"] --> V["React + Aladin Lite"]
  V -->|A| H["IRSA HiPS"]
  V -->|B| B["FastAPI"]
  B --> C[("cache")]
  B --> S["IRSA SIA2"]
  B -->|PNG| V
```

- **A** — دون خادم: يحمّل Aladin Lite مكعب HiPS الخاص بـ SPHEREx الذي تنشره IRSA مع شريط لطول الموجة وفهارس.
- **B** — مع خادم: يستعلم FastAPI عن SIA2 حسب الموضع ويجلب الصور ويجمعها حسب النطاق ويطرح الضوء البروجي ويحاذيها ويعيدها مرتبة زمنياً.

| القرار | السبب |
|---|---|
| **البيانات تمر عبر خادم** | لا تستجيب IRSA بترويسات CORS: لا يستطيع المتصفح طلب البيانات مباشرة. |
| **قراءة بنطاقات HTTP** | تزن الصورة الكاملة نحو 4 ميغابايت؛ وبالنطاقات تُطلب البكسلات اللازمة فقط. |
| **استجابة جزئية** | التسلسل الكامل مباشرةً يستغرق طويلاً: يُسلَّم الجاهز ويُطلب الباقي. |
| **تخزين مؤقت وخمسة حقول محسوبة مسبقاً** | لا يعتمد العرض على IRSA ولا على شبكة القاعة. |

## 👥 الفريق

ستة أشخاص بأدوار منفصلة منذ الساعة الأولى حول عقد للواجهة البرمجية.

| الدور | المسؤولية |
|:-:|---|
| **D1** ★ | الوصول إلى البيانات (دوري) |
| D2 | الإطارات والطيف |
| V1 | واجهة العارض |
| V2 | السماء والاكتشاف |
| C | التنسيق والنشر |
| N | النصوص والمحتوى |

<a id="mine"></a>

## 🙋 الجزء الذي أنجزته بالتفصيل

| المسؤولية | ما يتضمنه | المرجع |
|---|---|---|
| **الوصول إلى البيانات (الدور D1)** | استعلامات IRSA بتخزين مؤقت، ونقطة /api/epochs، وإعادة المحاولة عند أخطاء 502، وحساب مسبق لخمسة حقول للعرض. | `/api/epochs` |
| **تطبيقات قابلة للتثبيت** | واجهة للهاتف وPWA؛ ومثبّتات سطح المكتب عبر Tauri وملف APK عبر Capacitor. | [#43](https://github.com/mauriciovalenzuela742/SPHEREX/pull/43) · [#44](https://github.com/mauriciovalenzuela742/SPHEREX/pull/44) |
| **صفحة التنزيلات** | أزرار لكل منصة واكتشاف الجهاز وتعليمات التثبيت على الويب. | [#84](https://github.com/mauriciovalenzuela742/SPHEREX/pull/84) |
| **إصدار موحّد** | رقم إصدار المثبّتات وAPK يأتي من وسم الإصدار؛ وv0.4.2 أول إصدار متسق. | [#86](https://github.com/mauriciovalenzuela742/SPHEREX/pull/86) |
| **تدقيق الاتساق** | مقارنة التوثيق بالشيفرة: 10 ملاحظات مسجلة كقضايا وتشغيل 46 اختباراً للخادم. | [#71](https://github.com/mauriciovalenzuela742/SPHEREX/pull/71) · [#72–#81](https://github.com/mauriciovalenzuela742/SPHEREX/issues) |
| **تسليم قابل للتحقق** | مستودع عام بنسخة من الإصدارات السبعة ومجاميع SHA-256 وصفحة تنزيل. | [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) |

## 🕰️ تسلسل الإصدارات

نُشرت الإصدارات السبعة في مستودع الفريق أثناء الهاكاثون؛ والروابط تشير إلى النسخة العامة.

| الإصدار | توقيت سانتياغو | ما يتضمنه |
|---|---|---|
| 🟢 | السبت 14 · 10:00 | البداية · السبت 14، 10:00 |
| [**v0.1.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.1.0) | السبت 14 · 21:48 | PWA فقط؛ وكان العارض منشوراً على الويب. |
| [**v0.2.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.2.0) | السبت 14 · 22:13 | أول ملفات تنفيذية أصلية: Windows وmacOS وLinux وAndroid. |
| [**v0.3.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.0) | السبت 14 · 23:47 | حالة الفهارس مع إعادة المحاولة، ومرشحون متحركون، وحقول محسوبة مسبقاً، والطرح بين التواريخ. |
| [**v0.3.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.1) | الأحد 15 · 00:24 | طيف SPHEREx والنوع المرجح في وضع الاكتشاف. |
| [**v0.4.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.0) | الأحد 15 · 06:58 | عرض مبسّط ووضع علمي، ودليل بلغتين، وتعليقات الجمهور. |
| [**v0.4.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.1) | الأحد 15 · 09:51 | تحليل دوبلر والحركة الذاتية؛ وبديل عند عدم استجابة IRSA. |
| [**v0.4.2**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.2) | الأحد 15 · 10:44 | اسم AstroTrack وصفحة التنزيلات وواجهة جديدة وإصدار موحّد. |
| 🔴 | الأحد 15 · 11:00 | إغلاق التسليم · الأحد 15، 11:00 |

## 🧰 التقنيات حسب الطبقة

| الطبقة | |
|---|---|
| **البيانات والخادم** | Python 3.11 · FastAPI · pyvo (SIA2) · astropy (FITS, WCS) · numpy · scipy · pytest · ruff |
| **العارض** | React 18 · TypeScript · Vite · Aladin Lite 3.8.2 |
| **تطبيقات قابلة للتثبيت** | PWA · Tauri 2 (Windows, macOS, Linux) · Capacitor 6 (Android) |
| **النشر والتسليم** | Vercel · GitHub Actions · GitHub Releases · GitHub Pages · SHA-256 |
| **مصادر البيانات** | [NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/) (`spherex_dr1`, `spherex_qr3`) · [SIMBAD](https://simbad.cds.unistra.fr/) · Gaia · [SPHEREx](https://spherex.caltech.edu/) |

## 🎤 التسليم والعرض

- نص مدته دقيقتان مع عرض يعمل تلقائياً ويُروى بترجمة مكتوبة.
- تطلّب التسليم الاسم والملخص ورابط العرض ومصادر البيانات وإعلان استخدام الذكاء الاصطناعي.
- نسبة حرفية لمهمة SPHEREx في الأداة وفي ملف README.

## 🔁 ما يُكرَّر وما يُحسَّن

دروس مسجلة في توثيق المشروع.

**✅ يُكرَّر**

- تثبيت عقد الواجهة البرمجية في الساعة الأولى للعمل بالتوازي.
- القياس قبل القرار: غيّرت دراسة البيانات البنية.
- امتلاك خطة بديلة ظاهرة: حقول محسوبة مسبقاً وفيديو.

**🔧 يُحسَّن**

- إبقاء العقد مطابقاً للشيفرة: وجد التدقيق عشرة فروق.
- التحقق من النشر كاملاً قبل الإغلاق: بقي الخادم على الإصدار 0.0.1.
- الاختبار مع أشخاص من خارج المجال وعلى أجهزة حقيقية.
- ربط إصدار المثبّتات بالوسم منذ البداية.

## 🤖 استخدام الذكاء الاصطناعي

استخدمت Claude Code مساعداً برمجياً لكتابة شيفرة أجزاء التسليم ومراجعتها وتشغيل الاختبارات وصياغة تحليل الاتساق ونشر الإصدارات؛ وقد راجعت ذلك العمل ونشرته بنفسي.

## 🚧 الحدود المعلنة

- العارض والتصميم وبقية الخادم من عمل أعضاء آخرين في الفريق.
- المثبّتات غير موقّعة ولم تُختبر على أجهزة حقيقية.
- الأطياف التي تعرضها الأداة استرشادية وليست بجودة علمية.
- هذا وصف لمساهمتي وليس نتيجة للهاكاثون.

## 📚 توثيق معمّق

الدراسة الكاملة للمشروع في مستودع التنزيلات، بالإسبانية.

- [المشروع](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/01_PROYECTO.md)
- [البنية](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/02_ARQUITECTURA.md)
- [الواجهة البرمجية](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/03_API.md)
- [بيانات SPHEREx](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/04_DATOS_SPHEREX.md)
- [الخادم](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/05_BACKEND.md)
- [التطبيقات والإصدارات](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/07_APPS_NATIVAS_Y_RELEASES.md)
- [المخاطر والتدقيق](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/09_RIESGOS_Y_AUDITORIA.md)
- [العرض والتسليم](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/19_PITCH_Y_ENTREGA.md)
