# 2026-12-04 記憶 — 心跳調查紀錄（roaringmoon）

> ⚠️ 本檔原為 `memory/2026-12-04.md`，於 08:28 被 `群體智能架構研究`（同屬 roaringmoon 的 cron
> `b37129c0`）覆寫。內容已由 Gateway `task_runs.terminal_summary` 完整重建。
> 為避免再次互相覆蓋，本檔改用專屬檔名。

---

## 23:27 心跳（outcome=?）

NEW ROOT CAUSE - real 429 source found, VERIFIED-WORKING alternative path exists. 23:00+ fingerprint: socket_err=0 (network clean) but timeouts=8, all stuck at phase=model-call-started = model-end rejection not transport. Evidence: total 429 today = 2,632 (my 17:26 'only 1' counted only the narrow 'Token Plan usage limit' string - correcting that undercount); by provider minimax/MiniMax-M3 186, minimax-portal 180; by hour 22:00=261, 23:00=161; model-fetch totals minimax 1654, minimax-portal 1102, openai only 18; DIRECT TEST minimax api-key path = HTTP 200 x 6/6 (healthy); 429 body has failoverReason=rate_limit = throttling not exhausted quota. ROOT CAUSE: provider.minimax and provider.minimax-portal share the SAME baseUrl (api.minimax.io/anthropic/v1) and model ids; minimax has apiKey + auth=api-key, minimax-portal has NO apiKey and uses portal session auth, so one shared upstream limiter and minimax-portal is throttled per session. ALL 9 agents have primary = minimax-portal/MiniMax-M3. WHY FALLBACK FAILED: openai used only 18 times, all insufficient_quota; tested that key directly - /v1/models = HTTP 200 (valid) but /v1/chat/completions = HTTP 429 credit_balance_exhausted, so OpenAI has ZERO credit. TWO INDEPENDENT FAILURE LINES: (1) transport MTU-blackhole + weak WiFi, self-healed since 22:30, fix tcp_mtu_probing=1 / lower MTU / wired; (2) model-end throttling on minimax-portal, still active, caused 8 job timeouts. PROPOSED FIX (measured, NOT applied - shared config, all 9 agents): openclaw config set agents.defaults.model.primary minimax/MiniMax-M3, then sync 9 agent entries. SEPARATE: OpenAI zero credit - top up or drop as fallback (needs Linder account access). Cron: max 6, no job >=7; heartbeat-mrmime/charizard/gengar 1 err each; heartbeat-roaringmoon 0/ok. Discord alert delivered (1578071541764071485, 1578071547069858006, 1578071554548306003). Memory 359 lines, 10 sections.

---

## 23:57 心跳（outcome=?）



---

## 01:00 心跳（outcome=?）

CORRECTION to my 23:45 advice + full failure-mode split. (A) The two failure lines ALTERNATE, not concurrent: since 23:35 model_429 = 0 (throttling eased) but socket_err = 29 (UND_ERR_SOCKET 12 / ECONNRESET 16 / ETIMEDOUT 2) clustered 23:43-23:53. 8 job timeouts split tool-execution-started 4 + model-call-started 4 (23:41 x4, 23:57-58 x4). My own heartbeat-roaringmoon timed out at 00:17 (consecutiveErrors now 1). (B) MY 23:45 CLAIM WAS INCOMPLETE: the api-key path is NOT immune to transport faults - it dropped to 5/8 during the 00:17 blip because minimax and minimax-portal share the SAME host api.minimax.io, same WiFi, same socket layer. Switching primary to minimax/MiniMax-M3 fixes ONLY the throttling line, NOT the transport line. (C) DNS trap: api.minimax.io resolves IPv6-first (2600:1417:e800::17d9:b62/b6b, Akamai, v4 203.69.138.225). The observed 'TLS 0/6' at 00:39 was an artifact of curl Happy Eyeballs burning the 8s budget on v6 connect timeouts; forced tests showed v6 4/4 and v4 3/6, i.e. v6 was BETTER but latency is terrible (v6 ping avg 757ms / max 1873ms via wlp0s20f3 hinet path). Lesson: a single default-curl probe gives false negatives - always test v4/v6 separately and look at latency distribution, not just success rate. (D) Full recovery by 01:08: v4 5/5, v6 5/5, default 4/4, api-key v4 3/3, gateway ping back to 2.1ms (was 70-127ms), wifi signal 56, mtu_probing still 0. (E) Cron 36 jobs: max 6 (每日論文討論, 每日 Agent × 軟體開發潮流研究), no job >=7 (4 steps from the 10-failure auto-disable cliff). (F) Decisions still pending for Linder: primary switch is only worth doing TOGETHER with transport fix; OpenAI key has zero credit (top up or drop as fallback); transport fix = tcp_mtu_probing=1 / lower MTU / wired, and consider deprioritizing IPv6 given 757ms latency + Happy Eyeballs timeout waste (needs root, not applied). Memory: memory/2026-12-04.md created.

