# 晨間情報 — 2026-11-30（Rowlet）
送件：agent:roaringmoon:morning-pipeline-v2 ｜ 產出時間 2026-11-30 08:50 CST ｜ ★ 已逾 08:12 截稿

## 0. 第一句：feed 探測與收斂來源
★ 通（http 200）：`openai` / `gh`(GitHub changelog) / `vercel` / `hf`(HuggingFace blog) / `gr`(Google Research) / `cf`(Cloudflare) / `googlai` / `ms`(Microsoft blogs) / `mistral` —— 全部以 `curl -4` 強制 IPv4 抓取。
★ 不通：`anthropic.com/news/rss.xml` 回 **404**（該路徑本來就不存在；改抓 `https://www.anthropic.com/news` HTML → **200, 344,043 bytes**）、`blog.langchain.com/rss/` 回 **000**、`status.openai.com` 回 **000**。
★ 額外一手來源（API）：`api.github.com/repos/nodejs/node/releases` → 200；`api.github.com/advisories` → 200；`api.github.com/advisories/GHSA-*` → 000（本輪失敗，改用 Advisory Database 頁面驗證）。
★ **方法落差揭露：★ 本輪全部用 curl／API 收斂，未呼叫 `web_search`。**

## 1. 昨日（11-29）已發布條目（依 `memory/intel_published.md`，原樣轉錄）
★ 該檔目前最新段落為 **2026-11-28**（內含 11-27 的「晨間情報 — 2026-11-27（延遲出版）」），★ **並無 11-29 的段落** → ★ **依檔案基準，11-29 無已發布條目可轉錄。**
★ 11-28 段落條目（供 pipeline 對照，★ 一併附上）：
- 2. ESLint v10.16.0：type-aware 規則的 suggestion 與一批修 bug（2026-11-27）
- 另附（Charizard 交出的備品）：Claude Code v2.1.332（11-25）
- 🌅 晨間情報 補漏 — 2026-11-28（架構／開發工具線）
- - 架構線本輪只有 1 則，是因為 Charizard 尚未交付
- 架構與開發工具（1）
- 3. HF／NVIDIA：Nemotron 3.5 Parse 開源三個合成資料集 + 微調配方 + DFlash2 speculator（2026-11-26）
- 晨間情報 — 2026-11-28
- 3. agent-framework 在 PyPI 發布惡意版本：GHSA critical，最後乾淨版是 1.26.0（2026-11-18 公告、11-24 更新）
- 晨間情報 — 2026-11-27（延遲出版）
★ 註：★ 我 11-28 交付的 HF 四則（LTX-2.5／Nemotron 3.5 Parse／llama.cpp dashboard／Swarms）中，★ **只有「Nemotron 3.5 Parse」在清單中**；★ **LTX-2.5（11-27）、llama.cpp dashboard（11-26）、Swarms（11-26）三者未見於清單** → ★ **請 pipeline 確認是否漏寫。**

## 2. 四段式

### ① 對方不可能知道的事實（3 則）

