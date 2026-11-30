<div align="center">

# 🛰️ NASA Space Apps Hackathon 2026

[← Profile dön](../README.tr.md)

**🌐** [Español](HACKATHON.md) · [English](HACKATHON.en.md) · [Português](HACKATHON.pt.md) · [Italiano](HACKATHON.it.md) · [Français](HACKATHON.fr.md) · [简体中文](HACKATHON.zh.md) · [繁體中文](HACKATHON.zh-TW.md) · [日本語](HACKATHON.ja.md) · [한국어](HACKATHON.ko.md) · **Türkçe** · [Русский](HACKATHON.ru.md) · [Tiếng Việt](HACKATHON.vi.md) · [ไทย](HACKATHON.th.md) · [Deutsch](HACKATHON.de.md) · [Українська](HACKATHON.uk.md) · [Polski](HACKATHON.pl.md) · [العربية](HACKATHON.ar.md) · [فارسی](HACKATHON.fa.md) · [Bahasa Indonesia](HACKATHON.id.md) · [Nederlands](HACKATHON.nl.md) · [हिन्दी](HACKATHON.hi.md) · [Ελληνικά](HACKATHON.el.md)

![ekipteki kişi 6](https://img.shields.io/badge/ekipteki%20ki%C5%9Fi-6-0969da?style=for-the-badge) ![hackathon saati 25 h](https://img.shields.io/badge/hackathon%20saati-25%20h-8250df?style=for-the-badge) ![yayımlanan sürüm 7](https://img.shields.io/badge/yay%C4%B1mlanan%20s%C3%BCr%C3%BCm-7-1a7f37?style=for-the-badge) ![denetim bulgusu 10](https://img.shields.io/badge/denetim%20bulgusu-10-bc4c00?style=for-the-badge)

🌐 [Web uygulaması](https://spherex-planet-x-tau.vercel.app/) · 📦 [İndirmeler](https://vladimiracunadev-create.github.io/spherex-releases/) · 🏷️ [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) · 👥 [Ekip deposu](https://github.com/mauriciovalenzuela742/SPHEREX)

</div>

> NASA Space Apps Challenge 2026'daki katkım: görev, ürün, nasıl çalıştığı, ne yaptığım, hafta sonunun zaman çizelgesi, teknik kararlar, dersler ve sınırlar.

## 🎯 Görev

Planet X and SPHEREx: SPHEREx teleskobunun bir gökyüzü parçasına ait görüntülerini zaman içinde gösteren, neyin değiştiğini görmeye yarayan herkese açık bir web aracı yapmak.

| Konu | Ayrıntı |
|---|---|
| **Etkinlik** | NASA Space Apps Challenge 2026, Santiago |
| **Görev** | Planet X and SPHEREx, ileri düzey |
| **Tarihler** | 14 Cumartesi ve 15 Pazar, Kasım 2026 |
| **Sunum** | 2 dakikalık sunum ve 2 soru |
| **YZ kullanımı** | izinli; teslimde beyan zorunlu |
| **Jüri ölçütleri** | etki, yaratıcılık, geçerlilik, ilgililik ve sunum |

## 🔭 Nedir, ne değildir

- Bir görüntüleyicidir: değişimi fark eden insandır.
- Otomatik bir algılayıcı veya video modeli değildir.
- Yalnız gökbilimciler için değil, herkes için tasarlandı.
- WiseView'e göre ekip, tarihler arası yanıp sönmeye SPHEREx'in 102 bantlı tayf eksenini ekledi.

## 🌟 Beş sınama nesnesi

Görev metni, kabul ölçütü olarak kullanılan beş nesne sayar.

| Nesne | Tür | Görülmesi beklenen |
|---|---|---|
| **WISE 0855−0714** | soğuk kahverengi cüce | hareket; tek pozda soluk |
| **Barnard's Star** | değişen kırmızı cüce | hareket; görüntüyü doyurur |
| **Epsilon Indi B** | kahverengi cüce çifti | beşinin en belirgin hareketi |
| **RW Aurigae** | T Tauri değişen yıldızı | parlaklık değişimi; görüntüyü doyurur |
| **R Draconis** | uzun dönemli Mira değişeni | ışık eğrisi |

## 🏗️ Mimari: iki yol

```mermaid
flowchart LR
  U["RA · Dec"] --> V["React + Aladin Lite"]
  V -->|A| H["IRSA HiPS"]
  V -->|B| B["FastAPI"]
  B --> C[("cache")]
  B --> S["IRSA SIA2"]
  B -->|PNG| V
```

- **A** — arka uçsuz: Aladin Lite, IRSA'nın yayımladığı SPHEREx HiPS küpünü dalga boyu kaydırıcısı ve kataloglarla yükler.
- **B** — arka uçlu: FastAPI konuma göre SIA2'yi sorgular, görüntüleri alır, banda göre gruplar, zodyak ışığını çıkarır, hizalar ve zamana göre sıralı görüntü döndürür.

| Karar | Gerekçe |
|---|---|
| **Veri arka uçtan geçer** | IRSA CORS ile yanıt vermez: tarayıcı bu veriyi doğrudan isteyemez. |
| **HTTP aralık okuması** | Her tam görüntü yaklaşık 4 MB; aralıklarla yalnız gereken pikseller istenir. |
| **Kısmi yanıt** | Canlı tam dizi çok uzun sürer: hazır olan verilir, kalanı istenir. |
| **Önbellek ve beş hazır alan** | Demo ne IRSA'ya ne salon ağına bağlıdır. |

## 👥 Ekip

İlk saatten itibaren rolleri ayrılmış altı kişi, bir API sözleşmesi etrafında.

| Rol | Sorumluluk |
|:-:|---|
| **D1** ★ | Veri erişimi (benim rolüm) |
| D2 | Kareler ve tayf |
| V1 | Görüntüleyici arayüzü |
| V2 | Gökyüzü ve keşif |
| C | Koordinasyon ve dağıtım |
| N | Metin ve içerik |

<a id="mine"></a>

## 🙋 Payımın ayrıntısı

| Sorumluluk | Neleri kapsar | Başvuru |
|---|---|---|
| **Veri erişimi (D1 rolü)** | Disk önbellekli IRSA sorguları, /api/epochs uç noktası, 502 hatalarında yeniden deneme ve demodaki 5 alanın önceden hesaplanması. | `/api/epochs` |
| **Kurulabilir uygulamalar** | Mobil arayüz ve PWA; Tauri ile masaüstü kurulumları ve Capacitor ile Android APK. | [#43](https://github.com/mauriciovalenzuela742/SPHEREX/pull/43) · [#44](https://github.com/mauriciovalenzuela742/SPHEREX/pull/44) |
| **İndirmeler görünümü** | Platforma göre düğmeler, cihaz algılama ve web'de kurulum yönergeleri. | [#84](https://github.com/mauriciovalenzuela742/SPHEREX/pull/84) |
| **Tek sürüm** | Kurulum ve APK sürümü yayın etiketinden gelir; v0.4.2 ilk tutarlı olandır. | [#86](https://github.com/mauriciovalenzuela742/SPHEREX/pull/86) |
| **Tutarlılık denetimi** | Koda karşı belgeler: 10 bulgu issue olarak kaydedildi ve 46 arka uç testi çalıştırıldı. | [#71](https://github.com/mauriciovalenzuela742/SPHEREX/pull/71) · [#72–#81](https://github.com/mauriciovalenzuela742/SPHEREX/issues) |
| **Doğrulanabilir teslim** | 7 sürümün kopyası, SHA-256 özetleri ve indirme sayfası içeren herkese açık depo. | [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) |

## 🕰️ Sürüm çizelgesi

Yedi sürüm hackathon sırasında ekip deposunda yayımlandı; bağlantılar herkese açık kopyaya gider.

| Sürüm | Santiago saati | Neleri kapsar |
|---|---|---|
| 🟢 | Cmt 14 · 10:00 | başlangıç · 14 Cumartesi, 10:00 |
| [**v0.1.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.1.0) | Cmt 14 · 21:48 | Yalnız PWA; görüntüleyici zaten web'de yayındaydı. |
| [**v0.2.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.2.0) | Cmt 14 · 22:13 | İlk yerel ikililer: Windows, macOS, Linux ve Android. |
| [**v0.3.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.0) | Cmt 14 · 23:47 | Yeniden denemeli katalog durumu, hareketli adaylar, hazır alanlar ve tarihler arası fark. |
| [**v0.3.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.1) | Paz 15 · 00:24 | Keşif modunda SPHEREx tayfı ve olası tür. |
| [**v0.4.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.0) | Paz 15 · 06:58 | Basit görünüm ve bilim modu, iki dilde eğitim ve izleyici yorumları. |
| [**v0.4.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.1) | Paz 15 · 09:51 | Doppler ve öz hareket çözümlemesi; IRSA yanıt vermezse yedek. |
| [**v0.4.2**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.2) | Paz 15 · 10:44 | AstroTrack adı, İndirmeler görünümü, yeni açılış ekranı ve tek sürüm. |
| 🔴 | Paz 15 · 11:00 | teslim sonu · 15 Pazar, 11:00 |

## 🧰 Katmanlara göre teknolojiler

| Katman | |
|---|---|
| **Veri ve arka uç** | Python 3.11 · FastAPI · pyvo (SIA2) · astropy (FITS, WCS) · numpy · scipy · pytest · ruff |
| **Görüntüleyici** | React 18 · TypeScript · Vite · Aladin Lite 3.8.2 |
| **Kurulabilir uygulamalar** | PWA · Tauri 2 (Windows, macOS, Linux) · Capacitor 6 (Android) |
| **Dağıtım ve teslim** | Vercel · GitHub Actions · GitHub Releases · GitHub Pages · SHA-256 |
| **Veri kaynakları** | [NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/) (`spherex_dr1`, `spherex_qr3`) · [SIMBAD](https://simbad.cds.unistra.fr/) · Gaia · [SPHEREx](https://spherex.caltech.edu/) |

## 🎤 Teslim ve sunum

- Kendi kendine çalışan ve altyazıyla anlatılan demolu iki dakikalık metin.
- Teslimde ad ve özet, demo bağlantısı, veri kaynakları ve YZ kullanım beyanı istendi.
- Araçta ve README'de SPHEREx görevine birebir atıf.

## 🔁 Neyi tekrarlamalı, neyi iyileştirmeli

Proje belgelerinde kayıtlı dersler.

**✅ Tekrarla**

- Paralel çalışmak için API sözleşmesini ilk saatte sabitlemek.
- Karardan önce ölçmek: veri incelemesi mimariyi değiştirdi.
- Görünür bir B planı bulundurmak: hazır alanlar ve video.

**🔧 İyileştir**

- Sözleşmeyi kodla güncel tutmak: denetim on fark buldu.
- Teslimden önce tüm dağıtımı denetlemek: arka uç 0.0.1 sürümünde kaldı.
- Konu dışındaki kişilerle ve gerçek cihazlarda denemek.
- Kurulum sürümünü baştan etikete bağlamak.

## 🤖 YZ kullanımı

Teslim parçalarının kodunu yazıp gözden geçirmek, test çalıştırmak, tutarlılık çözümlemesini yazmak ve sürümleri yayımlamak için Claude Code'u programlama yardımcısı olarak kullandım; bu işi ben inceleyip yayımladım.

## 🚧 Beyan edilen sınırlar

- Görüntüleyici, tasarım ve arka ucun geri kalanı diğer ekip üyelerinin işidir.
- Kurulum dosyaları imzasızdır ve gerçek cihazlarda denenmemiştir.
- Aracın gösterdiği tayflar fikir vericidir, bilimsel nitelikte değildir.
- Bu, bir hackathon sonucunu değil, katkımı anlatır.

## 📚 Ayrıntılı belgeler

Projenin tam incelemesi indirme deposundadır, İspanyolca.

- [Proje](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/01_PROYECTO.md)
- [Mimari](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/02_ARQUITECTURA.md)
- [API](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/03_API.md)
- [SPHEREx verisi](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/04_DATOS_SPHEREX.md)
- [Arka uç](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/05_BACKEND.md)
- [Uygulamalar ve sürümler](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/07_APPS_NATIVAS_Y_RELEASES.md)
- [Riskler ve denetim](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/09_RIESGOS_Y_AUDITORIA.md)
- [Sunum ve teslim](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/19_PITCH_Y_ENTREGA.md)
