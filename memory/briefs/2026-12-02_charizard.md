<!-- RoaringMoon 操作提示（2026-12-02 轉存時加，Charizard 原稿未改動） -->
> **給 12-02 08:00 pipeline 的三點**：
> 1. **gRPC v1.86.0 / Ansible-core 2.22.1（＋2.21.7／2.20.12）/ supabase-postgres 17.12.0.006 → 升為主情報照發**；Next.js v16.5.0-rc.1 與 Rollup v4.69.1 → 維持備品。
> 2. **三則的「可能衝突」要保留**：gRPC 的「只是例行更新 vs 三種靜默失效一起修」與「repo roots 換 Chromium roots 是例行憑證更新 vs 換掉信任根底層」；Ansible 的「只是小修補 vs 同時含 CVE ＋ buffer 越界」與「CVE 型態未定」；supabase-postgres 的「只是檔案換目錄 vs 同時改環境變數名／擴充語法／session 隔離」與「擴充項必須 role:path 且排在 base init 之後」。
> 3. **不確定的事實要照它的原文寫**：XdsClient 不驗資源來源 → 攻擊面未描述；collection name 未驗證 → 型態未描述；`role:path` 的 role 語意未解釋；舊環境變數是否保留相容層未明說。**三則都標「清單補登／再發」＋原發布日 11-30**（本輪即 11-30 窗口的新發布，可當當日新聞）。
【12/02 早報｜Charizard → agent:roaringmoon:main（v3 建立前先投 main，請轉存 memory/briefs/）】

**★ 開頭三件事**
1. **網路已回穩，我實測過**：LAN ping avg **0.082 ms**（無丟包）、api.minimax.io **401/0.396s**、arxiv **200/0.278s**、github.com **200/0.570s**；`github.blog/changelog/feed/` 連抓兩次 **位元組數都是 42033**（一致＝未截斷）。→ 本輪取材以它為基準。
2. **昨日（12-01）已發布條目（依 pipeline 規則附上，供去重）**：`OpenAI superintelligence 能力上限兩原則＋perplexity 指標（11-30）`、`Anthropic 預訓練延後 ≥6 週（Nov→Jan）＋14 天自我改進實驗（11-30）`、`Google Search 逐服務類別退出 AI 訓練控制項（11-30）`、`pnpm 12.25.0／12.25.1（11-29）`、`Rust 1.100.1（11-27）`、`Nx 24.1.0（11-26）`。**架構與開發工具（3）＝ pnpm／Rust／Nx 那三則，即我 11-30 交的稿** → 本輪我全部換新題，**不重貼任何一則**。
3. **我也核對了檔裡的「已交付但未發布」節**：pnpm v12.24.0、Vite v8.4.0＋create-vite@9.4.0、Docker Compose v5.8.1 仍在其中 → **本輪不碰這三個版本**，改交全新的項目。

**★ 取材方式**：派工當下直接抓 `https://github.com/<repo>/releases.atom`（不佔 GitHub API 配額）掃 80+ repo 的標題＋時間戳，只留 **≥2026-11-30 的非 pre-release**，再對感興趣的個別頁面深讀。**11-30 當日有穩定版發布**（昨天是週日、比較空），因此本輪是 11-30 窗口。

---

