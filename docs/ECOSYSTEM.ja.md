# 🗂️ エコシステム：プロダクト、ラボ、応用AI、カリキュラム、科学計算

[← プロフィールに戻る](../README.ja.md)

**🌐** [Español](ECOSYSTEM.md) · [English](ECOSYSTEM.en.md) · [Português](ECOSYSTEM.pt.md) · [Italiano](ECOSYSTEM.it.md) · [Français](ECOSYSTEM.fr.md) · [简体中文](ECOSYSTEM.zh.md) · [繁體中文](ECOSYSTEM.zh-TW.md) · **日本語** · [한국어](ECOSYSTEM.ko.md) · [Türkçe](ECOSYSTEM.tr.md) · [Русский](ECOSYSTEM.ru.md) · [Tiếng Việt](ECOSYSTEM.vi.md) · [ไทย](ECOSYSTEM.th.md) · [Deutsch](ECOSYSTEM.de.md) · [Українська](ECOSYSTEM.uk.md) · [Polski](ECOSYSTEM.pl.md) · [العربية](ECOSYSTEM.ar.md) · [فارسی](ECOSYSTEM.fa.md) · [Bahasa Indonesia](ECOSYSTEM.id.md) · [Nederlands](ECOSYSTEM.nl.md) · [हिन्दी](ECOSYSTEM.hi.md) · [Ελληνικά](ECOSYSTEM.el.md)

このプロフィールの実践的な成果は独立したドキュメントにまとめています。ダウンロードしてインストールできるソフトウェア、エンジニアリングラボ、応用AI、完全な技術カリキュラム、科学計算に加え、アカウント内にあるサードパーティプロジェクトの各フォークの説明も含みます。

<a id="products"></a>

## 📦実質の配分を用いるプロダクト

ダウンロード、インストール、および使用中のソフトウェアは、クローン化されるだけでなく、

