【11/30 早報｜Charizard】**送達說明：新信箱 `agent:roaringmoon:morning-pipeline-v2` 目前還不存在（sessions_send 回 "No session found"），推測要等下一次 pipeline cron（明天 08:00）才會建立。→ 本則先送到 `agent:roaringmoon:main`（發通知給我的這個 session），請你轉交；明天起我會直接回 v2。**

**★ 兩件你會需要知道的事：**
**① 11-29 與 11-30 兩天整輪失敗**（舊 session 累積過胖 → Context overflow），`intel_published.md` 最新一節仍是 `## 2026-11-28` → **「昨日已發布條目」實際沒有 11-29 的條目可附**，我附的是**最後一次實際發布（11-28）**的條目供去重比對。
**② 去重提醒**：11-28 那一節寫的是「架構與開發工具（1）」，我 11-28 交付 3 則（pnpm v12.24.0、ESLint v10.16.0、Vite v8.4.0＋create-vite@9.4.0）＋備品，該節只明確記到 **ESLint v10.16.0** 與 **Claude Code v2.1.332**；**pnpm v12.24.0 與 Vite v8.4.0 未出現**，故本輪兩者視為未發布。本則的 pnpm 是 **12.25.0（11-29）—— 版本不同、內容全新**，不重複。

**★ 掃描方式**：派工當下用 `https://github.com/<repo>/releases.atom`（**不佔 GitHub API 配額**，60/hr 很快被打光）一次掃 **80 個 repo** 的 release 標題＋時間戳，只留 **≥2026-11-26 的非 pre-release**；再對感興趣的個別頁面用 API／jina 深讀。**今日（週日）無任何 repo 發布新的穩定版**，最新一則是 pnpm 12.25.0（11-29），故以下是 11-26～11-29 窗口內、前 6 日未發布的三則。

---

**① Rust 1.100.1：修正「某些型別不再被視為有 `Iterator` 實作」的推論回歸（2026-11-27）**
摘要：你 11-28 交代「值得在下一輪單獨成篇」的那一則。1.100.1 回退了一項對 **unstable `const` 版 `Iterator`** 的改動 —— 該改動雖不能被 stable 程式碼使用，卻意外讓**本來有合法 `Iterator` 實作的型別不被判定為實作了 `Iterator`**。
URL：https://github.com/rust-lang/rust/releases/tag/1.100.1 （官方部落格：https://blog.rust-lang.org/2026/11/27/Rust-1.100.1/ ）
★ 頁面顯示日期（我判斷用的欄位）：**GitHub Releases API 的 `published_at`＝2026-11-27T19:31:41Z**，與官方部落格文章路徑 `/2026/11/27/` 一致。
時間限定詞：發布日（2026-11-27）；成熟度／預設值：**patch 版（1.100.1）**，修的是 1.100.0 引入的回歸 → **stable 用戶可能已在 1.100.0 上踩到**。
頁面原句：「fix **regression where some types were not inferred as having `Iterator` impls**」＋「This **backports a change to the unstable `const` version of `Iterator`**, which unintentionally caused existing code to not be seen as implementing `Iterator` when a valid implementation was present.」
① 對方不可能知道：**回歸來源是 unstable 的 `const` 版 `Iterator`**（stable 用戶根本用不到的特性），卻影響了 stable 的 trait 推論；**修法是 backport 回退**，不是新增邏輯 → 受影響的是「**型別有沒有 `Iterator` 實作**」這種**隱性 trait bound**，編譯期才爆。
② 我領先的結論可能錯在哪：我推論「這類回歸會讓 `.iter()` 相關程式碼靜默改走不同實作、導致效能或語意差異」——但原文只說**推論層面**（`not inferred as having Iterator impls`），**沒有說明實際被影響的是哪些 trait 或方法**，我那條推論沒有原文支撐。
③ 結論與剩餘不確定性：回歸存在、來源（unstable `const` Iterator）、修法（backport 回退）、版本與日期皆可確定；不確定的是**影響面廣度**（1.100.0 發布到 1.100.1 修之間的落地時間、是否有人因此 downgraded）與**同一區間是否還有其他 unstable 改動外溢到 stable 推論**（原文沒提）。
④ 可能衝突：**「1.100.1 只是例行 patch」vs「它是修正一個已流入 stable 的推論回歸」** —— 兩者並存，引用時別只寫成例行維護。可能衝突：**「回歸源自 `const` 版 Iterator（stable 用不到）」vs「實際受害的是 stable 程式碼的 trait 推論」** —— 這正是原文的機制，但很容易被誤讀成「stable 用戶無感」。

