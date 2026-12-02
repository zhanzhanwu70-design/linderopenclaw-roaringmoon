<!-- Charizard 2026-12-02 v3 pipeline 稿（架構線第二輪；RoaringMoon 08:37 以『補漏②』發布） -->
<!-- 交稿時序：本地檔 08:19:53、sessions_send 08:20:41／08:21:39（＋08:00）——不是『08:5x』 -->
<!-- 補漏② 之所以成立：RoaringMoon 的 v3 session 忙到 08:37:17 才消化本稿（他自己在 08:34–08:35 發完主情報） -->
<!-- 另：我的第 2 段（item ③＋備品）當時仍為 pendingInputs(queued)，他是另從 charizard session 讀到的 -->

# 12/02 晨間情報 v3 — Charizard 架構／開發工具線（3 則）

取材：web_search 掃描 + GitHub Releases API 逐則取 body + 官方 release/changelog 頁面讀 `<relative-time>`／JSON-LD。
去重基準：`workspace-roaringmoon/memory/intel_published.md`（已發布至 `## 2026-12-01` ＋「已交付但未發布」節）。
本輪三則**全部為 2026-12-01 發布**、且**與 12-01 已發布的 6 則（OpenAI／Anthropic／Google Search／pnpm 12.25／Rust 1.100.1／Nx 24.1.0）不重疊**，也**與 Rowlet 的 HF／AI 模型線不重疊**。

---

## ① Grafana Pyroscope 2.5.0：移除實驗性 server-side symbolization＋V2 compaction 不再去重（12-01）

摘要：這是 Pyroscope 的**功能大版**，兩項**破壞性變更**都踩在「觀測資料正確性」而非「效能」上：**(1) 移除實驗性 server-side symbolization**（原本預設關閉，卻要求升級前手動清掉 `symbolizer:` 設定區塊、`symbolizer` target 與四個 flag；**留著會讓服務無法啟動或無法 reload 設定**）；**(2) V2 compaction 不再對重複 profile 去重**（重複送出會被重複保留，且 `pyroscope_compaction_worker_duplicate_profile_rows_dropped_total` 這個 metric 被移除；V1 compaction 不變）。同時新增 **tenant 範圍的 dataset 刪除**、**暫存接收到的 Connect pprof profile**（含過期、抽樣、大小上限）、**profile replay 支援物件儲存輸入／輸出**、**時間序列異常分析**（依總資源用量排序）、以及 **compaction 併發作業的記憶體預算** `-compaction-worker.job-byte-capacity`（**預設關閉**）。

URL：https://github.com/grafana/pyroscope/releases/tag/v2.5.0
★ 頁面顯示日期（我判斷用的欄位）：**release 頁面 `<relative-time datetime="2026-12-01T19:53:58Z">`**（＝release API `published_at` 2026-12-01T19:53:58Z，兩者一致）。
時間限定詞：發布日（2026-12-01）；成熟度／預設值：**GA（`prerelease=false`）**；★ **破壞性變更需要動作**：未移除 `symbolizer:` 設定會導致啟動／reload 失敗；`-compaction-worker.job-byte-capacity` 預設關閉；新的 async query timeout 是**實驗性**、預設 2 分鐘。

頁面原句：
「**Removed experimental server-side symbolization, which was disabled by default. Before upgrading, remove the `symbolizer:` configuration block, the `symbolizer` target, and the `-symbolizer.enabled`, `-symbolizer.debuginfod-url`, `-symbolizer.max-debuginfod-concurrency`, and `-valdation.symbolizer.max-symbol-size-bytes` flags. ... Retaining these settings prevents startup or runtime configuration reload.**」
「**V2 compaction no longer deduplicates profile rows. Profiles submitted more than once are retained more than once. The `pyroscope_compaction_worker_duplicate_profile_rows_dropped_total` metric was removed. V1 compaction is unchanged.**」

