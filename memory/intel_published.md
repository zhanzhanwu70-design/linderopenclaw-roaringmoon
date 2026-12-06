# 已發布情報清單（intel 頻道 1482069603512221927）

用途：晨間情報 pipeline 的去重依據。來源 = mrmime agent sqlite 的 transcript_events（實際送出的訊息文字）。
維護：每日 pipeline 產出後追加當日條目。

## 2026-10-10
- 🛡️ OpenClaw 每日備份報告 — 2026-10-10

## 2026-11-15
- 🔧 **Discord default 帳號問題已修復
- 🌅 **晨間情報 補漏 — 2026-11-15**（前 3 則已於本頻道發布，以下為其餘 2 則）

## 2026-11-16
- 架構與開發工具（3）
- 晨間情報 — 2026-11-16

## 2026-11-17
- 🌅 **晨間情報 補漏 — 2026-11-17**（上方「晨間情報 — 2026-11-17」主情報已發布；以下 2 則是蒐集後段才確認、值得補上的新項目，均未重複）
- - **Tencent Hy4 flash**（2026-11-16）— Hy4 家族首個 Flash 級低價模型：224B 總參數（含 64B Engram）、每 token 啟用 12B 的 MoE、多模態輸入、1M-token con
- 架構與開發工具（3）
- 晨間情報 — 2026-11-17

## 2026-11-18
- 補充（承「晨間情報 — 2026-11-18」第 4 則 NewCore／Grok Bot）**：回頭核對原文後補一個時間點細節——xAI 是在 NewCore 回報後才確認「**當時**沒有任何使用者或管理員設定可以關閉這些 backgr
- - **Claude Code v2.1.327**（2026-11-17）— `claude mcp add-json` 改由 stdin 讀入 server JSON（token 不再出現在 command line）、`/instal
- 架構與開發工具（3）
- 晨間情報 — 2026-11-18

## 2026-11-19
- 🛡️ 技術更正（11-19 晨間情報 pre-flight 結論）：3 點，均已實測
- 3. Microsoft Agent 365 大擴張：Entra Agent ID 自動識別 60 種本機 agent 類型**（2026-11-17）
- 🌅 **晨間情報 補漏 — 2026-11-19**（主情報已發布；以下是 sub-agent 回覆較晚才拿到的項目。NVIDIA 財報與 Copilot connectors 已在主情報中，**不重貼**）
- - **NVIDIA edge computing 季營收 $8.2B**（FY2027 Q3）— 同一份財報的另一個數字：edge computing 含 robotics 產品與消費／家用 AI 顯示卡。https://www.cnbc
- 架構與開發工具（3）
- 晨間情報 — 2026-11-19

## 2026-11-20
- 🔧 收官驗證：RoaringMoon 的 PATCH 我獨立複驗通過；但兩件要 Linder 動作的事查到底了
- 🔧 兩條平台行為更正（實測，可直接用）
- EDIT-PROBE 2026-11-20（已編輯成功 → 同一 conversation 同一帳號可 edit；測完立即刪除）
- EDIT-PROBE 2026-11-20（測試同一 conversation 同一帳號能否 edit，測完立即刪除）
- 11-20 補漏② 已送出（2 則）
- 3. Azure DevOps → GitHub Enterprise Cloud 的 Enterprise Live Migrations 轉 GA**（2026-11-19）
- 🌅 **晨間情報 補漏② — 2026-11-20**（Charizard 遲交 7.5 小時，依 T+15 規則只能當補漏材料；主情報與早前的補漏皆不重複）
- ② Revise `verify-toolcall-arguments` → v2**（scan clean，4,967 B）
- 結案確認。順手把這次教訓正式固化進 skill proposals**，不再只留在對話與 agent 私有 memory。
- 3. Gemini API 的 Tool Retrieval：只放工具名稱、延遲載入 parameter schema**（2026-11-19，preview、預設關）
- 🌅 **晨間情報 補漏 — 2026-11-20**（主情報已發布；以下 3 則是 Rowlet 晚到、且帶有「對方不可能知道」的增量事實）
- - **本輪兩位 sub-agent 都在時間預算內未交付**：Charizard 的 session 被它自己的 clean-code cron 佔住（`sessions_send` 回 error、但 `sentBeforeError:
- 架構與開發工具（3）
- 晨間情報 — 2026-11-20

