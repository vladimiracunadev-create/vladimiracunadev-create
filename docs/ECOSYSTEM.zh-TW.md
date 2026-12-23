# 🗂️ 生態系統：產品、實驗室、應用 AI、課程與科學運算

[← 返回檔案](../README.zh-TW.md)

**🌐** [Español](ECOSYSTEM.md) · [English](ECOSYSTEM.en.md) · [Português](ECOSYSTEM.pt.md) · [Italiano](ECOSYSTEM.it.md) · [Français](ECOSYSTEM.fr.md) · [简体中文](ECOSYSTEM.zh.md) · **繁體中文** · [日本語](ECOSYSTEM.ja.md) · [한국어](ECOSYSTEM.ko.md) · [Türkçe](ECOSYSTEM.tr.md) · [Русский](ECOSYSTEM.ru.md) · [Tiếng Việt](ECOSYSTEM.vi.md) · [ไทย](ECOSYSTEM.th.md) · [Deutsch](ECOSYSTEM.de.md) · [Українська](ECOSYSTEM.uk.md) · [Polski](ECOSYSTEM.pl.md) · [العربية](ECOSYSTEM.ar.md) · [فارسی](ECOSYSTEM.fa.md) · [Bahasa Indonesia](ECOSYSTEM.id.md) · [Nederlands](ECOSYSTEM.nl.md) · [हिन्दी](ECOSYSTEM.hi.md) · [Ελληνικά](ECOSYSTEM.el.md)

本檔案的實作成果集中在獨立文件中：可下載安裝的軟體、工程實驗室、應用 AI、完整技術課程與科學運算，以及帳號中每個第三方專案 fork 的說明。

<a id="products"></a>

## 📦具有實際分佈的產品

軟體被下載,安裝,使用——不僅被克隆.