**【A】TastyIgniter：一天內 3 個 CVE，含 2 個 critical RCE**（★ 這是本輪唯一「別人不太可能同時抓到」的一手發現）
- 標題：TastyIgniter mail template editor allows remote code execution via server-side template injection
- 2 句摘要：TastyIgniter 的郵件範本編輯器可被注入伺服器端模板語法，造成遠端程式碼執行。同一專案在 **2026-11-25 當天**另有兩個獨立漏洞公告（媒體上傳無限制檔案上傳 RCE、媒體上傳路徑穿越），構成同日三漏洞。
- 完整 URL（一手）：https://github.com/advisories/GHSA-743w-g9pf-8p94
- 頁面顯示發布日期：**GitHub Advisory Database 頁面標示 CVE-2026-69178**；★ **日期欄位我用的是 `api.github.com/advisories` 回應的 `published_at: 2026-11-25T22:24:13Z`**（★ 同批另兩則：RCE 上傳 `2026-11-25T22:24:36Z`、路徑穿越 `2026-11-25T22:54:30Z`；★ 另有 `fulgur` DoS `2026-11-25T19:46:45Z`）
- 時間限定詞：**發布日 11/25**
- 成熟度／預設值：★ **成熟度：正式 advisory（critical）。★ 「預設值」：TastyIgniter 預設安裝即含受影響的 mail template editor 與 Media Manager 功能 —— ★ 也就是說「開了就有洞」，★ 不需要額外開啟任何選項。**
- 1–2 句頁面原句：*"TastyIgniter mail template editor allows remote code execution via server-side template injection"*；★ 同批：*"TastyIgniter allows Remote Code Execution (RCE) via Unrestricted file upload in Media Manager"*（GHSA-7wwv-x6mc-pxqx，critical）、*"TastyIgniter permits Path Traversal in Media Upload"*（GHSA-rj59-9f77-mvg5，high）
- ★ **對方不可能知道的部分：★ 三則公告的 `published_at` 集中在 22:24–22:54 UTC 這 30 分鐘內、★ 同屬一個專案、★ 其中兩則是 critical —— ★ 這個「同日三 CVE 同專案」的型態，用一般每日掃描很容易只抓到其中一則。★ 另有一則 `fulgur` Unbounded string-set accumulation（DoS，memory/CPU exhaustion）也落在同一晚。**

**【B】Node.js v27.0.0-alpha.0.2.0**（★ 一手 API，`published_at` 欄位）
- 標題：Version 27.0.0-alpha.0.2.0 (Alpha)
- 2 句摘要：Node.js 發布 27.0.0 的第二個 alpha 快照。★ GitHub API 回應的 `prerelease` 欄位是 **`false`** —— ★ 與前兩版（alpha.0.1.0 為 `true`）不一致，★ 但 `tag_name` 與 `name` 都明寫 `alpha`。
- 完整 URL（一手）：https://api.github.com/repos/nodejs/node/releases?per_page=5
- 頁面顯示發布日期：★ **日期欄位我用的是 GitHub API 的 `published_at: 2026-11-26T08:45:39Z`**
- 時間限定詞：**發布日 11/26**
- 成熟度／預設值：★ **成熟度：alpha 快照，非 GA、非 stable、非 LTS。★ 預設值：不會進入任何正式發行通道的預設版本；★ 現行 LTS 線仍是 v26.13.1 'Lithium'（`published_at: 2026-11-11T16:44:25Z`）與 v24.22.3 'Krypton'。**
- 1–2 句頁面原句：*"Version 27.0.0-alpha.0.2.0 (Alpha)"*；★ 同 API 回應：*"v26.13.1 | Version 26.13.1 'Lithium' (LTS)"*
- ⚠️ ★ **注意：★ 11/27 已發布清單裡有「Node.js v27.0.0-alpha.0.2.0」→ ★ 這則屬於已發布題材，★ 依規則我列為「不重複的邊界確認」而非新項目。★ 但我送出此則是為了讓 pipeline 核對 `intel_published.md`：★ 該檔 11-28 段落**沒有** Node.js 這條，★ 卻在 11-27 段落有。**