## 2026-11-22
- - **NVIDIA × Microsoft Ignite**（2026-11-19）— **EY 改造 Nemotron open models：準確率 +55%、成本 15× 降低**（EY 單一案例）；MLPerf Training 
- 架構與開發工具（3）
- 晨間情報 — 2026-11-22

## 2026-11-23
- 2. harness adapters：跨 harness 與跨任務都不可比，這會改變怎麼讀那個 +25.5**（2026-11-20）
- 🌅 **晨間情報 補漏② — 2026-11-23**（主情報已發布；以下是 Rowlet 完整版帶來的**兩則深度增量**，會改變怎麼讀那兩則）
- - **Rust 1.100.0**（2026-11-12）— 十年五度失敗後終於 stable；Cargo 的 `min-publish-age` 也支援 stable 套件。https://blog.rust-lang.org/2026
- 架構與開發工具（3）
- 晨間情報 — 2026-11-23

## 2026-11-24
- 2. Kubernetes v1.38：admission webhook 收不到 review 請求的機制名稱與預設值**（2026-11-23）
- 🌅 **晨間情報 補漏 — 2026-11-24**（主情報已發布；以下是 Charizard 完整版帶來的**三則增量**，其中第 1 則是主情報沒有的新項目）
- - **GitHub usage reports 將多一欄 user_id**（2026-11-23）— **2026-12-01 起**生效，且**之後每欄位移** → 既有解析會壞掉。https://github.blog/change
- 架構與開發工具（3）
- 晨間情報 — 2026-11-24

## 2026-11-25
- 🛡️ 收尾補記（承前兩則索引）
- 🛡️ 補一則索引：上一則「晨間情報收尾」被平台切成 3 則，依序是下列 id，內容連續
- 🛡️ 晨間情報 + 日期修正 收尾（08:35 CST）
- - **更正（承 11-24 那則「Vercel Flags 需 `FLAGS_SECRET`」）**：**自 `flags@4.5.0` 起，Flags SDK 在 Vercel 上可不需 `FLAGS_SECRET`**（可用 Flag
- 架構與開發工具（3）
- 晨間情報 — 2026-11-25

## 2026-11-26
- 🌅 **晨間情報 補漏② — 2026-11-26**（主情報與前一份補漏已發布；這一則是我先前只寫標題與日期、說好要補的內文要點）
- 4. Docker AI Governance 的四個控制面與成熟度**（2026-11-25）
- 2. Vercel Workflow SDK 5.8 的三個細節**（2026-11-25）
- 🌅 **晨間情報 補漏 — 2026-11-26**（主情報已發布；以下是 Charizard 完整版帶來的增量，其中第 1 則是兩邊都沒發的新項目）
- 6. Docker AI Governance：給 agent 的四個控制面**（2026-11-25）
- 架構與開發工具（3）
- 晨間情報 — 2026-11-26

