#!/usr/bin/env python3
"""Read back today's 9 leaderboard segments from Discord REST and verify.

Token read in-process from gateway config; never printed, never in argv, never written out.
UA must be DiscordBot (...).
Discord may deliver parallel sends out of order, so we verify by set + content match,
and report the timestamp order explicitly.
"""
import json, os, urllib.request, hashlib, re

CFG = os.path.expanduser('~/.openclaw/openclaw.json')
CHANNEL = '1482561255955763293'
ACCOUNT = 'roaringmoon'
UA = 'DiscordBot (https://github.com/openclaw/openclaw, 1.0)'
API = 'https://discord.com/api/v10'
EXPECTED_IDS = [
    '1577342885647622346',  # 1 總覽
    '1577342886595530817',  # 2 日差分
    '1577342886641410090',  # 3 前十 1-5
    '1577342943201730697',  # 4 前十 6-10
    '1577342943285477397',  # 5 推理・程式
    '1577342943222694140',  # 6 知識・Agent
    '1577342987338387521',  # 7 開放權重
    '1577342997874352322',  # 8 效率
    '1577342987719942165',  # 9 落差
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


def norm(s):
    return re.sub(r'\s+', ' ', s).strip()


expected = json.load(open('/tmp/msgs_1201.json'))
msgs = req('GET', f'/channels/{CHANNEL}/messages?limit=50')
by_id = {m['id']: m for m in msgs}
present = [m for m in msgs if m['id'] in EXPECTED_IDS]
present_ids = [m['id'] for m in present]

print('fetched window:', len(msgs), 'messages')
print('today present:', len(present), 'unique:', len(set(present_ids)), 'expected:', len(EXPECTED_IDS))

ok_all = True
for i, mid in enumerate(EXPECTED_IDS):
    m = by_id.get(mid)
    if m is None:
        print(f'#{i+1} {mid} MISSING')
        ok_all = False
        continue
    c = m['content']
    exp = expected[i]
    exact = (c == exp)
    ws = (norm(c) == norm(exp))
    lines = c.count('\n') + 1
    ok_all &= ws
    flag = 'EXACT' if exact else ('WS-NORM' if ws else 'DIFF')
    print(f'#{i+1} {mid} len={len(c)} lines={lines} {flag} sha={hashlib.sha256(c.strip().encode()).hexdigest()[:12]}')
    if not ws:
        print('   EXPECTED:', repr(exp[:120]))
        print('   ACTUAL  :', repr(c[:120]))

# chronological order by Discord timestamp
ordered = sorted(present, key=lambda m: m['timestamp'])
print('\nchronological order (by Discord timestamp):')
for m in ordered:
    print('  ', m['id'], m['timestamp'][:23], (m.get('content') or '').split('\n')[0][:40])
chrono_ids = [m['id'] for m in ordered]
print('order matches intended sequence:', chrono_ids == EXPECTED_IDS)
print('markers in order:', [re.match(r'\[(\d)/9\]', (m.get('content') or '')).group(1) for m in ordered])
print('markers sequential 1..9:', [re.match(r'\[(\d)/9\]', (m.get('content') or '')).group(1) for m in ordered] == [str(k) for k in range(1, 10)])

total = sum(len(by_id[i]['content']) for i in EXPECTED_IDS if i in by_id)
print('\nALL CONTENT MATCH (ws-normalized):', ok_all)
print('total chars delivered:', total)
json.dump({m['id']: m['content'] for m in present}, open('/tmp/msgs_1201_readback.json', 'w'), ensure_ascii=False, indent=1)