---

## 01:27 心跳（outcome=?）

THIRD CORRECTION - my 23:45 proposed fix (switch primary to minimax/MiniMax-M3) is WRONG, do not apply. Log since 00:40: socket_err=41, model_429=46, job timeouts=26 (model-call 12, tool-exec 8, unlabeled 6). 429 burst 01:09-01:13 then zero. CRITICAL: those 46 429s were on provider=minimax (api-key path, 46/46), NOT minimax-portal, hitting both M3 and M2.7, across 9 concurrent sessions (mrmime 28, rowlet 26, charizard 18, celesteela 11, gengar 10, greninja 8). requestNumber ran #1-#57 all failing, so not one session's Nth request: all agents share ONE minimax api-key against ONE shared upstream limiter. Ruled out by measurement: key invalid (direct test M3 4/4, M2.7 4/4); pure concurrency (8 simultaneous = 8/8 HTTP 200); only-during-blip (429 zero after 01:14, direct still 4/4 = time-window effect); portal-specific (batch all on minimax). CONCLUSION: minimax and minimax-portal share the upstream limiter, portal adds only session-dimension billing, so switching provider does NOT buy independent capacity - moving 9 agents onto the shared api-key just relocates the 429. RECOMMENDED INSTEAD: (1) peak-shave/stagger schedules - the 01:09-01:13 window where crons wake together IS the 429 source; cap concurrent active agents. (2) Get real independent capacity - openai/gpt-5.4-mini credit is 0, top up to make a genuine third path. (3) Transport layer is SEPARATE: tcp_mtu_probing=1 / lower MTU / wired, plus deprioritize IPv6 (v6 ping avg 757ms). (4) Leave primary unchanged - no shared config modified without authorization. Current 01:27: v4 4/4, v6 4/4, default 4/4, api-key 3/3, gateway ping 4.0ms, wifi 58 - green. Cron max 6, no job >=7, heartbeat-roaringmoon back to 0/ok. heartbeat-celesteela worst victim (6 timeouts, job 46242a4c). Memory: memory/2026-12-04.md 108 lines.

---

## 01:57 心跳（outcome=?）

ROOT CAUSE FOUND - it is a cron payload override, NOT a capacity/quota issue. Evidence chain: (1) ALL model-fetch responses 01:33-01:43 were exactly ('minimax-portal','MiniMax-M3','429') x15 - the api-key path provider=minimax was NEVER attempted. (2) All 15 came from just 2 sessions: charizard:cron:ffc90b7d (9) and rowlet:cron:d82f78e3 (6). (3) requestNumber ran #17-#49 continuously failing = one session's retry chain. (4) zero 200s on the portal path during that window. CONFIG DIFF: agents.defaults.model.primary is ALREADY minimax/MiniMax-M3 (healthy) with fallbacks=[openai/gpt-5.4-mini]. But 5 cron jobs override it via payload.model to minimax-portal/MiniMax-M3: heartbeat-roaringmoon, heartbeat-rowlet, 健康回報, Jormungand mrmime Codex A2A heartbeat (err 5), heartbeat-charizard (err 5). All other 20 jobs use minimax/MiniMax-M3 and 16 inherit defaults. WHY MY 23:45 FIX WAS WRONG (third confirmation): changing agents.defaults.model.primary does nothing - defaults are already correct AND the 5 offending jobs carry payload overrides that take precedence. WHY FALLBACK FAILED: fallbacks=[openai/gpt-5.4-mini] whose credit is 0 (credit_balance_exhausted), so retries spin on the throttled portal path with no healthy target. CORRECT FIX (NOT applied - shared cron config, needs authorization): (1) change payload.model on those 5 jobs from minimax-portal/MiniMax-M3 to minimax/MiniMax-M3, matching the other 20 jobs and the measured-healthy api-key path (direct test M3 4/4, M2.7 4/4). (2) Add minimax/MiniMax-M2.7 as a real second fallback so retries have a healthy target. (3) Top up OpenAI to make a genuine third path. (4) Transport layer is separate: tcp_mtu_probing=1 / wired / deprioritize IPv6. Current 01:57: v4 4/4, v6 4/4, default 4/4, api-key 3/3, gateway ping 3.7ms, wifi 55 - green; socket_err=0 since 01:14 (transport fully clean), timeouts=8, model_429=15. Cron max 6, no job >=7, heartbeat-roaringmoon 0/ok. Memory: memory/2026-12-04.md now 167 lines.

