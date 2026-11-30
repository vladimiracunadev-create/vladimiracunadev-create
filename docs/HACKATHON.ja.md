<div align="center">

# 🛰️ NASA Space Apps ハッカソン 2026

[← プロフィールに戻る](../README.ja.md)

**🌐** [Español](HACKATHON.md) · [English](HACKATHON.en.md) · [Português](HACKATHON.pt.md) · [Italiano](HACKATHON.it.md) · [Français](HACKATHON.fr.md) · [简体中文](HACKATHON.zh.md) · [繁體中文](HACKATHON.zh-TW.md) · **日本語** · [한국어](HACKATHON.ko.md) · [Türkçe](HACKATHON.tr.md) · [Русский](HACKATHON.ru.md) · [Tiếng Việt](HACKATHON.vi.md) · [ไทย](HACKATHON.th.md) · [Deutsch](HACKATHON.de.md) · [Українська](HACKATHON.uk.md) · [Polski](HACKATHON.pl.md) · [العربية](HACKATHON.ar.md) · [فارسی](HACKATHON.fa.md) · [Bahasa Indonesia](HACKATHON.id.md) · [Nederlands](HACKATHON.nl.md) · [हिन्दी](HACKATHON.hi.md) · [Ελληνικά](HACKATHON.el.md)

