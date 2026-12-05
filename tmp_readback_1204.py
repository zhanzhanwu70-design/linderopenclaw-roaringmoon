#!/usr/bin/env python3
"""Read back today's leaderboard segments from Discord REST and verify.

Token read in-process from gateway config; never printed, never in argv, never written out.
UA must be DiscordBot (...).
"""
import json, os, urllib.request, re, sys

CFG = os.path.expanduser('~/.openclaw/openclaw.json')
CHANNEL = '1482561255955763293'
ACCOUNT = 'roaringmoon'
UA = 'DiscordBot (https://github.com/openclaw/openclaw, 1.0)'
API = 'https://discord.com/api/v10'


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


expected = json.load(open('/tmp/msgs_1204.json'))
msgs = req('GET', f'/channels/{CHANNEL}/messages?limit=50')
print('fetched window:', len(msgs), 'messages')

by_content = {}
for m in msgs:
    by_content.setdefault(m['content'], []).append(m)

ok_all = True
matched = []
for i, e in enumerate(expected, 1):
    got = by_content.get(e, [])
    if len(got) == 1:
        m = got[0]
        print(f'#{i:2d} id={m["id"]} EXACT=1 len={len(e)} ts={m["timestamp"]} first={e.splitlines()[0][:28]}')
        matched.append(m)
    else:
        ok_all = False
        print(f'#{i:2d} MISSING_OR_DUP count={len(got)} expected_head={e.splitlines()[0][:40]}')

print('present:', len(matched), '/', len(expected))
print('duplicates:', len(msgs) - len(set(m['id'] for m in msgs)))
if matched:
    ordered = sorted(matched, key=lambda m: m['timestamp'])
    heads = [re.match(r'\[(\d+)/(\d+)\]', m['content'].splitlines()[0]).group(0) for m in ordered]
    print('timestamp order:', ','.join(heads))
    seq_ok = heads == sorted(heads, key=lambda h: int(re.search(r'\d+', h).group(0)))
    print('sequence_correct:', seq_ok)
    print('total chars:', sum(len(m['content']) for m in matched))
    trunc = [m['id'] for m in matched if len(m['content']) != len([e for e in expected if e == m['content']][0])]
    print('truncated:', trunc if trunc else 'NONE')

# Any leftover '2026-12-04' leaderboard messages not in our expected set?
extra = []
for m in msgs:
    if '模型排行前十 · 2026-12-04' in m['content'] and m['content'] not in expected:
        extra.append((m['id'], m['content'].splitlines()[0][:60]))
print('unexpected same-day extras:', extra if extra else 'NONE')

print()
print('READBACK_RESULT:', 'PASS' if (ok_all and len(matched) == len(expected)) else 'FAIL')