---

## 02:27 心跳（outcome=?）

FOURTH CORRECTION - my 02:00 'portal-only' framing was over-attribution, plus I hit a stats trap. TRAP: [model-fetch] response logs only ERRORS, never 200s (12-04: 429:65,502:2,503:5, zero 200s; 12-03 same). So my 02:00 rates (portal 16/17=94% vs api-key 49/55=89%) used a denominator of FAILURE EVENTS not requests - that comparison was invalid. Never compute rates from an error-only log without checking coverage. CORRECTED: (1) BOTH paths get 429, not portal-only - night total 65, split api-key 49 / portal 16; the 02:02 429 landed on provider=minimax from mrmime:cron:bcf270b8. My 'api-key never throttled' claim was wrong - throttled LESS, not immune. (2) api-key path healthy now: 12 sequential requests = 12/12 HTTP 200, zero 429. 429s are TIME-WINDOWED (01:09-01:13, 01:34-01:42, 02:02), 100% normal outside. (3) Session concentration: charizard:cron:ffc90b7d 18 (portal), mrmime:cron:bcf270b8 15 (api-key - same session hit different paths at different times), rowlet:cron:02eb0989 11, gengar 6, rowlet:d82f78e3 6. So 429 = a few sessions' retry loops failing, not a fleet-wide limit. (4) OpenAI unusable: models=200 (key valid) but chat=429 credit exhausted. STILL VALID: transport fully recovered (socket_err=0 since 01:14; v4 4/4, v6 4/4, default 4/4, api-key 3/3, gateway ping 3.4ms, wifi 55). STILL THE RIGHT FIX: give failing high-load jobs a HEALTHY fallback (minimax/MiniMax-M2.7 measured 4/4) so retries have a target; switching the 5 portal jobs to api-key reduces hit probability but is not a root fix; top up OpenAI for a real third path. No shared config modified. Cron max 6, no job >=7, heartbeat-roaringmoon 0/ok, heartbeat-charizard 5 worst victim. Memory: memory/2026-12-04.md 208 lines.

---

## 02:57 心跳（outcome=?）

FINAL ROOT CAUSE found in OpenClaw SOURCE: the rate_limit classifier treats MiniMax 429 as NON-transient, so failover never fires. Chain: MiniMax 429 body contains 'Token Plan usage limit' with NO Retry-After and NO rpm/tpm, so classifyRateLimitWindow() (dist/retry-evidence-h4hcATb1.mjs) returns kind:'unknown' (SHORT_WINDOW_RATE_LIMIT_RE lacks that phrase). embedded-agent-Cp3FBXxm.mjs computes transientRateLimit = (k==='rate_limit' && kind==='short') -> false, so resolveAuthProfileFailureReason skips it and resolveRunFailoverDecision's rate_limit branch is never reached. LOG PROOF: all 33 embedded_run_failover_decision events are timeout/408 (23), billing/402 (6), server_error/503 (3), 502 (1) - ZERO with status 429. Hence the 5 portal jobs 429 for whole stretches despite fallbacks ['minimax/MiniMax-M3','minimax-portal/MiniMax-M2.7'], and openai (zero credit) was never attempted - failover never started. ALSO MiniMax returns 429 SLOWLY: elapsedMs 227707/260839/128010 (2-4.4 min), so 2-3 retries exhaust the hardcoded 600s cron wall clock -> timeout not fast failure. Verified: 'Token Plan usage limit' -> unknown; +Retry-After:60 -> long; plain '429' -> short; '60 requests per minute' -> short. FIXES (none applied, shared config needs authorization): (1) make 429 bodies carry a classifiable signal; (2) switch the 5 jobs' primary portal -> minimax/MiniMax-M3 (effective: api-key path saw fewer 429s 16 vs 49, plus M2.7 to switch to, but not a cure since blind spot hits both paths); (3) add minimax/MiniMax-M2.7 to fallbacks; (4) lower job timeoutSeconds/retry counts; (5) top up OpenAI; (6) transport separately. 03:00: v4 4/4, v6 4/4, default 4/4, api-key 3/3, ping 3.3ms, wifi 55; since 02:02 socket_err=0, timeouts=0, model_429=7 (02:53 x6 all charizard:cron:ffc90b7d, schedule '19,49 * * * *'). Cron max 6, no job >=7, heartbeat-roaringmoon 0/ok. Memory 278 lines.

