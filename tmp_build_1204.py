#!/usr/bin/env python3
"""Build the 10 Discord segments for 2026-12-04 leaderboard publish."""
import json

CUR = json.load(open('memory/leaderboard/snapshot-2026-12-04.json'))
PREV = json.load(open('memory/leaderboard/snapshot-2026-12-03.json'))
BYTES = 1513941

t = {r['slug']: r for r in CUR['top20']}
p = {r['slug']: r for r in PREV['top20']}
dw = CUR['domains_open_weights']

segs = []

# 1. header
segs.append(f"""[1/10] 📊 模型排行前十 · 2026-12-04
來源：artificialanalysis.ai/leaderboards/models（單次 curl 落地 {BYTES:,} B）
Intelligence Index {CUR['index'].split()[-1]}（未換版）｜解析 slug {CUR['slugs_parsed']}｜active scored {CUR['active_scored']}
🔝 榜首 Claude Fable 5.2 (max) 64.77 — 連續第 23 個日曆天（自 11/11；回讀 22 份快照確認，11-14 無快照）
♻️ 連續性：12-03 已正常發布（10/10 回讀通過），本輪無缺口""")

# 2. day diff
segs.append("""[2/10] 🔁 日差分（vs 2026-12-03）
新進 1：GLM-5.4 (max) 41.68 → 榜上第 15
退榜 0（前 20 名範圍內）
前 10 名：分數全 ±0.00、名次零變動（1→1 … 10→10）
第 11–14 名：分數全 ±0.00，名次不變
第 15 名起：因 GLM-5.4 進榜，15–20 名各下移 1 位（分數本身 ±0.00）
全池 active scored 131 → 129（qwen3.8-27b 系列 deprecated 轉 inactive）""")

# 3. top 1-5
def topn(a, b):
    return '\n'.join(f"{r['rank']}. {r['name']} — {r['idx']:.2f}"
                     for r in CUR['top20'] if a <= r['rank'] <= b)

segs.append("[3/10] 🏆 Intelligence Index 前十（1–5）\n" + topn(1, 5))

# 4. top 6-10
r11 = t.get('muse-wonder-full')
r12 = t.get('kimi-k3-1-pro')
segs.append(f"""[4/10] 🏆 Intelligence Index 前十（6–10）
{topn(6, 10)}
榜外：#11 Muse Wonder Full (max) 49.93／#12 Kimi K3.1 Pro 46.55（開放權重第一）""")

# 5. domains reasoning + coding
segs.append(f"""[5/10] 🎯 各領域最佳（一）推理・程式
推理 HLE-Diamond → Claude Fable 5.2 (max) 80.2
推理 CritPt v2 Hard → Claude Fable 5.2 (max) 76.5
推理 GPQA Diamond → MiniMax-M3 92.9
推理 Humanity's Last Exam → Claude Fable 5.2 (max) 74.3
推理 長上下文推理 → Kimi K3.1 Pro 86.3 ≡ MiMo-V2.6-Pro 86.3
程式 FrontierCode 2.0 → Claude Fable 5.2 (high) 49.1
程式 Terminal-Bench 4.0 → Kimi K3.1 Pro 67.2
程式 SciCode → Claude Fable 5.2 (max) 67.7
程式 GDP.pdf → Gemini 4 Neon (high) 33.4""")

# 6. knowledge
segs.append("""[6/10] 🎯 各領域最佳（二）知識
知識 Omniscience 準確率 → Claude Fable 5.2 (max) 79.1
知識 非幻覺率 → Gemini 4 Carbon (medium) 95.8
知識 MMMU-Pro → GPT-6.2 Astra (max) 89.5
知識 MKA 多模態知識 → Claude Fable 5.2 (max) 56.6
（知識四項冠軍分數皆與昨日一致）""")

# 7. agent
segs.append("""[7/10] 🤖 Agent 領域最佳
Agent AA-Briefcase → Claude Sonnet 5.5 (max) 1810
Agent AutomationBench-AA → Gemini 4 Neon (xhigh) 79.3
Agent Terminal-Bench-Science → GPT-6.2 Astra (xhigh) 78.6
Agent GDPval-AA → Claude Opus 5.5 (max) 186627.0
Agent AA-Analyst-Agent → GPT-6.2 Astra (max) 62.5
Agent APEX-Agents-AA → Qwen4 Max 59.1
Agent Tau3-Banking → GLM-5.3 (max) 50.3""")

# 8. open weights
ow_names = ['Kimi K3.1 Pro', 'Amazon Ergo', 'Tencent Hy4', 'DeepSeek V4.1 Flash 1017 (max)',
            'GLM-5.3 (max)', 'ERNIE 5.5 Flash Preview', 'Inkling 2 Small', 'MiMo-V2.6-Pro']
ow_vals = [46.55, 38.02, 34.57, 32.40, 31.55, 31.29, 30.68, 29.94]
ow_lines = []
for i, (n, v) in enumerate(zip(ow_names, ow_vals), 1):
    mark = ''
    ow_lines.append(f"{i}. {n} {v}{mark}")
segs.append("[8/10] 🐙 開放權重 TOP 8\n" + '\n'.join(ow_lines))

# 9. open weight domains + efficiency
segs.append("""[9/10] 🐙 開放權重分項冠軍・效率指標
開放權重：Terminal-Bench 4.0 → Kimi K3.1 Pro 67.2｜HLE → Kimi K3.1 Pro 37.3
AutomationBench-AA → Kimi K3.1 Pro 73.3｜AA-Briefcase → Kimi K3.1 Pro 1671
FrontierCode 2.0 → Tencent Hy4 31.2｜GPQA Diamond → MiniMax-M3 92.9
🚀 最快輸出：Beam 1.0 363 tok/s｜Muse Ember (max) 332｜Nemotron 3.5 Super VL 329
⏱ 最低延遲 TTFT：LFM3-1.7B 0.5s｜LFM3-VL-2B 0.6s｜North Mini Code 0.6s
💰 每任務最便宜：K2 Horizon 375B $0.00｜MiniCPM5-15B $0.00｜Command A+ $0.00
前十內最低：GPT-6.1 Terra (max) $0.96｜GPT-6.2 Sol (max) $1.01""")

# 10. gap notes
segs.append(f"""[10/10] ⚠️ 落差提醒（以官方榜為準）
Qwen3.8-27B：modelgrep / llm-stats 仍列為在榜，但官方頁面標記 deprecated → 官方無 active 項目
鏡像另列 Qwen3.5-27B、Qwen3.6-27B，官方榜今日完全無此兩者
Tencent Hy4：官方榜開放權重第 3 名，三家鏡像皆未收錄（鏡像落後）
新進的 GLM-5.4 官方榜已可見，鏡像收錄不完整
llm-stats / modelgrep / benchlm 本輪皆 200；一律以官方榜為準
來源：artificialanalysis.ai/leaderboards/models（{BYTES:,} B）｜Index {CUR['index'].split()[-1]}｜slug {CUR['slugs_parsed']}｜active {CUR['active_scored']}""")

json.dump(segs, open('/tmp/msgs_1204.json', 'w'), ensure_ascii=False)

ok = True
for i, s in enumerate(segs, 1):
    n = len(s)
    lines = len(s.splitlines())
    flag = 'OK ' if (n <= 500 and lines <= 13) else 'OVER'
    if flag == 'OVER':
        ok = False
    print(f'{i:2d}. chars={n:4d} lines={lines:2d} {flag}')
print('ALL WITHIN LIMITS:', ok)