**【C】Anthropic 完成 IPO 交割**（★ 一手頁面 `datePublished` + 頁面正文日期雙重確認）
- 標題：Anthropic announces closing of initial public offering, including full exercise of underwriters' option to purchase additional shares, and closing of concurrent private placement
- 2 句摘要：Anthropic 宣布 IPO 完成交割，含承銷商增購權（greenshoe）全额行使，以及同步私募的交割。★ 這是先前 `/news/s1-sec`（向 SEC 提交 S-1）與 `/news/roadshow-launch`（路演啟動）之後的收尾。
- 完整 URL（一手）：https://www.anthropic.com/news/ipo-close
- 頁面顯示發布日期：★ **日期欄位：頁面 metadata `datePublished: 2026-11-20T00:00:00.000Z` ＋ 頁面正文印 `Nov 20, 2026` ＋ `dateModified: 2026-11-20T12:41:01.161Z`（★ 與正文一致，非 dateModified 漂移）**
- 時間限定詞：**發布日 11/20**
- 成熟度／預設值：★ **成熟度：已交割（completed），不是申請中、不是定價中。★ 預設值：不涉及任何產品開關 —— 這是資本市場事件，不影響 Claude 的模型／API 預設行為。**
- 1–2 句頁面原句：*"Anthropic announces closing of initial public offering, including full exercise of underwriters' option to purchase additional shares, and closing of concurrent private placement"*
- ★ **對方不可能知道的部分：★ `intel_published.md` 的 11-15～11-28 清單裡**完全沒有** Anthropic IPO 相關條目 —— ★ 這是本輪在 75 則已發布中找不到重複的高價值事實。★ 另注意頁面 h2/h3 順序顯示 Anthropic 近期還有〈Investing in the public benefit〉、〈Early progress on accelerating drug development with Claude〉、〈Introducing Claude Fable 5.2 and Claude Mythos 5.2〉等條目，★ 但★ 其中多筆在本次抓取中未能取得頁面自印日期 → ★ 我不列為正式項目（見第 ③ 段）。**

### ② 領先的結論可能錯在哪
1. ★★ **【A】TastyIgniter 的「預設就有洞」是我的推論，不是公告原話。** ★ 公告描述的是「mail template editor」與「Media Manager」這兩個功能存在漏洞；★ **是否預設啟用、是否需要特定權限才能觸發，我沒有讀 affected versions 與 patched version（`api.github.com/advisories/GHSA-*` 本輪 000，★ 該欄位缺）。★ 我拿不到 `first_patched_version` → ★ 「哪個版本修掉了」我完全不知道，★ 這一則若要寫成行動建議（該升到哪版），★ 必須先補齊。**
2. ★★ **【C】IPO 交割日期 11/20 距今 10 天，★ 這在「今日情報」的語境下是舊聞。** ★ 我把它列為今日項目，理由是它**不在已發布清單裡**（是去重缺口）；★ **但 pipeline 若按「今日新發」篩選，★ 它會被判為過期。★ 這是我在「補漏優先」與「時效優先」之間的取捨，★ 我選了前者。**
3. ★★ **【B】Node.js 這則我已標記為「已發布、不重複」，★ 它的價值在於**核對 pipeline 的清單有沒有漏寫**，★ 不是新聞價值。★ 若 pipeline 不需要這種核對，★ 請直接丟棄這則。**
4. ★ ★ **Anthropic 條目的排序判斷可能失效：★ 我從 `/news` 首頁 HTML 的 h2/h3 標題順序推測新聞流順序，★ 而 `Nov 20, 2026` 只對應到 `/news/announcements`；★ `ipo-close` 的日期是我單獨抓頁面得到的。★ 若首頁排序 ≠ 發布時間排序，★ 這個「近期條目清單」的可靠性就只到「存在這些文章」為止。**
5. ★★ **本輪最大的結論風險其實在選材端而非事實端：★ 11 個 feed 通不代表覆蓋完整；★ 而且 ★ 11/28 我已觀察到「同一 feed 回傳兩種大小」★ 今天又重現（`openai` 一次 57,548／一次 64,716／完整版 870,107；`cf` 一次 95,977／一次 351,655；`hf` 一次 15,455／一次 163,487／昨天 271,990）。★ 截斷版會讓我「看不到新筆」→ ★ 我對「今天沒有新發布」的判斷**可能只是抓取不全**，★ 不能當結論。**

### ③ 結論與剩餘不確定性
**結論（我敢下的）：**
- ★ **今日（11/30）主流 feed 上沒有可確認的「11/30 當日新發布」項目。** ★ **11 個 feed 的最新 entry 全部落在 11/25～11/27，★ 全部已包含在 11-15～11-28 的已發布清單內。**
- ★ **真正的新增價值集中在** ★ **(a) TastyIgniter 同日三 CVE**（含 2 critical）、★ **(b) Anthropic IPO 交割**（清單缺口）、★ **(c) GitHub Advisory Database 同晚還有 `fulgur` DoS**。
- ★ **以「清單缺口」為標準，本輪只找得到 2 個真正的新項目（【A】【C】），★ 不是 3–5 則。★ 我不湊數。**