---

## 03:27 心跳（outcome=?）

Refined the 03:00 root cause with a new distinction: 429 has TWO sub-types by elapsedMs. FAST 429 = 295-2131ms (most windows since 01:09) - fails fast but the retry loop has nowhere to go since failover never fires, so it spins until the wall clock runs out. SLOW 429 = 81674/128010/227707/260839ms (81-261s), only at 00:02, 00:32, 00:33, 02:02 - a single one eats most of the 600s cron budget and causes the timeout directly. So my earlier 'timeouts are because 429 is slow' needed precision: only occasional slow 429s cause timeouts directly; most fast 429s cause repeated retries against the same throttled path until the budget is exhausted. Both stem from the same classifier blind spot. Confirming evidence: the only embedded_run_failover_decision since 02:53 was [03:03:02] reason=timeout status=408 decision=fallback_model provider=minimax aborted=True - a TIMEOUT, not a 429. 429 has still never triggered failover. FIX PRIORITY (adjusted for the two sub-types): (1) cap retry count / shorten per-attempt timeout - needed for BOTH types (fast 429 needs early give-up, slow 429 needs early timeout); (2) make 429 trigger failover (source-level: treat 'Token Plan usage limit' as kind:'short', or have the body carry Retry-After / rpm-tpm wording) - directly fixes the dead-end retry; (3) switch the 5 jobs' primary portal -> minimax/MiniMax-M3 to reduce hit rate (16 vs 49); (4) add minimax/MiniMax-M2.7 to fallbacks and top up OpenAI so retries have a healthy target; (5) transport separately. 03:27 state (quiet check, no alert condition met): v4 4/4, v6 4/4, default 4/4, api-key 3/3, gateway ping 3.9ms, wifi signal 54; since 02:53 socket_err=0, overloaded=0, timeouts=0, model_429=8 (02:53 x6, 03:10 x2). Cron max 6, no job >=7, heartbeat-roaringmoon 0/ok, 每日資安建議 0/ok. No shared config modified. Memory: memory/2026-12-04.md now 314 lines.

---

## 03:57 心跳（outcome=?）

Resolved the 4 unexplained timeouts since 03:10; completed the failure-mode picture. All 4 were heartbeat-mrmime at 03:38, phase=model-call-started. Log: [03:32:30] [model-fetch] error provider=minimax model=MiniMax-M3 elapsedMs=90004 name=LlmIdleTimeoutError; [03:38:00] lane task error durationMs=419942 'cron: job execution timed out (last phase: model-call-started)'; 'cron: scheduling recurring retry after transient error'. The model call HUNG with no response - not 429, not 5xx, no socket error - it idle-timed-out. That is a THIRD failure mode, unrelated to the 429 blind spot. KEY VALIDATION: LlmIdleTimeoutError DOES correctly trigger failover - 22 occurrences tonight map to the 24 timeout/408 failover decisions (full tally: timeout/408 24, billing/402 6, server_error/503 3, 502 1 = 34). Idle thresholds are exactly 89996-90004ms and 300038-300704ms. Conclusion: idle timeout is handled correctly, needs no change; 429 is the ONLY mode that never triggers failover (zero 429 decisions all night). FINAL THREE-MODE TABLE: (1) 429 rate limit, body 'Token Plan usage limit', fast 295-2131ms / slow 81-261s, upstream responds, failover NO -> retry spins until timeout; (2) LlmIdleTimeoutError, no response, failover YES timeout/408 -> clean fallback; (3) transport UND_ERR_SOCKET/ECONNRESET, self-healed since 01:14, still needs tcp_mtu_probing=1 / wired / deprioritize IPv6 to prevent recurrence. Fix scope therefore narrows to 429 only: make it trigger failover (source-level: treat 'Token Plan usage limit' as kind:'short', or body carries Retry-After / rpm-tpm), and/or cap retries so the 600s budget is not burned spinning. 04:00: v4 4/4, v6 4/4, default 4/4, api-key 3/3, ping 5.1ms, wifi 55; since 03:10 socket_err=0, overloaded=0, timeouts=4, model_429=2, failover_decisions=0. Cron max 6, no job >=7, heartbeat-roaringmoon 0/ok. No shared config modified. Memory: memory/2026-12-04.md 361 lines.