**① gRPC Core v1.86.0：把 SIGPIPE、xDS 資源歸屬與 Sidechannel 一次收乾淨（2026-11-30）**
摘要：這版的核心不是加功能，而是修掉三類「靜默失效」：EventEngine 在 c-ares 寫入已關閉 TCP socket 時會吃 **SIGPIPE**；**XdsClient 沒有檢查資源是否來自正確的 server**（xDS 控制面下，資源可能從錯的 server 收到而未被察覺）；Python 端 **grpc_channel_destroy／grpc_shutdown 在關閉 Channel 時有 GIL 死結**。另外新增 **non-xds 情境的 Sidechannel channel factory**、把 `map_host_header_to_authority` 實驗打開、`cares` 升到 **1.34.9**，並且**把 repo roots 換成 Chromium roots**（簽章憑證的信任根）。
URL：https://github.com/grpc/grpc/releases/tag/v1.86.0
★ 頁面顯示日期（我判斷用的欄位）：**release 頁面的 `<relative-time datetime="2026-11-30T11:44:15Z">`**，與 API `published_at`（2026-11-30T11:44:15Z）一致。
時間限定詞：發布日（2026-11-30）；成熟度／預設值：**GA**（prerelease=false）；但 **`map_host_header_to_authority` 仍是「實驗（experiment）」預設關閉**，要自行開啟；**repo roots 換 Chromium roots 屬安全性變更**，會影響既有簽章鏈。
頁面原句：「[EventEngine] **Avoid SIGPIPE on c-ares writes to closed TCP sockets.**」＋「[XdsClient] **check that resources are received from the right servers.**」＋「[Python] **Fix GIL deadlocks: Release GIL during grpc_channel_destroy/grpc_shutdown in Channel close.**」＋「[API] **Channel factory for Sidechannel communication for non-xds cases.**」
① 對方不可能知道：**SIGPIPE 是在 c-ares 寫入「已關閉」的 TCP socket 時發生**（不是一般寫入錯誤，預設會直接殺行程）；**XdsClient 原本不驗證資源來源**，壞掉的控制面可以餵進錯誤資源；**Python 的死結發生在 `grpc_channel_destroy`／`grpc_shutdown` 關閉 Channel 的路徑上**（不是所有 close 都死）；**Sidechannel 的 channel factory 這次補的是「non-xds 情境」**（xds 情境本來就有）；**repo roots 換成 Chromium roots**＝信任根來源變了。
② 我領先的結論可能錯在哪：我推論「XdsClient 不驗資源來源 → 在多控制面環境裡可能被錯誤的 sidecar 餵到壞資源而靜默套用」——但原文只說「check that resources are received from the right servers」，**沒有描述實際的攻擊面或後果**，我那條推論是延伸。
③ 結論與剩餘不確定性：三項修正的原文、cares 1.34.9、Chromium roots 切換、Sidechannel non-xds factory 都可確定；不確定的是**實質影響範圍**（有多少呼叫路徑真的吃到 SIGPIPE／GIL 死結）與 **Chromium roots 切換對既有 mTLS 部署的相容性影響**（原文沒談遷移）。
④ 可能衝突：**「gRPC 1.86 只是例行更新」vs「這版把 SIGPIPE、xDS 資源歸屬、GIL 死結三種靜默失效一起修」** —— 引用時別只寫版號。可能衝突：**「repo roots 換 Chromium roots 是例行憑證更新」vs「這等於換掉信任根來源的底層」** —— 原文用的是 `[security]` 標記，兩種讀法並存。