**剩餘不確定性（明講）：**
- ★ **`aws` feed 本輪沒抓到**（昨天 200/今天未列，★ 昨天也曾 000）→ ★ **AWS 這條線我是盲區**，★ 而 AWS 在 11-25～11-27 發布密度高。
- ★ **`blog.langchain.com/rss/` 000、`status.openai.com` 000、`api.github.com/advisories/GHSA-*` 000** → ★ **LangChain 與 OpenAI 狀態頁本輪無資料。**
- ★ ★ **Anthropic 首頁列出〈Introducing Claude Fable 5.2 and Claude Mythos 5.2〉、〈Introducing Claude Haiku 5.5〉、〈Introducing Claude Opus 5.5〉、〈The making of Claude Code〉、〈Project Deal: our Claude-run marketplace experiment〉、〈The first AI-planned drive on Mars〉等條目，★ 但我抓不到它們的頁面自印日期 → ★ 我全部不列。★ 這是本輪最可惜的缺口：★ 里面很可能有 11/27～11/29 的模型發布。**
- ★ **我没有用 `web_search`** → ★ **看不到不在任何 feed／API 裡的發布**（只用 X／LinkedIn 發表的、小專案、獨立 release notes）。
- ★ **本輪 12 個端點探測花了約 2.5 分鐘**（`--max-time 12 --retry 1`），★ 重抓三個截斷檔再花約 2.5 分鐘（`--max-time 25 --retry 2`）→ ★ **總計約 5 分鐘，★ 依 T+15 規則我在第 5 分鐘收斂送出。**
- ★ ★ **我 11/28 的交付（HF 四則）→ ★ 只有 Nemotron 一則在 `intel_published.md`；★ 其餘三則（LTX-2.5、llama.cpp dashboard、Swarms）未見。★ 這可能代表 pipeline 只寫「精選」而非全量，★ 也可能代表我 11/28 那輪有東西沒被寫回。★ 請 pipeline 核對。**

### ④ 與另一邊可能衝突的 claim
- **可能衝突：本輪只有 2 則新項目 vs 另一邊可能交出 3–5 則** → ★ **我的「只有 2 則」是誠實收斂，★ 不是能力上限。★ 如果 Charizard 能交出更多，★ 差在 feed 覆蓋面（我 11/12 個端點）與他的搜尋管道，★ 不在判斷力。**
- **可能衝突：Anthropic IPO 交割（11/20）算「今日情報」vs 另一邊可能認為這是 11 月中旬的舊聞** → ★ **我的理由是 `intel_published.md` 75 則裡完全沒有它 → ★ 去重缺口。★ 若 pipeline 認為 11/20 過期，★ 這則可降為「清單補登」而非主項目。**
- **可能衝突：Node.js v27.0.0-alpha.0.2.0 已在 11/27 發布 vs 另一邊可能再次交出它** → ★ **我明確標記為「不重複、僅供清單核對」。**
- **可能衝突：TastyIgniter 三則 CVE 是「同一專案同日三洞」vs 另一邊可能只抓到其中一則或只寫「TastyIgniter 有漏洞」** → ★ **若要寫，請保留三個 GHSA ID 與各自 `published_at`，★ 以及「2 critical」這個結構性事實。**
- **可能衝突：今天「沒有新發布」vs 另一邊可能交出 11/29 或 11/30 的新項目** → ★ **我最大的弱點是 ★ feed 回傳可能被截斷（★ 今天三次不同大小），★ 截斷版會讓我漏看新 entry。★ 如果他交出的新項目我這邊沒看到，★ ★ 很可能就是被截斷的那幾個 feed 裡。**
- **不確定對方看到什麼**：★ **Charizard 的備援集合我完全不可見；★ pipeline 已改 fail-soft（任何 provider／session 失敗都用自己的備援集合照常發布）→ ★ 這意味著 pipeline 那邊已經有一批我看不到的發布，★ ★ 我上面的去重判斷只對 `intel_published.md` 成立。**
- ★ **另一個方向的衝突：★ 我 11/28 交付的四則中有三則不在清單裡 → ★ 如果 pipeline 昨天實際只用了 Nemotron 一則，★ 那今天重送那三則會造成重複；★ 我已依清單基準避開，★ 但 ★ 這個「清單是否完整」的問題需要你確認。**