![人のチーム 6](https://img.shields.io/badge/%E4%BA%BA%E3%81%AE%E3%83%81%E3%83%BC%E3%83%A0-6-0969da?style=for-the-badge) ![時間のハッカソン 25 h](https://img.shields.io/badge/%E6%99%82%E9%96%93%E3%81%AE%E3%83%8F%E3%83%83%E3%82%AB%E3%82%BD%E3%83%B3-25%20h-8250df?style=for-the-badge) ![件のリリース 7](https://img.shields.io/badge/%E4%BB%B6%E3%81%AE%E3%83%AA%E3%83%AA%E3%83%BC%E3%82%B9-7-1a7f37?style=for-the-badge) ![件の監査指摘 10](https://img.shields.io/badge/%E4%BB%B6%E3%81%AE%E7%9B%A3%E6%9F%BB%E6%8C%87%E6%91%98-10-bc4c00?style=for-the-badge)

🌐 [Web アプリ](https://spherex-planet-x-tau.vercel.app/) · 📦 [ダウンロード](https://vladimiracunadev-create.github.io/spherex-releases/) · 🏷️ [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) · 👥 [チームのリポジトリ](https://github.com/mauriciovalenzuela742/SPHEREX)

</div>

> NASA Space Apps Challenge 2026 での私の貢献：課題、プロダクト、仕組み、担当した作業、週末の時系列、技術判断、学び、限界。

## 🎯 課題

Planet X and SPHEREx：SPHEREx 望遠鏡が撮った空の一角の画像を時間順に示し、何が変化するかを確認できる公開 Web ツールを作る。

| 項目 | 内容 |
|---|---|
| **イベント** | NASA Space Apps Challenge 2026 サンティアゴ会場 |
| **課題** | Planet X and SPHEREx（上級） |
| **日程** | 2026年11月14日(土)・15日(日) |
| **発表** | ピッチ2分と質問2件 |
| **AI の利用** | 可。提出時の申告が必須 |
| **審査基準** | 影響、独創性、妥当性、関連性、発表 |

## 🔭 何であり、何でないか

- ビューアであり、変化を見つけるのは人です。
- 自動検出器でも映像モデルでもありません。
- 天文学者に限らず誰でも使える設計です。
- WiseView に対し、日付間の点滅比較に SPHEREx の102バンドの分光軸を加えました。

## 🌟 5つのテスト天体

課題文は5つの天体を挙げており、受け入れ基準としました。

| 天体 | 種類 | 見えるべきもの |
|---|---|---|
| **WISE 0855−0714** | 低温の褐色矮星 | 移動。1回の露出では暗い |
| **Barnard's Star** | 変光する赤色矮星 | 移動。画像が飽和する |
| **Epsilon Indi B** | 褐色矮星のペア | 5天体で最も明瞭な移動 |
| **RW Aurigae** | おうし座T型変光星 | 明るさの変化。画像が飽和する |
| **R Draconis** | 長周期ミラ型変光星 | 光度曲線 |

## 🏗️ アーキテクチャ：2つの経路

```mermaid
flowchart LR
  U["RA · Dec"] --> V["React + Aladin Lite"]
  V -->|A| H["IRSA HiPS"]
  V -->|B| B["FastAPI"]
  B --> C[("cache")]
  B --> S["IRSA SIA2"]
  B -->|PNG| V
```

- **A** — バックエンドなし：Aladin Lite が IRSA 公開の SPHEREx HiPS キューブを波長スライダーとカタログ付きで読み込む。
- **B** — バックエンドあり：FastAPI が位置で SIA2 を照会し、画像を取得してバンド別にまとめ、黄道光を引いて位置合わせし、時間順の画像を返す。

| 判断 | 理由 |
|---|---|
| **データはバックエンド経由** | IRSA は CORS 付きで応答せず、ブラウザから直接取得できない。 |
| **HTTP レンジ読み込み** | 画像全体は約4MB。レンジ指定で必要な画素だけ取得する。 |
| **部分応答** | 全系列の実時間生成は遅すぎるため、準備できた分を返し残りを再要求する。 |
| **キャッシュと事前計算の5視野** | デモは IRSA にも会場の回線にも依存しない。 |

## 👥 チーム

最初の1時間から役割を分けた6人が、API 契約を中心に作業しました。

| 役割 | 担当 |
|:-:|---|
| **D1** ★ | データ取得（私の役割） |
| D2 | フレームとスペクトル |
| V1 | ビューアの UI |
| V2 | 天球と発見 |
| C | 調整とデプロイ |
| N | 文章とコンテンツ |

<a id="mine"></a>

## 🙋 私の担当の詳細

| 担当 | 内容 | 参照 |
|---|---|---|
| **データ取得（役割 D1）** | ディスクキャッシュ付き IRSA 問い合わせ、/api/epochs、502 エラー時の再試行、デモ用5視野の事前計算。 | `/api/epochs` |
| **インストール型アプリ** | モバイル UI と PWA。Tauri のデスクトップインストーラーと Capacitor の Android APK。 | [#43](https://github.com/mauriciovalenzuela742/SPHEREX/pull/43) · [#44](https://github.com/mauriciovalenzuela742/SPHEREX/pull/44) |
| **ダウンロード画面** | プラットフォーム別ボタン、端末判定、Web 上の導入手順。 | [#84](https://github.com/mauriciovalenzuela742/SPHEREX/pull/84) |
| **バージョン統一** | インストーラーと APK の版はリリースタグから取得。v0.4.2 が最初の整合版。 | [#86](https://github.com/mauriciovalenzuela742/SPHEREX/pull/86) |
| **整合性監査** | 文書とコードを照合し、指摘10件を issue 化、バックエンドのテスト46件を実行。 | [#71](https://github.com/mauriciovalenzuela742/SPHEREX/pull/71) · [#72–#81](https://github.com/mauriciovalenzuela742/SPHEREX/issues) |
| **検証できる納品** | 7リリースの写し、SHA-256、ダウンロードページを持つ公開リポジトリ。 | [spherex-releases](https://github.com/vladimiracunadev-create/spherex-releases) |

## 🕰️ バージョンの時系列

7つのリリースは大会中にチームのリポジトリで公開されました。リンクは公開用の写しです。

| 版 | サンティアゴ時間 | 内容 |
|---|---|---|
| 🟢 | 14日(土) · 10:00 | 開始 · 14日(土) 10:00 |
| [**v0.1.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.1.0) | 14日(土) · 21:48 | PWA のみ。ビューアは Web 公開済み。 |
| [**v0.2.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.2.0) | 14日(土) · 22:13 | 初のネイティブ版：Windows、macOS、Linux、Android。 |
| [**v0.3.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.0) | 14日(土) · 23:47 | カタログ状態と再試行、移動候補、事前計算視野、日付差分。 |
| [**v0.3.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.3.1) | 15日(日) · 00:24 | 発見モードの SPHEREx スペクトルと推定される種類。 |
| [**v0.4.0**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.0) | 15日(日) · 06:58 | 簡易表示と科学モード、2言語のチュートリアル、観客コメント。 |
| [**v0.4.1**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.1) | 15日(日) · 09:51 | ドップラーと固有運動の解析。IRSA 無応答時の予備手段。 |
| [**v0.4.2**](https://github.com/vladimiracunadev-create/spherex-releases/releases/tag/v0.4.2) | 15日(日) · 10:44 | AstroTrack に改名、ダウンロード画面、新しいトップ画面、版の統一。 |
| 🔴 | 15日(日) · 11:00 | 提出締切 · 15日(日) 11:00 |

## 🧰 レイヤー別の技術

| レイヤー | |
|---|---|
| **データとバックエンド** | Python 3.11 · FastAPI · pyvo (SIA2) · astropy (FITS, WCS) · numpy · scipy · pytest · ruff |
| **ビューア** | React 18 · TypeScript · Vite · Aladin Lite 3.8.2 |
| **インストール型アプリ** | PWA · Tauri 2 (Windows, macOS, Linux) · Capacitor 6 (Android) |
| **デプロイと納品** | Vercel · GitHub Actions · GitHub Releases · GitHub Pages · SHA-256 |
| **データ出典** | [NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/) (`spherex_dr1`, `spherex_qr3`) · [SIMBAD](https://simbad.cds.unistra.fr/) · Gaia · [SPHEREx](https://spherex.caltech.edu/) |

## 🎤 提出と発表

- 自動で進むデモに字幕で説明を付けた2分の台本。
- 提出物は名称と概要、デモのリンク、データ出典、AI 利用の申告。
- ツールと README に SPHEREx ミッションの帰属表示を原文で掲載。

## 🔁 続けることと改善すること

プロジェクト文書に記録した学びです。

**✅ 続ける**

- 並行作業のため、最初の1時間で API 契約を固める。
- 決める前に測る：データ調査がアーキテクチャを変えた。
- 見える代替案を持つ：事前計算視野と動画。

**🔧 改善する**

- 契約をコードに合わせて更新する：監査で10件の差異が見つかった。
- 締切前にデプロイ全体を確認する：バックエンドは 0.0.1 のままだった。
- 専門外の人と実機で試す。
- インストーラーの版を最初からタグに結び付ける。

## 🤖 AI の利用

納品部分のコードの作成とレビュー、テスト実行、整合性分析の起草、リリース公開に Claude Code をプログラミング補助として使い、その成果は私が確認して公開しました。

## 🚧 明示する限界

- ビューア、デザイン、残りのバックエンドは他のメンバーの仕事です。
- インストーラーは未署名で実機未検証です。
- ツールが示すスペクトルは参考値で、科学研究の品質ではありません。
- これは私の貢献の説明であり、大会の成績ではありません。

## 📚 詳細ドキュメント

プロジェクトの詳しい調査はダウンロード用リポジトリにあります（スペイン語）。

- [プロジェクト](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/01_PROYECTO.md)
- [アーキテクチャ](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/02_ARQUITECTURA.md)
- [API](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/03_API.md)
- [SPHEREx データ](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/04_DATOS_SPHEREX.md)
- [バックエンド](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/05_BACKEND.md)
- [アプリとリリース](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/07_APPS_NATIVAS_Y_RELEASES.md)
- [リスクと監査](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/09_RIESGOS_Y_AUDITORIA.md)
- [ピッチと提出](https://github.com/vladimiracunadev-create/spherex-releases/blob/main/documentacion/19_PITCH_Y_ENTREGA.md)