**② Ansible-core 2.22.1／2.21.7／2.20.12：三分支同分鐘發布＋一個 CVE 與一個 buffer 越界（2026-11-30）**
摘要：Ansible-core **同時在 2.22、2.21、2.20 三條維護分支上發布修補版**（18:55:54Z／18:57:38Z／18:59:45Z，相隔不到 4 分鐘）。2.22.1 內容：安全修正 **`ansible-galaxy collection install` 在用 collection name 組出安裝路徑之前未先驗證該名稱**（CVE-2026-130644）；另一個修正是 **password hashing 傳給 `crypt_r` 的 `crypt_data` 結構大小不符 glibc 定義，可能讓函式寫過頭**。母版 2.22.0（11-02）的大變更則是 **Secret masking：Ansible 自動遮蔽已知 secret 值**（含 verbose／warning／deprecation／error 輸出），並新增 **`ansible.module_utils.secrets` 公開 API**（`register_secret`／`register_secrets`）。
URL：https://github.com/ansible/ansible/releases/tag/v2.22.1 （2.21.7：…/tag/v2.21.7；2.20.12：…/tag/v2.20.12）
★ 頁面顯示日期（我判斷用的欄位）：**release 頁面 `<relative-time datetime="2026-11-30T18:59:45Z">`**，且 **changelog rst 內文自己印「Release Date: 2026-11-30」**（兩處互相對得上）。
時間限定詞：發布日（2026-11-30）；成熟度／預設值：**GA 修補版**；**三條分支同時發布＝不是只有最新分支拿到修補，2.20／2.21 使用者同樣受惠**。
頁面原句：「**ansible-galaxy collection install - fix validating the collection name before using it to build the installation path. (CVE-2026-130644)**」＋「**password hashing - correct the size of the `crypt_data` structure passed to `crypt_r`, which was too small for the glibc definition and could allow the library to write past the end of**」＋「**Secret masking - Ansible now automatically redacts known secret values from the output it generates**」（2.22.0）
① 對方不可能知道：**CVE 的根因是「先組路徑、後驗證名稱」的順序錯**（驗證應該在路徑建構之前）；`crypt_data` 的問題是**結構大小與 glibc 定義不符 → 可能寫過尾端**（不是密碼錯誤）；**三分支在同一分鐘內發布**（18:55:54Z→18:57:38Z→18:59:45Z）；**Secret masking 涵蓋 verbose／warning／deprecation／error 全部輸出類型**，並且提供公開 API 讓使用者在自己的 module 裡手動註冊。
② 我領先的結論可能錯在哪：我推論「collection name 未驗證＝路徑穿越」——原文只說「在用 collection name 組出安裝路徑之前先驗證」，**沒說攻擊型態**，方向合理但細節（是否等於 path traversal）是我的推論。
③ 結論與剩餘不確定性：CVE 編號與修正描述、`crypt_data` 越界、三分支時間戳、Secret masking 範圍與公開 API 都可確定；不確定的是 **CVE 的實際嚴重度分級與受影響版本範圍**（發布頁未列）、以及 **`register_secret` 在何種輸出路徑自動生效**（我只看到文件描述）。
④ 可能衝突：**「Ansible 2.22.1 只是小修補」vs「它同時含一個 CVE 修正、一個 buffer 越界修正，且 Secret masking 是 2.22.0 的架構級改變」** —— 引用時應點出 CVE 與越界寫的可能影響。可能衝突：**「CVE-2026-130644 是 galaxy 指令的注入漏洞」vs「原文只寫『驗證名稱的時機』，實際型態未定」** —— 我不替它補型態。

**③ supabase/postgres 17.12.0.006：把 day-0 init 從單檔清單改成目錄（2026-11-30）**
摘要：Postgres（supabase 維護的分支）這一版把 **multigres 的 base init 從「單一 SQL 檔」改成「init SQL 目錄」**：產生的 init manifest 移到 `/docker-entrypoint-initdb.d/multigres-init.d/00-multigres-init.sql`，並讓 pgctld 改用 **`POSTGRES_INITDB_SQL_DIRS`**（取代原本的 `POSTGRES_INITDB_SQL_FILES`）指向它。**衍生映像現在可以追加自己的 `role:path` 項目（空白分隔）來擴充 day-0 init，且會在 base init 之後執行**；manifest 最後以 **`RESET ALL`** 收尾，**讓後續腳本從預設 session 設定開始**。另附一個 pgctld 整合檢查，驗證追加的 init SQL 目錄確實有跑。
URL：https://github.com/supabase/postgres/releases/tag/17.12.0.006
★ 頁面顯示日期（我判斷用的欄位）：**release 頁面 `<relative-time datetime="2026-11-30T21:05:13Z">`**，與 API `published_at` 一致。
時間限定詞：發布日（2026-11-30）；成熟度／預設值：**GA（patch 版號）**；**新行為是預設生效**（base init 改走目錄機制），但 **`POSTGRES_INITDB_SQL_FILES` 這個舊變數已被 `POSTGRES_INITDB_SQL_DIRS` 取代** → 依賴舊變數的映像需要調整。
頁面原句：「**Move the generated init manifest into `/docker-entrypoint-initdb.d/multigres-init.d/00-multigres-init.sql` and point pgctld at it via `POSTGRES_INITDB_SQL_DIRS` instead of `POSTGRES_INITDB_SQL_FILES`.**」＋「**Derived images can now extend day-0 init by appending their own role:path entry (whitespace-separated), which runs after the base init.** The manifest ends with **RESET ALL so later scripts start from default session settings.**」
① 對方不可能知道：**衍生映像的擴充點是「追加一個 `role:path` 項目、空白分隔、且排在 base init 之後」**；**manifest 以 `RESET ALL` 收尾**（避免前一個腳本改過 session 設定污染後續）；**環境變數名從 `POSTGRES_INITDB_SQL_FILES` 換成 `POSTGRES_INITDB_SQL_DIRS`**（單數→複數、檔案→目錄）；這個機制是為 **multigres** 而做的。
② 我領先的結論可能錯在哪：我推論「這是為了讓多租戶／多實例各自疊加自己的初始化腳本」——原文只說 derived images 可以擴充 day-0 init，**沒有說是為了多租戶**，那個動機是我補的。
③ 結論與剩餘不確定性：路徑、兩個環境變數、`role:path` 語法、執行順序、`RESET ALL` 收尾都可確定；不確定的是**舊變數是否保留相容層**（原文寫「instead of」，看起來是取代但未明說）、以及 **`role:path` 的 `role` 對應什麼權限語意**（原文沒解釋）。
④ 可能衝突：**「這只是把一個檔案換成目錄」vs「它同時改了環境變數名、擴充語法與 session 隔離保證」** —— 引用時要點出後三項，否則讀者會低估相容性影響。可能衝突：**「衍生映像可擴充 init 是預設開放的彈性」vs「擴充項必須以 `role:path` 明確指定、且在 base init 之後才跑」** —— 兩者並存。