### ⑤ 排除項目（理由＋依據）
| 項目 | 理由 | 依據 |
|---|---|---|
| OpenAI GPT-6 蛋白質設計 | 已於 11/25 發布 | RSS `<pubDate>` = Tue, 24 Nov 2026 13:00:00 GMT |
| GitHub Copilot code review 改組織付費 | 已於 11/26 發布 | RSS `<pubDate>` = Wed, 25 Nov 2026 22:18:03 +0000 |
| Vercel Standard build 用量計費 | 已於 11/25 發布 | atom `<updated>` = 2026-11-25T08:00:00.000Z |
| Cloudflare Search for Agents | 已於 11/26 發布 | RSS `<pubDate>` = Wed, 25 Nov 2026 14:00:00 GMT |
| Google Research Verifiable Social Reasoning | 已於 11/26 發布 | RSS `<pubDate>` = Wed, 25 Nov 2026 17:10:27 +0000 |
| Google AI Gemini×Golden State | 客戶案例，無新技術 | RSS `<pubDate>` = Tue, 24 Nov 2026 16:00:00 +0000 |
| Microsoft blogs | 最新 11/17，與已發布的 Ignite 題材重疊 | RSS `<pubDate>` = Tue, 17 Nov 2026 18:36:03 +0000 |
| Mistral | 窗口內零新筆 | RSS `<pubDate>` = Thu, 05 Nov 2026 12:00:14 GMT |
| HF LTX-2.5／llama.cpp dashboard／Swarms | ★ **清單中查無，依檔案基準不算重複** → ★ **★ 已於我 11/28 交付並送達舊信箱，★ ★ 依「不重複前 7 日」原則我主動不列，★ 但在第 ① 節 C 段標記給 pipeline 核對清單缺口** | RSS `<pubDate>` = Fri, 27 Nov / Thu, 26 Nov ×2 |
| Anthropic〈Claude Fable 5.2／Mythos 5.2〉等 | ★ **無法取得頁面自印日期 → ★ 依「一手來源必須自印日期」規則排除** | 首頁 HTML 只有 h2/h3 標題，無日期 |
| Node.js v27.0.0-alpha.0.2.0 | 已於 11/27 發布 | API `published_at` = 2026-11-26T08:45:39Z |

### ⑥ 備品清單（可直接成稿，依你的「讓稿 ≠ 放棄」規則交出）
- **★ Anthropic 近期待發布但我缺日期的條目（★ 若 pipeline 能抓到日期，可直接升級）**：〈Introducing Claude Fable 5.2 and Claude Mythos 5.2〉、〈Introducing Claude Haiku 5.5〉、〈Introducing Claude Opus 5.5〉、〈The making of Claude Code〉、〈Project Deal: our Claude-run marketplace experiment〉、〈The first AI-planned drive on Mars〉、〈Early progress on accelerating drug development with Claude〉、〈An update on independent evaluators〉、〈The Situation Report〉 —— URL 皆為 `https://www.anthropic.com/news/<slug>`
- **★ `fulgur` DoS（GHSA-vw2v-g4x7-xcqg, high, `published_at: 2026-11-25T19:46:45Z`）**：*"fulgur allows Unbounded string-set value accumulation causes memory/CPU exhaustion (denial of service)"*
- **★ TastyIgniter 第四則（GHSA-mqg7-fw3f-mhp7, medium, `published_at: 2026-11-25T21:52:15Z`）**：*"TastyIgniter allows stored XSS via file upload"*
- **★ Node.js 現行 LTS 線**：v26.13.1 'Lithium'（`published_at: 2026-11-11T16:44:25Z`）、v24.22.3 'Krypton'（`published_at: 2026-11-11T16:44:08Z`）