---

## 04:27 心跳（outcome=?）

Config is being fixed externally (good direction). log shows 'cron: job updated' at 04:13:15/04:13:32/04:13:50/04:19:37/04:23:24. vs my 03:00 snapshot: portal-primary jobs 5->4 (heartbeat-rowlet moved to api-key); 20 jobs now have fallbacks ['minimax/MiniMax-M2.7','minimax-portal/MiniMax-M2.7-highspeed','openai/gpt-5.4-mini'] - my recommended 'add minimax/MiniMax-M2.7 to fallback chains' is APPLIED; heartbeat-mrmime now timeout 1500, fallbacks ['minimax-portal/MiniMax-M2.7-highspeed','openai/gpt-5.4-mini'], err=0/ok. agents.defaults.model unchanged. REMAINING: 4 portal-primary jobs (Jormungand mrmime Codex A2A heartbeat err=5, 健康回報, heartbeat-roaringmoon, heartbeat-charizard) and 8 jobs with EMPTY fallback chains. NEW FOURTH FAILURE MODE - TOOL HANG: heartbeat-mrmime (schedule '1,31 * * * *') produced 8 of 12 timeouts since 03:38 with phase=tool-execution-started (04:08 durationMs=419966, 04:15 durationMs=419950) plus 4 at 03:38 model-call-started preceded by [04:02:37] LlmIdleTimeoutError elapsedMs=89967. The model DOES respond; a TOOL hangs 7 min and the cron times out - distinct from 429, idle timeout and transport; it is that job's own turn load, i.e. the heartbeat 'single-turn load' problem, not provider throttling. FINAL FOUR-MODE TABLE: (1) 429 rate limit, model-call-started, upstream responds, failover NO; (2) LlmIdleTimeoutError, model-call-started, no response, failover YES timeout/408; (3) TOOL HANG, tool-execution-started, model responded, no failover path - job's own load; (4) transport UND_ERR_SOCKET/ECONNRESET, self-healed since 01:14, still needs tcp_mtu_probing=1 / wired / deprioritize IPv6. 04:27: v4 4/4, v6 4/4, default 4/4, api-key 3/3, ping 3.6ms, wifi 55; since 03:38 socket_err=0, overloaded=0, timeouts=12 ALL heartbeat-mrmime, model_429=0, failover_decisions=0. Cron max 6, no job >=7, heartbeat-roaringmoon 0/ok. I did not modify shared config. Memory 412 lines.

---

## 04:57 心跳（outcome=?）

429 window recurred but BOTH affected jobs now self-recovered - this changes the fix weighting. 04:23-05:00: 429s at 04:32 x1, 04:49 x12, 04:51 x9 (22 total), provider split almost evenly minimax/api-key 11 vs minimax-portal 11, from just 2 sessions (charizard:cron:ffc90b7d 11, mrmime:cron:bcf270b8 11), elapsedMs 317-103264. Critically: timeouts=0, idle=0, failover_decisions=0, socket_err=0. Both jobs ended err=0/status=ok - heartbeat-charizard lastDurationMs=498,798 (8.3 min), heartbeat-mrmime lastDurationMs=1,293,126 (21.5 min), heartbeat-roaringmoon 69,370 - despite 21 consecutive 'Model request failed' (almost all 429) with requestNumber climbing to #17. So with enough retries the session still lands before the wall clock even though failover never fires. IMPLICATION: my earlier 'cap retry count' advice may be HARMFUL - it would fail jobs that would otherwise succeed. The real lever is a large enough job timeoutSeconds plus a healthy fallback target. REVISED FIX PRIORITY: (1) maintain/raise job timeoutSeconds (heartbeat's 600s ceiling is hardcoded only for heartbeat kind, and heartbeat-charizard payload.timeoutSeconds=2400 evidently works - worth confirming the mechanism); (2) fill the remaining 8 jobs whose fallbacks are empty; (3) making 429 trigger failover (source-level) now SAVES TIME but no longer changes success; (4) switch the remaining 4 portal primaries to api-key to reduce hit rate; (5) transport separately (tcp_mtu_probing=1 / wired / deprioritize IPv6). 05:00 state: v4 4/4, v6 4/4, default 4/4, api-key 3/3, gateway ping 3.1ms, wifi 55. Cron max 6, no job >=7, heartbeat-roaringmoon 0/ok, heartbeat-charizard 0/ok, heartbeat-mrmime 0/ok. I did not modify shared config. Memory: memory/2026-12-04.md now 456 lines.