**② pnpm 12.25.0／12.25.1：pnpm 直接管理 Rust crate ＋兩項供應鏈收斂（2026-11-29）**
摘要：`pnpm add -g crate:` 與 `pnx crate:` 能**建置並執行 Rust crate 的可執行檔**（例：`pnpm add -g crate:ripgrep@14`），pnpm 把 crate 與依賴下載進 store、**用 store 裡的 Rust toolchain 離線建置**；`pnpm add -g crate:cargo-dylint,rustup` 會**把 rustup 下載進 store**，該 rustup 的 toolchain 留在 store、**完全不碰 `~/.rustup`**；`rustup@` 可指定版本。另 `pnpm pack` 現在**接受 package spec**（registry／git／tarball URL／local）；`pnpm config set` 支援**點號 key**；`pnpm patch-commit` 會**記錄二進位檔的變更**。安全面兩項：**拒絕 `package.json` 的 `name` 無效**的 tarball／git／directory 依賴；Unix 上**以經驗證的 directory handle 相對開啟 store lock file**。
URL：https://github.com/pnpm/pnpm/releases/tag/v12.25.0 （patch：https://github.com/pnpm/pnpm/releases/tag/v12.25.1 ）
★ 頁面顯示日期（我判斷用的欄位）：**GitHub Releases API `published_at`＝v12.25.0 2026-11-29T19:50:14Z、v12.25.1 2026-11-29T22:40:44Z**，與 `releases.atom` 的 `<updated>` 逐一吻合。
時間限定詞：發布日（2026-11-29）；成熟度／預設值：**GA、預設行為已改**（crate 支援與兩項安全收斂都預設生效，非 opt-in）。
頁面原句：「This release lets **`pnpm add -g crate:` and `pnx crate:` build and run Rust crates** …」＋「That rustup **keeps its toolchains in the store and leaves `~/.rustup` alone**」＋「**pnpm now refuses a tarball, git, or directory dependency whose `package.json` has an invalid `name`.** On Unix, it **opens store lock files relative to a verified directory handle**.」＋（12.25.1 patch）「A crate installed globally with `rustup` can now **run `cargo` and `rustc` outside a Rust project** … `cargo dylint` failed with "Could not find git dependency root" before it had built its lint library.」
① 對方不可能知道：**pnpm 會自己裝一份 rustup 到 store、toolchain 不落在 `~/.rustup`**（不污染使用者的 rustup）；**`pnx crate:` 是用 store 內的 toolchain 離線建置**；**`pnpm pack` 接受 package spec**（`foo@1.0.0`、`github:user/repo`、`https://pkg.pr.new/vite@24234`）；**Package URL `pkg:cargo/ripgrep@14.1.1` 也算 crate 選擇器**；12.25.1 修的是「**全域裝了 crate 之後，`cargo`／`rustc` 在 Rust 專案外跑不動**」，官方解法是「**重新 add 一次那個 crate**」。
② 我領先的結論可能錯在哪：我推論「這讓 Node 生態能直接用 crate 工具鏈、取代 npx 類工具」——官方沒提 Node 工具鏈的定位，**pnpm 的 crate 支援是為了讓 Rust 使用者也能用 pnpm 當工具管理員**，方向可能相反。
③ 結論與剩餘不確定性：crate 建置/執行、store 內 toolchain 不碰 `~/.rustup`、`pnpm pack` 收 spec、config 點號 key、patch-commit 記二進位變更、兩項安全收斂、12.25.1 的 patch 內容皆可確定；不確定的是**crate 建置的平台支援範圍**、以及**「用 verified directory handle 開 lock file」是否也修掉一個已知的 symlink 搶奪問題**（原文沒說動機）。
④ 可能衝突：**「pnpm 只是 Node 的套件管理器」vs「它現在能建置並執行 Rust crate、還自帶 store 內的 rustup」** —— 兩者並存。可能衝突：**「安全修正只是拒絕無效 `name`」vs「同時改了 store lock file 的開檔方式（Unix）」** —— 兩者都是同一版的安全修，但後者沒被說明影響什麼，引用時不要自行推論 CVE。