| 產品 | 是什麼來著? | 堆疊 | 交付 |
|---|---|---|---|
| [🔍 **RootCause Windows**](https://github.com/vladimiracunadev-create/rootcause-windows-inspector) | 網路安全法證:每一次異常的資源扭曲,都可能是威脅的第一個跡象. 先診斷,後干預 | 鏽🦀 ·ETW/WPR 電子資料交換系統 | **v0.19.0** · **16次釋出** · **5個版本**: 圖形介面·可移植·國家學習水平·電殼·VS 程式碼· [landing](https://vladimiracunadev-create.github.io/rootcause-windows-inspector/) |
| [📱 **RootCause Mobile**](https://github.com/vladimiracunadev-create/rootcause-mobile-inspector) | 移動兄弟:一個法證感測器,將每個應用程式與自己進行比較,標出跟蹤器的旗子,並將所授予的許可與僅要求的許可分開。 | 小蝶 , 蝶 , 蝶 , 蝶 , 蝶 , 蝶·科特林語Name·輕取 | **v0.8.0** ·可核查的Android APK·5種語言· **零遙測** · [landing](https://vladimiracunadev-create.github.io/rootcause-mobile-inspector/) |
| [🍎 **RootCause macOS**](https://github.com/vladimiracunadev-create/rootcause-macos-inspector) | macOS 版 :`launchd`持續、守門、SIP、FileVault、XProtect、TCC許可權、簽名程序和網路鄰居——每個表面都對照已知的良好狀態檢查 | 鏽🦀 ·macOS 13+ 常規 | **v0.1.0** ·首次釋出·阿帕奇-2.0 維基月球線上解說-阿帕奇-2.0· [landing](https://vladimiracunadev-create.github.io/rootcause-macos-inspector/) |
| [🐧 **RootCause Linux**](https://github.com/vladimiracunadev-create/rootcause-linux-inspector) | Linux 工作站唯讀、單次快照（snapshot）診斷感測器：CPU、記憶體、根磁碟、可見行程數與網路計數器 · **3 條規則**：`cpu-pressure`、`memory-pressure`、`storage-pressure` · 宣告式涵蓋範圍：明確說明哪些面**無法**檢查 · **不**偵測持續化、檔案完整性或核心面 | 標準 Python · Tk · 零依賴 | **v0.1.0** · **alpha** 狀態：發布皆為 *prerelease* · **37 項測試** · CI 全綠，**6 個 job** · JSON 證據，附版本化契約 `schema_version 0.1` · CLI + GUI · 零網路 · 零權限 · 實機驗證待完成 · 無原生安裝包（沒有 `.deb`、AppImage 或二進位） · 產物未簽章 · [landing](https://vladimiracunadev-create.github.io/rootcause-linux-inspector/) |
| [🧪 **RootCause ChromeOS**](https://github.com/vladimiracunadev-create/rootcause-chromeos-inspector) | Chromebook 的本機取證感測器：量測 CPU、記憶體壓力與磁碟容量，並在畫面上宣告每一個**無法**檢查的面 · 輔助決策的感測器，**不是防毒軟體**：不刪除、不封鎖任何東西 | JavaScript · MV3 擴充功能 · 零依賴 | **v0.3.0** 已在儲存庫中 · **2 releases** · 最新已發布的是 `v0.2.0` · **4 種型態** 可在 Chromebook 上執行:MV3 擴充功能、可安裝的 Web 應用、Android APK 與用於 Crostini 的 `.deb` 套件;容器類型態會在每份報告中如實宣告,且絕不給出無異常的結論 · 以 `node:test` 撰寫的 **71 項測試** · Node 20/22/24 上的 CI · ES/EN 面板 · 淺色/深色主題 · 附 SHA-256 指紋的 JSON 匯出 · CI 中驗證的零遙測 · Apache-2.0 · **尚未在實體 Chromebook 上驗證** · **未上架 Chrome Web Store** · [landing](https://vladimiracunadev-create.github.io/rootcause-chromeos-inspector/) |
| [🖥️ **RootCause Server**](https://github.com/vladimiracunadev-create/rootcause-server) | 伺服器兄弟關係:將沒有單一日誌所看到的東西聯絡起來——曝光的表面、訪問的嘗試、給予同一地址的會話、關鍵檔案完整性和感測器的沉默——並將其變成一個可操作的句子 | 鏽🦀 ·視窗·連結·macOS 系統 | **v0.2.0** · **18 第 條**證據和記錄·從未單獨執行動作·本地控制檯, 不含網路依賴性· **目前尚未釋出** · [landing](https://vladimiracunadev-create.github.io/rootcause-server/) |
| [🌐 **RootCause Web**](https://github.com/vladimiracunadev-create/rootcause-web-inspector) | 瀏覽器法證感測器: cookie, 電子郵件會話, 擴充套件, 下載, 許可權, 以及模模擬實視窗的頁面 | Java 指令碼·MV3 擴充套件 | **v0.2.0** ·目前尚未釋出·面板開口`127.0.0.1` ·零依賴關係·在 CI 中驗證的零遙測· [landing](https://vladimiracunadev-create.github.io/rootcause-web-inspector/) |
| [₿ **RootCause Bitcoin Defense**](https://github.com/vladimiracunadev-create/rootcause-bitcoin-defense) | 僅監視Bitcoin監管的辯護:盤點每把鑰匙的來源,用公佈的警告進行交叉核對,用證據解釋根源 | Java 指令碼·視窗應用程式·本地面板 | **v0.3.0** · **2次釋出** ·零依賴關係·永遠不要要求種子·已核實的 CI· [landing](https://vladimiracunadev-create.github.io/rootcause-bitcoin-defense/) |
| [⛓️ **RootCause Blockchain Security**](https://github.com/vladimiracunadev-create/rootcause-blockchain-security) | 多鏈只監視控制檯:庫存合同、代理、甲骨文、橋樑、治理和依賴性,生成根源執行本 | Java 指令碼·視窗應用程式·本地面板 | **v0.3.0**儲存器中·已釋出發行 :`v0.1.0` ·零依賴關係·從未要求私鑰·已核實的 CI· [landing](https://vladimiracunadev-create.github.io/rootcause-blockchain-security/) |
| [📷 **RootCause QR Inspector**](https://github.com/vladimiracunadev-create/rootcause-qr-inspector) | 用於檢查 QR 程式碼的本地Android app 操作前: 解釋 28 個訊號, 將事實與假說區分開來, 並輸出被編輯的證據 | 小蝶 , 蝶 , 蝶 , 蝶 , 蝶 , 蝶·達特 | **v0.2.0** · **6次釋出** · **163次測試** ·已出版的Android APK·可核查的SHA-256·APK 成套技術簽名;商業/儲存簽名正在進行·零遙測· [landing](https://vladimiracunadev-create.github.io/rootcause-qr-inspector/) |
| [🏢 **Empresa Operativa Chile**](https://github.com/vladimiracunadev-create/empresa-operativa-chile) | 將註冊前的證券交易指南改為每月關閉:附有證據的註冊、增值稅結轉、F29草案、不可改變的關閉和審計記錄。 每一個規則都指向它的官方來源 | Java 指令碼·鏽·太平洋婦女協會 | **v1.8.0** ·機器人·視窗·瀏覽器· **230次試驗** · **0個生產依賴** ·零遙測· [landing](https://vladimiracunadev-create.github.io/empresa-operativa-chile/) |
| [🔍 **Universal Code Scanner**](https://github.com/vladimiracunadev-create/universal-code-scanner) | QR 和條碼讀取器**行動前的翻譯**: 16個本地URL風險訊號並明確確認 | 小蝶 , 蝶 , 蝶 , 蝶 , 蝶 , 蝶·達特 | **v1.1.0** ·機器人·iOS 系統·macOS 系統·太平洋婦女協會·加密歷史**AES-256-GCM 導彈** · [landing](https://vladimiracunadev-create.github.io/universal-code-scanner/) |
| [🗄️ **GabySQL**](https://github.com/vladimiracunadev-create/gabysql) | 嵌入式資料庫:單`.db`檔案, WAL, 基於成本的最佳化器, HTTP/ JSON API | 鏽🦀 | 視窗·macOS 系統·連結· [landing](https://vladimiracunadev-create.github.io/gabysql/) |
| [🤖 **Automa PC**](https://github.com/vladimiracunadev-create/automa-pc) | 本地管絃樂器:JSON 流出開啟真實視窗,與 DOM 互動,留下證據 | 蟒蛇·劇作家·pywebview 頁面檢視 | **v0.3.0** · **27個流動** ·已公佈和可核查的安裝器· [landing](https://vladimiracunadev-create.github.io/automa-pc/) |
| [🏭 **AI Dataset Foundry**](https://github.com/vladimiracunadev-create/ai-dataset-foundry) | 本地第一工廠,將PDF、Word、Web、Git、JSON和CSV轉化為可審計的資料集,用於預訓、微調、RAG和評價 | 蟒蛇 | **v0.2.0** ·Windows + 離線Android 軟體·首次釋出· [landing](https://vladimiracunadev-create.github.io/ai-dataset-foundry/) |
| [☁️ **AWS Desktop Studio**](https://github.com/vladimiracunadev-create/aws-desktop-studio) | 本地第一應用程式,包含15個AWS庫存整合,20個教程,CLI/SSO,以及只讀預設;執行中,沒有普及 | Java 指令碼·視窗 | **v0.1.1** ·首次釋出· [landing](https://vladimiracunadev-create.github.io/aws-desktop-studio/) |
| [🧭 **Commerce OS**](https://github.com/vladimiracunadev-create/commerce-operating-system) | 商業業務的引導概念示範:目錄、庫存、客戶關係管理、訂單、模擬付款和可追蹤性 | Java 指令碼·網頁·視窗·機器人 | **v0.3.0** · **3次釋出** ·沒有任何實收資金或智利稅務當局的一體化· [landing](https://vladimiracunadev-create.github.io/commerce-operating-system/) |
| [📄 **PDF Reader**](https://github.com/vladimiracunadev-create/pdf-reader-windows-android) | Android- 第一臺本地只讀讀取器, 其無剪輯縮放, 可重開歷史、 WhatsApp 共享以及預設讀取器選擇 | HTML 語言·網頁·機器人·視窗 | **v0.4.0** · **8 releases** · 需要 Android 8 或更高版本(使用 7.x 的使用者停留在 `v0.3.4`) · APK 已簽章 · 零帳號、零敏感權限、零遙測 · [landing](https://vladimiracunadev-create.github.io/pdf-reader-windows-android/) |
| [🎙️ **Video Transcript Studio**](https://github.com/vladimiracunadev-create/video-transcript-studio) | 影片、播放列表或**整個YouTube頻道**以時間戳來文字。 它不依賴現有的字幕: 低聲識別音訊**訣竟**,沒有 API、賬戶或金鑰來配置 | 蟒蛇·雙管6·FastAPI 軟體·快速低聲 | **v0.2.0** ·視窗桌面+ 本地面板在`127.0.0.1`+CLI, + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + +**共享相同的佇列** ·貨幣·個人檔案·自動除錯·特別審判庭·虛擬TT·傑森,你好嗎?·MP3 調變解調器·歐格· **89次測試** ·捆綁的FFmpeg 軟體·零遙測· [landing](https://vladimiracunadev-create.github.io/video-transcript-studio/) |
| [🎨 **ChofyAI Studio**](https://github.com/vladimiracunadev-create/chofyai-studio) | 本地創意AI發射裝置:管弦樂團 Qune3-TTS,低語.cpp,FaceFusion,AceForge,和ComfyUI | 陶里語 2·鏽·反應 | v0.5.1 · **5/5 工具,並有真實的推論** ·macOS 蘋果矽·實驗視窗· **目前尚未釋出** · [site](https://vladimiracunadev-create.github.io/chofyai-studio/) |
| [🦏 **Rhino Suite**](https://github.com/vladimiracunadev-create/rhino-suite) | 從頭開始的辦公套件:文件規則不依賴於 DOM —— HTML 僅僅是一個投影 | 粗口/瓦斯米·去吧,我們走·反應 19 | 按相位演化的單重力· [landing](https://vladimiracunadev-create.github.io/rhino-suite/) |
| [🎻 **My Violin Adventure**](https://github.com/vladimiracunadev-create/violin-adventure) | 兒童教育應用:花色調奏器、錄音鍾精確的節拍器、有真琴的歌曲 | 陶里語 2·反應·TS 調製 | **v1.3.0** ·視窗·機器人·連結·macOS 系統·太平洋婦女協會· [landing](https://vladimiracunadev-create.github.io/violin-adventure/) |
| [🎸 **My Guitar Adventure**](https://github.com/vladimiracunadev-create/guitarra-adventure) | 接弦的弟弟: 6個世界的24個課,6個弦調奏者,無漂流的節奏, 和11個真正的吉他音符 | 陶里語 2·反應·TS 調製 | **v1.0.0** ·視窗·機器人·連結·macOS 系統·iOS 系統·太平洋婦女協會·沒有賬戶、廣告或線上依賴· [landing](https://vladimiracunadev-create.github.io/guitarra-adventure/) |
| [🧣 **Pañuelo al Viento**](https://github.com/vladimiracunadev-create/panuelo-al-viento-cueca-app) | 10歲的Cueca:8級24個班級,72個活動,6個脈衝實驗室(3+3和2+2+2),以及可訪問的地平圖. 宣告如下:**補充,而不是替換**教師和文化傳承者 | 小蝶 , 蝶 , 蝶 , 蝶 , 蝶 , 蝶·達特 | **v0.2.0** ·7+號機器人·Windows 10/11 視窗 10/11·APK 自動交換·EXE 資料·模里西斯·行動式· **29個測試+2個驗證器** ·沒有相機、麥克風、賬戶、廣告或網際網路· [landing](https://vladimiracunadev-create.github.io/panuelo-al-viento-cueca-app/) |
| [🔌 **Universal API Orchestrator**](https://github.com/vladimiracunadev-create/universal-api-orchestrator) | FastAPI 多渠道閘道器：13 項服務、69 個操作（Gmail、Outlook/Graph、WhatsApp、Telegram、Slack、Teams、Twilio、GitHub……），覆蓋 REST、GraphQL、SOAP 和 gRPC。OAuth 加密、Webhook 簽名、可對賬的冪等；查詢不等於授權傳送 | Python · FastAPI | **v0.3.0** · 尚未釋出 release · **162 項測試**（模擬傳輸，未使用真實賬戶，未傳送任何訊息）· MIT · Linux · macOS · Windows |
| [🛰️ **AstroTrack · SPHEREx**](https://github.com/vladimiracunadev-create/spherex-releases) | AstroTrack · SPHEREx（NASA Space Apps 2026）安裝包的公開副本：Windows、macOS、Linux、Android 以及適用於 iPhone 的 PWA。不含原始碼：程式碼屬於團隊 | Tauri 2 · Capacitor · PWA | **v0.4.2** · **7 個釋出版本**，附 SHA-256 校驗和 · 安裝包未簽名，未在真實裝置上測試 · NASA/IPAC IRSA 資料 · [網頁](https://spherex-planet-x-tau.vercel.app/) · [下載](https://vladimiracunadev-create.github.io/spherex-releases/) |
| [🗂️ **ChromeOS File Explorer**](https://github.com/vladimiracunadev-create/chromeos-file-explorer) | Chromebook 的檔案管理器,採用 Windows 11 檔案總管的介面:可從 Chrome 以 PWA 安裝,無需 Linux 或 `.deb`,也可作為用於 Crostini 的 `.deb` 套件安裝 · 分頁各有獨立歷程、雙窗格、資源回收筒、ZIP 與 CLI · 複製、移動與重新命名時 **絕不覆寫** 既有檔案,也不會永久刪除 | Tauri 2 · Rust · TypeScript · PWA · 不使用 Electron | **v0.3.0** · **4 releases** · 附 `SHA256SUMS` 的 amd64 `.deb` 套件 · **19 項** 介面測試,另加 Rust 測試 · 資料夾中有 10,000 個檔案時,記憶體從 745 MB 降至 335 MB · 介面 CI 與在 `debian:bookworm` 中打包 `.deb` · MIT · `.deb` 的安裝已由該儲存庫在真實 Chromebook 上驗證 |
| [🌐 **Universal Web Research**](https://github.com/vladimiracunadev-create/universal-web-research) | 不依賴 Google 的網路搜尋與研究:查詢 Mwmbl、Marginalia 和自架的 SearXNG,無需強制金鑰,每個來源都註明讀取的是網頁還是僅摘要 · CLI、API 和本機網頁 · **尚無自有索引,也未做品質評測** | Python 3.12+ · FastAPI · Typer · Docker | **v0.2.0** · alpha 階段,以預先發行版發布、無二進位檔:從原始碼安裝 · **16 項測試** · 在 CI 中執行 · MIT · [介紹頁](https://vladimiracunadev-create.github.io/universal-web-research/) |
| [🖥️ **ChromeOS System Manager**](https://github.com/vladimiracunadev-create/chromeos-system-manager) | Chromebook 上 Debian (Crostini) 的桌面管理器:診斷容器的 CPU、記憶體、磁碟、行程、網路與套件,並提供需確認的清理 · 僅有兩個清理操作——`uv cache prune` 與 `pip cache purge`——一律在明確確認之後執行 · 不觸碰 ChromeOS,也不是防毒軟體 | Rust · GTK4 · 不使用 Electron | **v0.1.0** · 首個已發布 release · 9 個面板 · 適用於 amd64 與 arm64 的 `.deb`,約 250 KB · 4 項核心測試 · 無伺服器、無遙測 · MIT |

<a id="labs"></a>

## 🧪工程實驗室

| 重播( R) | 所顯示的 |
|---|---|
| [🐳 **Problem-Driven Systems Lab**](https://github.com/vladimiracunadev-create/problem-driven-systems-lab) | **20個真正的問題**(負載下緯度,N+1,重試風暴,出洩,單層,快取被印出,回壓,零下行遷移,被遺忘 DLQ) 具有高純度注入出故障,解入.**7個堆**: 首頁8·蟒蛇·節點.js·爪哇島21·.NET 8 資料· **衝出1.23** · **粗口1.83 號** · [landing](https://vladimiracunadev-create.github.io/problem-driven-systems-lab/) |
| [📆 **Social Bot Scheduler**](https://github.com/vladimiracunadev-create/social-bot-scheduler) | **v4.12.0** · **20個案件**來源=n8n=收件者**18+ DB 發動機** —**19起業務**,個人審計 與多克 -**8層**審計、一手護欄、斷路器和DLQ · **Power BI** 分析：3 份 `.pbix` 報表、星型模型和 19 個 DAX 度量值 · 唯讀 Metabase · [landing](https://vladimiracunadev-create.github.io/social-bot-scheduler/) |
| [🧰 **DevTools Learning Suite**](https://github.com/vladimiracunadev-create/devtools-learning-suite) | **14 個** Web 微應用,用於診斷、支援、DevOps、學習與 PHP 現代化 · 單一儀表板 + Hub CLI · Docker 或 PHP CLI · 面向 AI 代理的唯讀 MCP 伺服器 · 三階段強化:CSRF、速率限制與供應鏈掃描 · **v4.1.0** · [landing](https://vladimiracunadev-create.github.io/devtools-learning-suite/) |
| [🧪 **Docker Labs**](https://github.com/vladimiracunadev-create/docker-labs) | **12個實驗室**4個服務平臺+自動`.exe`裝有發射裝置的安裝器· [landing](https://vladimiracunadev-create.github.io/docker-labs/) |
| [🐳 **WSL Labs**](https://github.com/vladimiracunadev-create/wsl-labs) | **12個案件**開啟`wslc`,本地WSL集裝箱發動機——**不掛起子桌面** · [landing](https://vladimiracunadev-create.github.io/wsl-labs/) |
| [⚡ **Unikernel Labs**](https://github.com/vladimiracunadev-create/unikernel-labs) | “單核管的容器桌面” : 使用 WSL2 後端控制 Unikraft 的 Windows 控制器,`kraft`+ QEMU/KVM· [landing](https://vladimiracunadev-create.github.io/unikernel-labs/) |
| [🧰 **QEMU/KVM Labs**](https://github.com/vladimiracunadev-create/qemu-kvm-labs) | **12個實驗室**與QEMU、KVM、libvirt、雲-init以及`vm-manager`有關 Linux 和 WSL2 的· [landing](https://vladimiracunadev-create.github.io/qemu-kvm-labs/) |
| [🛡️ **Sandbox Labs**](https://github.com/vladimiracunadev-create/sandbox-labs) | Linux 隔離: 執行第三方程式碼、檔案, 以及宣佈的政策下的商務模式**簽發了實際適用控制措施的簽名證據** · **36個案件**15個技術市場和21個資本市場,·* 已申報為實驗和教育產品,* 不是安全產品*· [landing](https://vladimiracunadev-create.github.io/sandbox-labs/) |
| [💳 **Universal Payments Engineering Lab**](https://github.com/vladimiracunadev-create/universal-payments-engineering-lab) | **28個支付家庭**當地自我解釋演示:狀態、分類賬、對賬、安全和執行指南· [landing](https://vladimiracunadev-create.github.io/universal-payments-engineering-lab/) |
| [🕹️ **Decentraland Social Arcade**](https://github.com/vladimiracunadev-create/decentraland-social-arcade) | 原生的Decentraliand 社交 三維體驗:一個MVP和多遊戲架構,並配有 SDK7, ECS, 和 TypeScript·西班牙文文件·無付款或遙測 |
| [☁️ **AWS Projects**](https://github.com/vladimiracunadev-create/proyectos-aws) | Progressive cases where each one adds one AWS service **and** a new GitHub Actions capability · SAA-C03 · DVA-C02 · SOA-C02 coverage · 在 GitLab 上由 [proyectos-aws-gitlab](https://gitlab.com/vladimir.acuna.dev-group/proyectos-aws-gitlab) 補充：16 個案例（A–P），使用 GitLab CI → AWS |
| [📊 **Applied Data Analysis Lab**](https://github.com/vladimiracunadev-create/applied-data-analysis-and-assessment-lab) | **v0.11.0** · 逐步解決的真實公開資料：用 Pandas、Polars、R、SQL 與 Excel 完成 **17 個案例**、**14 本筆記本**與 **20 個問題** · **772 項測試**交叉核對數值結果，並聲明資料**無法**得出的結論 · [筆記本](https://github.com/vladimiracunadev-create/applied-data-analysis-and-assessment-lab/blob/main/docs/cuadernos.md) |

<a id="ai"></a>

## 🤖應用AI

| 重播( R) | 所顯示的 |
|---|---|
| [🤖 **LangGraph RealWorld**](https://github.com/vladimiracunadev-create/langgraph-realworld) | **25/25 業務後端**——打出狀態,有條件的路線,NDJSON流線,DEMO/LIVE模式,8個安全層,SHA-256 監管鏈 |
| [🧭 **Operational AI Agents**](https://github.com/vladimiracunadev-create/operational-ai-agents) | **31個業務代理**克勞德密碼和相容執行時間:每個系統都收到一個完整的任務——儲存器演變、遺產現代化、課程設計、組合出版、安全補救、事件分析——根據申報的合同、人口和可核查的證據· **93個確定性評估** ·87個測試·零潛入( 僅限Stdlib)·連結·macOS 系統·視窗· [site](https://vladimiracunadev-create.github.io/operational-ai-agents/) |
| [🧠 **MCP + Ollama Local**](https://github.com/vladimiracunadev-create/mcp-ollama-local) | 沙盒中帶有 MCP 工具的本地首個AI· `127.0.0.1`繫結·多層信任配置·誠實地說,這是有限度的, |
| [🧩 **Agentic Plugins Toolkit**](https://github.com/vladimiracunadev-create/agentic-plugins-toolkit) | **6個代理外掛**可從一個來源在克洛德碼、OpenAI/Codex、副駕駛、雙子座和MCP中安裝:`repository-engineering`, `legacy-modernization`, `learning-program-studio`, `product-evolution`, `portfolio-governance`,以及`rootcause-response` · **69個生成的不漂移的檢視**——每次執行時間都從同一份合同中收到其格式.·零讀取·連結·macOS 系統·視窗· [site](https://vladimiracunadev-create.github.io/agentic-plugins-toolkit/) |
| [🧰 **Claude Skills Toolkit**](https://github.com/vladimiracunadev-create/claude-skills-toolkit) | **22個代理技能**克勞德程式碼· **安保服務**: 12 層`security-audit`維也納(OSV)·開源軟體國際化之簡體中文組·電子軟體系統·薩斯德·容器·保密)和14階段`bitcoin-custody-audit` · **重置閘門**: `pre-commit-guard`, `pre-push-guard`, `yaml-control`, `md-lint-fix`, `python-lint-guard` · **一致性**: `repo-coherence-audit`, `version-bump`, `python-version-control`, `python-deps-pinning` · **掛起點**: `docker-cleanup`, `docker-compose-doctor` · **文件**: `md-to-doc` ·零讀取·跨平臺 |
| [🧰 **Codex Skills Toolkit**](https://github.com/vladimiracunadev-create/codex-skills-toolkit) | **19個代理技能**用於編碼:安全和供應鏈、飛行前、功能流動、復原力和狀態、釋放證據、Python/YAML/Markdown門、版本、依賴、Docker和檔案·蟒蛇第一號· `pnpm` ·連結·macOS 系統·視窗· [site](https://vladimiracunadev-create.github.io/codex-skills-toolkit/) |
| [📚 **Learning Path Datasets**](https://github.com/vladimiracunadev-create/learning-path-datasets) | 將學習課程轉換為帶有來源、許可和評估資訊的 JSONL 資料集，並提供本地向量庫（精確 NumPy 與 Qdrant）。首個資料包：智利小學一年級，16,386 條記錄。**只准備資料，不訓練也不分發模型** · 內容由 AI 輔助完成，未經專業人工稽核 · 程式碼 MIT，資料 CC BY-NC-SA 4.0 |
| [🤖 **Operational AI Bots**](https://github.com/vladimiracunadev-create/operational-ai-bots) | 內建模擬器的 **15 個營運機器人**:監控、ETL、備份、報告、本機與 API 方式的 AI、LinkedIn、YouTube、WhatsApp 與 Slack · SQLite 佇列、重試與端到端稽核 · 引擎無需 AI、無需 Internet、無需 Docker、無需付費服務即可運作 · 正式環境、安全與成本指南 · **v0.5.0** · **4 releases** · **110 項測試** · Python 3.11+,無依賴 · MIT · [landing](https://vladimiracunadev-create.github.io/operational-ai-bots/) |
| [🔭 **State of Knowledge Observatory**](https://github.com/vladimiracunadev-create/state-of-knowledge-observatory) | 聯邦式觀測站,將 78 個公開儲存庫與智利的需求、就業機會、招標和研究問題關聯起來 · 比對結果是啟發式的,**任何機會未經人工審查都不會被標記為合格** · 離線報告 · **v0.1.1** · **25 項測試** · 零依賴 · **尚無已發布的 release** · 擬採用 MIT 授權 · [示範報告](https://vladimiracunadev-create.github.io/state-of-knowledge-observatory/) |

<a id="curricula"></a>

## 📚完成技術課程

西班牙語序列程式,每個儲存器都宣告狀態和範圍. 29個方案加起來是:**34 203個班級**,計算為[a workflow](../.github/workflows/stats.yml),從真正的暫存器結構或暫存器中宣告的可核查源;徽章每週重新整理一次,不由手寫. 標有 \* 的是其儲存庫已宣告、但仍在開發中的課程。

🧭 [**Lifelong Learning Ecosystem**](https://github.com/vladimiracunadev-create/lifelong-learning-ecosystem)是一個聯邦指南針,透過視覺地圖和影象圖連線6個地區的30個真實路徑[accessible offline portal](https://vladimiracunadev-create.github.io/lifelong-learning-ecosystem/);不計為附加程式。

| 程式 | 類 | 範圍 |
|---|---:|---|
| [🔢 **Computational Mathematics**](https://github.com/vladimiracunadev-create/computational-mathematics-program) | 360 | 從依靠手指到複製出紙· **360起在CI核實的決定性示威** ·1 080個筆記本·489個術語表· [site](https://vladimiracunadev-create.github.io/computational-mathematics-program/) |
| [🏦 **Finance and Banking**](https://github.com/vladimiracunadev-create/finance-and-banking-evolution-program) | 356 | 534小時·金融數學和《國際財務報告準則》 ——信貸、風險、巴塞爾三號、公開金融、DLT、穩定幣和MICA· **27個案件** · **298次測試** · [site](https://vladimiracunadev-create.github.io/finance-and-banking-evolution-program/) |
| [🎮 **GameDev**](https://github.com/vladimiracunadev-create/modern-gamedev-program) | 352 | 數學和C#/C++/GDScript → 陰影器,AI,多人遊戲,VR/AR·哥多特語·團結·虛幻· **在CI中核實的10個戈多實驗室**(301次檢查)· [site](https://vladimiracunadev-create.github.io/modern-gamedev-program/) |
| [🛡️ **Cybersecurity**](https://github.com/vladimiracunadev-create/modern-cybersecurity-program) | 385 | **v1.3.0** · 23 個部分 · 基礎 → Red Team、DFIR、cloud security、exploit dev、CTF 與 game security · 22 個實驗室 · 457 張圖示 · 對應 **7 項認證** · 離線 Android/Web 應用 · PDF 手冊 · CI、Security 與 Pages 均已驗證 · [site](https://vladimiracunadev-create.github.io/modern-cybersecurity-program/) |
| [🧑‍💼 **人員選拔**](https://github.com/vladimiracunadev-create/professional-recruitment-learning-path) | 449 | 如何為一個職位選拔人員:32 個區塊與 8 個階段 · **449 堂課** 的課綱,全部已完成 · 1,290 部已登錄為來源的作品 · 依處境與角色劃分的 30 條路徑 · 930 條術語的詞彙表 · 121 個情境 · 履歷、面試、心理職業與技術評估、公開招考、智利勞動權益、談判與入職 · 模擬器與圖示 · **專家審查待完成** · [site](https://vladimiracunadev-create.github.io/professional-recruitment-learning-path/) |
| [📈 **Marketing, Sales, and Growth**](https://github.com/vladimiracunadev-create/marketing-sales-growth-evolution-program) | 336 | 24個部分,包括業務定義、計量單、可核查的參考書目和智利的監管背景· **v1.6.0** ·1.82M字數·17個基於角色的路徑· [site](https://vladimiracunadev-create.github.io/marketing-sales-growth-evolution-program/) |
| [🏢 **Business Creation**](https://github.com/vladimiracunadev-create/modern-business-creation-program) | 336 | 在智利建立和經營一家真正的公司:從想法到成立、稅務當局、業務、危機和退出·360 個圖表·1 251個任期詞彙表·1 756頁手冊· [site](https://vladimiracunadev-create.github.io/modern-business-creation-program/) |
| [🏛️ **Architecture and Built Environment**](https://github.com/vladimiracunadev-create/architecture-built-environment-learning-program) | 840 | 84個編·60屆綜合會議·35道路徑·可追蹤來源·下行、離線閱讀器和 GitHub Pages· [site](https://vladimiracunadev-create.github.io/architecture-built-environment-learning-program/) |
| [🇨🇱 **Chilean School Learning Path**](https://github.com/vladimiracunadev-create/chilean-school-learning-path) | 17,327 | 從小學一年級到高中四年級,另加選修課、技術職業專業、青年與成人教育(2,352)、宗教(969)、法語(860)與辭典 · **4,156 項跨領域整合活動** · **4,553 個學習目標** · MINEDUC 來源 · 無待處理提案,仍需專業人工審查 · [site](https://vladimiracunadev-create.github.io/chilean-school-learning-path/) |
| [🧭 **Modern Software Engineering**](https://github.com/vladimiracunadev-create/modern-software-engineering-program) | 612 | 47 條職務路徑與 32 個案例研究 · 51個部分和8個階段·基礎 → 產品、建築、安全、DevOps、SRE、SPEC、AI和多代理系統·資料庫宣佈的編輯地位· [site](https://vladimiracunadev-create.github.io/modern-software-engineering-program/) |
| [🎓 **Pedagogy and Learning Sciences**](https://github.com/vladimiracunadev-create/education-pedagogy-learning-sciences-program) | 336 | 從一個人如何學習,到如何培訓教師 · 28 個部分 · 840 小時 · **每堂課都宣告其證據狀態與限制** · 早期識字、比較方法、特殊教育需求、共處、文化多樣性與國際證據 · 1,238 條術語的詞彙表、364 張圖示與含 72 項課堂活動的活動庫 · 依角色劃分的 18 條職涯路徑 · 可匯出至 LMS · **v3.1.0** · [site](https://vladimiracunadev-create.github.io/education-pedagogy-learning-sciences-program/) |
| [☁️ **Multi-Cloud**](https://github.com/vladimiracunadev-create/multi-cloud-engineering-program) | 288 | 自動取款機·阿蘇雷·GCP 常規·庫伯涅斯·地表·塞爾維亞·財務操作· **1 288小時** ·288個有JSON證據的實驗室·1 032個來源·2 884頁PDF手冊· [site](https://vladimiracunadev-create.github.io/multi-cloud-engineering-program/) |
| [🎖️ **Executive Leadership**](https://github.com/vladimiracunadev-create/executive-leadership-founder-program) | 288 | 從擁有第一個結果到領導一個公司和建立自己的團隊:團隊、KPI/OKR、金融、產品、風險、板子和併購·24個病例、96個實驗室和45個模板· [site](https://vladimiracunadev-create.github.io/executive-leadership-founder-program/) |
| [🐍 **Python Data Science**](https://github.com/vladimiracunadev-create/python-data-science-program) | 232 | **v3.12.0** · 232 堂課皆含分步講解，483 張圖表，1,421 條術語表 · 極地,ML+Optuna/SHAP,PyTorch/LLMS/LORA,MLOps·本地 Windows 應用程式 + Android APK· [site](https://vladimiracunadev-create.github.io/python-data-science-program/) |
| [🧠 **AI Evolution**](https://github.com/vladimiracunadev-create/artificial-intelligence-evolution-program) | 184 | 典型的 / 機率的 / 深層學習 / 法學碩士、 研究與培訓、代理、安全和邊境· **v0.19.0** · **708個筆記本** · **148份基礎檔案** ·離線的 Windows, Android, 和 PWA 應用程式· [site](https://vladimiracunadev-create.github.io/artificial-intelligence-evolution-program/) |
| [🌐 **Comparative Programming**](https://github.com/vladimiracunadev-create/polyglot-programming-labs) | 176 | 有個概念**10種語言**由CI核實 -**1 360項執行**+ 加上**1 632個方案**以活語言(COBOL、Fortran、Ada、RPG、MUPS......)和地圖集**15個家庭的60張卡片** · v1.1.0 · [site](https://vladimiracunadev-create.github.io/polyglot-programming-labs/) |
| [🧩 **Frameworks Compared**](https://github.com/vladimiracunadev-create/framework-ecosystems-labs) | 149 | 一份沒有介面卡的可執行合同,針對快遞、快活API、斯普林布特、ASP.NET、Django、Rails、Laravel、React、Vue、Svelte等·12個部分· **113個建築班級** · **205 ISBN/DOI來源 網際網路檔案館的存檔,存檔日期2013-03-02.** · [site](https://vladimiracunadev-create.github.io/framework-ecosystems-labs/) |
| [🗄️ **Databases**](https://github.com/vladimiracunadev-create/database-systems-labs) | 74 | **v3.0.0** ·15個部分的資料庫工程·230小時· **每項索賠的可核實來源**:120 有ISBN,DOI,或標準來源.·27個引擎破了同樣的案子·306個術語表·150個火試· [site](https://vladimiracunadev-create.github.io/database-systems-labs/) |
| [📐 **Psychometrics and Assessment**](https://github.com/vladimiracunadev-create/psychometrics-and-assessment-program) | 210 | 如何建構、計分、驗證與稽核一項測量工具 · 21 個部分 · 177 張工具卡片,其中 6 張可執行(368 個題項) · ✍️ **210/210** 已撰寫 · v0.2.0 · 未經同儕審查 |
| [⛓️ **Blockchain**](https://github.com/vladimiracunadev-create/blockchain-learning-path) | 66 | **v0.17.1** ·從零到可程式設計的金融基礎設施和鏈上分析· **91個做法**財務報告和已審計財務報表**572次測試** ·與開業公司(模糊和變化不定)和CI的Slither靜態分析的合同·開啟二進位制並計數其內容的離線應用程式· [site](https://vladimiracunadev-create.github.io/blockchain-learning-path/) |
| [🧠 **Neural Network Training Labs**](https://github.com/vladimiracunadev-create/neural-network-training-labs) | 31 | 7 modules · ≈214 hours · **93 notebooks** —31 classes, 31 student versions, and 31 solutions— · questions, visual maps, practices, and assessment with real public data · PyTorch · [study site](https://vladimiracunadev-create.github.io/neural-network-training-labs/) |
| [🕹️ **Machine Operator**](https://github.com/vladimiracunadev-create/machine-operator-program) | 451 | **41個培訓單元**,每臺一臺機器· **502小時15分鐘** ·系統、控制、物理、安全和模擬設計,每類源·*還沒有可執行模擬器,而且它被宣佈為這樣* |
| [🌌 **天文學、天體物理學、太空科學與航空太空工程**](https://github.com/vladimiracunadev-create/astronomy-astrophysics-space-sciences-aerospace-engineering-learning-program) | 2,077 | 24 條職涯路徑 · **已計入統計：**12 個領域、133 個模組共 2,077 堂課程；全部已有正文，仍處於 E0 狀態（待專業審閱與作者核准）。包含 10 個任務工作坊和 23 個使用 NASA/JPL 資料的太陽系模擬器。獨立培訓，並非職業資格認證 · [網站](https://vladimiracunadev-create.github.io/astronomy-astrophysics-space-sciences-aerospace-engineering-learning-program/)。 |
| [🧠 **整合心理學**](https://github.com/vladimiracunadev-create/integral-psychology-program) | 2,104\* | 17 個區塊 · 116 個模組 · 16 條路徑 · 案例、實驗室與詞彙表 · **1,200 堂課附有學習指南** (藉助 AI 輔助完成),另有 904 堂只有標題 · 來源查核中 · 未經專家審查 |
| [📐 **隨機與不確定性數學**](https://github.com/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program) | 2,743\* | 108 個區塊 · **5 堂課已開發完成** · 另有 2,738 張卡片待完成 · 20 個實驗室 · 20 個 notebook · 50 個司法管轄區 · v0.1.0 · 未經專家審查 |
| [⚖️ **法律與法律實務**](https://github.com/vladimiracunadev-create/integral-legal-studies-program) | 2,015\* | 智利 · 9 個區塊共 95 個模組 · 47 條依角色劃分的路徑 · 已編目 418 場會議與聽證 · 3,273 條術語與 590 個用語的詞彙表 · **目前尚無任何一堂課已撰寫:全部列為規劃中** · [site](https://vladimiracunadev-create.github.io/integral-legal-studies-program/) |
| [📚 **圖書與出版**](https://github.com/vladimiracunadev-create/writing-publishing-and-editorial-program) | 1,097\* | 50 個部分 · 57 個角色 · 29 條路徑 · 3 部圖集 · v0.1.0 · 目前 **每堂課都是一張學習卡片** · 其自有內容仍在開發中 · 未經專家審查 |
| [🏛️ **克里奧動力學與社會系統**](https://github.com/vladimiracunadev-create/cliodynamics-and-social-systems-program) | 120 | 16 個區塊 · 16 個 Python 實驗室,在 CI 中驗證 · 每堂課宣告其證據 · 計量歷史、人口學與模擬 · 以智利與拉丁美洲的視角 · 未經同儕審查 |
| [🎓 **藉助 AI 學習研究**](https://github.com/vladimiracunadev-create/ai-augmented-learning-and-research-program) | 209 | 44 個區塊 · 788 小時 · 以 AI 為輔助的方法、來源、資料、寫作與發表 · 附解答的練習與 SVG 圖表 · [site](https://vladimiracunadev-create.github.io/ai-augmented-learning-and-research-program/) |

\* **已宣告、但尚未全部完成的課程。** 這四個課程專案合計的是其儲存庫所宣告的課程,但其中大多數目前仍只是卡片:整合心理學 2,104 堂中有 1,200 堂附學習指南,隨機數學 2,743 堂中有 5 堂,法律 2,015 堂中有 0 堂,圖書與出版 1,097 堂中有 0 堂。在 34,203 堂課中,共有 **6,754** 堂處於已宣告、開發中的狀態;其餘均已撰寫。

📖 [**Nobel Knowledge Program**](https://github.com/vladimiracunadev-create/nobel-knowledge-program) 是為每一位諾貝爾獎得主編寫的教學百科(1901 年至 2026 年共 688 屆,1,028 位得主,6 個學科),每位得主有一份含 20 個單元的檔案:目前已撰寫 150 篇傳記與 151 份檔案。其單位是檔案而非課程,因此 **不計入課程數**。

<a id="science"></a>

## 🔬科學計算

| 重播( R) | 所顯示的 |
|---|---|
| [🧬 **Human Genome Labs**](https://github.com/vladimiracunadev-create/human-genome-labs) | 複製基因組學平臺:已打入`ScientificResult<T>`合同,FASTA/GFF3/VCF,模組與**明確到期和證據**. 絕對誠實:*它不進行臨床診斷*· [site](https://vladimiracunadev-create.github.io/human-genome-labs/) |

<a id="forks"></a>

## 🍴 第三方專案的 fork (79)

這些是保存在本帳號中的他人專案 fork。**它們不是我的原創作品**：功勞屬於原作者，不計入本檔案的任何數字，每則說明僅概述原專案自身的聲明，並不代表我提供支援、稽核或具備正式環境經驗。說明依據原專案 · 2026-11-09。 之後新增的 fork,其說明依據其原專案在 2026-12-22 的狀態。

### 🤖 編碼代理與代理框架 (20)

| Fork | 原專案 | 語言 | 簡介 |
|---|---|---|---|
| [**OpenHands**](https://github.com/vladimiracunadev-create/OpenHands) | [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | TypeScript | AI 驅動的軟體開發代理平台 |
| [**cline**](https://github.com/vladimiracunadev-create/cline) | [cline/cline](https://github.com/cline/cline) | TypeScript | 以 SDK、IDE 擴充或 CLI 形式提供的自主編碼代理 |
| [**opencode**](https://github.com/vladimiracunadev-create/opencode) | [anomalyco/opencode](https://github.com/anomalyco/opencode) | TypeScript | 開源編碼代理 |
| [**qwen-code**](https://github.com/vladimiracunadev-create/qwen-code) | [QwenLM/qwen-code](https://github.com/QwenLM/qwen-code) | TypeScript | 面向終端機的開源 AI 編碼代理 |
| [**goose**](https://github.com/vladimiracunadev-create/goose) | [aaif-goose/goose](https://github.com/aaif-goose/goose) | Rust | 可擴充代理，可用任意 LLM 安裝、執行、編輯並測試程式碼 |
| [**pi**](https://github.com/vladimiracunadev-create/pi) | [earendil-works/pi](https://github.com/earendil-works/pi) | TypeScript | 代理工具包：統一 LLM API、代理迴圈、TUI 與編碼 CLI |
| [**hermes-agent**](https://github.com/vladimiracunadev-create/hermes-agent) | [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | Python | 與你一同成長的代理（NousResearch） |
| [**deepagents**](https://github.com/vladimiracunadev-create/deepagents) | [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) | Python | 「開箱即用」的代理框架（LangChain） |
| [**crewAI**](https://github.com/vladimiracunadev-create/crewAI) | [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | Python | 編排扮演角色之自主代理的框架 |
| [**agent-framework**](https://github.com/vladimiracunadev-create/agent-framework) | [microsoft/agent-framework](https://github.com/microsoft/agent-framework) | Python | 微軟用於建構並部署代理與多代理工作流程的框架，支援 Python 與 .NET |
| [**deepseek-harness**](https://github.com/vladimiracunadev-create/deepseek-harness) | [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) | TypeScript | DeepSeek 代理框架，一切皆外掛 |
| [**agent-orchestrator**](https://github.com/vladimiracunadev-create/agent-orchestrator) | [OrchestratorInc/agent-orchestrator](https://github.com/OrchestratorInc/agent-orchestrator) | Go | 規劃、執行並監督代理叢集，從任務到合併 PR |
| [**orca**](https://github.com/vladimiracunadev-create/orca) | [stablyai/orca](https://github.com/stablyai/orca) | TypeScript | 管理編碼代理叢集的工作區（桌面、行動與遠端） |
| [**kander**](https://github.com/vladimiracunadev-create/kander) | [dualface/kander](https://github.com/dualface/kander) | Go | 看板，以隔離的 git worktree 與審查代理協調編碼代理 |
| [**OpenBot**](https://github.com/vladimiracunadev-create/OpenBot) | [CopilotKit/OpenBot](https://github.com/CopilotKit/OpenBot) | TypeScript | AI 同事，各自擁有獨立電腦；每個動作事前決定、事後記錄 |
| [**browser-use**](https://github.com/vladimiracunadev-create/browser-use) | [browser-use/browser-use](https://github.com/browser-use/browser-use) | Python | 讓 AI 代理操作瀏覽器的 Python 函式庫 |
| [**agent-desktop**](https://github.com/vladimiracunadev-create/agent-desktop) | [vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop) | Rust | 面向 AI 代理的 computer use CLI |
| [**treg**](https://github.com/vladimiracunadev-create/treg) | [superdesigndev/treg](https://github.com/superdesigndev/treg) | Python | 「面向代理工具的 OpenRouter」 |
| [**nod**](https://github.com/vladimiracunadev-create/nod) | [n8n-io/nod](https://github.com/n8n-io/nod) | TypeScript | 擁有自己電腦的開源個人智慧體：追收發票、準備通話、在真實網站上取消試用，並在行動前先詢問 |
| [**FreeHand**](https://github.com/vladimiracunadev-create/FreeHand) | [microsoft/FreeHand](https://github.com/microsoft/FreeHand) | Python | 無預設工作流程的代理框架:讓前沿模型自行決定路徑(Microsoft) |

### 🧩 面向代理的技能、外掛與工作流程 (13)

| Fork | 原專案 | 語言 | 簡介 |
|---|---|---|---|
| [**claude-plugins-official**](https://github.com/vladimiracunadev-create/claude-plugins-official) | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | Python | 由 Anthropic 管理的 Claude Code 優質外掛官方目錄 |
| [**agentic-awesome-skills**](https://github.com/vladimiracunadev-create/agentic-awesome-skills) | [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | Python | 本機控制平面，用於探索、選擇並驗證大型 agentic 技能目錄（CLI、本機 MCP、外掛） |
| [**claude-review-all**](https://github.com/vladimiracunadev-create/claude-review-all) | [ncoevoet/claude-review-all](https://github.com/ncoevoet/claude-review-all) | Python | 面向 Claude Code 的多代理程式碼審查 |
| [**blender-skills**](https://github.com/vladimiracunadev-create/blender-skills) | [arjun988/blender-skills](https://github.com/arjun988/blender-skills) | TypeScript | 面向編碼代理的 Blender 專業技能，以 MCP 驅動的流程 |
| [**diagram-design**](https://github.com/vladimiracunadev-create/diagram-design) | [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | HTML | 面向編碼代理的編輯級圖表設計（HTML + SVG） |
| [**elephant-goldfish-model**](https://github.com/vladimiracunadev-create/elephant-goldfish-model) | [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | Python | Google 開放技能，用於借助 AI 代理設計與審查軟體 |
| [**Claude-Code-Game-Studios**](https://github.com/vladimiracunadev-create/Claude-Code-Game-Studios) | [Donchitos/Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios) | Shell | 把 Claude Code 變成由協同代理組成的遊戲工作室 |
| [**headcount**](https://github.com/vladimiracunadev-create/headcount) | [cbrock84/headcount](https://github.com/cbrock84/headcount) | Markdown | 像公司一樣組織的代理體系：部門與可安裝技能 |
| [**agentic-qe**](https://github.com/vladimiracunadev-create/agentic-qe) | [proffesor-for-testing/agentic-qe](https://github.com/proffesor-for-testing/agentic-qe) | TypeScript | 開放的 QA/QE 平台，代理與技能涵蓋軟體全生命週期 |
| [**OpenExecutive**](https://github.com/vladimiracunadev-create/OpenExecutive) | [SenteLabsAI/OpenExecutive](https://github.com/SenteLabsAI/OpenExecutive) | Python | 虛擬管理團隊：由 8 個專業 Claude 代理支撐的一位管理者形象 |
| [**n8n-mcp**](https://github.com/vladimiracunadev-create/n8n-mcp) | [czlonkowski/n8n-mcp](https://github.com/czlonkowski/n8n-mcp) | TypeScript | 讓 Claude、Cursor 或 Windsurf 建立 n8n 工作流程的 MCP 伺服器 |
| [**n8n**](https://github.com/vladimiracunadev-create/n8n) | [n8n-io/n8n](https://github.com/n8n-io/n8n) | TypeScript | 原生整合 AI 的工作流自動化平臺：視覺化構建或自定義程式碼，400 多個整合 |
| [**fast-anything**](https://github.com/vladimiracunadev-create/fast-anything) | [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) | Rust | 分析 Python、Node 或 Ruby 應用程式的效能，藉助編碼代理移植緩慢函式，並證明行為一致 |

### 🛡️ 資安與軟體分析 (17)

| Fork | 原專案 | 語言 | 簡介 |
|---|---|---|---|
| [**raptor**](https://github.com/vladimiracunadev-create/raptor) | [gadievron/raptor](https://github.com/gadievron/raptor) | Python | 把 Claude Code 變成攻防兼備的資安代理 |
| [**Cybersecurity-Projects**](https://github.com/vladimiracunadev-create/Cybersecurity-Projects) | [CarterPerez-dev/Cybersecurity-Projects](https://github.com/CarterPerez-dev/Cybersecurity-Projects) | Go | 70 個由淺入深的資安專案 |
| [**SkillSpector**](https://github.com/vladimiracunadev-create/SkillSpector) | [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | Python | NVIDIA 的代理技能資安掃描器（提示注入、資料外洩、供應鏈） |
| [**Anthropic-Cybersecurity-Skills**](https://github.com/vladimiracunadev-create/Anthropic-Cybersecurity-Skills) | [mukul975/Anthropic-Cybersecurity-Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills) | Python | 數百個面向代理的資安技能，對應 MITRE ATT&CK、NIST CSF 等框架 |
| [**security-audit-skill**](https://github.com/vladimiracunadev-create/security-audit-skill) | [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | JavaScript | Cloudflare 的多階段資安稽核技能，結論經獨立驗證 |
| [**siteone-crawler**](https://github.com/vladimiracunadev-create/siteone-crawler) | [janreges/siteone-crawler](https://github.com/janreges/siteone-crawler) | Rust | 面向 SEO、資安、無障礙與效能的網站爬取與分析工具 |
| [**rea**](https://github.com/vladimiracunadev-create/rea) | [morluto/rea](https://github.com/morluto/rea) | TypeScript | 藉由代理進行逆向工程，從應用程式行為到原生二進位檔 |
| [**craft-anything**](https://github.com/vladimiracunadev-create/craft-anything) | [storytold/craft-anything](https://github.com/storytold/craft-anything) | Rust | 弄懂任何軟體如何運作，並打造自己的軟體 |
| [**ARTEX**](https://github.com/vladimiracunadev-create/ARTEX) | [BaaRai/ARTEX](https://github.com/BaaRai/ARTEX) | Go | 基於 AI 的自主滲透測試系統（英文譯本；上游：Autumn-27/ARTEX，AGPL-3.0） |
| [**ghidra**](https://github.com/vladimiracunadev-create/ghidra) | [NationalSecurityAgency/ghidra](https://github.com/NationalSecurityAgency/ghidra) | Java | 軟體逆向工程（SRE）框架 |
| [**ScopeSentry**](https://github.com/vladimiracunadev-create/ScopeSentry) | [Autumn-27/ScopeSentry](https://github.com/Autumn-27/ScopeSentry) | Go | 網路空間測繪：子域名列舉、埠掃描、敏感資訊發現、漏洞掃描和分散式節點 |
| [**open-code-review**](https://github.com/vladimiracunadev-create/open-code-review) | [alibaba/open-code-review](https://github.com/alibaba/open-code-review) | Go | 混合式程式碼審查（阿里巴巴）：確定性流水線加上 LLM 代理，提供精確到行的評論 |
| [**jmeter**](https://github.com/vladimiracunadev-create/jmeter) | [apache/jmeter](https://github.com/apache/jmeter) | Java | Apache JMeter：服務的負載測試與效能量測 |
| [**codex-security**](https://github.com/vladimiracunadev-create/codex-security) | [openai/codex-security](https://github.com/openai/codex-security) | TypeScript | OpenAI 的 CLI 與 TypeScript SDK，用於發現、驗證與修補安全漏洞 |
| [**cvelistV5**](https://github.com/vladimiracunadev-create/cvelistV5) | [CVEProject/cvelistV5](https://github.com/CVEProject/cvelistV5) | JSON | 官方 CVE 清單的快取，採用 CVE JSON 5 格式 |
| [**Shuffle**](https://github.com/vladimiracunadev-create/Shuffle) | [Shuffle/Shuffle](https://github.com/Shuffle/Shuffle) | JavaScript | 通用資安自動化平台,著重協作與資源共享 |
| [**wazuh**](https://github.com/vladimiracunadev-create/wazuh) | [wazuh/wazuh](https://github.com/wazuh/wazuh) | C++ | 開源資安平台:面向端點與雲端工作負載的統一 XDR 與 SIEM |

### 🧠 AI 模型與基礎設施 (8)

| Fork | 原專案 | 語言 | 簡介 |
|---|---|---|---|
| [**marin**](https://github.com/vladimiracunadev-create/marin) | [marin-community/marin](https://github.com/marin-community/marin) | Python | 面向基礎模型研究與開發的開放框架 |
| [**prime-rl**](https://github.com/vladimiracunadev-create/prime-rl) | [PrimeIntellect-ai/prime-rl](https://github.com/PrimeIntellect-ai/prime-rl) | Python | 大規模代理式強化學習訓練 |
| [**Olmo-core**](https://github.com/vladimiracunadev-create/Olmo-core) | [allenai/Olmo-core](https://github.com/allenai/Olmo-core) | Python | OLMo 生態系統的 PyTorch 基礎模組 |
| [**DeepInfer**](https://github.com/vladimiracunadev-create/DeepInfer) | [deepseek-ai/DeepInfer](https://github.com/deepseek-ai/DeepInfer) | Python | 面向 DeepSeek 模型的高效能大規模推論框架 |
| [**heretic**](https://github.com/vladimiracunadev-create/heretic) | [p-e-w/heretic](https://github.com/p-e-w/heretic) | Python | 無需重新訓練即可修改語言模型（審查、諂媚等） |
| [**freellmapi**](https://github.com/vladimiracunadev-create/freellmapi) | [tashfeenahmed/freellmapi](https://github.com/tashfeenahmed/freellmapi) | TypeScript | 單一的 OpenAI 相容 /v1 端點，可在數十家免費 LLM 提供商之間智慧路由 |
| [**PixelRAG**](https://github.com/vladimiracunadev-create/PixelRAG) | [StarTrail-org/PixelRAG](https://github.com/StarTrail-org/PixelRAG) | Python | 直接以像素為基礎的搜尋，取代解析網頁 HTML |
| [**MiniCPM-V**](https://github.com/vladimiracunadev-create/MiniCPM-V) | [OpenBMB/MiniCPM-V](https://github.com/OpenBMB/MiniCPM-V) | Python | 用於在本機裝置上觀看、聆聽與互動的多模態模型(OpenBMB) |

### 🏢 企業管理與平台 (9)

| Fork | 原專案 | 語言 | 簡介 |
|---|---|---|---|
| [**erpnext**](https://github.com/vladimiracunadev-create/erpnext) | [frappe/erpnext](https://github.com/frappe/erpnext) | Python | 自由開源的 ERP |
| [**odoo**](https://github.com/vladimiracunadev-create/odoo) | [odoo/odoo](https://github.com/odoo/odoo) | Python | 開源企業應用 |
| [**mautic**](https://github.com/vladimiracunadev-create/mautic) | [mautic/mautic](https://github.com/mautic/mautic) | PHP | 開源行銷自動化 |
| [**crm**](https://github.com/vladimiracunadev-create/crm) | [trycompai/crm](https://github.com/trycompai/crm) | TypeScript | 為 AI 代理設計的開源 CRM（Comp AI） |
| [**harness**](https://github.com/vladimiracunadev-create/harness) | [harness/harness](https://github.com/harness/harness) | Go | 端到端開發平台：程式碼管理、CI/CD、環境與製品庫 |
| [**traccar**](https://github.com/vladimiracunadev-create/traccar) | [traccar/traccar](https://github.com/traccar/traccar) | Java | 開源 GPS 追蹤平台，支援 200 多種裝置協定 |
| [**dbeaver**](https://github.com/vladimiracunadev-create/dbeaver) | [dbeaver/dbeaver](https://github.com/dbeaver/dbeaver) | Java | 開源的通用資料庫工具與 SQL 用戶端 |
| [**hrms**](https://github.com/vladimiracunadev-create/hrms) | [frappe/hrms](https://github.com/frappe/hrms) | Python | 開源人力資源與薪資軟體(Frappe) |
| [**Resume-Matcher**](https://github.com/vladimiracunadev-create/Resume-Matcher) | [srbhr/Resume-Matcher](https://github.com/srbhr/Resume-Matcher) | Python | 在本機建構履歷、PDF 與求職信的 AI 框架,支援 100 多個語言模型 |

### 🔎 搜尋與通用工具 (5)

| Fork | 原專案 | 語言 | 簡介 |
|---|---|---|---|
| [**MarginaliaSearch**](https://github.com/vladimiracunadev-create/MarginaliaSearch) | [MarginaliaSearch/MarginaliaSearch](https://github.com/MarginaliaSearch/MarginaliaSearch) | Java | 面向文字網站的 Internet 搜尋引擎:索引小眾、古老而罕見的網路 |
| [**mwmbl**](https://github.com/vladimiracunadev-create/mwmbl) | [mwmbl/mwmbl](https://github.com/mwmbl/mwmbl) | Python | 開源、非營利的網路搜尋引擎 |
| [**searxng**](https://github.com/vladimiracunadev-create/searxng) | [searxng/searxng](https://github.com/searxng/searxng) | Python | 自由的元搜尋引擎,彙整多個搜尋服務與資料庫的結果 |
| [**doublecmd**](https://github.com/vladimiracunadev-create/doublecmd) | [doublecmd/doublecmd](https://github.com/doublecmd/doublecmd) | Pascal | 自由、跨平台的檔案管理器,左右並排兩個窗格 |
| [**obs-studio**](https://github.com/vladimiracunadev-create/obs-studio) | [obsproject/obs-studio](https://github.com/obsproject/obs-studio) | C | 用於直播與螢幕錄製的自由軟體 |

### 🎓 教育與參考 (7)

| Fork | 原專案 | 語言 | 簡介 |
|---|---|---|---|
| [**computer-science**](https://github.com/vladimiracunadev-create/computer-science) | [ossu/computer-science](https://github.com/ossu/computer-science) | HTML | 免費電腦科學自學路徑（OSSU） |
| [**math**](https://github.com/vladimiracunadev-create/math) | [ossu/math](https://github.com/ossu/math) | — | 免費數學自學路徑（OSSU） |
| [**manim**](https://github.com/vladimiracunadev-create/manim) | [ManimCommunity/manim](https://github.com/ManimCommunity/manim) | Python | 社群維護的數學動畫 Python 框架 |
| [**asm-atari-2600**](https://github.com/vladimiracunadev-create/asm-atari-2600) | [johnidm/asm-atari-2600](https://github.com/johnidm/asm-atari-2600) | Assembly | Atari 2600 遊戲組合語言範例原始碼 |
| [**SPHEREX**](https://github.com/vladimiracunadev-create/SPHEREX) | [mauriciovalenzuela742/SPHEREX](https://github.com/mauriciovalenzuela742/SPHEREX) | Jupyter Notebook | NASA Space Apps 2026 駭客松的團隊倉庫（Planet X and SPHEREx 挑戰）；6 人專案 |
| [**SpacePixels**](https://github.com/vladimiracunadev-create/SpacePixels) | [ppissias/SpacePixels](https://github.com/ppissias/SpacePixels) | Java | 天文 FITS 影象分析，用於檢測小行星、彗星、衛星和移動天體 |
| [**moodle**](https://github.com/vladimiracunadev-create/moodle) | [moodle/moodle](https://github.com/moodle/moodle) | PHP | 開源學習平台 |