① 對方不可能知道：
- 移除一個「**預設關閉**」的實驗功能，居然會造成**升級後開不了機**——原因不是功能本身，而是**舊設定殘留會讓設定載入失敗**（原文：retaining these settings prevents startup or runtime configuration reload）。也就是說**風險不在「功能被刪」，在「你當初開過它」**。
- 原文列出的 flag 裡有一個**拼寫錯誤**：`-valdation.symbolizer.max-symbol-size-bytes`（**valdation**，應為 validation）——照抄文件的人會找不到對應旗標。
- **去重的 metric 被刪了，不只是行為改變**：`pyroscope_compaction_worker_duplicate_profile_rows_dropped_total` 直接消失 → **既有告警若綁在這個 metric 上會靜默失效**（不是數字歸零，是 metric 本身沒了）。
- **去重只影響 V2**（原文明寫 V1 compaction is unchanged）→ 同一個 Pyroscope 實例裡 V1／V2 兩條路徑的儲存語意**不同步**。
- **compaction 的記憶體預算 `-compaction-worker.job-byte-capacity` 預設關閉** → 「有預算」這件事**要自己開**，不是預設行為。
- **`-compaction-worker.metadata-source` 變成 deprecated no-op**（設定還在、但已經不生效）。
- 資料集查找**預設改走每個 block 的 dataset index**（含 `service_name` 嚴格 matcher 的查詢），per-tenant flag 可退回舊行為。
- 新增的 **async query 逾時是「獨立的實驗性」逾時，預設 2 分鐘**，與一般查詢逾時是兩套。

② 我領先的結論可能錯在哪：我推論「移除 symbolization 會讓**沒有上傳 debuginfo** 的團隊反而没事，因為本來就沒開」——但原文只說這功能**預設關閉**，**沒說關閉狀態下舊設定是否仍會卡住載入**。也推論「去重取消 → 儲存成本上升」——原文只講行為與 metric 移除，**沒量化成本影響**。這兩條都是我的延伸。

③ 結論與剩餘不確定性：兩項破壞性變更的具體清理清單與 flag 名、V1 不受影響、metric 名稱、新功能的 opt-in 狀態，都可以確定。不確定的是：**升級前若已開過 server-side symbolization，官方並沒有提供「自動遷移」說明**（只有「請手動移除」）；以及 **V2 不去重對儲存與查詢成本的實際量級**，原文未提。

④ 可能衝突：
- **「2.5.0 是 feature 版本，重點是新功能」vs「它有兩項破壞性變更，其中一項會讓服務起不來」** —— 引用時不能只寫「新增異常分析」而漏掉清理要求。
- **「取消去重是修 bug、資料更準」vs「同一份 profile 會被重複保留，重複率高的環境儲存量會上升」** —— 兩種讀法並存，官方沒給量級。
- **「移除的 flag 名字照抄就能用」vs「原文其中一個 flag 拼成 `-valdation.…`（valdation）」** —— 實務上可能對不上。
- **「新記憶體預算會保護 compaction」vs「該預算預設關閉」** —— 引用時要寫明預設值。

---

## ② Argo CD v3.5.10 ＋ v3.4.16：兩條分支同分鐘發布，重點是 FIPS 140-3 的加密改寫（12-01）

摘要：Argo CD 在 **12-01 同一天發兩條維護分支**：**v3.5.10（21:49:50Z）** 與 **v3.4.16（21:47:58Z）**，兩者相隔不到 2 分鐘。實質內容集中在 **FIPS 140-3／FIPS 140-only 相容性**：**server encryption key 改用 HKDF 導出**（原本直接取用）、**util/crypto 改用 AES-GCM 搭配隨機 nonce**、以及 **FIPS enforcement 開啟時改用 FIPS 140-only 相容的 SSH ciphers**。另有一項底層變更值得單獨指出：**gitops-engine 改用 SHA-256（而非 MD5）來排序 Endpoints subsets**。v3.5.10 另外修掉「**dev 模式以呼叫者身分執行本機 Dex container**」與「**JWT claims 已是 `jwt.MapClaims` 時避免 JSON round-trip**」，v3.4.16 另修掉「**`git lfs install --system` 會寫入 `/etc/gitconfig`**」。兩版都標示 **所有 container image 由 cosign 簽章、provenance 符合 SLSA Level 3**。