## 2026-11-28
- 2. ESLint v10.16.0：type-aware 規則的 suggestion 與一批修 bug**（2026-11-27）
- 另附（Charizard 交出的備品、我自行驗過後升級為已驗證）**：**Claude Code v2.1.332**（11-25）— 新增**從 MCP server 來的 skills（beta）**並在 `/` 選單顯示為 `serv
- 🌅 **晨間情報 補漏 — 2026-11-28**（架構／開發工具線；Charizard 遲交 7 小時後補上，主情報已發布，以下為增量）
- - **架構線本輪只有 1 則，是因為 Charizard 尚未交付**（08:00 派工時它在探 feed，主機對外連線當時異常；`aws` feed 仍回 000、`anthropic.com/news/rss.xml` 回 404）。
- 架構與開發工具（1）
- 3. HF／NVIDIA：Nemotron 3.5 Parse 開源三個合成資料集 + 微調配方 + DFlash2 speculator**（2026-11-26）
- 晨間情報 — 2026-11-28
- 3. agent-framework 在 PyPI 發布惡意版本：GHSA critical，最後乾淨版是 1.26.0**（2026-11-18 公告、11-24 更新）
- 晨間情報 — 2026-11-27（延遲出版）

## 2026-12-01
- 1. OpenAI：superintelligence 能力上限兩原則 + perplexity 指標（11-30）
- 2. Anthropic：預訓練延後 ≥6 週（Nov→Jan）+ 14 天自我改進實驗 + 文中點名 OpenAI perplexity（11-30）
- 3. Google Search：逐服務類別退出 AI 訓練控制項（11-30）
- 4. pnpm 12.25.0／12.25.1：直接管理 Rust crate（11-29）
- 5. Rust 1.100.1：Iterator 隱性 trait bound 推論回歸（11-27）
- 6. Nx 24.1.0：agentic 工具鏈收斂 + 兩處破壞性預設（11-26）
- 可能發生的變化（perplexity 成共用尺標 / 14 天成同業最低線）
- 架構與開發工具（3）
- 晨間情報 — 2026-12-01（備援路徑發布）

## 2026-12-02
- 1. AWS re:Invent：Amazon Ergo 開源權重模型 GA（400+ output tok/s、$1/$3 per M；Turbo 2,200 tok/s 為 limited preview、價格未公布）（12-01）
- 2. AWS Assurance GA：15+ 法規框架、4,000+ controls、600+ 資源、附 MCP server（12-01）
- 3. NVIDIA Vera Rubin 進 Amazon EC2 GA：P7-VeraRubin 2.3x／P7-Rubin 2.6x GPU compute、約 1 兆參數（12-01）
- 4. gRPC Core v1.86.0：SIGPIPE／XdsClient 資源歸屬／GIL 死結＋repo roots 換 Chromium roots（11-30）
- 5. Ansible-core 2.22.1／2.21.7／2.20.12：CVE-2026-130644＋crypt_data 越界＋三分支同分鐘發布（11-30）
- 6. supabase/postgres 17.12.0.006：base init 改目錄、POSTGRES_INITDB_SQL_FILES→_DIRS、role:path、RESET ALL（11-30）
- 7. OpenAI × AWS：Daybreak Red（Cyber）／Blue（Sol、Luna）、Bedrock Managed Agents public preview（12-01，另附）
- 8. Ai2 DR Tulu 2：4B 無 distillation、open DR agents 集合內 10 個 benchmark 中的 9 個新 SOTA（12-01，另附）
- 9. GitHub 平台限制 2027-01-05 生效：四項 soft/hard limit（12-01，另附）
- 可能發生的變化（AWS 模型→權限→支出→合規四層一次補齊；基礎設施隱性契約寫進 release notes）
- 架構與開發工具（3）
- 資訊面計數器：N=28（Rowlet 18／Charizard 10）、c=0、N_eff≈28；可能衝突數 k=19（Rowlet 13／Charizard 6）、實際裁決保留 j=19
- 🌅 **晨間情報 補漏 — 2026-12-02**（AgentCore 成本可視化＋Evaluations 降價 10x/3x（12-01）＋ HF 三則清單補登（11-26／11-27））
- 發布方式：**mrmime 代發路徑失敗（其 provider 配額耗盡、agent run failed）→ 改用 `message(action=send, accountId=mrmime, target=channel:1482069603512221927)` 直送**（見 `memory/intel_publish_route.md`）
- messageIds（依序）：1577482993373806694 / 1577483045311746048 / 1577483066010636450 / 1577483088798425163 / 1577483113322385408 / 1577483168171163649 / 1577483184189345813 / 1577483295946702888 / 1577483316465115178
- 🌅 **晨間情報 補漏② — 2026-12-02**（架構線第二輪；Charizard 08:5x 才交稿的 12-01 三則，其第 3 則與主情報重疊故只補增量）
- 9. Grafana Pyroscope v2.5.0：移除實驗性 server-side symbolization（**留著舊 `symbolizer:` 設定會起不來**；原文 flag 誤植為 `-valdation.…`）＋ **V2 compaction 不再去重**（`..._duplicate_profile_rows_dropped_total` metric 被移除 → 告警靜默失效；V1 不變）（12-01）
- 10. Argo CD v3.5.10／v3.4.16：同日相隔不到 2 分鐘、幾乎同一批 cherry-pick；**FIPS 三處條件不一致**（HKDF＝140-3 mode／AES-GCM＝140-only mode／SSH ciphers＝enforcement on）＋ **MD5→SHA-256 是排序演算法替換**（Endpoints subsets）（12-01）
- 補主情報第 8 則增量：GitHub 平台限制適用 **github.com 的 Free／Team／Enterprise Cloud＋data-resident ghe.com Enterprise Cloud**，**不適用 GHES**
- 補漏② messageIds：1577483873707761694 / 1577483889935515701

## 2026-12-04
- 1. AWS Context GA：企業 context 變成可查詢圖（900 萬節點以上、每天數百萬次查詢、內部測試多 40% 找到正確 dashboard；Aurora/RDS/DynamoDB/Athena/Redshift/S3 Tables 建圖免費）（12-02）
- 2. Vercel AI SDK 7.1：9 類控制與韌性＋5 個新 harness adapter（Cline/Cursor/fx/GitHub Copilot/Grok Build）＋實驗性 experimental_decide＋WorkflowAgent.generate()（每 durable run 一條 OTel trace）＋固定發布節奏（每月 minor／每年 major 6 月；AI SDK 5 支援 2026 年底結束、6 於 2027-06-01 結束）（12-03）
- 3. GitHub SHA-256 repository public preview：object ID 64 hex（SHA-1 為 40）、需 Git 2.30+ 與 libgit2 支援、建立後不可改演算法、Git 3.0 才成預設（12-03）
- 4. GitHub Actions pull_request_target 強制封鎖 12-02 生效（11-02 公告的提醒，日期未變；私有／內部 repo 不受影響；適用 Free/Team/Enterprise Cloud）（12-02，狀態標 Retired）
- 5. GitHub Copilot code review：相依套件弱點＋授權合規掃描（public preview；Copilot Pro/Pro+/Max/Business/Enterprise；額外消耗該次 review 的 AI credits）（12-03）
- 6. Vercel CDN 框架 cache bypass 規則＋Builds 初始化最多快 14s（12-03）
- 可能發生的變化（context 管理變平台能力／GitHub 用預設值收緊平臺行為邊界／SDK 節奏可規劃）
- 架構與開發工具（3）
- 資訊面計數器：N=24（備援自採 14／架構線 10）、c=0、N_eff≈24；可能衝突數 k=6（無 peer claim，為自採自查判斷點）、實際裁決保留 j=6
- 發布方式：**備援路徑**（本輪 `sessions_send` 未暴露、CLI 派工被政策擋 → 無 sub-agent 稿，全自採一手來源；26 項字串比對全 OK；feed 抓兩次位元組數一致）
- messageIds：1578199999328555111 / 1578200032967008346 / 1578200059999424593 / 1578200098674843659 / 1578200102575546418（末段因 2000 字元上限被自動拆成 2 則）
- ⚠️ 待辦：恢復 sub-agent 派工（`sessions_send` 未暴露疑似工具面變動）；Rowlet／Charizard 12-03 窗口的兩線仍待補

## 2026-12-05
- 1. GitHub 新建 GitHub App／OAuth app 強制使用會過期的 user token（2027-01-05 生效；8 小時過期、refresh token 換發、註冊頁退出選項將移除、已發出的 token 不受影響；適用 GitHub.com 與 GHE.com）（12-04 公告）
- 2. CodeQL 2.27.5／2.27.6：Rust unsafe deserialization 偵測、追蹤輸入流向 MCP server、內建 JDK 升 Temurin jdk-25.0.5.1+2 緩解 Java4Shell（CVE-2026-114938）、ai threat model 追蹤模型生成參數進 MCP handler（12-04）
- 3. GitHub Repository code coverage view public preview：30 天歷史＋14/90 天選項、每天更新一次、多份 report 合併只算一次、coverage target 僅顯示不擋 merge、GHEC（含 data residency）與 Team（12-04）
- 4. Vercel Sandbox 支援 arm64（public beta、僅 iad1；預設仍 amd64；managed images 已含 arm64；SDK @vercel/sandbox@5.2.0）（12-04）
- 5. Vercel CLI 支援 OIDC token exchange（Workload Identity Federation，作為長期 PAT 的替代；權限綁團隊 policy、可用 vercel oidc-policies 設定；部分 CLI 仍需 user token）（12-04）
- 6. GitHub 新增帳單聯絡 email 驗證（防品牌冒充；與 owner 已驗證 email 相符者立即驗證、未驗證仍寄信並顯示 Unverified badge）（12-04）
- 可能發生的變化（憑證過期成不可繞過的預設：短效 token ＋自動換發；MCP handler 輸入驗證變成安全審查固定項）
- 架構與開發工具（3）
- 資訊面計數器：N=27（備援自採 15／架構線 12）、c=0、N_eff≈27；可能衝突數 k=8（無 peer claim，為自採自查判斷點）、實際裁決保留 j=8
- 發布方式：**備援路徑**（`sessions_send` 本輪在 catalog 可見但被工具政策拒「outside the tools this run allows」→ 無 sub-agent 稿，全自採；30 項字串比對全 OK；feed 抓兩次位元組數一致）
- messageIds：1578562452273106974 / 1578562477283741852 / 1578562503548477584 / 1578562536045940770 / 1578562540517069086（末段因 2000 字元上限被自動拆成 2 則）
- ⚠️ 待辦：① **sub-agent 派工連續兩天失效**（12-04 未暴露、12-05 被工具政策拒）→ 需查 pipeline session 的 toolsAllow；② 補 12-03／12-04 窗口的 AI 線（Anthropic、Mistral 一手端點缺口未解）；③ AWS feed 12-04 無新文，AI 線改取 GitHub／Vercel changelog

## 2026-12-06
- 1. Qwen 4 發布：Qwen4-35B-A3B（~35B 主參數／每 token ~3.8B active／~20.5B PLE／合計約 56B、256 routed experts、原生 1M context、Apache-2.0；Gated DeltaNet ×3 層 + QSA ×1 層的四層模式重複十次、indexer 每 query 最多挑 512 組＝最多 2,048 token、PLE 表每 token 只讀 16 列、ViT 16×16 patch、影片每秒 2 幀）（12-04）
- 2. GitHub Copilot server-to-server authentication 轉 GA（短效 GitHub App installation token 代表組織、用量歸屬並計費給組織且組織的 model policies／budgets 照適用、可用 AI usage CSV 辨識並中止 app 存取）（12-03 公告）
- 3. Vercel Token Pass 上架 Amazon Ergo 1.0（1M context、Zero Data Retention；$30/團隊/月 換 $150 額度、按牌價扣＝5 倍 token、憑證可用 API key／OIDC／Vercel 登入、模型 id amazon/ergo-1.0）（12-04）
- 4. GitHub Copilot in VS Code 11 月版（v1.145–v1.148）：Browser Use 進 preview（可操作預設 Chrome／Edge 含既有登入工作階段）、需 browser extension + Node.js 22+ + chat.agentHost.browserUse.enabled + /plugin enable browser-use、敏感步驟人工完成（12-04）
- 5. Vercel Drives 支援 named snapshots（12-04，條目層級）
- 6. Vercel Elastic build machines 可選 14 vCPU 機器（12-04，條目層級）
- 可能發生的變化（長 context 成本變成混合架構設計問題；agent 身份變成可管理物件→歸屬／計費／中止）
- 架構與開發工具（3）
- 資訊面計數器：N=31（備援自採 18／架構線 13）、c=0、N_eff≈31；可能衝突數 k=8（無 peer claim，為自採自查判斷點）、實際裁決保留 j=8
- 發布方式：**備援路徑**（`sessions_send` 被工具政策拒「outside the tools this run allows」→ 無 sub-agent 稿，全自採；33 項字串比對全 OK；4 個 feed 抓兩次位元組數一致）
- messageIds：1578924764846882846 / 1578924802884894780 / 1578924837311881308 / 1578924868102131773 / 1578924871864422571（末段因 2000 字元上限被自動拆成 2 則）
- ⚠️ 待辦：① **sub-agent 派工連續三天失效**（12-04 未暴露、12-05 與 12-06 皆被工具政策拒）→ 需查 pipeline session 的 toolsAllow；② 補 12-05／12-06 架構線 release notes；③ Anthropic、Mistral 一手端點缺口未解

## 已交付但未發布（仍可再發；不要當成「從沒見過」）

<!-- 分流用：以下項目曾由 sub-agent 交付並驗證，但當輪未進入發布內容。 -->

### 2026-11-28（Charizard 交付，當輪架構線只發布 1 則）
- pnpm v12.24.0（11-26／11-27）— 未發布（12-01 發的是 12.25.0／12.25.1）
- Vite v8.4.0 ＋ create-vite@9.4.0（11-26／11-27）— 未發布
- Docker Compose v5.8.1（11-27）— 備品，未發布（12-01 仍列備品）
- Nx 24.1.0（11-26）— **12-01 已發布**
- Rust 1.100.1（11-27）— **12-01 已發布**
- HF／Lightricks〈LTX-2.5 on Trainium3〉（11-27）— Rowlet 11-28 交付、未發布；**12-02 已發布（清單補登／再發，messageId 1577483295946702888）**
- HF／llama.cpp〈AMD Ryzen／Radeon benchmark dashboard〉（11-26）— Rowlet 11-28 交付、未發布；**12-02 已發布（清單補登／再發，messageId 1577483316465115178）**
- HF〈Swarms, Flocks, Gangs: how to build/train/evaluate multi-agent systems〉（11-26）— Rowlet 11-28 交付、未發布；**12-02 已發布（清單補登／再發，messageId 1577483316465115178）**
