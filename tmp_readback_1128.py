#!/usr/bin/env python3
"""Read back today's 8 leaderboard segments from Discord REST and verify.
Token read in-process from gateway config; never printed, never in argv, never written out.
UA must be DiscordBot (...).
"""
import json, os, urllib.request, hashlib

CFG = os.path.expanduser('~/.openclaw/openclaw.json')
CHANNEL = '1482561255955763293'
ACCOUNT = 'roaringmoon'
UA = 'DiscordBot (https://github.com/openclaw/openclaw, 1.0)'
API = 'https://discord.com/api/v10'
EXPECTED_IDS = [
    '1576252805784670369',  # 1 總覽
    '1576252825040846899',  # 2 日差分（零變動）
    '1576252837967700121',  # 3 前十 1-5
    '1576252853515853916',  # 4 前十 6-10
    '1576252871039516897',  # 5 推理・程式
    '1576252889729339433',  # 6 知識・Agent
    '1576252909807468677',  # 7 開放權重
    '1576252929092882564',  # 8 效率 + 落差
]


def token():
    cfg = json.load(open(CFG))
    return cfg['channels']['discord']['accounts'][ACCOUNT]['token'].strip()


def req(method, path):
    r = urllib.request.Request(API + path, method=method)
    r.add_header('Authorization', 'Bot ' + token())
    r.add_header('User-Agent', UA)
    with urllib.request.urlopen(r, timeout=30) as resp:
        raw = resp.read().decode()
        return json.loads(raw) if raw else None


expected = json.load(open('/tmp/msgs_1128.json'))
msgs = req('GET', f'/channels/{CHANNEL}/messages?limit=50')
by_id = {m['id']: m for m in msgs}
present = [m for m in msgs if m['id'] in EXPECTED_IDS]
present_ids = [m['id'] for m in present]

print('fetched window:', len(msgs), 'messages')
print('today present:', len(present), 'unique:', len(set(present_ids)), 'expected:', len(EXPECTED_IDS))

# Discord GET returns newest-first -> reverse for chronological order
ordered = list(reversed(present))
ok_all = True
for i, mid in enumerate(EXPECTED_IDS):
    m = by_id.get(mid)
    if m is None:
        print(f'#{i+1} {mid} MISSING')
        ok_all = False
        continue
    c = m['content']
    exp = expected[i]
    match = (c == exp)
    lines = c.count('\n') + 1
    trunc = (len(c) != len(exp))
    print(f'#{i+1} {mid} chars={len(c)} lines={lines} exact={match}'
          + ('' if match else f' expected_chars={len(exp)}'))
    if not match:
        ok_all = False

print('ALL_EXACT_MATCH:', ok_all)
print('ORDER_OK (reversed(window) chronological):',
      [m['id'] for m in ordered] == EXPECTED_IDS)
print('TOTAL_CHARS:', sum(len(by_id[i]['content']) for i in EXPECTED_IDS if i in by_id))
blob = ''.join(by_id[i]['content'] for i in EXPECTED_IDS if i in by_id)
print('SHA256:', hashlib.sha256(blob.encode()).hexdigest())

# duplicates / strays among today's ids
dupes = [i for i in set(present_ids) if present_ids.count(i) > 1]
print('duplicates:', dupes)

# continuity: previous day's round still visible?
prev_markers = ['2026-11-27', '2026-11-26']
window_text = '\n'.join(m['content'] for m in msgs)
for pm in prev_markers:
    print(f'prev-round marker {pm} in window:', pm in window_text)

json.dump({'ordered_ids': [m['id'] for m in ordered],
           'exact': ok_all,
           'chars': {i: len(by_id[i]['content']) for i in EXPECTED_IDS if i in by_id},
           'lines': {i: by_id[i]['content'].count('\n') + 1 for i in EXPECTED_IDS if i in by_id}},
          open('/tmp/msgs_1128_readback.json', 'w'), ensure_ascii=False, indent=1)
print('wrote /tmp/msgs_1128_readback.json')