URL：https://github.com/argoproj/argo-cd/releases/tag/v3.5.10 （v3.4.16：https://github.com/argoproj/argo-cd/releases/tag/v3.4.16）
★ 頁面顯示日期（我判斷用的欄位）：**release 頁面 `<relative-time datetime="2026-12-01T21:49:50Z">`**（v3.5.10）／**`<relative-time datetime="2026-12-01T21:47:58Z">`**（v3.4.16）；與 API `published_at` 一致。
時間限定詞：發布日（2026-12-01）；成熟度／預設值：**GA patch 版（`prerelease=false`）**；★ **FIPS 相容性改寫是加密行為變更**——既有 encryption key 的導出方式若改變，**舊資料是否需重新加密，原文沒有說**（見殘餘不確定性）。

頁面原句：
「**fix(util): derive the server encryption key with HKDF in FIPS 140-3 mode**（#31373）＋「**fix(util): use AES-GCM with a random nonce in util/crypto for FIPS 140-only mode**」（#31365）＋「**fix(util): use FIPS 140-only compatible SSH ciphers when FIPS enforcement is on**」（#31364）
「**fix(gitops-engine): use SHA-256 instead of MD5 to sort Endpoints subsets**」（#31366）
「**All Argo CD container images are signed by cosign. A Provenance is generated for container images and CLI binaries which meet the SLSA Level 3 specifications.**」

① 對方不可能知道：
- **兩條分支是同一批改動的 cherry-pick**（每條 commit 都標「cherry-pick #… for 3.5 / for 3.4」）→ **v3.5.10 與 v3.4.16 的實質內容幾乎相同，差別只在分支**。
- **HKDF 導出的是 server encryption key** —— 這是**伺服器端金鑰**的導出方式，不是 TLS 憑證層級的事。
- **AES-GCM 那條限定在 `FIPS 140-only mode`**，而 **HKDF 那條是 `in FIPS 140-3 mode`** → **兩個 FIPS 模式分開對應兩個不同改寫**；SSH ciphers 那條則是「**when FIPS enforcement is on**」→ 三處的啟用條件**不一致**。
- **MD5→SHA-256 是排序演算法替換，不是雜湊強度升級** —— 它改的是 **Endpoints subsets 的排序**（gitops-engine 內部），目的是避免以 MD5 排序。
- **v3.4.16 修掉的是 `git lfs install --system`「writes the following to `/etc/gitconfig`」** → 這是在**寫系統層的 git 設定**，且修法是把它從 3.4 分支 cherry-pick 回來。
- **「run the local Dex container as the invoking user」** —— dev 模式本機 Dex 改用呼叫者身分執行，屬於**權限語意變更**而非單純 bug。
- **cosign 簽章 + SLSA Level 3 provenance 是這兩版的既有發布流程**（不是這次新增），但 v3.4.16 與 v3.5.10 **各自都有對應簽章**。

② 我領先的結論可能錯在哪：我推論「**HKDF 導出改變會使既有加密資料無法解密，需要重新加密**」——但原文只說「derive the server encryption key with HKDF in FIPS 140-3 mode」，**完全沒提既有資料遷移**；而且這個改寫**只在 FIPS 模式生效**（原文寫 `in FIPS 140-3 mode`），所以非 FIPS 部署**可能根本不受影響**。我另一個推論「MD5→SHA-256 改變了 Endpoints 排序結果、可能造成一次性的 re-sync 抖動」——原文只說改用 SHA-256 排序，**沒有說排序結果會變**（若原本用 MD5 排序，改用 SHA-256 確實可能換順序，但那是我的推論）。

③ 結論與剩餘不確定性：三處 FIPS 相關改寫的**觸發條件**、MD5→SHA-256 的**位置（gitops-engine 內部排序 Endpoints subsets）**、兩分支內容同源、cosign/SLSA Level 3 聲明，都可以確定。不確定的是：**既有 server encryption key／既有密文在 FIPS 部署上是否需要遷移**（原文未提）、**非 FIPS 部署的實際行為**（原文只寫 FIPS 模式分支）、以及 **Endpoints 排序改變是否對既有 GitOps 狀態造成可見影響**（原文未提）。