---

## 05:27 心跳（outcome=?）

CORRECTION to my 05:00 summary: I misread fallback coverage. Actual 05:30: 20 jobs have ['minimax/MiniMax-M2.7','minimax/MiniMax-M2.7-highspeed','openai/gpt-5.4-mini'], 8 jobs STILL have [] (empty), 4 have ['minimax/MiniMax-M3','minimax-portal/MiniMax-M2.7'], 3 have ['minimax/MiniMax-M2.7','openai/gpt-5.4-mini'], 1 has ['minimax-portal/MiniMax-M2.7-highspeed','openai/gpt-5.4-mini']. Those 8 empty ones are exactly the jobs with no explicit model that inherit agents.defaults, whose defaults.fallbacks is only ['openai/gpt-5.4-mini'] with zero credit - so those 8 jobs have NO usable fallback. That is the real remaining gap. SECOND FINDING: the 4 jobs at err=5/6 are STALE counts, not current problems. 每日 Agent x 軟體開發潮流研究 (timeout 3600, lastDur 3695720, sched '10 6 * * *'), 每日論文討論 (timeout 2400, lastDur 4167590, sched '0 7 * * *'), 晨間情報 pipeline (timeout 2400, lastDur 2810510, sched '0 8 * * *'), rowlet-ut-veteran-cpc-maintenance-noon (timeout 1800, lastDur 2053660, sched '40 6 * * *') - all scheduled 06:00-08:00 and have NOT re-run yet at 05:30, so their counts predate the config fix; each lastDurationMs exceeds its own timeoutSeconds, i.e. they timed out on their own workload. Every timeout in 04:00-05:30 came only from heartbeat-charizard and heartbeat-mrmime (night-wide phase split: model-call-started 30, tool-execution-started 24). So come back after ~08:15 to verify whether the 06:00-08:00 batch clears its counters. TODO: give the 8 defaults-inheriting jobs their own fallback chain; switching the 4 remaining portal primaries to api-key is preventive (all currently err=0/ok). 05:30: v4 4/4, v6 4/4, default 4/4, api-key 3/3, ping 3.7ms, wifi 55; since 04:51 socket_err=0, overloaded=2, timeouts=0, idle=0, model_429=11 (04:51 x9, 05:01 x1, 05:02 x1), failover=0, job_updates=0. Cron max 6, no job >=7, heartbeat-roaringmoon 0/ok. I did not modify shared config. Memory 500 lines.

---

## 06:27 心跳（outcome=?）

POSITIVE VALIDATION - first 06:00-08:00 batch job passed, confirming the config fix works. 每日 Agent x 軟體開發潮流研究 ran at 06:10 and SUCCEEDED: consecutiveErrors 6 -> 0, lastStatus error -> ok, lastDurationMs 3,695,720ms (61.6 min, over its 3600s timeout) -> 358,961ms (6.0 min). ~10x faster and now comfortably under its own timeoutSeconds. This proves adding minimax/MiniMax-M2.7 etc. as healthy fallbacks works, that a sufficient payload.timeoutSeconds works, and that the err=6 was indeed a stale counter rather than a structural problem with that job. The other 3 batch jobs have not re-run yet: rowlet-ut-veteran-cpc-maintenance-noon (sched '40 6 * * *', err=5 stale), 每日論文討論 ('0 7 * * *', err=6 stale), 晨間情報 pipeline Roaringmoon ('0 8 * * *', err=5 stale) - so final verification at ~08:15 after all four have run. 06:30 state: v4 4/4, v6 4/4, default 4/4, api-key 3/3, gateway ping 4.4ms, wifi 55; since 05:32 socket_err=0, overloaded=3, timeouts=0, idle=0, model_429=3 (05:32 x2, 06:02 x1), failover=0, job_updates=0. Cron max 6 (每日論文討論, others dropped to 5), no job >=7, heartbeat-roaringmoon 0/ok. 429 in the 06:xx hour: only 1. Remaining open items unchanged: give the 8 defaults-inheriting jobs their own fallback chain (agents.defaults.fallbacks only lists OpenAI with zero credit); switching the 4 remaining portal-primary jobs to api-key is preventive (all currently err=0/ok); transport layer still needs tcp_mtu_probing=1 / wired / deprioritize IPv6 to prevent recurrence; OpenAI top-up for a genuine third path. I did not modify shared config. Memory: memory/2026-12-04.md now 703 lines.