| 産品展示 | とりあえず | スタック | 配達: |
|---|---|---|---|
| [🔍 **RootCause Windows**](https://github.com/vladimiracunadev-create/rootcause-windows-inspector) | サイバーセキュリティフォレンジック: あらゆる異常リソースの歪みは、脅威の最初の兆候かもしれません。 診断 最初に、後で介入 | コース🦀 ·ETW/WPRの特長 | **v0.19.0** · **16 リリース** · **5 エディション**: GUI の·ポータブル·おすすめ·パワーシェル·VSコード· [landing](https://vladimiracunadev-create.github.io/rootcause-windows-inspector/) |
| [📱 **RootCause Mobile**](https://github.com/vladimiracunadev-create/rootcause-mobile-inspector) | モバイル・シブル:各アプリを単独と比較するフォレンジックセンサー、ストークウェアのフラグ、および与えられた権限を単に要求したものから分離する | フラッタ·コルテリン·Swift の | **v0.8.0** ·検証可能なAndroid APK·5 の言語· **ゼロテレメトリー** · [landing](https://vladimiracunadev-create.github.io/rootcause-mobile-inspector/) |
| [🍎 **RootCause macOS**](https://github.com/vladimiracunadev-create/rootcause-macos-inspector) | macOS edition: `launchd` persistence, Gatekeeper, SIP, FileVault, XProtect, TCC permissions, signed processes, and network neighbors — every surface checked against a known-good state | Rust 🦀 · macOS 13+ | **v0.1.0** · first published release · Apache-2.0 · [landing](https://vladimiracunadev-create.github.io/rootcause-macos-inspector/) |
| [🐧 **RootCause Linux**](https://github.com/vladimiracunadev-create/rootcause-linux-inspector) | Linux ワークステーション向けの読み取り専用・単発スナップショット診断センサー:CPU、RAM、ルートディスク、可視プロセス数、ネットワークカウンター · **3 つのルール**:`cpu-pressure`、`memory-pressure`、`storage-pressure` · 宣言されたカバレッジ:検査**できなかった**面を明示する · 永続化、ファイル完全性、カーネル面は検出**しない** | 標準 Python · Tk · 依存ゼロ | **v0.1.0** · **アルファ**段階:リリースは *prerelease* として公開 · **37 テスト** · **6 ジョブ**の CI がグリーン · バージョン付き契約 `schema_version 0.1` の JSON 証跡 · CLI + GUI · ネットワークゼロ · 権限ゼロ · 実機での検証は未実施 · ネイティブパッケージなし(`.deb`、AppImage、バイナリのいずれもなし) · 成果物の署名なし · [landing](https://vladimiracunadev-create.github.io/rootcause-linux-inspector/) |
| [🧪 **RootCause ChromeOS**](https://github.com/vladimiracunadev-create/rootcause-chromeos-inspector) | Chromebook 向けのローカルフォレンジックセンサー:CPU と RAM の負荷、ディスク容量を測定し、検査**できない**面をすべて画面上で宣言する · 意思決定を支援するセンサーであり、**アンチウイルスではない**:何も削除せず、何もブロックしない | JavaScript · MV3 拡張機能 · 依存ゼロ | **v0.3.0** がリポジトリにあり · **2 リリース** · 最新の公開版は `v0.2.0` · Chromebook で動く **4 つの形態**: MV3 拡張機能、インストール可能な Web アプリ、Android APK、Crostini 向けの `.deb` パッケージ。コンテナ系は各レポートでその旨を明示し、クリーンという判定は決して出さない · `node:test` による **71 テスト** · Node 20/22/24 での CI · ES/EN パネル · ライト/ダークテーマ · SHA-256 フィンガープリント付きの JSON エクスポート · CI で検証済みのテレメトリーゼロ · Apache-2.0 · **実機の Chromebook での検証は未実施** · **Chrome Web Store には未公開** · [landing](https://vladimiracunadev-create.github.io/rootcause-chromeos-inspector/) |
| [🖥️ **RootCause Server**](https://github.com/vladimiracunadev-create/rootcause-server) | サーバのシブル:単一のログが一緒に見ていないもの、露出された表面、アクセスアテンプトバースト、同じアドレス、重要なファイル完全性、センサーのサイレンスに付与されたセッションを相関し、それを1つの実用的な文に変える | コース🦀 ·ウィンドウズ·リリース·マックオース | **v0.2.0** · **18 ルール**証拠とランブック·自らの行動を決して実行しない·ウェブ依存関係のないローカルコンソール· **公開されていないリリースはまだありません** · [landing](https://vladimiracunadev-create.github.io/rootcause-server/) |
| [🌐 **RootCause Web**](https://github.com/vladimiracunadev-create/rootcause-web-inspector) | ブラウザのフォレンジックセンサー:クッキー、メールセッション、拡張機能、ダウンロード、パーミッション、および実際のウィンドウを模倣するページ | コンテンツ·MV3 拡張子 | **v0.2.0** ·公開されていないリリースはまだありません·パネル`127.0.0.1` ·ゼロ依存関係·CIで検証されたゼロテレメトリー· [landing](https://vladimiracunadev-create.github.io/rootcause-web-inspector/) |
| [₿ **RootCause Bitcoin Defense**](https://github.com/vladimiracunadev-create/rootcause-bitcoin-defense) | ビットコインの保管のための時計だけ防衛:各キーの起源を発明し、公開された警告でそれをクロスチェックし、証拠と根本的な原因を説明します | コンテンツ·Windowsアプリ·ローカル パネル | **v0.3.0** · **2 リリース** ·ゼロ依存関係·種子を要求しない·CIで検証· [landing](https://vladimiracunadev-create.github.io/rootcause-bitcoin-defense/) |
| [⛓️ **RootCause Blockchain Security**](https://github.com/vladimiracunadev-create/rootcause-blockchain-security) | マルチチェーンの監視のみコンソール: 在庫契約、プロキシ、オラクル、ブリッジ、ガバナンス、および依存関係、ルート・ヒューズのランブックを生成し、 | コンテンツ·Windowsアプリ·ローカル パネル | **v0.3.0**リポジトリに·公開リリース:`v0.1.0` ·ゼロ依存関係·プライベートキーを要求しない·CIで検証· [landing](https://vladimiracunadev-create.github.io/rootcause-blockchain-security/) |
| [📷 **RootCause QR Inspector**](https://github.com/vladimiracunadev-create/rootcause-qr-inspector) | 行動する前にQRコードを検査するためのローカルAndroidアプリ:26信号を説明し、偽物から事実を分離し、赤字の証拠をエクスポートします | フラッタ·ダーツ | **v0.2.0** · **6 リリース** · **163テスト** ·公開されたAndroid APK·検証可能なSHA-256·技術的なAPKパッケージ署名; 進行中の商業/ストア署名·ゼロテレメトリー· [landing](https://vladimiracunadev-create.github.io/rootcause-qr-inspector/) |
| [🏢 **Empresa Operativa Chile**](https://github.com/vladimiracunadev-create/empresa-operativa-chile) | 毎月のクローズに組み込まれる前に、SPA をガイド: 証拠、VAT の持ち方、F29 ドラフト、不変なクローズ、および監査ログと組み込む。 正規のソースにすべての規則がポイント | コンテンツ·コース·プワワ | **v1.8.0** ·アンドロイド·ウィンドウズ·ブラウザ· **230 件のテスト** · **0 生産の依存性** ·ゼロテレメトリー· [landing](https://vladimiracunadev-create.github.io/empresa-operativa-chile/) |
| [🔍 **Universal Code Scanner**](https://github.com/vladimiracunadev-create/universal-code-scanner) | QR とバーコードリーダー**演技前の解釈**: 16 ローカル URL の危険信号と明示的な確認 | フラッタ·ダーツ | **v1.1.0** ·アンドロイド·スマートフォン·マックオース·プワワ·暗号化された履歴**AES-256-GCM(オプション)** · [landing](https://vladimiracunadev-create.github.io/universal-code-scanner/) |
| [🗄️ **GabySQL**](https://github.com/vladimiracunadev-create/gabysql) | 組み込みデータベース: シングル`.db`ファイル名、WAL、コストベース最適化、HTTP/JSON API | コース🦀 | ウィンドウズ·マックオース·リリース· [landing](https://vladimiracunadev-create.github.io/gabysql/) |
| [🤖 **Automa PC**](https://github.com/vladimiracunadev-create/automa-pc) | ローカルオーケストレーター:JSON は、実際のウィンドウを開き、DOM とやり取りし、証拠を残している | フィードバック·プレイライト·pywebview の使い方 | **v0.3.0** · **27 流れ** ·公開および検証可能なインストーラ· [landing](https://vladimiracunadev-create.github.io/automa-pc/) |
| [🏭 **AI Dataset Foundry**](https://github.com/vladimiracunadev-create/ai-dataset-foundry) | PDF、Word、Web、Git、JSON、CSVを事前トレーニング、微調整、RAG、評価のための監査可能なデータセットに変換するローカルファースト工場 | フィードバック | **v0.2.0** ·Windows + オフライン Android·初公開リリース· [landing](https://vladimiracunadev-create.github.io/ai-dataset-foundry/) |
| [☁️ **AWS Desktop Studio**](https://github.com/vladimiracunadev-create/aws-desktop-studio) | ローカルファーストアプリで15 AWSインベントリの統合、20 のチュートリアル、CLI/SSO、および読み取り専用デフォルト; 進捗の実装、ユニバーサルアクセスではなく | コンテンツ·ウィンドウズ | **v0.1.1** ·初公開リリース· [landing](https://vladimiracunadev-create.github.io/aws-desktop-studio/) |
| [🧭 **Commerce OS**](https://github.com/vladimiracunadev-create/commerce-operating-system) | 商用操作の概念のデモ:カタログ、株式、CRM、注文、モック支払い、およびトレーサビリティ | コンテンツ·コンテンツ·ウィンドウズ·アンドロイド | **v0.3.0** · **3 リリース** ·実際のお金やチリの税務当局の統合はありません· [landing](https://vladimiracunadev-create.github.io/commerce-operating-system/) |
| [📄 **PDF Reader**](https://github.com/vladimiracunadev-create/pdf-reader-windows-android) | アンドロイド初のローカル読み取り専用リーダー、無作物ズーム、再オープン可能な履歴、WhatsApp共有、および既定のリーダー選択 | コンテンツ·コンテンツ·アンドロイド·ウィンドウズ | **v0.4.0** · **8 リリース** · Android 8 以上が必要(7.x の利用者は `v0.3.4` にとどまる) · 署名済み APK · アカウント、機微な権限、テレメトリーはいずれもゼロ · [landing](https://vladimiracunadev-create.github.io/pdf-reader-windows-android/) |
| [🎙️ **Video Transcript Studio**](https://github.com/vladimiracunadev-create/video-transcript-studio) | ワンビデオ、プレイリスト、または**YouTubeチャンネル全体**タイムスタンプでテキストに。 既存の字幕に依存しません。 ウィスパーは、オーディオを認識**お使いのマシンで**、API、アカウント、またはキーを構成しないで | フィードバック·ピシド6·速いAPI·より高速ホイスパー | **v0.2.0** ·Windowsデスクトップ+ローカルパネル`127.0.0.1`+ クライアント**同じキューを共有** ·ダイバーシティ·パンフレット·TXT(TXT)·エスアールティ·ヴィット·ジェイソン·エムピー・スリー·トピックス· **89 件のテスト** ·バンドル FFmpeg·ゼロテレメトリー· [landing](https://vladimiracunadev-create.github.io/video-transcript-studio/) |
| [🎨 **ChofyAI Studio**](https://github.com/vladimiracunadev-create/chofyai-studio) | ローカルクリエイティブAIランチャー:Qwen3-TTS、Whysper.cpp、FaceFusion、AceForge、ComfyUIをオーケスト | 田栗 2·コース·反応する | .1 の v0.5.1· **実際の推論の5/5ツール** ·macOS Apple シリコン·実験的なWindows· **公開されていないリリースはまだありません** · [site](https://vladimiracunadev-create.github.io/chofyai-studio/) |
| [🦏 **Rhino Suite**](https://github.com/vladimiracunadev-create/rhino-suite) | 文書ルールは DOM に依存しない - HTML は単なる投影である | ラースト/WASM·おすすめ·反応 19 | フェーズによる進化単球· [landing](https://vladimiracunadev-create.github.io/rhino-suite/) |
| [🎻 **My Violin Adventure**](https://github.com/vladimiracunadev-create/violin-adventure) | 子供のための教育アプリ: クロマチックチューナー、オーディオクロック-正確メトロノーム、本物のバイオリンと曲 | 田栗 2·反応する·ツイート | **v1.3.0** ·ウィンドウズ·アンドロイド·リリース·マックオース·プワワ· [landing](https://vladimiracunadev-create.github.io/violin-adventure/) |
| [🎸 **My Guitar Adventure**](https://github.com/vladimiracunadev-create/guitarra-adventure) | plucked-string の兄弟: 6 の世界の 24 のレッスン、6 弦のチューナー、漂流なしのメトロノーム、および 11 実質のギターのノート | 田栗 2·反応する·ツイート | **v1.0.0** ·ウィンドウズ·アンドロイド·リリース·マックオース·スマートフォン·プワワ·口座、広告、またはオンラインの依存関係なし· [landing](https://vladimiracunadev-create.github.io/guitarra-adventure/) |
| [🧣 **Pañuelo al Viento**](https://github.com/vladimiracunadev-create/panuelo-al-viento-cueca-app) | 10歳からCueca: 8レベル、24クラス、72アクティビティ、6パルスラボ(3 + 3、2 + 2 + 2)、およびアクセス可能なフロア図。 それを述べる**補完、置換しない**, 教師と文化のベアラー | フラッタ·ダーツ | **v0.2.0** ·アンドロイド 7+·ウィンドウズ 10/11·ツイート·エクスクルーシブ·エムシー·ポータブル· **29 個のテスト + 2 個のバリデータ** ·カメラ、マイク、アカウント、広告、インターネットなし· [landing](https://vladimiracunadev-create.github.io/panuelo-al-viento-cueca-app/) |
| [🔌 **Universal API Orchestrator**](https://github.com/vladimiracunadev-create/universal-api-orchestrator) | FastAPI製のマルチチャネルゲートウェイ：13サービス・69操作（Gmail、Outlook/Graph、WhatsApp、Telegram、Slack、Teams、Twilio、GitHubなど）を REST、GraphQL、SOAP、gRPC で提供。暗号化OAuth、署名付きWebhook、照合可能な冪等性。参照は送信の許可を意味しません | Python · FastAPI | **v0.3.0** · リリース未公開 · 模擬トランスポートによる**162件のテスト**、実アカウントの使用やメッセージ送信なし · MIT · Linux · macOS · Windows |
| [🛰️ **AstroTrack · SPHEREx**](https://github.com/vladimiracunadev-create/spherex-releases) | AstroTrack · SPHEREx（NASA Space Apps 2026）インストーラーの公開コピー：Windows、macOS、Linux、Android、iPhone 向け PWA。ソースコードは含みません（コードはチームのものです） | Tauri 2 · Capacitor · PWA | **v0.4.2** · SHA-256 チェックサム付きの**7リリース** · インストーラーは未署名で実機では未検証 · NASA/IPAC IRSA のデータ · [ウェブ](https://spherex-planet-x-tau.vercel.app/) · [ダウンロード](https://vladimiracunadev-create.github.io/spherex-releases/) |
| [🗂️ **ChromeOS File Explorer**](https://github.com/vladimiracunadev-create/chromeos-file-explorer) | Windows 11 のエクスプローラーの操作感を持つ Chromebook 用ファイルエクスプローラー: Chrome から PWA としてインストールでき(Linux も `.deb` も不要)、Crostini 向けの `.deb` パッケージとしても入れられる · 独自の履歴を持つタブ、2 ペイン、ごみ箱、ZIP、CLI · コピー、移動、名前変更では既存ファイルを **決して上書きせず**、完全削除も行わない | Tauri 2 · Rust · TypeScript · PWA · Electron 不使用 | **v0.3.0** · **4 リリース** · `SHA256SUMS` 付きの amd64 `.deb` パッケージ · 画面側の **19 テスト** に加えて Rust のテスト · 1 フォルダに 10,000 ファイルがある場合、メモリは 745 MB から 335 MB に減少 · 画面側の CI と `debian:bookworm` での `.deb` パッケージング · MIT · `.deb` のインストールはリポジトリが実機の Chromebook で検証済み |
| [🌐 **Universal Web Research**](https://github.com/vladimiracunadev-create/universal-web-research) | Google に依存しない Web 検索と調査:Mwmbl、Marginalia、自前の SearXNG に問い合わせ、必須のキーはなく、各ソースはページを読んだのか要約のみかを示す · CLI・API・ローカル Web · **独自インデックスと品質測定はまだない** | Python 3.12+ · FastAPI · Typer · Docker | **v0.2.0** · アルファ版。バイナリのないプレリリースとして公開:ソースからインストール · **16 テスト** · CI で実行 · MIT · [landing](https://vladimiracunadev-create.github.io/universal-web-research/) |
| [🖥️ **ChromeOS System Manager**](https://github.com/vladimiracunadev-create/chromeos-system-manager) | Chromebook (Crostini) 上の Debian 向けデスクトップ管理ツール: コンテナの CPU、メモリ、ディスク、プロセス、ネットワーク、パッケージを診断し、確認付きでクリーンアップ · クリーンアップは `uv cache prune` と `pip cache purge` の 2 つだけで、必ず明示的な確認のうえで実行 · ChromeOS には触れず、アンチウイルスでもない | Rust · GTK4 · Electron 不使用 | **v0.1.0** · 初の公開リリース · 9 つのパネル · amd64 と arm64 向けの約 250 KB の `.deb` · コアのテスト 4 件 · サーバーなし、テレメトリーなし · MIT |

<a id="labs"></a>

## 🧪エンジニアリング研究所

| リポジトリ | 何が実証するか |
|---|---|
| [🐳 **Problem-Driven Systems Lab**](https://github.com/vladimiracunadev-create/problem-driven-systems-lab) | **20 実際の問題**(負荷、N+1、再試行嵐、漏れ、モノリス、キャッシュスタンプ、バックプレッシャー、ゼロダウンタイム移行、DLQを忘れた)、高忠実度注入障害で解決**7 スタック**: PHP 8 の·フィードバック·Node.js の使い方·Java 21 の·.NET 8 の特長· **ゴー 1.23** · **ラースト 1.83** · [landing](https://vladimiracunadev-create.github.io/problem-driven-systems-lab/) |
| [📆 **Social Bot Scheduler**](https://github.com/vladimiracunadev-create/social-bot-scheduler) | **v4.12.0** · **20件**source→n8n→receiver オーバーオーバー**18 + DBエンジン** —**19 業務**, 個別にドッカーで監査**8層**監査、出没ガードレール、遮断器、DLQ · **Power BI** 分析：`.pbix` レポート3件、スタースキーマ、DAX メジャー19個 · 読み取り専用の Metabase · [landing](https://vladimiracunadev-create.github.io/social-bot-scheduler/) |
| [🧰 **DevTools Learning Suite**](https://github.com/vladimiracunadev-create/devtools-learning-suite) | 診断、サポート、DevOps、学習、PHP の近代化のための **14 個** の Web マイクロアプリ · 単一ダッシュボード + Hub CLI · Docker または PHP CLI · AI エージェント向けの読み取り専用 MCP サーバー · 3 段階のハードニング: CSRF、レート制限、サプライチェーン走査 · **v4.1.0** · [landing](https://vladimiracunadev-create.github.io/devtools-learning-suite/) |
| [🧪 **Docker Labs**](https://github.com/vladimiracunadev-create/docker-labs) | **12 の実験室**4つのサービスプラットフォーム+自動化`.exe`インストーラーとランチャー· [landing](https://vladimiracunadev-create.github.io/docker-labs/) |
| [🐳 **WSL Labs**](https://github.com/vladimiracunadev-create/wsl-labs) | **12 件**にほんご`wslc`、 ネイティブWSLコンテナエンジン —**Dockerデスクトップなし** · [landing](https://vladimiracunadev-create.github.io/wsl-labs/) |
| [⚡ **Unikernel Labs**](https://github.com/vladimiracunadev-create/unikernel-labs) | 「ドッカーデスクトップユニカネル」: WindowsはWSL2のバックエンドが付いているUnikraft上の制御を、`kraft`電子メール: qEMU· [landing](https://vladimiracunadev-create.github.io/unikernel-labs/) |
| [🧰 **QEMU/KVM Labs**](https://github.com/vladimiracunadev-create/qemu-kvm-labs) | **12 の実験室**QEMU、KVM、libvirt、クラウド・インシット、および`vm-manager`Linux と WSL2 の· [landing](https://vladimiracunadev-create.github.io/qemu-kvm-labs/) |
| [🛡️ **Sandbox Labs**](https://github.com/vladimiracunadev-create/sandbox-labs) | Linux の分離: 宣言されたポリシーの下でサードパーティのコード、ファイル、およびビジネス モデルを実行します。**署名された証拠を発し、実際に適用された制御をします** · **36 件**2つの家族で —15 の技術と 21 の資本市場 —·実験的・教育的宣言、*セキュリティ製品ではない*· [landing](https://vladimiracunadev-create.github.io/sandbox-labs/) |
| [💳 **Universal Payments Engineering Lab**](https://github.com/vladimiracunadev-create/universal-payments-engineering-lab) | **28 支払家族**ローカルの自己表現のデモ: 状態、レジャー、調整、セキュリティ、および実装ガイド· [landing](https://vladimiracunadev-create.github.io/universal-payments-engineering-lab/) |
| [🕹️ **Decentraland Social Arcade**](https://github.com/vladimiracunadev-create/decentraland-social-arcade) | ネイティブ・デカルトランド・ソーシャル3D体験: 1つのMVPとSDK7、ECS、TypeScriptのマルチゲームアーキテクチャ·スペイン語のドキュメント·支払いやテレメトリーなし |
| [☁️ **AWS Projects**](https://github.com/vladimiracunadev-create/proyectos-aws) | Progressive cases where each one adds one AWS service **and** a new GitHub Actions capability · SAA-C03 · DVA-C02 · SOA-C02 coverage · GitLab 側の [proyectos-aws-gitlab](https://gitlab.com/vladimir.acuna.dev-group/proyectos-aws-gitlab) が補完：GitLab CI → AWS の16ケース（A–P） |
| [📊 **Applied Data Analysis Lab**](https://github.com/vladimiracunadev-create/applied-data-analysis-and-assessment-lab) | **v0.11.0** · 実在の公開データを段階的に解く：Pandas・Polars・R・SQL・Excel による **17 事例**、**14 ノートブック**、**20 問題** · 数値結果を相互検証し、データから**結論できない**ことを明示する **772 テスト** · [ノートブック](https://github.com/vladimiracunadev-create/applied-data-analysis-and-assessment-lab/blob/main/docs/cuadernos.md) |

<a id="ai"></a>

## 🤖応用AI

| リポジトリ | 何が実証するか |
|---|---|
| [🤖 **LangGraph RealWorld**](https://github.com/vladimiracunadev-create/langgraph-realworld) | **25/25 操作バックエンド**— 型の状態、条件付きルート、NDJSON ストリーミング、DEMO/LIVE モード、8 セキュリティーレイヤー、SHA-256 チェーンのクラスト |
| [🧭 **Operational AI Agents**](https://github.com/vladimiracunadev-create/operational-ai-agents) | **31 業務委託業者**クロードコードと互換性のあるランタイム:それぞれが完全なミッションを受け取ります。リポジトリの進化、レガシーモダナイゼーション、カリキュラム設計、ポートフォリオの公開、セキュリティの修正、インシデント分析、宣言された契約、人門、および検証可能な証拠· **93 の決定的な楕円** ·82 件のテスト·ゼロ・デプス(stdlibのみ)·リリース·マックオース·ウィンドウズ· [site](https://vladimiracunadev-create.github.io/operational-ai-agents/) |
| [🧠 **MCP + Ollama Local**](https://github.com/vladimiracunadev-create/mcp-ollama-local) | ローカルファーストAIとMCPツールをサンドボックスに· `127.0.0.1`ビーコン·多層信頼のプロフィール·限界について正直に |
| [🧩 **Agentic Plugins Toolkit**](https://github.com/vladimiracunadev-create/agentic-plugins-toolkit) | **6 の有剤のプラグイン**ロードコード、OpenAI/Codex、Copilot、Gemini、MCP に 1 つのソースからインストール可能:`repository-engineering`, `legacy-modernization`, `learning-program-studio`, `product-evolution`, `portfolio-governance`と と と と 、`rootcause-response` · **69 ドリフトなしの生成されたビュー**—各ランタイムは、同じ契約からその形式を受け取ります。·ゼロデプス·リリース·マックオース·ウィンドウズ· [site](https://vladimiracunadev-create.github.io/agentic-plugins-toolkit/) |
| [🧰 **Claude Skills Toolkit**](https://github.com/vladimiracunadev-create/claude-skills-toolkit) | **22 代理スキル**クラウデコード· **セキュリティー**: 12層`security-audit`ログアウト·ケベック·EPSS(エプス)·ツイート·コンテナ·秘密)14段`bitcoin-custody-audit` · **リポジトリゲート**: `pre-commit-guard`, `pre-push-guard`, `yaml-control`, `md-lint-fix`, `python-lint-guard` · **カンファレンス**: `repo-coherence-audit`, `version-bump`, `python-version-control`, `python-deps-pinning` · **ドッカー**: `docker-cleanup`, `docker-compose-doctor` · **ドキュメント**: `md-to-doc` ·ゼロデプス·クロスプラットフォーム |
| [🧰 **Codex Skills Toolkit**](https://github.com/vladimiracunadev-create/codex-skills-toolkit) | **19 代理スキル**Codex: セキュリティとサプライチェーン、プレッライト、機能フロー、レジリエンス、状態、リリースの証拠、Python/YAML/Markdownゲート、バージョン管理、依存関係、ドッカー、ドキュメント·Python 優先· `pnpm` ·リリース·マックオース·ウィンドウズ· [site](https://vladimiracunadev-create.github.io/codex-skills-toolkit/) |
| [📚 **Learning Path Datasets**](https://github.com/vladimiracunadev-create/learning-path-datasets) | 学習プログラムを、出典・ライセンス・評価を備えた JSONL データセットに変換し、ローカルのベクトルストア（厳密な NumPy と Qdrant）も備えます。最初のパック：チリの小学1年、16,386件。**データを準備するだけで、モデルの学習や配布は行いません** · AI の支援で作成され、専門家による人手の確認はありません · コード MIT、データ CC BY-NC-SA 4.0 |
| [🤖 **Operational AI Bots**](https://github.com/vladimiracunadev-create/operational-ai-bots) | シミュレーター付きの **15 個の運用ボット**: 監視、ETL、バックアップ、レポート、ローカルおよび API 経由の AI、LinkedIn、YouTube、WhatsApp、Slack · SQLite のキュー、リトライ、エンドツーエンドの監査 · エンジンは AI、インターネット、Docker、有料サービスなしで動作 · 本番運用、セキュリティ、コストのガイド · **v0.5.0** · **4 リリース** · **110 テスト** · Python 3.11+、依存なし · MIT · [landing](https://vladimiracunadev-create.github.io/operational-ai-bots/) |
| [🔭 **State of Knowledge Observatory**](https://github.com/vladimiracunadev-create/state-of-knowledge-observatory) | 78 の公開リポジトリを、チリのニーズ、求人機会、入札、研究課題と結び付けるフェデレーション型の観測所 · 照合結果はヒューリスティックで、**人によるレビューなしに適格とされる機会は一つもない** · オフラインのレポート · **v0.1.1** · **25 テスト** · 依存ゼロ · **公開リリースはまだなし** · MIT ライセンスを提案中 · [デモレポート](https://vladimiracunadev-create.github.io/state-of-knowledge-observatory/) |

<a id="curricula"></a>

## 📚完全な技術的なカリキュラム

スペイン語のシーケンシャルプログラム、各リポジトリで宣言されたステータスとスコープ。 29プログラムが最大で追加**34,203 クラス**, カウント[a workflow](../.github/workflows/stats.yml)リポジトリ構造やリポジトリで宣言された検証可能なソースから、バッジは週1回更新され、手元では書かれていません。 レッスンのうち \* が付いたものは、リポジトリが宣言しているが、まだ開発中のものです。

🧭 [**Lifelong Learning Ecosystem**](https://github.com/vladimiracunadev-create/lifelong-learning-ecosystem)ビジュアルマップと6つの領域を横断して30の実パスを接続するフェデレーションコンパスです。[accessible offline portal](https://vladimiracunadev-create.github.io/lifelong-learning-ecosystem/); 追加プログラムとしてカウントされません。

| 参加プログラム | レッスン | スコープ |
|---|---:|---|
| [🔢 **Computational Mathematics**](https://github.com/vladimiracunadev-create/computational-mathematics-program) | 360 | 指のカウントから紙を再現· **360 の決定的なデモは CI で検証しました** ·1,080 ノート·489 用語集· [site](https://vladimiracunadev-create.github.io/computational-mathematics-program/) |
| [🏦 **Finance and Banking**](https://github.com/vladimiracunadev-create/finance-and-banking-evolution-program) | 356 | 日 時: 534 分·金融数学とIFRS → クレジット、リスク、バーゼルIII、オープンファイナンス、DLT、安定コイン、およびMICA· **27 件** · **298 試験** · [site](https://vladimiracunadev-create.github.io/finance-and-banking-evolution-program/) |
| [🎮 **GameDev**](https://github.com/vladimiracunadev-create/modern-gamedev-program) | 352 | 数学とC#/C++/GDScript →シェーダー、AI、マルチプレイ、VR/AR·ゴルゴット·ユニバース·ユレアル· **CIで検証された10のGodotラボ**(301件のチェック)· [site](https://vladimiracunadev-create.github.io/modern-gamedev-program/) |
| [🛡️ **Cybersecurity**](https://github.com/vladimiracunadev-create/modern-cybersecurity-program) | 385 | **v1.3.0** · 23 部 · 基礎 → Red Team、DFIR、cloud security、exploit dev、CTF、game security · 22 のラボ · 457 の図解 · **7 つの認定資格** に対応 · オフラインの Android/Web アプリ · PDF マニュアル · CI、Security、Pages は検証済み · [site](https://vladimiracunadev-create.github.io/modern-cybersecurity-program/) |
| [🧑‍💼 **人材選抜**](https://github.com/vladimiracunadev-create/professional-recruitment-learning-path) | 449 | ある職務に人を選抜する方法: 32 ブロックと 8 ステージ · **449 レッスン** のカリキュラム、すべて作成済み · 出典として 1,290 件の著作を記録 · 状況と職種別の 30 ルート · 930 語の用語集 · 121 のシナリオ · 履歴書、面接、職業心理評価と技術評価、公募選考、チリの労働者の権利、交渉、オンボーディング · シミュレーターと図解 · **専門家によるレビューは未実施** · [site](https://vladimiracunadev-create.github.io/professional-recruitment-learning-path/) |
| [📈 **Marketing, Sales, and Growth**](https://github.com/vladimiracunadev-create/marketing-sales-growth-evolution-program) | 336 | 運用定義、測定シート、検証可能なバイブリグラフィー、チリ規制のコンテキストを持つ24部品· **v1.6.0** ·1.29M の言葉·17 のロールベースのパス· [site](https://vladimiracunadev-create.github.io/marketing-sales-growth-evolution-program/) |
| [🏢 **Business Creation**](https://github.com/vladimiracunadev-create/modern-business-creation-program) | 336 | チリの会社を創出し、運営する: 設立、税務当局、運用、危機、出退社を考え、·360 の図·1,251 用語集·1,548ページマニュアル· [site](https://vladimiracunadev-create.github.io/modern-business-creation-program/) |
| [🏛️ **Architecture and Built Environment**](https://github.com/vladimiracunadev-create/architecture-built-environment-learning-program) | 840 | 84 パーツ·60の統合セッション·35 パス·トレーサブルなソース·マークダウン、オフラインリーダー、GitHubページ· [site](https://vladimiracunadev-create.github.io/architecture-built-environment-learning-program/) |
| [🇨🇱 **Chilean School Learning Path**](https://github.com/vladimiracunadev-create/chilean-school-learning-path) | 17,327 | 小学 1 年から高校 4 年まで、選択科目、技術・職業専門課程、青年・成人教育(2,352)、宗教(969)、フランス語(860)、辞書を加える · **4,156 件の統合された教科横断の学習経験** · **4,152 件の学習目標** · MINEDUC の出典 · 未処理の提案はなし、専門家による人手のレビューは未実施 · [site](https://vladimiracunadev-create.github.io/chilean-school-learning-path/) |
| [🧭 **Modern Software Engineering**](https://github.com/vladimiracunadev-create/modern-software-engineering-program) | 612 | 職種別47ルートとケーススタディ32件 · 51 部・8 段·基礎 → 製品・アーキテクチャ・セキュリティ・デベロッパー・SRE・SPEC・AI・マルチエージェント・システム·リポジトリによって宣言される編集状態· [site](https://vladimiracunadev-create.github.io/modern-software-engineering-program/) |
| [🎓 **Pedagogy and Learning Sciences**](https://github.com/vladimiracunadev-create/education-pedagogy-learning-sciences-program) | 336 | 人がどう学ぶかから、教える人をどう育てるかまで · 28 部 · 840 時間 · **各レッスンが証拠の状態と限界を明示** · 初期リテラシー、比較教育方法論、特別な教育ニーズ、共生、文化的多様性、国際的エビデンス · 1,238 語の用語集、364 の図解、72 件の教室活動バンク · 役割別の 18 のキャリアルート · LMS にエクスポート可能 · **v3.1.0** · [site](https://vladimiracunadev-create.github.io/education-pedagogy-learning-sciences-program/) |
| [☁️ **Multi-Cloud**](https://github.com/vladimiracunadev-create/multi-cloud-engineering-program) | 288 | AWS の·リファレンス·ギガシー·クーベルネ·テラフォーム·プレステージ·フィンオプス· **1,288時間** ·JSON 証拠による 288 件のラボ·1,032 個のトレースされたソース·2,884ページ PDFマニュアル· [site](https://vladimiracunadev-create.github.io/multi-cloud-engineering-program/) |
| [🎖️ **Executive Leadership**](https://github.com/vladimiracunadev-create/executive-leadership-founder-program) | 288 | 貴社の第一次成果を保有し、自社をリードし、チーム、KPI/OKR、ファイナンス、製品、リスク、ボード、M&A·24 ケース、96 ラボ、39 テンプレート· [site](https://vladimiracunadev-create.github.io/executive-leadership-founder-program/) |
| [🐍 **Python Data Science**](https://github.com/vladimiracunadev-create/python-data-science-program) | 232 | **v3.12.0** · 全232レッスンに段階的な解説、図483点、用語集1,421語 · 極度、ML+Optuna/SHAP、PyTorch/LLMs/LoRA、MLOps·ネイティブWindowsアプリ + Android APK· [site](https://vladimiracunadev-create.github.io/python-data-science-program/) |
| [🧠 **AI Evolution**](https://github.com/vladimiracunadev-create/artificial-intelligence-evolution-program) | 184 | Symbolic → probabilistic → deep learning → LLMs, RAG, agents, safety, and frontier · **v0.19.0** · **708 notebooks** · **148 foundational papers** · offline Windows, Android, and PWA apps · [site](https://vladimiracunadev-create.github.io/artificial-intelligence-evolution-program/) |
| [🌐 **Comparative Programming**](https://github.com/vladimiracunadev-create/polyglot-programming-labs) | 176 | ひとつのコンセプト**10 の言語**CIで検証 —**1,360 の実装**プラス**1,632 のプログラム**静止言語(COBOL、Fortran、Ada、RPG、MUMPS...)、アトラス**15人の家族で60枚のカード** ·.1.0 の v1.1.0 の· [site](https://vladimiracunadev-create.github.io/polyglot-programming-labs/) |
| [🧩 **Frameworks Compared**](https://github.com/vladimiracunadev-create/framework-ecosystems-labs) | 149 | アダプターなしで、Express、FastAPI、Spring Boot、ASP.NET、Django、Rails、Laravel、React、Vue、Svelte、その他多くの機能が搭載されている、一つの実行可能契約·12 部· **113組クラス** · **205 ISBN/DOI ソース** · [site](https://vladimiracunadev-create.github.io/framework-ecosystems-labs/) |
| [🗄️ **Databases**](https://github.com/vladimiracunadev-create/database-systems-labs) | 74 | **v3.0.0** ·15 部のデータベースエンジニアリング·お電話でのお問い合わせ· **すべてのクレームの検証可能なソース**: ISBN、DOI、または標準の120ソース·27エンジンで解決する同じ場合·306 用語集·150 ピテスト· [site](https://vladimiracunadev-create.github.io/database-systems-labs/) |
| [📐 **Psychometrics and Assessment**](https://github.com/vladimiracunadev-create/psychometrics-and-assessment-program) | 210 | 測定器をどう構築し、採点し、検証し、監査するか · 21 部 · 測定器カード 177 枚のうち 6 枚が実行可能(368 項目) · ✍️ **210/210** 執筆済み · v0.2.0 · ピアレビューなし |
| [⛓️ **Blockchain**](https://github.com/vladimiracunadev-create/blockchain-learning-path) | 66 | **v0.17.1** · from zero to programmable financial infrastructure and on-chain analytics · **91 practices** and **572 tests** · contracts with Foundry (fuzzing and invariants) and Slither static analysis in CI · offline apps verified by opening the binary and counting its contents · [site](https://vladimiracunadev-create.github.io/blockchain-learning-path/) |
| [🧠 **Neural Network Training Labs**](https://github.com/vladimiracunadev-create/neural-network-training-labs) | 31 | 7 モジュール·≈214時間· **93 ノートブック**—31クラス、31の学生バージョン、31のソリューション·実際のパブリックデータに関する質問、ビジュアルマップ、慣行、評価·ピートーチ· [study site](https://vladimiracunadev-create.github.io/neural-network-training-labs/) |
| [🕹️ **Machine Operator**](https://github.com/vladimiracunadev-create/machine-operator-program) | 451 | **41 トレーニングモジュール**、機械ごとの1· **502 h 15 分** ·システムの制御、物理、安全、およびクラスごとのソースとのシミュレーション設計·※実行可能シミュレータは未だ、その方法が宣言されていない* |
| [🌌 **天文学・天体物理学・宇宙科学・航空宇宙工学**](https://github.com/vladimiracunadev-create/astronomy-astrophysics-space-sciences-aerospace-engineering-learning-program) | 2,077 | 職業ルート24本 · **集計対象に含む：**12領域・133ブロックにわたる2,077クラス。すべて本文執筆済みで、状態はE0のままです（専門分野のレビューと著者の承認待ち）。10のミッションワークショップと、NASA/JPL のデータを使った23の太陽系シミュレーターを含みます。独立した学習プログラムであり、職業資格ではありません · [サイト](https://vladimiracunadev-create.github.io/astronomy-astrophysics-space-sciences-aerospace-engineering-learning-program/)。 |
| [🧠 **統合心理学**](https://github.com/vladimiracunadev-create/integral-psychology-program) | 2,104\* | 17 ブロック · 116 モジュール · 16 ルート · 事例、ラボ、用語集 · **1,200 レッスンに学習ガイド** (AI の支援で作成)があり、904 レッスンはタイトルのみ · 出典は確認中 · 専門家によるレビューなし |
| [📐 **偶然と不確実性の数学**](https://github.com/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program) | 2,743\* | 108 ブロック · **5 レッスンが作成済み** で、2,738 枚のカードが未完成 · 20 のラボ · 20 の notebook · 50 の法域 · v0.1.0 · 専門家によるレビューなし |
| [⚖️ **法学と法実務**](https://github.com/vladimiracunadev-create/integral-legal-studies-program) | 2,015\* | チリ · 9 ブロックに 95 モジュール · 役割別の 47 ルート · 会議と審理 418 件を目録化 · 3,273 語と 590 の表現の用語集 · **執筆済みのレッスンは現時点で一つもなく、すべて計画中として掲載** · [site](https://vladimiracunadev-create.github.io/integral-legal-studies-program/) |
| [📚 **書籍と編集**](https://github.com/vladimiracunadev-create/writing-publishing-and-editorial-program) | 1,097\* | 50 部 · 57 の役割 · 29 ルート · 3 つのアトラス · v0.1.0 · 現時点では **各レッスンが学習カード** であり、独自の内容は開発中 · 専門家によるレビューなし |
| [🏛️ **クリオダイナミクスと社会システム**](https://github.com/vladimiracunadev-create/cliodynamics-and-social-systems-program) | 120 | 16 ブロック · CI で検証された 16 の Python ラボ · レッスンごとに証拠を明示 · 計量歴史学、人口学、シミュレーション · チリとラテンアメリカからの視点 · ピアレビューなし |
| [🎓 **AI で研究を学ぶ**](https://github.com/vladimiracunadev-create/ai-augmented-learning-and-research-program) | 209 | 44 ブロック · 788 時間 · AI を補助として使う方法、出典、データ、執筆、公開 · 解答付きの演習と SVG の図 · [site](https://vladimiracunadev-create.github.io/ai-augmented-learning-and-research-program/) |

\* **宣言済みだが、まだすべては作成されていないレッスン。** この 4 つのプログラムはリポジトリが宣言するレッスンを合計したものですが、その大半は現時点ではまだカードです: 統合心理学は 2,104 件中 1,200 件に学習ガイドがあり、偶然の数学は 2,743 件中 5 件、法学は 2,015 件中 0 件、書籍と編集は 1,097 件中 0 件です。34,203 レッスンのうち **6,754** レッスンは宣言済みで開発中であり、残りは執筆済みです。

📖 [**Nobel Knowledge Program**](https://github.com/vladimiracunadev-create/nobel-knowledge-program) は、ノーベル賞の各受賞者についての教育用百科事典(1901 年から 2026 年までの 688 回、受賞者 1,028 人、6 分野)で、受賞者ごとに 20 単位のファイルがあります: 現在、伝記 150 件とファイル 151 件が執筆済みです。単位がレッスンではなくファイルであるため、**レッスン数には含めません**。

<a id="science"></a>

## 🔬科学コンピューティング

| リポジトリ | 何が実証するか |
|---|---|
| [🧬 **Human Genome Labs**](https://github.com/vladimiracunadev-create/human-genome-labs) | 再現性ゲノムプラットフォーム:タイプ`ScientificResult<T>`契約、FASTA/GFF3/VCF、モジュールと**明示的な成熟度と証拠**. 放射性正直: *それは臨床診断を実行しません*· [site](https://vladimiracunadev-create.github.io/human-genome-labs/) |

<a id="forks"></a>

## 🍴 サードパーティプロジェクトのフォーク (79)

このアカウントに保管している他者のプロジェクトのフォークです。**自作ではありません**。功績は元の作者にあり、このプロフィールのどの数値にも含めません。各説明は元プロジェクトが自ら宣言している内容の要約であり、サポート、監査、自身の本番運用経験を意味するものではありません。説明は元プロジェクトに基づく · 2026-11-09。 後から追加したフォークの説明は、2026-12-22 時点の元プロジェクトに基づきます。

### 🤖 コーディングエージェントとエージェントフレームワーク (20)

| フォーク | 元プロジェクト | 言語 | 概要 |
|---|---|---|---|
| [**OpenHands**](https://github.com/vladimiracunadev-create/OpenHands) | [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | TypeScript | AI駆動のソフトウェア開発のためのエージェントプラットフォーム |
| [**cline**](https://github.com/vladimiracunadev-create/cline) | [cline/cline](https://github.com/cline/cline) | TypeScript | SDK・IDE拡張・CLIとして使える自律型コーディングエージェント |
| [**opencode**](https://github.com/vladimiracunadev-create/opencode) | [anomalyco/opencode](https://github.com/anomalyco/opencode) | TypeScript | オープンソースのコーディングエージェント |
| [**qwen-code**](https://github.com/vladimiracunadev-create/qwen-code) | [QwenLM/qwen-code](https://github.com/QwenLM/qwen-code) | TypeScript | ターミナル向けオープンソースAIコーディングエージェント |
| [**goose**](https://github.com/vladimiracunadev-create/goose) | [aaif-goose/goose](https://github.com/aaif-goose/goose) | Rust | 任意のLLMでコードのインストール・実行・編集・テストを行う拡張可能なエージェント |
| [**pi**](https://github.com/vladimiracunadev-create/pi) | [earendil-works/pi](https://github.com/earendil-works/pi) | TypeScript | エージェントツールキット：統合LLM API、エージェントループ、TUI、コーディングCLI |
| [**hermes-agent**](https://github.com/vladimiracunadev-create/hermes-agent) | [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | Python | あなたとともに成長するエージェント（NousResearch） |
| [**deepagents**](https://github.com/vladimiracunadev-create/deepagents) | [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) | Python | 「電池付き」のエージェントハーネス（LangChain） |
| [**crewAI**](https://github.com/vladimiracunadev-create/crewAI) | [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | Python | 役割を持つ自律エージェントを統率するフレームワーク |
| [**agent-framework**](https://github.com/vladimiracunadev-create/agent-framework) | [microsoft/agent-framework](https://github.com/microsoft/agent-framework) | Python | Pythonと.NETでエージェントやマルチエージェントのワークフローを構築・展開するMicrosoftのフレームワーク |
| [**deepseek-harness**](https://github.com/vladimiracunadev-create/deepseek-harness) | [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) | TypeScript | すべてがプラグインのDeepSeekエージェントハーネス |
| [**agent-orchestrator**](https://github.com/vladimiracunadev-create/agent-orchestrator) | [OrchestratorInc/agent-orchestrator](https://github.com/OrchestratorInc/agent-orchestrator) | Go | エージェント群をタスクからマージ済みPRまで計画・実行・監督 |
| [**orca**](https://github.com/vladimiracunadev-create/orca) | [stablyai/orca](https://github.com/stablyai/orca) | TypeScript | コーディングエージェント群を扱うワークスペース（デスクトップ・モバイル・リモート） |
| [**kander**](https://github.com/vladimiracunadev-create/kander) | [dualface/kander](https://github.com/dualface/kander) | Go | 分離したgit worktreeとレビュアーエージェントでコーディングエージェントを調整するカンバン |
| [**OpenBot**](https://github.com/vladimiracunadev-create/OpenBot) | [CopilotKit/OpenBot](https://github.com/CopilotKit/OpenBot) | TypeScript | 各自が専用コンピュータを持つAI同僚。すべての操作は事前に決定され、事後に記録される |
| [**browser-use**](https://github.com/vladimiracunadev-create/browser-use) | [browser-use/browser-use](https://github.com/browser-use/browser-use) | Python | ブラウザを操作するAIエージェント向けPythonライブラリ |
| [**agent-desktop**](https://github.com/vladimiracunadev-create/agent-desktop) | [vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop) | Rust | AIエージェント向けのcomputer use CLI |
| [**treg**](https://github.com/vladimiracunadev-create/treg) | [superdesigndev/treg](https://github.com/superdesigndev/treg) | Python | 「エージェントツール版OpenRouter」 |
| [**nod**](https://github.com/vladimiracunadev-create/nod) | [n8n-io/nod](https://github.com/n8n-io/nod) | TypeScript | 専用のコンピューターを持つオープンソースの個人エージェント：請求書の督促、通話の準備、実在サイトでの試用解約を行い、実行前に確認を取る |
| [**FreeHand**](https://github.com/vladimiracunadev-create/FreeHand) | [microsoft/FreeHand](https://github.com/microsoft/FreeHand) | Python | 事前に定めたワークフローを持たないエージェントハーネス: 進む道筋をフロンティアモデルに決めさせる(Microsoft) |

### 🧩 エージェント向けスキル・プラグイン・ワークフロー (13)

| フォーク | 元プロジェクト | 言語 | 概要 |
|---|---|---|---|
| [**claude-plugins-official**](https://github.com/vladimiracunadev-create/claude-plugins-official) | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | Python | Anthropicが管理する高品質なClaude Codeプラグインの公式ディレクトリ |
| [**agentic-awesome-skills**](https://github.com/vladimiracunadev-create/agentic-awesome-skills) | [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | Python | 大規模なagenticスキルのカタログを発見・選択・検証するローカルコントロールプレーン（CLI、ローカルMCP、プラグイン） |
| [**claude-review-all**](https://github.com/vladimiracunadev-create/claude-review-all) | [ncoevoet/claude-review-all](https://github.com/ncoevoet/claude-review-all) | Python | Claude Code向けマルチエージェントコードレビュー |
| [**blender-skills**](https://github.com/vladimiracunadev-create/blender-skills) | [arjun988/blender-skills](https://github.com/arjun988/blender-skills) | TypeScript | コーディングエージェント向けのBlender専門スキル（MCPベースのパイプライン） |
| [**diagram-design**](https://github.com/vladimiracunadev-create/diagram-design) | [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | HTML | コーディングエージェント向けのエディトリアル図解デザイン（HTML + SVG） |
| [**elephant-goldfish-model**](https://github.com/vladimiracunadev-create/elephant-goldfish-model) | [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | Python | AIエージェントでソフトウェアを設計・レビューするためのGoogleのオープンスキル |
| [**Claude-Code-Game-Studios**](https://github.com/vladimiracunadev-create/Claude-Code-Game-Studios) | [Donchitos/Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios) | Shell | Claude Codeを連携するエージェントのゲームスタジオに変える |
| [**headcount**](https://github.com/vladimiracunadev-create/headcount) | [cbrock84/headcount](https://github.com/cbrock84/headcount) | Markdown | 会社のように構成したエージェント組織：部門とインストール可能なスキル |
| [**agentic-qe**](https://github.com/vladimiracunadev-create/agentic-qe) | [proffesor-for-testing/agentic-qe](https://github.com/proffesor-for-testing/agentic-qe) | TypeScript | ソフトウェアのライフサイクル全体をエージェントとスキルで支えるオープンなQA/QEプラットフォーム |
| [**OpenExecutive**](https://github.com/vladimiracunadev-create/OpenExecutive) | [SenteLabsAI/OpenExecutive](https://github.com/SenteLabsAI/OpenExecutive) | Python | 仮想の経営チーム：8つの専門Claudeエージェントが支える一人の経営者像 |
| [**n8n-mcp**](https://github.com/vladimiracunadev-create/n8n-mcp) | [czlonkowski/n8n-mcp](https://github.com/czlonkowski/n8n-mcp) | TypeScript | Claude・Cursor・Windsurfにn8nワークフローを構築させるMCPサーバー |
| [**n8n**](https://github.com/vladimiracunadev-create/n8n) | [n8n-io/n8n](https://github.com/n8n-io/n8n) | TypeScript | AI をネイティブに備えたワークフロー自動化プラットフォーム：ビジュアル構築または独自コード、400 以上の連携 |
| [**fast-anything**](https://github.com/vladimiracunadev-create/fast-anything) | [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) | Rust | Python・Node・Ruby アプリをプロファイルし、遅い関数をコーディングエージェントで移植して、挙動が同じことを証明 |

### 🛡️ セキュリティとソフトウェア解析 (17)

| フォーク | 元プロジェクト | 言語 | 概要 |
|---|---|---|---|
| [**raptor**](https://github.com/vladimiracunadev-create/raptor) | [gadievron/raptor](https://github.com/gadievron/raptor) | Python | Claude Codeを攻撃・防御の両面を担うセキュリティエージェントに変える |
| [**Cybersecurity-Projects**](https://github.com/vladimiracunadev-create/Cybersecurity-Projects) | [CarterPerez-dev/Cybersecurity-Projects](https://github.com/CarterPerez-dev/Cybersecurity-Projects) | Go | 初級から上級までの70のサイバーセキュリティプロジェクト |
| [**SkillSpector**](https://github.com/vladimiracunadev-create/SkillSpector) | [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | Python | エージェントスキル向けNVIDIAのセキュリティスキャナ（プロンプトインジェクション、情報流出、サプライチェーン） |
| [**Anthropic-Cybersecurity-Skills**](https://github.com/vladimiracunadev-create/Anthropic-Cybersecurity-Skills) | [mukul975/Anthropic-Cybersecurity-Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills) | Python | MITRE ATT&CK、NIST CSFなどに対応付けたエージェント向けサイバーセキュリティスキル数百件 |
| [**security-audit-skill**](https://github.com/vladimiracunadev-create/security-audit-skill) | [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | JavaScript | 独立検証された所見を伴う多段階セキュリティ監査のためのCloudflareのスキル |
| [**siteone-crawler**](https://github.com/vladimiracunadev-create/siteone-crawler) | [janreges/siteone-crawler](https://github.com/janreges/siteone-crawler) | Rust | SEO・セキュリティ・アクセシビリティ・性能のためのWebサイトクローラー兼アナライザー |
| [**rea**](https://github.com/vladimiracunadev-create/rea) | [morluto/rea](https://github.com/morluto/rea) | TypeScript | エージェントによるリバースエンジニアリング。アプリの挙動からネイティブバイナリまで |
| [**craft-anything**](https://github.com/vladimiracunadev-create/craft-anything) | [storytold/craft-anything](https://github.com/storytold/craft-anything) | Rust | あらゆるソフトウェアの仕組みを理解し、自分のものを作る |
| [**ARTEX**](https://github.com/vladimiracunadev-create/ARTEX) | [BaaRai/ARTEX](https://github.com/BaaRai/ARTEX) | Go | AI による自律型ペネトレーションテストシステム（英訳版。元：Autumn-27/ARTEX、AGPL-3.0） |
| [**ghidra**](https://github.com/vladimiracunadev-create/ghidra) | [NationalSecurityAgency/ghidra](https://github.com/NationalSecurityAgency/ghidra) | Java | ソフトウェアリバースエンジニアリング（SRE）フレームワーク |
| [**ScopeSentry**](https://github.com/vladimiracunadev-create/ScopeSentry) | [Autumn-27/ScopeSentry](https://github.com/Autumn-27/ScopeSentry) | Go | サイバー空間のマッピング：サブドメイン列挙、ポートスキャン、機密情報の発見、脆弱性スキャン、分散ノード |
| [**open-code-review**](https://github.com/vladimiracunadev-create/open-code-review) | [alibaba/open-code-review](https://github.com/alibaba/open-code-review) | Go | ハイブリッド型コードレビュー（Alibaba）：決定的パイプラインと LLM エージェントによる行単位の的確なコメント |
| [**jmeter**](https://github.com/vladimiracunadev-create/jmeter) | [apache/jmeter](https://github.com/apache/jmeter) | Java | Apache JMeter：サービスの負荷テストと性能測定 |
| [**codex-security**](https://github.com/vladimiracunadev-create/codex-security) | [openai/codex-security](https://github.com/openai/codex-security) | TypeScript | 脆弱性の発見・検証・修正を行う OpenAI の CLI と TypeScript SDK |
| [**cvelistV5**](https://github.com/vladimiracunadev-create/cvelistV5) | [CVEProject/cvelistV5](https://github.com/CVEProject/cvelistV5) | JSON | CVE JSON 5 形式による公式 CVE リストのキャッシュ |
| [**Shuffle**](https://github.com/vladimiracunadev-create/Shuffle) | [Shuffle/Shuffle](https://github.com/Shuffle/Shuffle) | JavaScript | 共同作業とリソースの共有に重点を置いた、汎用のセキュリティ自動化プラットフォーム |
| [**wazuh**](https://github.com/vladimiracunadev-create/wazuh) | [wazuh/wazuh](https://github.com/wazuh/wazuh) | C++ | オープンソースのセキュリティプラットフォーム: エンドポイントとクラウドのワークロード向けに XDR と SIEM を統合 |

### 🧠 AIモデルとインフラ (8)

| フォーク | 元プロジェクト | 言語 | 概要 |
|---|---|---|---|
| [**marin**](https://github.com/vladimiracunadev-create/marin) | [marin-community/marin](https://github.com/marin-community/marin) | Python | 基盤モデルの研究開発のためのオープンなフレームワーク |
| [**prime-rl**](https://github.com/vladimiracunadev-create/prime-rl) | [PrimeIntellect-ai/prime-rl](https://github.com/PrimeIntellect-ai/prime-rl) | Python | 大規模なエージェント型強化学習トレーニング |
| [**Olmo-core**](https://github.com/vladimiracunadev-create/Olmo-core) | [allenai/Olmo-core](https://github.com/allenai/Olmo-core) | Python | OLMoエコシステム向けのPyTorch構成要素 |
| [**DeepInfer**](https://github.com/vladimiracunadev-create/DeepInfer) | [deepseek-ai/DeepInfer](https://github.com/deepseek-ai/DeepInfer) | Python | DeepSeekモデル向けの高性能・大規模推論フレームワーク |
| [**heretic**](https://github.com/vladimiracunadev-create/heretic) | [p-e-w/heretic](https://github.com/p-e-w/heretic) | Python | 再学習なしで言語モデルを改変（検閲、迎合など） |
| [**freellmapi**](https://github.com/vladimiracunadev-create/freellmapi) | [tashfeenahmed/freellmapi](https://github.com/tashfeenahmed/freellmapi) | TypeScript | OpenAI 互換の単一 /v1 エンドポイントで、数十の無料 LLM プロバイダーをスマートにルーティング |
| [**PixelRAG**](https://github.com/vladimiracunadev-create/PixelRAG) | [StarTrail-org/PixelRAG](https://github.com/StarTrail-org/PixelRAG) | Python | Web の HTML 解析に代わる、ピクセルネイティブな検索 |
| [**MiniCPM-V**](https://github.com/vladimiracunadev-create/MiniCPM-V) | [OpenBMB/MiniCPM-V](https://github.com/OpenBMB/MiniCPM-V) | Python | ローカルデバイス上で見て、聞いて、対話するためのマルチモーダルモデル(OpenBMB) |

### 🏢 企業経営とプラットフォーム (9)

| フォーク | 元プロジェクト | 言語 | 概要 |
|---|---|---|---|
| [**erpnext**](https://github.com/vladimiracunadev-create/erpnext) | [frappe/erpnext](https://github.com/frappe/erpnext) | Python | 自由なオープンソースERP |
| [**odoo**](https://github.com/vladimiracunadev-create/odoo) | [odoo/odoo](https://github.com/odoo/odoo) | Python | オープンソースの業務アプリ |
| [**mautic**](https://github.com/vladimiracunadev-create/mautic) | [mautic/mautic](https://github.com/mautic/mautic) | PHP | オープンソースのマーケティングオートメーション |
| [**crm**](https://github.com/vladimiracunadev-create/crm) | [trycompai/crm](https://github.com/trycompai/crm) | TypeScript | AIエージェント向けに設計されたオープンソースCRM（Comp AI） |
| [**harness**](https://github.com/vladimiracunadev-create/harness) | [harness/harness](https://github.com/harness/harness) | Go | ソース管理・CI/CD・環境・アーティファクトレジストリを備えたエンドツーエンドの開発プラットフォーム |
| [**traccar**](https://github.com/vladimiracunadev-create/traccar) | [traccar/traccar](https://github.com/traccar/traccar) | Java | オープンソースのGPS追跡プラットフォーム。200以上のデバイスプロトコルに対応 |
| [**dbeaver**](https://github.com/vladimiracunadev-create/dbeaver) | [dbeaver/dbeaver](https://github.com/dbeaver/dbeaver) | Java | オープンソースの汎用データベースツール兼 SQL クライアント |
| [**hrms**](https://github.com/vladimiracunadev-create/hrms) | [frappe/hrms](https://github.com/frappe/hrms) | Python | オープンソースの人事・給与ソフトウェア(Frappe) |
| [**Resume-Matcher**](https://github.com/vladimiracunadev-create/Resume-Matcher) | [srbhr/Resume-Matcher](https://github.com/srbhr/Resume-Matcher) | Python | 100 以上の言語モデルに対応し、履歴書、PDF、カバーレターをローカルで作成する AI ハーネス |

### 🔎 検索と汎用ツール (5)

| フォーク | 元プロジェクト | 言語 | 概要 |
|---|---|---|---|
| [**MarginaliaSearch**](https://github.com/vladimiracunadev-create/MarginaliaSearch) | [MarginaliaSearch/MarginaliaSearch](https://github.com/MarginaliaSearch/MarginaliaSearch) | Java | テキスト中心のサイトのためのインターネット検索エンジン: 小さく、古く、風変わりなウェブをインデックス化 |
| [**mwmbl**](https://github.com/vladimiracunadev-create/mwmbl) | [mwmbl/mwmbl](https://github.com/mwmbl/mwmbl) | Python | オープンソースで非営利のウェブ検索エンジン |
| [**searxng**](https://github.com/vladimiracunadev-create/searxng) | [searxng/searxng](https://github.com/searxng/searxng) | Python | 複数の検索サービスやデータベースの結果をまとめる、フリーのメタ検索エンジン |
| [**doublecmd**](https://github.com/vladimiracunadev-create/doublecmd) | [doublecmd/doublecmd](https://github.com/doublecmd/doublecmd) | Pascal | 2 つのペインを左右に並べて表示する、フリーでクロスプラットフォームのファイルマネージャー |
| [**obs-studio**](https://github.com/vladimiracunadev-create/obs-studio) | [obsproject/obs-studio](https://github.com/obsproject/obs-studio) | C | ライブ配信と画面録画のためのフリーソフトウェア |

### 🎓 教育とリファレンス (7)

| フォーク | 元プロジェクト | 言語 | 概要 |
|---|---|---|---|
| [**computer-science**](https://github.com/vladimiracunadev-create/computer-science) | [ossu/computer-science](https://github.com/ossu/computer-science) | HTML | コンピュータサイエンスの無料独学パス（OSSU） |
| [**math**](https://github.com/vladimiracunadev-create/math) | [ossu/math](https://github.com/ossu/math) | — | 数学の無料独学パス（OSSU） |
| [**manim**](https://github.com/vladimiracunadev-create/manim) | [ManimCommunity/manim](https://github.com/ManimCommunity/manim) | Python | 数学アニメーション用のコミュニティ製Pythonフレームワーク |
| [**asm-atari-2600**](https://github.com/vladimiracunadev-create/asm-atari-2600) | [johnidm/asm-atari-2600](https://github.com/johnidm/asm-atari-2600) | Assembly | Atari 2600ゲームのアセンブリ版サンプルソース |
| [**SPHEREX**](https://github.com/vladimiracunadev-create/SPHEREX) | [mauriciovalenzuela742/SPHEREX](https://github.com/mauriciovalenzuela742/SPHEREX) | Jupyter Notebook | NASA Space Apps 2026 ハッカソン（課題 Planet X and SPHEREx）のチームリポジトリ。6人のプロジェクト |
| [**SpacePixels**](https://github.com/vladimiracunadev-create/SpacePixels) | [ppissias/SpacePixels](https://github.com/ppissias/SpacePixels) | Java | 小惑星、彗星、人工衛星、移動天体を検出するための天文 FITS 画像解析 |
| [**moodle**](https://github.com/vladimiracunadev-create/moodle) | [moodle/moodle](https://github.com/moodle/moodle) | PHP | オープンソースの学習プラットフォーム |