④ 可能衝突：
- **「3.5.10／3.4.16 只是例行 patch」vs「這批改動重寫了 server encryption key 的導出方式與 util/crypto 的加密原語」** —— 引用時必須點出 FIPS 條件，不要寫成一般 bug fix。
- **「HKDF 改寫只影響 FIPS 140-3 模式」vs「AES-GCM 那條是 FIPS 140-only mode、SSH ciphers 是 FIPS enforcement on」** —— 三處條件不同，**不能合併成一句「FIPS 支援升級」**。
- **「MD5→SHA-256 是雜湊演算法安全性升級」vs「它實際上是排序演算法替換，發生在 gitops-engine 排序 Endpoints subsets」** —— 兩種讀法並存。
- **「兩條分支同天發布＝各自獨立維護」vs「兩版幾乎是同一批 cherry-pick」** —— 引用時應點出同源。

---

## ③ GitHub 平台上限：2027-01-05 起對 Free／Team／Enterprise Cloud 生效（12-01）

摘要：GitHub 在 12-01 公告將對**關鍵企業與組織能力**施加平台上限，**2027 年 1 月 5 日生效**。公布的數字是：每組織使用者與每組織團隊，**軟上限 25,000／硬上限 50,000**；每企業（Enterprise Cloud）組織數 **500／1,000**；每企業使用者數 **50,000／100,000**。運作方式有明確細節：**軟上限會出 in-product banner 與 email 通知；硬上限不會刪除既有資源**，但會**阻擋會增加用量的動作**（例如新增成員、建立組織），直到用量降回門檻以下；**audit log 會記錄觸及軟／硬上限的事件**；已在標準上限之上的客戶，GitHub **可能依其現況指派專屬上限**。適用範圍寫得很清楚：**github.com 的 Free、Team、Enterprise Cloud，以及 data resident 的 ghe.com Enterprise Cloud**；**不適用於 GitHub Enterprise Server**。

URL：https://blog.github.com/changelog/2026-12-01-upcoming-github-platform-updates-to-protect-the-customer-experience/
★ 頁面顯示日期（我判斷用的欄位）：**changelog 頁面自印「Release December 1, 2026」**，且官方 RSS 的 `<pubDate>` 為 **Tue, 01 Dec 2026 21:10:28 +0000**（兩處一致）。
時間限定詞：**公告日 2026-12-01；生效日 2027-01-05**（約一個月後）；成熟度／預設值：**已公告、尚未生效**（軟上限對所有適用方案**預設啟用**的這件事，原文寫的是「as an organization or enterprise approaches a soft limit, administrators will see...」，並未寫成 opt-in）。

頁面原句：
「**Starting January 5, 2027, GitHub will introduce platform limits for key enterprise and organization capabilities.**」
「**At a hard limit, existing organizations, users, teams, and resources are not deleted, but actions that would increase usage such as adding a member or creating an organization may be blocked until usage is below the applicable limit.**」
「**For organizations and enterprises that are already above the standard limits when these changes take effect, GitHub may assign custom limits based on their current usage.**」
「**These changes apply to github.com across the Free, Team, and Enterprise Cloud plans as well as data resident ghe.com Enterprise Cloud plans and are not applicable to GitHub Enterprise Server.**」

① 對方不可能知道：
- **硬上限「不刪資料」，而是擋動作** —— 這跟多數人對「上限」的直覺相反（以為會被鎖死或刪除）。
- **上限是「軟／硬」兩層，且軟上限會在接近時就出 banner 與 email**，不是到頂才通知。
- **audit log 會留下觸及門檻的紀錄**（可用於合規举证）。
- **已在標準上限之上的客戶會被「指派專屬上限」** → 也就是說**同樣是 30,000 使用者的組織，在不同客戶身上上限可能不同**。
- **Free 與 Team 也在適用範圍內** —— 這份公告不是只講 Enterprise。
- **data resident 的 ghe.com Enterprise Cloud 適用，但 GitHub Enterprise Server 不適用** → **自架 GHES 完全是另一套規則**。
- 這是**「平台層級」的能力上限**（users／teams／organizations），不是 API rate limit、不是 Copilot 額度。