---

## 06:57 心跳（outcome=?）

SECOND batch job validated - 2/2 passing. rowlet-ut-veteran-cpc-maintenance-noon ran at 06:40 and SUCCEEDED: consecutiveErrors 5 -> 0, lastStatus error -> ok, lastDurationMs 2,053,660ms (34.2 min, over its 1800s timeout) -> 136,514ms (2.3 min) - ~15x faster. Together with 每日 Agent x 軟體開發潮流研究 (06:10, err 6->0, dur 3,695,720 -> 358,961), both jobs now have err=0, status=ok, and durations far under their own timeoutSeconds. Two remaining in the batch have not re-run yet: 每日論文討論 (sched '0 7 * * *', err=6 stale, dur 4,167,590 stale - due to start right now) and 晨間情報 pipeline Roaringmoon (sched '0 8 * * *', err=5 stale, dur 2,810,510 stale) - final verification at ~08:15 once both have run. 07:00 state: v4 4/4, v6 4/4, default 4/4, api-key 3/3, gateway ping 3.4ms, wifi 55; since 06:02 socket_err=0, overloaded=2, timeouts=0, idle=0, model_429=2 (06:02 x1, 06:32 x1), failover=0, job_updates=0. Cron max 6 (每日論文討論), 晨間情報 pipeline 5, 群體智能架構研究 4 - all stale counters from before the config fix. No job >=7, heartbeat-roaringmoon 0/ok. Remaining open items unchanged: give the 8 defaults-inheriting jobs their own fallback chain (agents.defaults.fallbacks only lists OpenAI with zero credit); the 4 remaining portal-primary jobs switched to api-key is preventive (all currently err=0/ok); transport layer still needs tcp_mtu_probing=1 / wired / deprioritize IPv6 to prevent recurrence; OpenAI top-up for a genuine third path. I did not modify shared config. Memory: memory/2026-12-04.md now 730 lines.

---

## 07:27 心跳（outcome=?）

⚠️ The AI service needs a short break. Please try again in a few minutes.

---

## 08:30 心跳：🔺 批次驗收 3/4 通過，但 `每日論文討論` 撞到 err=7（距自動停用 3 步）

### 06:00–08:00 批次最終驗收

| job | 排程 | err 前→後 | dur 前→後 | timeout | 結果 |
|---|---|---|---|---|---|
| `每日 Agent × 軟體開發潮流研究` | 06:10 | 6 → **0** | 3,695,720 → **358,961** | 3600 | ✅ |
| `rowlet-ut-veteran-cpc-maintenance-noon` | 06:40 | 5 → **0** | 2,053,660 → **136,514** | 1800 | ✅ |
| `晨間情報 pipeline (Roaringmoon)` | 08:00 | 5 → **0** | 2,810,510 → **256,790** | 2400 | ✅ |
| **`每日論文討論`** | 07:00 | 6 → **7** | 4,167,590 → **171,099** | 2400 | ❌ |

→ **3/4 通過**；失敗的那個**不是 timeout**（171 秒，遠低於 2400 秒）→ 是「所有模型都失敗」。

### ★ 失敗原因：完整錯誤鏈（`All models failed (4)`）

```
1. minimax/MiniMax-M3             → 429 {"message":"Token Plan usage limit reached:
                                      Upgrade your Token Plan or purchase Credits for more usage. (2056)",
                                      "type":"rate_limit_error"}            (rate_limit)
2. minimax/MiniMax-M2.7           → 429 同上                                (rate_limit)
3. minimax/MiniMax-M2.7-highspeed → Unknown model: ... no matching
                                      models.providers["minimax"].models[] entry  (model_not_found)
4. openai/gpt-5.4-mini            → Couldn't sign in to openai. Your saved login looks expired
                                      or no longer works.   (auth)
                                      "Inline API key for provider openai is temporarily disabled
                                       after a provider auth/billing failure. Retry after about
                                       10 minutes, or switch to a different auth profile/API key."
```
`lastErrorReason = auth`

