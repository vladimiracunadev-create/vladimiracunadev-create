<div align="center">

# 🛰️ Hackathon NASA Space Apps 2026

[← Quay lại hồ sơ](../README.vi.md)

**🌐** [Español](HACKATHON.md) · [English](HACKATHON.en.md) · [Português](HACKATHON.pt.md) · [Italiano](HACKATHON.it.md) · [Français](HACKATHON.fr.md) · [简体中文](HACKATHON.zh.md) · [繁體中文](HACKATHON.zh-TW.md) · [日本語](HACKATHON.ja.md) · [한국어](HACKATHON.ko.md) · [Türkçe](HACKATHON.tr.md) · [Русский](HACKATHON.ru.md) · **Tiếng Việt** · [ไทย](HACKATHON.th.md) · [Deutsch](HACKATHON.de.md) · [Українська](HACKATHON.uk.md) · [Polski](HACKATHON.pl.md) · [العربية](HACKATHON.ar.md) · [فارسی](HACKATHON.fa.md) · [Bahasa Indonesia](HACKATHON.id.md) · [Nederlands](HACKATHON.nl.md) · [हिन्दी](HACKATHON.hi.md) · [Ελληνικά](HACKATHON.el.md)

![người trong đội 6](https://img.shields.io/badge/ng%C6%B0%E1%BB%9Di%20trong%20%C4%91%E1%BB%99i-6-0969da?style=for-the-badge) ![giờ hackathon 25 h](https://img.shields.io/badge/gi%E1%BB%9D%20hackathon-25%20h-8250df?style=for-the-badge) ![bản phát hành 7](https://img.shields.io/badge/b%E1%BA%A3n%20ph%C3%A1t%20h%C3%A0nh-7-1a7f37?style=for-the-badge) ![phát hiện kiểm tra 10](https://img.shields.io/badge/ph%C3%A1t%20hi%E1%BB%87n%20ki%E1%BB%83m%20tra-10-bc4c00?style=for-the-badge)

🌐 [Ứng dụng web](https://spherex-planet-x-tau.vercel.app/) · 📦 [Tải xuống](https://vladimiracunadev-create.github.io/spherex-releases/) · 🏷️ [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) · 👥 [Kho mã của đội](https://github.com/mauriciovalenzuela742/SPHEREX)

</div>

> Đóng góp của tôi tại NASA Space Apps Challenge 2026: thử thách, sản phẩm, cách hoạt động, phần tôi làm, dòng thời gian cuối tuần, quyết định kỹ thuật, bài học và giới hạn.

## 🎯 Thử thách

Planet X and SPHEREx: xây công cụ web công khai hiển thị ảnh một vùng trời từ kính thiên văn SPHEREx theo thời gian, để thấy điều gì thay đổi.

| Hạng mục | Chi tiết |
|---|---|
| **Sự kiện** | NASA Space Apps Challenge 2026, điểm Santiago |
| **Thử thách** | Planet X and SPHEREx, mức nâng cao |
| **Ngày** | thứ Bảy 14 và Chủ nhật 15 tháng 11 năm 2026 |
| **Trình bày** | 2 phút thuyết trình và 2 câu hỏi |
| **Dùng AI** | được phép, bắt buộc khai báo khi nộp |
| **Tiêu chí chấm** | tác động, sáng tạo, tính đúng đắn, mức liên quan và trình bày |

## 🔭 Là gì và không là gì

- Đây là trình xem: con người là người phát hiện thay đổi.
- Không phải bộ phát hiện tự động hay mô hình video.
- Dành cho bất kỳ ai, không riêng nhà thiên văn.
- So với WiseView, đội thêm trục phổ 102 dải của SPHEREx vào việc nhấp nháy giữa các ngày.

## 🌟 Năm đối tượng kiểm thử

Đề bài nêu tên năm đối tượng, dùng làm tiêu chí nghiệm thu.

| Đối tượng | Loại | Cần thấy gì |
|---|---|---|
| **WISE 0855−0714** | sao lùn nâu lạnh | chuyển động; mờ trong một lần chụp |
| **Barnard's Star** | sao lùn đỏ biến quang | chuyển động; làm bão hòa ảnh |
| **Epsilon Indi B** | cặp sao lùn nâu | chuyển động rõ nhất trong năm |
| **RW Aurigae** | sao biến quang T Tauri | đổi độ sáng; làm bão hòa ảnh |
| **R Draconis** | sao biến quang Mira chu kỳ dài | đường cong ánh sáng |

## 🏗️ Kiến trúc: hai đường

```mermaid
flowchart LR
  U["RA · Dec"] --> V["React + Aladin Lite"]
  V -->|A| H["IRSA HiPS"]
  V -->|B| B["FastAPI"]
  B --> C[("cache")]
  B --> S["IRSA SIA2"]
  B -->|PNG| V
```

- **A** — không backend: Aladin Lite tải khối HiPS của SPHEREx do IRSA công bố, có thanh trượt bước sóng và danh mục.
- **B** — có backend: FastAPI hỏi SIA2 theo vị trí, lấy ảnh, gom theo dải, trừ ánh sáng hoàng đạo, căn chỉnh và trả ảnh theo thứ tự thời gian.

| Quyết định | Lý do |
|---|---|
| **Dữ liệu đi qua backend** | IRSA không trả lời kèm CORS: trình duyệt không thể xin dữ liệu trực tiếp. |
| **Đọc theo khoảng HTTP** | Mỗi ảnh đầy đủ khoảng 4 MB; đọc theo khoảng chỉ lấy pixel cần dùng. |
| **Phản hồi từng phần** | Chuỗi đầy đủ chạy trực tiếp quá lâu: giao phần đã xong rồi xin phần còn lại. |
| **Bộ đệm và năm vùng tính sẵn** | Bản demo không phụ thuộc IRSA hay mạng của hội trường. |

## 👥 Đội

Sáu người với vai trò tách bạch ngay giờ đầu, xoay quanh một hợp đồng API.

| Vai trò | Trách nhiệm |
|:-:|---|
| **D1** ★ | Truy cập dữ liệu (vai trò của tôi) |
| D2 | Khung ảnh và phổ |
| V1 | Giao diện trình xem |
| V2 | Bầu trời và khám phá |
| C | Điều phối và triển khai |
| N | Văn bản và nội dung |

<a id="mine"></a>

## 🙋 Chi tiết phần của tôi

| Trách nhiệm | Gồm những gì | Tham chiếu |
|---|---|---|
| **Truy cập dữ liệu (vai trò D1)** | Truy vấn IRSA có bộ đệm đĩa, endpoint /api/epochs, thử lại khi lỗi 502 và tính sẵn 5 vùng dùng để trình diễn. | `/api/epochs` |
| **Ứng dụng cài đặt được** | Giao diện di động và PWA; bộ cài máy tính với Tauri và APK Android với Capacitor. | [#43](https://github.com/mauriciovalenzuela742/SPHEREX/pull/43) · [#44](https://github.com/mauriciovalenzuela742/SPHEREX/pull/44) |
| **Trang Tải xuống** | Nút theo nền tảng, nhận diện thiết bị và hướng dẫn cài đặt trên web. | [#84](https://github.com/mauriciovalenzuela742/SPHEREX/pull/84) |
| **Một phiên bản** | Phiên bản bộ cài và APK lấy từ thẻ phát hành; v0.4.2 là bản nhất quán đầu tiên. | [#86](https://github.com/mauriciovalenzuela742/SPHEREX/pull/86) |
| **Kiểm tra tính nhất quán** | Tài liệu đối chiếu với mã: 10 phát hiện ghi thành issue và 46 kiểm thử backend đã chạy. | [#71](https://github.com/mauriciovalenzuela742/SPHEREX/pull/71) · [#72–#81](https://github.com/mauriciovalenzuela742/SPHEREX/issues) |
| **Bàn giao kiểm chứng được** | Kho công khai chứa bản sao 7 bản phát hành, mã SHA-256 và trang tải xuống. | [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) |

## 🕰️ Dòng thời gian phiên bản

Bảy bản phát hành được đăng trong kho của đội trong thời gian hackathon; liên kết trỏ đến bản sao công khai.

| Phiên bản | Giờ Santiago | Gồm những gì |
|---|---|---|
| 🟢 | T7 14 · 10:00 | bắt đầu · thứ Bảy 14, 10:00 |
| [**v0.1.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.1.0) | T7 14 · 21:48 | Chỉ PWA; trình xem đã có trên web. |
| [**v0.2.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.2.0) | T7 14 · 22:13 | Các tệp chạy gốc đầu tiên: Windows, macOS, Linux và Android. |
| [**v0.3.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.0) | T7 14 · 23:47 | Trạng thái danh mục có thử lại, ứng viên chuyển động, vùng tính sẵn và phép trừ giữa các ngày. |
| [**v0.3.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.1) | CN 15 · 00:24 | Phổ SPHEREx và loại khả dĩ trong chế độ khám phá. |
| [**v0.4.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.0) | CN 15 · 06:58 | Chế độ đơn giản và khoa học, hướng dẫn hai ngôn ngữ và bình luận của khán giả. |
| [**v0.4.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.1) | CN 15 · 09:51 | Phân tích Doppler và chuyển động riêng; dự phòng khi IRSA không phản hồi. |
| [**v0.4.2**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.2) | CN 15 · 10:44 | Tên AstroTrack, trang Tải xuống, màn hình mở đầu mới và một phiên bản. |
| 🔴 | CN 15 · 11:00 | hạn nộp · Chủ nhật 15, 11:00 |

## 🧰 Công nghệ theo lớp

| Lớp | |
|---|---|
| **Dữ liệu và backend** | Python 3.11 · FastAPI · pyvo (SIA2) · astropy (FITS, WCS) · numpy · scipy · pytest · ruff |
| **Trình xem** | React 18 · TypeScript · Vite · Aladin Lite 3.8.2 |
| **Ứng dụng cài đặt được** | PWA · Tauri 2 (Windows, macOS, Linux) · Capacitor 6 (Android) |
| **Triển khai và bàn giao** | Vercel · GitHub Actions · GitHub Releases · GitHub Pages · SHA-256 |
| **Nguồn dữ liệu** | [NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/) (`spherex_dr1`, `spherex_qr3`) · [SIMBAD](https://simbad.cds.unistra.fr/) · Gaia · [SPHEREx](https://spherex.caltech.edu/) |

## 🎤 Nộp bài và trình bày

- Kịch bản hai phút với bản demo tự chạy và thuyết minh bằng phụ đề.
- Bài nộp yêu cầu tên và tóm tắt, liên kết demo, nguồn dữ liệu và khai báo dùng AI.
- Ghi công nguyên văn sứ mệnh SPHEREx trong công cụ và README.

## 🔁 Nên lặp lại và nên cải thiện

Bài học ghi trong tài liệu dự án.

**✅ Lặp lại**

- Chốt hợp đồng API ngay giờ đầu để làm song song.
- Đo trước khi quyết: khảo sát dữ liệu đã đổi kiến trúc.
- Có phương án B rõ ràng: vùng tính sẵn và video.

**🔧 Cải thiện**

- Giữ hợp đồng khớp với mã: kiểm tra phát hiện mười khác biệt.
- Kiểm toàn bộ triển khai trước hạn: backend còn ở phiên bản 0.0.1.
- Thử với người ngoài chủ đề và trên thiết bị thật.
- Gắn phiên bản bộ cài vào thẻ ngay từ đầu.

## 🤖 Dùng AI

Tôi dùng Claude Code làm trợ lý lập trình để viết và rà mã các phần bàn giao, chạy kiểm thử, soạn phân tích nhất quán và đăng bản phát hành; tôi đã rà soát và công bố phần việc đó.

## 🚧 Giới hạn đã khai báo

- Trình xem, thiết kế và phần backend còn lại là công sức của thành viên khác.
- Bộ cài chưa ký số và chưa thử trên thiết bị thật.
- Phổ do công cụ hiển thị chỉ mang tính tham khảo, chưa đạt chuẩn khoa học.
- Nội dung này mô tả đóng góp của tôi, không phải kết quả hackathon.

## 📚 Tài liệu chuyên sâu

Nghiên cứu đầy đủ về dự án nằm trong kho tải xuống, bằng tiếng Tây Ban Nha.

- [Dự án](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/01_PROYECTO.md)
- [Kiến trúc](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/02_ARQUITECTURA.md)
- [API](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/03_API.md)
- [Dữ liệu SPHEREx](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/04_DATOS_SPHEREX.md)
- [Backend](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/05_BACKEND.md)
- [Ứng dụng và bản phát hành](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/07_APPS_NATIVAS_Y_RELEASES.md)
- [Rủi ro và kiểm tra](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/09_RIESGOS_Y_AUDITORIA.md)
- [Thuyết trình và nộp bài](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/19_PITCH_Y_ENTREGA.md)