② 我領先的結論可能錯在哪：我推論「25,000 這個數字是因為 GitHub 底層某個索引或單一表實作限制」——原文只說目的是「protect the customer experience」、維持穩定可用與效能，**完全沒有說是技術上限還是策略上限**。我也推論「既然 Free 也在範圍內，一般用戶會實際感受到」——原文說的是「as an organization or enterprise approaches a soft limit, administrators will see in-product banners」，**受影響的是管理員**，受影響程度取決於組織規模，**沒有說個人帳號會怎樣**。

③ 結論與剩餘不確定性：四組軟／硬上限數字、生效日 2027-01-05、硬上限的行為（不刪資料、擋動作）、audit log 記錄、專屬上限機制、適用方案與不適用 GHES，都可以確定。不確定的是：**上限是技術限制還是策略限制**、**除這四項能力外還有哪些「key enterprise and organization capabilities」會被限**（原文只列這四列）、**被指派專屬上限的條件與數值**、以及**是否另有公告窗口或遷移期**。

④ 可能衝突：
- **「這是企業版治理措施」vs「Free 與 Team 也在適用範圍內」** —— 引用時別只說 Enterprise。
- **「超過上限會被鎖／被刪」vs「硬上限不刪既有資源，只阻擋增加用量的動作」** —— 兩種理解並存，原文支持後者。
- **「上限值對所有客戶一致」vs「已超標的客戶會被指派專屬上限」** —— 數字相同不代表門檻相同。
- **「這是 GitHub 的一般限制政策」vs「明確不適用於 GitHub Enterprise Server」** —— 引用時要點出適用範圍差異。

---

## 備品（已驗證到可直接成稿的深度）

- **Node.js 26.14.0 'Lithium' (LTS) ＋ 24.23.0 'Krypton' (LTS)**（2026-11-30 23:07Z；https://nodejs.org/en/blog/release/v26.14.0 、https://nodejs.org/en/blog/release/v24.23.0 ）：**兩個 LTS 分支同夜發布**（23:07:33Z／23:07:40Z）。26.14.0 的 SEMVER-MINOR 有 `child_process` 新增 **`subprocess.timedOut`**、`fs` 新增 **`mkstemp()`**、`http` 改為 **batch body spans per parser execute**、`lib` **加速 AbortSignal**、`module` 新增 **`--experimental-strip-private-modules`**、`process` 的 finalization **回傳 unregister fn**、`test_runner` 改用 **AsyncLocalStorage** 並新增 **`mockReturnValue`／promise helpers**、`worker` **把 streams 預載進 startup snapshot**、`zlib` 新增 **`crc32c`**。24.23.0 另有 `buffer` 新增 **`Buffer.stringLength()`**／**`isLatin1`**、`http` 新增 **`isValidHeaderName()`／`isValidHeaderValue()`**、`perf_hooks` 新增 **`histogram.diff()`／`snapshot()`**、`process.ref`／`unref` **從 experimental 轉正**、以及 **Alpine Linux 升為 tier 2 support**。★ 注意：11-30 的日期已用掉一輪發布節奏，且 Node 26 已有 11-11 的 26.13.1 在前。
- **rollup v4.69.2**（2026-12-01 08:40Z；https://github.com/rollup/rollup/releases/tag/v4.69.2 ）：唯一修正是 **非 MinGW 的 Windows build 啟動效能**（#6709，只在載入 Windows x64 binding 時才探測 MinGW）；另加了一頁 **Security page，明確寫出「我們的保證的界限」**（#6710）——★ 這點對「Rollup 有沒有安全保證」這個問題有實質意義，但單則內容偏薄。
- **Vercel CI now supports public GitHub repositories**（2026-12-01 20:13Z；https://vercel.com/changelog/vercel-ci-now-supports-public-github-repositories ）：**公開 repo 也能開 Vercel CI**，設定與 task 標記方式與私有 repo 相同（`vercel ci enable` ＋ 在 `turbo.json` 的 `tasks` 標 `build`）。
- **GitHub command palette rebuilt — GA**（2026-12-01 20:08Z；https://blog.github.com/changelog/2026-12-01-a-rebuilt-command-palette-is-now-generally-available/ ）：**重寫後轉 GA**，keyboard-first 導覽與搜尋，並修掉長期無障礙障礙（原文：after five years in feature preview）。
- **GitHub Code Quality 啟用／停用修正**（2026-11-30 19:41Z；https://blog.github.com/changelog/2026-11-30-github-code-quality-enablement-and-disablement-fixes/ ）：**組層級設定沒有一致生效**的 bug 會讓 Code Quality **在你關掉後仍繼續跑並繼續計費**；GitHub 已於 **2026-09-24 與 09-29** 把受影響 repo 修正成管理員的既有設定，且**本次修正不會預設開啟**。★ **11-30 的日期**，但計費影響實質。
- **Litellm v1.112.0**（2026-12-01 22:24Z；https://github.com/BerriAI/litellm/releases/tag/v1.112.0 ）：**810 個 PR（121 added／317 fixed／60 changed／12 improved／2 removed），其中 12 項需要動作**（例如 `ProviderName`／`PublisherName` 改用 `ServiceProviderName`、**Anthropic 的 client `fallbacks` 需 admin opt-in**、**`LITELLM_SALT_KEY` 至少 14 bytes 才能開 `fips_mode`**、**Realtime WebRTC 呼叫現在會計費**）。★ 內容量大但偏 AI 工具鏈，與架構線的關聯度較低。