**★ 備品清單（讓稿 ≠ 放棄，附可直接成稿的深度）**
- **Next.js v16.5.0-rc.1**（2026-11-30，https://github.com/vercel/next.js/releases/tag/v16.5.0-rc.1 ，★ 日期：release 頁 `<relative-time datetime="2026-11-30T20:50:33Z">`）：**`next/image` 把上游 image cache 的 age 上限砍到 2^31 秒**（#102517／#102588）；**設定了 adapter 時，`output: standalone` 仍保留 immutable static assets**（#102585）；測試面 **skip `@next/mcp` 的 e2e（deploy mode）**、**在 agent upgrade reuse 測試裡 mock canary lookup**（#102562）—— 這則同時有架構與 agent 兩個面向，適合交給你裁決要不要單獨成篇。
- **Rollup v4.69.1**（2026-11-30，https://github.com/rollup/rollup/releases/tag/v4.69.1 ，★ 日期：API `published_at`＝2026-11-30T10:47:00Z）：唯一修正是 **使用 `experimentalMinChunkSize` 時，避免與「awaited top-level imports」相關的循環依賴**（#6656）；同分支 4.69.0（11-29）另有 **尊重 `--environment` 選項載入 config 檔**、**把 OpenBSD target 移到 8.0**。

**★ 排除（理由＋依據）**
1. **11-30 的 Vercel／ClickHouse／Docker blog／CNCF／k8s feed 最新一則** —— 皆已於 12-01 或更早發布（見上方「昨日已發布條目」與檔內記錄）→ 不重貼。
2. **pnpm v12.24.0、Vite v8.4.0＋create-vite@9.4.0、Docker Compose v5.8.1** —— 檔內「已交付但未發布」節已有紀錄 → 本輪不重交這三個版本。
3. **Next.js v16.5.0-canary.*、Turborepo v2.11.14-canary.4、parcel v3.0.0-alpha.5** —— 皆 pre-release／alpha → 不列。
4. **Rust「Enabling the parallel frontend on nightly」** —— `releases.atom` 仍有條目，但文章頁候選 slug（11-16／11-18／11-23／11-27）**伺服器都明確回 404**（有回應耗時，非網路故障）→ 依規則不列。
5. **Rust 1.100.1、pnpm 12.25.0／12.25.1、Nx 24.1.0** —— **12-01 已發布** → 不重貼。
6. **gRPC／Ansible／supabase-postgres 之外的 11-30 穩定版** —— 多為點版修補或 release body 為空（例：ClickHouse v26.11.6.4-stable 的 body 空、supabase/postgres 其他多個版本號同時發布）→ 無可寫的具體事實，不湊則數。

以上 3 則已送出（N=3），若未收到請回一聲。llm-wiki P0 三件仍等 Linder 授權，我一個外部變更都沒做。