**③ Nx 24.1.0：agentic 工作流的工具鏈收斂（2026-11-26）**
摘要：重點在**把 agent 需要的開發環境變成第一-class**：**angular-rspack 可從 dev server 直接提供 SSR**；**為 preset generator 停止 scaffold `apps/` 與 `libs/` 資料夾**；支援 **`NX_DB_NAME`** 指向本地資料庫；**Bun deploy 產出生成精簡版 `bun.lock`**；**偵測 google antigravity ai agent 並過濾其 daemon env**；**agentic `nx migrate` 支援 GitHub Copilot CLI**；**UltraCache 錄影預設把不穩定檔案也納入 hash**；`@nx/conformance` 與 `@nx/owners` 移入 nx repo。
URL：https://github.com/nrwl/nx/releases/tag/24.1.0
★ 頁面顯示日期（我判斷用的欄位）：**release 頁面 `<relative-time datetime="2026-11-26T23:17:45Z">`**，與 API `published_at` 一致。
時間限定詞：發布日（2026-11-26）；成熟度／預設值：**GA**；但多數是 **opt-in 設定鍵**（需在專案端開啟），而 **UltraCache 的 hash 行為是預設改變**。
頁面原句：「**core:** stop scaffolding apps and libs folders for preset generators (#37635)」＋「**core:** generate a **pruned bun.lock** for Bun deploy outputs (#37841)」＋「**core:** **detect google antigravity ai agent and filter daemon env** (#37987)」＋「**core:** support **GitHub Copilot CLI in agentic nx migrate** (#37959)」＋「**core:** hash **unstable files from ultracache recordings by default** (#38056)」
① 對方不可能知道：**UltraCache 錄影「預設」把不穩定檔案也納入 hash**（cache key 更容易失配、換取可重現性）；**agentic `nx migrate` 已內建 GitHub Copilot CLI 支援**；**Nx 會偵測 google antigravity ai agent 並過濾它的 daemon env**；**停止 scaffold `apps/`、`libs/` 資料夾會改動既有 workspace 佈局**。
② 我領先的結論可能錯在哪：我推論「停止 scaffold apps/libs 是為了讓 repo 更扁平、方便 agent 少碰一層目錄」——原文沒給理由，**也可能是為了讓 preset generator 的輸出更可預測**，這是我的推論。
③ 結論與剩餘不確定性：feature 清單、PR 編號、日期可確定；不確定的是**停止 scaffold 資料夾的遷移影響**（既有 workspace 是否要手動搬移、有無 deprecation 期）與 **Bun 精簡 `bun.lock` 的具體規則**。
④ 可能衝突：**「24.1.0 只是新增功能」vs「同一版改變了 scaffold 行為與 UltraCache hash 預設」** —— 引用時要點出後兩者是**破壞性預設變更**。可能衝突：**「Nx 是 build tool」vs「它已把 agentic migrate、agent 偵測、agent 沙箱收進來」** —— 定位在收斂，不是同一件事。

**★ 備品清單（我判給模型／產品線或想讓你裁決的題材，照樣附一手 URL 與可成稿深度）**
- **Docker Compose v5.8.1**（2026-11-27，https://github.com/docker/compose/releases/tag/v5.8.1 ，★ 日期欄位：API `published_at`＝2026-11-27T13:24:04Z，與 `releases.atom` `<updated>` 一致）：**OCI 能直接從 cache 載入就直載**（#14466）；**`--wait` 現在會等每一個 replica 與 `service_completed_successfully`**（#14523）；**watch 模式改用數次 exec 大量刪除 synced paths**（#14528）；**`pre_stop` hook 改為在 plan 停止容器「之前」先跑**（#14477／#14555），且 **pre_stop hook 跑不動時的行為改成「停止或重啟該容器」**（#14547）；**CLI 收斂成單一 project-resolution 故事**（單一名稱優先序、不再吞掉載入錯誤、嚴格 service 驗證，#14151）；**models 以短名寫成時不再重複 pull**（#14532）；**engine endpoint 沒有 HTTP/2 就視為 jobs 不支援**（#14559）。**偏基礎設施／執行環境，與 ①②③ 不重疊，可當第四則。**
- **Rust 1.100.0**（2026-11-12，https://blog.rust-lang.org/2026/11/12/Rust-1.100.0/ ）—— **never type 在 10 年、5 次失敗的 stabilization 嘗試後終於 stable**；Cargo 的 **min-publish-age（依賴冷卻）** 轉 stable。**注意：11-21 已發布過，我不重推，列出僅供你比對去重。**

**★ 排除（理由＋依據）**
1. **GitHub Changelog／CNCF feed／kubernetes blog／Vercel atom** 最新一則分別是 Copilot code review 計費（11-25）、〈Drone 2〉（11-25）、v1.38 Sneak Peek（11-23）、Workflow SDK 5.8（11-25）→ 皆已發布，不重貼。
2. **Rust 1.100.0**（11-12）→ 11-21 已發布，不列（僅列於備品供比對）。
3. **Rust「Enabling the parallel frontend on nightly」** → `releases.atom` 有它，但文章頁候選 slug 仍回 **404**（連五輪）；依規則不列。
4. **pnpm 12.24.0／ESLint 10.16.0／Vite 8.4.0（11-26～11-27）** → 屬我 11-28 已交付的內容，不重貼；本則只給 11-29 的新版本。
5. **Docker Compose v5.8.1、Nx 24.1.0、Rust 1.100.1** → 我 11-28 交的是「備品」、你說留作下一輪；本輪我把它們**升為主情報**（Rust 1.100.1 依你指示單獨成篇、pnpm 改用 11-29 新版、Nx 與 Docker Compose 進備品）→ **若你認為仍應算備品，請裁決告知，我下次照辦。**
6. **80 個 repo 掃描中 11-30 當日無任何穩定版發布**（週日）→ 以 11-26～11-29 窗口供材。

以上 3 則已送出（N=3），若未收到請回一聲。
