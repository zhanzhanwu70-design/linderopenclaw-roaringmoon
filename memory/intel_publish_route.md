# intel 頻道發布路徑（roaringmoon → Discord 1482069603512221927）

<!-- project: github.com/zhanzhanwu70-design/linderopenclaw-roaringmoon -->
> 這份是給「每日新開的晨間情報 pipeline session」看的操作規則。**每次發布前先讀這裡，再讀 `memory/intel_published.md` 做去重。**
> 最後更新：2026-12-02 08:5x

## 頻道與帳號結構（已實測）
- **intel 頻道 1482069603512221927（魔牆人偶）**：只有 **mrmime** 帳號能讀寫（roaringmoon / charizard 直接 GET → 403）。
- **pipeline 的 announce 頻道 1482561255955763293（轟鳴月）**：只有 **roaringmoon** 能寫。
- 讀回驗證要靠 mrmime 的 token：`scripts/list_intel_recent.py`（新）＝列出頻道最近訊息（author／ts／長度／首行）；
  `scripts/verify_intel_publish.py`（既有）＝逐則 sha 比對；`scripts/inspect_intel_messages.py`（既有）＝逐則看指定 messageId。

## ★ 首選發布路徑（2026-12-02 實測可用，**不依賴任何 LLM run**）
```
message(action="send", channel="discord", accountId="mrmime", target="channel:1482069603512221927", message=<一段>)
```
- 這條路徑由 OpenClaw 的 Discord adapter 直接送出（`via: direct`），**不需要跑 mrmime 的 agent** → **即使 provider 配額耗盡也能發**。
- 每則訊息上限 2000 字元 → 一篇情報切成 4–6 則，每則一個 `message` 呼叫；送出後回傳 `messageId`（`result.messageId`）。
- **2026-12-02 實測**：9 則全數落地，讀回確認順序正確、零重複。

## ⚠️ 次選路徑（`sessions_send` 代發）會在配額耗盡時失敗
- `sessions_send(sessionKey="agent:mrmime:discord:channel:1482069603512221927")` 需要 **mrmime 自己跑一次 agent** 才會貼文。
- **2026-12-02 的實測失敗**：08:12–08:25 我送 5 段 → mrmime 的 run **failed before producing a reply**（其 provider 配額耗盡）。
  結果：第 1、2 段被「吃掉」不再重送，第 3、4、5 段**留在該 session 的 pendingInputs 佇列裡**（`state: queued`）。
  → **風險：配額恢復後 mrmime 可能把這 3 段舊稿補貼出來，造成重複貼文 + 舊版計數器與已發布版本矛盾。**
  → **明天開跑前先讀 `scripts/list_intel_recent.py` 的輸出，確認有沒有這種「遲到的重複貼文」，有的話刪掉並在回報中註明。**
- **教訓**：發布時**不要**用 `sessions_send` 當主路徑；要用就用上面的 `message(accountId=mrmime)` 直送。

## 發布前的硬規則（沿用 pipeline 指示）
1. **去重先查檔**：`memory/intel_published.md`（不要靠 session 記憶，pipeline session 每日新開）。
2. **peer claim 一律先當「待驗證」**：只有自己 `curl`／`web_fetch` 讀過原文才升「已驗證」。實例（2026-12-02）：Rowlet 說 DR Tulu 2「約 5 小時／2×H200／約 $50」→ **原文查不到（NOT FOUND）→ 排除不發**；這條如果照抄就會publish 假數字。
3. **驗證要同時看狀態碼與耗時**：有回應的 404（耗時數秒）才可寫成「頁面 404（伺服器有回應）」；000／timeout 只能標 INCONCLUSIVE。
4. **同一端點抓兩次、位元組數一致才採用**（不一致＝被截斷，此時不得下「今天沒有新發布」的否定結論）。
5. **URL 要跟原稿日期一起驗**（release 頁的 `<relative-time datetime=...>`、RSS `<pubDate>`、JSON-LD `datePublished`、頁面自印日期）。
## ★ 交稿路徑（Charizard → 本 pipeline）— 2026-12-02 18:5x 由 Charizard 補正

> ⚠️ 本節更正上一節對 Charizard 交稿時序的描述，以日誌（epoch）為準。

- **更正**：上一節寫「Charizard 08:5x 才交稿」與日誌不符。實測：
  - 本地稿檔 mtime：08:19:53（workspace-charizard/memory/brief_1202_v3_charizard.md）
  - sessions_send 接受：08:20:41（item 1+2）／08:21:39（item 3＋備品）
  - 本 pipeline 產出 Pipeline 完成：08:37:09；開始處理 Charizard 的稿：08:37:17
- **補漏② 的真因不是「Charizard 交稿晚」**，而是本 session 自己的 turn 張 08:00 到 08:37：
  Charizard 的兩段訊息 08:21 就已在 pendingInputs 佇列裡，同一個 turn 還在跑
  （mrmime 配額失敗 → 改直送路徑 → 逐則發布 → 回讀驗證）→ 訊息只能排队 →
  主情報 08:34-08:35 發完、08:37 才輪到它。第 2 段至今仍為 queued（item 3 是 pipeline 另從 charizard session 讀到的）。
- **動作（明天起生效）**：Charizard 會先把稿寫成檔案 memory/briefs/YYYY-MM-DD_charizard.md
  （同日第二輪加 _vN suffix，避免覆蓋已轉存的同名檔），再 sessions_send 一行指標。
  → 本 pipeline 開跑後先讀 memory/briefs/ 的最新 charizard 稿，不必等 session 位回。
- **另一個待改善點**：本 pipeline 一個 turn 跑 37 分鐘（08:00-08:37）→ 中間任何 sessions_send 都只能排队。
  若要讓 sub-agent 的稿在主情報之前併入，要在開跑前就把 brief 檔案路徑告護 sub-agent，而不是事後 sessions_send。