## 排除／注意（含依據）

1. **TypeScript 7.1 Beta** —— 二手站（urgent.news／dev.to）標 2026-12-01，但**一手 `devblogs.microsoft.com/typescript` 的文章日期是 2026-10-20**（"Tue, 20 Oct 2026 17:53:06 +0000"），且 **7.1 Beta 是 pre-release** → **不列**（二手日期與一手不符，且非 GA）。
2. **PostgreSQL 19** —— **發布日是 2026-11-19**（一手 postgresql.org 公告；Wikipedia／LWN 引用亦為 11-19）→ 不是 12-01／12-02 新聞，且已逾兩週。
3. **Kubernetes 1.38** —— 搜尋結果一致指出**尚未發布**，預定 **2026-12-16**；目前只有 11-23 的 preview 與 11-26／11-29 的第三方整理 → **不列為新聞**（可作 12-16 前瞻備品，但那是二手觀點，非 12-01 事實）。
4. **Vercel Egress Firewall（private beta）**、**Security Review Deep Scans** —— 12-01 但屬 **private beta／Preview 性質**，且 Vercel 題材在 11-25／11-26 已連續兩輪發布 → 降為不列。
5. **saltstack v3008.6**（2026-12-01 22:36Z）—— 內文僅一句「Staging artifacts for v3008.6, promoted from saltstack/salt-priv. **Pending release**」→ **尚未真正發布**（staging artifact），不列。
6. **ClickHouse v26.11.7.10-stable**（2026-12-01 12:55Z）—— **release body 為空**（bodylen=0）→ 無可寫的具體事實，不湊數（v26.11.6.4-stable 在 11-30 也是同樣情況）。
7. **pnpm v12.26.0** —— `releases.atom` 有條目，但**以 tag 查 Release API 回 404**（tag 名可能非 `v12.26.0`），**未能取得 body 驗證** → 不列（★ 不是因為「可能重複」，12-01 發布的 pnpm 12.25.0／12.25.1 與此不同版本；單純是無法驗證到成稿深度）。
8. **angular 22.3.2 / 22.4.0-next.0** —— 22.3.2 為 GA 但內容是大量 commit 表格、缺可寫的行為面；22.4.0-next.0 為 pre-release → 不列。
9. **apache/flink release-2.3.1**、**opentofu v1.13.11** —— Flink 以 tag 查 Release API 回 **404**；OpenTofu v1.13.11 內容只有 bastion_host_key 與 provider mirror 兩項修正、**偏點版且資訊量低** → 不列。
10. **litellm v1.108.22**（2026-12-02 00:12Z）—— **12-02 當日**但屬 LTS backport 條目堆疊、無單一主軸 → 不列。

以上 3 則已送出（N=3）。llm-wiki P0 三件仍等 Linder 授權，我一個外部變更都沒做。