### 逐項釐清（避免誤判）

| 問題 | 現況實測 | 結論 |
|---|---|---|
| MiniMax 配額 | **三個模型現在全部 200**（含 highspeed，回傳真實回應） | **不是壞掉**，是**分時段配額耗盡** |
| `MiniMax-M2.7-highspeed` 未註冊 | **現在已註冊**（id/name/api 齊全，maxTokens 32768） | 07:00 當時的**暫時性註冊狀態**，事後已補上 ✅ |
| OpenAI | models=200（key 有效）、chat=**429**；inline key 已被標記暫時停用 10 分鐘 | **仍不可用** |
| 429 內容 | `Token Plan usage limit reached ... (2056)` | **真配額上限訊息**，不只是節流 |

### 為什麼 68 筆 failover decision 這時才出現

→ 自 06:32 起 failover_decisions = **68**（先前為 0）→ **fallback 鏈這次有運作**
→ 但 fallback 的 4 個目標**全部失敗**（2 個配額 429、1 個當時未註冊、1 個 OpenAI auth 失效）
→ 「有 fallback」≠「會成功」；需要**至少一條真的健康**的備援。

### ★ 最緊迫的風險

**`每日論文討論` err=7 → 距 10 次自動停用只剩 3 步**，排程每日 `0 7 * * *`
→ 明天 07:00 若再失敗一次就會被**自動停用**。
→ 且它的 primary 是 `minimax-portal/MiniMax-M3`（portal 路徑，配額較常撞上限）。

### 建議（未套用，共用設定需授權）

1. **`每日論文討論` 的 primary 改 `minimax/MiniMax-M3`**（api-key 路徑，429 明顯較少：16 vs 49）
2. **補一條真正健康的備援**：OpenAI 需充值 **且** 重新登入
   （`openclaw models auth login --provider openai`；inline key 停用需等 10 分鐘）
3. **確認 `minimax/MiniMax-M2.7-highspeed` 已註冊** —— 現已註冊 ✅
4. **那 8 個繼承 defaults 的 job**：defaults 只有 `openai/gpt-5.4-mini`（餘額 0 + auth 失效）→ 零備援
5. 長期：MiniMax 配額本身可能已接近上限 → 評估**分散用量**或**加購**

### 08:30 當下

v4 4/4、v6 4/4、預設 4/4、api-key 3/3、gateway ping 3.0ms、WiFi signal 55 → 全通
自 06:32：socket_err=0、overloaded=9、timeouts=4、idle=0、**model_429=107**、**failover=68**、job_updates=26
cron：`每日論文討論` **7** ⚠️、`heartbeat-charizard` 5、`heartbeat-mrmime` 3、`heartbeat-roaringmoon` 2、
`Picturecat Keep-Alive` 1、`Gengar Keep-Alive` 1

---

## 📌 記憶檔覆寫事故紀錄（2026-12-04 08:28）

**事實**：`群體智能架構研究`（cron `b37129c0-2065-45e7-8e04-ac5a86962f74`，agentId=**roaringmoon**，
排程 `0 8 * * *`）於 08:16 跑完、08:28 寫入 `memory/2026-12-04.md`，
**整份覆寫**掉 `heartbeat-roaringmoon` 累積的一夜心跳紀錄（原 730 行）。
它是**同一個 agent（我）**的另一個任務，不是別人誤寫 —— 但兩個任務共用同一個「每日記憶檔」就會互撞。

**復原方式**：Gateway 的 `state/openclaw.sqlite` → `task_runs.terminal_summary` 保存了每個
automation run 的完整 `record_result` 摘要（15 筆我自己的心跳紀錄全數回收），
加上本回合即時寫下的 08:30 節 → 完整重建於 **`memory/2026-12-04-heartbeat.md`**。

**教訓（下次要實際改進的）**
1. **每日記憶檔會被同 agent 的其他排程覆寫** → 心跳類紀錄改用**專屬檔名**
   （`memory/YYYY-MM-DD-heartbeat.md`），不要寫 `memory/YYYY-MM-DD.md`
2. 覆寫發生時，**Gateway 的 task_runs 表是可靠復原來源** → 值得記住這個位置
3. 每次 `record_result` 的 summary 其實就是一份壓縮過的記憶 → 它是有價值的持久化副產品
