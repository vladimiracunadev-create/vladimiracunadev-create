<div align="center">

# 🛰️ Hackathon NASA Space Apps 2026

[← Kembali ke profil](../README.id.md)

**🌐** [Español](HACKATHON.md) · [English](HACKATHON.en.md) · [Português](HACKATHON.pt.md) · [Italiano](HACKATHON.it.md) · [Français](HACKATHON.fr.md) · [简体中文](HACKATHON.zh.md) · [繁體中文](HACKATHON.zh-TW.md) · [日本語](HACKATHON.ja.md) · [한국어](HACKATHON.ko.md) · [Türkçe](HACKATHON.tr.md) · [Русский](HACKATHON.ru.md) · [Tiếng Việt](HACKATHON.vi.md) · [ไทย](HACKATHON.th.md) · [Deutsch](HACKATHON.de.md) · [Українська](HACKATHON.uk.md) · [Polski](HACKATHON.pl.md) · [العربية](HACKATHON.ar.md) · [فارسی](HACKATHON.fa.md) · **Bahasa Indonesia** · [Nederlands](HACKATHON.nl.md) · [हिन्दी](HACKATHON.hi.md) · [Ελληνικά](HACKATHON.el.md)

![orang dalam tim 6](https://img.shields.io/badge/orang%20dalam%20tim-6-0969da?style=for-the-badge) ![jam hackathon 25 h](https://img.shields.io/badge/jam%20hackathon-25%20h-8250df?style=for-the-badge) ![rilis diterbitkan 7](https://img.shields.io/badge/rilis%20diterbitkan-7-1a7f37?style=for-the-badge) ![temuan audit 10](https://img.shields.io/badge/temuan%20audit-10-bc4c00?style=for-the-badge)

🌐 [Aplikasi web](https://spherex-planet-x-tau.vercel.app/) · 📦 [Unduhan](https://vladimiracunadev-create.github.io/spherex-releases/) · 🏷️ [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) · 👥 [Repositori tim](https://github.com/mauriciovalenzuela742/SPHEREX)

</div>

> Kontribusi saya di NASA Space Apps Challenge 2026: tantangannya, produknya, cara kerjanya, apa yang saya kerjakan, linimasa akhir pekan, keputusan teknis, pelajaran, dan batasan.

## 🎯 Tantangan

Planet X and SPHEREx: membuat alat web publik yang menampilkan citra teleskop SPHEREx atas sepetak langit dari waktu ke waktu, untuk melihat apa yang berubah.

| Aspek | Rincian |
|---|---|
| **Acara** | NASA Space Apps Challenge 2026, lokasi Santiago |
| **Tantangan** | Planet X and SPHEREx, tingkat lanjut |
| **Tanggal** | Sabtu 14 dan Minggu 15 November 2026 |
| **Presentasi** | pitch 2 menit dan 2 pertanyaan |
| **Penggunaan AI** | diizinkan, dengan pernyataan wajib saat pengumpulan |
| **Kriteria juri** | dampak, kreativitas, validitas, relevansi, dan presentasi |

## 🔭 Apa ini dan apa bukan

- Ini penampil: manusialah yang mendeteksi perubahan.
- Bukan pendeteksi otomatis atau model video.
- Dirancang untuk siapa saja, bukan hanya astronom.
- Dibanding WiseView, tim menambahkan sumbu spektral SPHEREx, dengan 102 pita, pada kedipan antartanggal.

## 🌟 Lima objek uji

Pernyataan tantangan menyebut lima objek yang dipakai sebagai kriteria penerimaan.

| Objek | Jenis | Yang diharapkan terlihat |
|---|---|---|
| **WISE 0855−0714** | katai cokelat dingin | gerak; redup dalam satu eksposur |
| **Barnard's Star** | katai merah variabel | gerak; menjenuhkan citra |
| **Epsilon Indi B** | pasangan katai cokelat | gerak paling jelas di antara kelimanya |
| **RW Aurigae** | bintang variabel T Tauri | perubahan kecerahan; menjenuhkan citra |
| **R Draconis** | variabel Mira berperiode panjang | kurva cahaya |

## 🏗️ Arsitektur: dua jalur

```mermaid
flowchart LR
  U["RA · Dec"] --> V["React + Aladin Lite"]
  V -->|A| H["IRSA HiPS"]
  V -->|B| B["FastAPI"]
  B --> C[("cache")]
  B --> S["IRSA SIA2"]
  B -->|PNG| V
```

- **A** — tanpa backend: Aladin Lite memuat kubus HiPS SPHEREx terbitan IRSA, dengan penggeser panjang gelombang dan katalog.
- **B** — dengan backend: FastAPI menanyai SIA2 berdasarkan posisi, mengambil citra, mengelompokkannya per pita, mengurangi cahaya zodiak, menyejajarkannya, dan mengembalikan citra berurut waktu.

| Keputusan | Alasan |
|---|---|
| **Data melewati backend** | IRSA tidak menjawab dengan CORS: peramban tidak bisa meminta data itu langsung. |
| **Pembacaan rentang HTTP** | Tiap citra penuh sekitar 4 MB; dengan rentang hanya piksel yang perlu diminta. |
| **Respons sebagian** | Urutan langsung yang lengkap terlalu lama: yang siap dikirim, sisanya diminta lagi. |
| **Cache dan lima bidang prahitung** | Demo tidak bergantung pada IRSA atau jaringan ruangan. |

## 👥 Tim

Enam orang dengan peran terpisah sejak jam pertama, berpusat pada kontrak API.

| Peran | Tanggung jawab |
|:-:|---|
| **D1** ★ | Akses data (peran saya) |
| D2 | Bingkai dan spektrum |
| V1 | Antarmuka penampil |
| V2 | Langit dan penemuan |
| C | Koordinasi dan penerapan |
| N | Teks dan konten |

<a id="mine"></a>

## 🙋 Bagian saya secara rinci

| Tanggung jawab | Cakupannya | Rujukan |
|---|---|---|
| **Akses data (peran D1)** | Kueri ke IRSA dengan cache disk, endpoint /api/epochs, percobaan ulang pada galat 502, dan prahitung 5 bidang demo. | `/api/epochs` |
| **Aplikasi yang bisa dipasang** | Antarmuka seluler dan PWA; penginstal desktop dengan Tauri dan APK Android dengan Capacitor. | [#43](https://github.com/mauriciovalenzuela742/SPHEREX/pull/43) · [#44](https://github.com/mauriciovalenzuela742/SPHEREX/pull/44) |
| **Tampilan Unduhan** | Tombol per platform, deteksi perangkat, dan petunjuk pemasangan di web. | [#84](https://github.com/mauriciovalenzuela742/SPHEREX/pull/84) |
| **Satu versi** | Versi penginstal dan APK diambil dari tag rilis; v0.4.2 adalah yang pertama konsisten. | [#86](https://github.com/mauriciovalenzuela742/SPHEREX/pull/86) |
| **Audit koherensi** | Dokumentasi terhadap kode: 10 temuan dicatat sebagai issue dan 46 tes backend dijalankan. | [#71](https://github.com/mauriciovalenzuela742/SPHEREX/pull/71) · [#72–#81](https://github.com/mauriciovalenzuela742/SPHEREX/issues) |
| **Serahan terverifikasi** | Repositori publik berisi salinan 7 rilis, checksum SHA-256, dan halaman unduhan. | [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) |

## 🕰️ Linimasa versi

Ketujuh rilis diterbitkan di repositori tim selama hackathon; tautan menuju salinan publik.

| Versi | Waktu Santiago | Cakupannya |
|---|---|---|
| 🟢 | Sab 14 · 10:00 | mulai · Sabtu 14, 10:00 |
| [**v0.1.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.1.0) | Sab 14 · 21:48 | Hanya PWA; penampil sudah terbit di web. |
| [**v0.2.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.2.0) | Sab 14 · 22:13 | Biner native pertama: Windows, macOS, Linux, dan Android. |
| [**v0.3.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.0) | Sab 14 · 23:47 | Status katalog dengan coba lagi, kandidat bergerak, bidang prahitung, dan pengurangan antartanggal. |
| [**v0.3.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.1) | Min 15 · 00:24 | Spektrum SPHEREx dan jenis yang mungkin dalam mode penemuan. |
| [**v0.4.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.0) | Min 15 · 06:58 | Tampilan sederhana dan mode sains, tutorial dua bahasa, dan komentar publik. |
| [**v0.4.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.1) | Min 15 · 09:51 | Analisis Doppler dan gerak diri; cadangan bila IRSA tidak menjawab. |
| [**v0.4.2**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.2) | Min 15 · 10:44 | Nama AstroTrack, tampilan Unduhan, halaman depan baru, dan satu versi. |
| 🔴 | Min 15 · 11:00 | tenggat pengumpulan · Minggu 15, 11:00 |

## 🧰 Teknologi per lapisan

| Lapisan | |
|---|---|
| **Data dan backend** | Python 3.11 · FastAPI · pyvo (SIA2) · astropy (FITS, WCS) · numpy · scipy · pytest · ruff |
| **Penampil** | React 18 · TypeScript · Vite · Aladin Lite 3.8.2 |
| **Aplikasi yang bisa dipasang** | PWA · Tauri 2 (Windows, macOS, Linux) · Capacitor 6 (Android) |
| **Penerapan dan serahan** | Vercel · GitHub Actions · GitHub Releases · GitHub Pages · SHA-256 |
| **Sumber data** | [NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/) (`spherex_dr1`, `spherex_qr3`) · [SIMBAD](https://simbad.cds.unistra.fr/) · Gaia · [SPHEREx](https://spherex.caltech.edu/) |

## 🎤 Pengumpulan dan presentasi

- Naskah dua menit dengan demo yang berjalan sendiri dan dinarasikan lewat teks.
- Pengumpulan meminta nama dan ringkasan, tautan demo, sumber data, dan pernyataan penggunaan AI.
- Atribusi harfiah misi SPHEREx di alat dan di README.

## 🔁 Yang diulang dan yang diperbaiki

Pelajaran yang dicatat dalam dokumentasi proyek.

**✅ Ulangi**

- Tetapkan kontrak API pada jam pertama agar bisa bekerja paralel.
- Ukur sebelum memutuskan: studi data mengubah arsitektur.
- Miliki rencana B yang terlihat: bidang prahitung dan video.

**🔧 Perbaiki**

- Jaga kontrak selaras dengan kode: audit menemukan sepuluh perbedaan.
- Periksa seluruh penerapan sebelum tenggat: backend tertinggal di versi 0.0.1.
- Uji dengan orang di luar topik dan pada perangkat nyata.
- Ikat versi penginstal ke tag sejak awal.

## 🤖 Penggunaan AI

Saya memakai Claude Code sebagai asisten pemrograman untuk menulis dan meninjau kode bagian serahan, menjalankan tes, menyusun analisis koherensi, dan menerbitkan rilis; pekerjaan itu saya tinjau dan terbitkan.

## 🚧 Batasan yang dinyatakan

- Penampil, desain, dan sisa backend adalah karya anggota tim lain.
- Penginstal tidak ditandatangani dan tidak diuji pada perangkat nyata.
- Spektrum yang ditampilkan alat bersifat indikatif, bukan mutu ilmiah.
- Ini menjelaskan kontribusi saya, bukan hasil hackathon.

## 📚 Dokumentasi mendalam

Studi lengkap proyek ada di repositori unduhan, dalam bahasa Spanyol.

- [Proyek](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/01_PROYECTO.md)
- [Arsitektur](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/02_ARQUITECTURA.md)
- [API](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/03_API.md)
- [Data SPHEREx](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/04_DATOS_SPHEREX.md)
- [Backend](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/05_BACKEND.md)
- [Aplikasi dan rilis](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/07_APPS_NATIVAS_Y_RELEASES.md)
- [Risiko dan audit](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/09_RIESGOS_Y_AUDITORIA.md)
- [Pitch dan pengumpulan](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/19_PITCH_Y_ENTREGA.md)
