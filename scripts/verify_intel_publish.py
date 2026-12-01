#!/usr/bin/env python3
"""Verify a morning-intel publish landed in Discord 1482069603512221927 (mrmime channel).

Usage: python3 scripts/verify_intel_publish.py <src_parts_file> <id1> [id2 ...]
Reads the mrmime Discord token from ~/.openclaw/openclaw.json (never prints it),
reads the channel via REST, and SHA-256 compares each message against the
corresponding source part split on '^P\\d+$' markers.
"""
import json, re, sys, hashlib, urllib.request

CH = '1482069603512221927'
cfg = json.load(open('/home/amr/.openclaw/openclaw.json'))
tok = cfg['channels']['discord']['accounts']['mrmime']['token']
req = urllib.request.Request(
    f"https://discord.com/api/v10/channels/{CH}/messages?limit=30",
    headers={'Authorization': f'Bot {tok}', 'User-Agent': 'DiscordBot (x,1)'})
byid = {m['id']: (m.get('content') or '') for m in json.load(urllib.request.urlopen(req, timeout=20))}

src = open(sys.argv[1], encoding='utf-8').read()
parts = [p.strip() for p in re.split(r'^P\d+\n', src, flags=re.M) if p.strip()]
ids = sys.argv[2:]
if len(ids) != len(parts):
    print(f"MISMATCH: {len(ids)} ids vs {len(parts)} parts"); sys.exit(1)
ok = True
for mid, p in zip(ids, parts):
    c = byid.get(mid)
    if c is None:
        print(f"{mid} NOT FOUND in channel"); ok = False; continue
    same = c.strip() == p.strip()
    ok &= same
    print(f"{mid} len={len(c)} lines={c.count(chr(10))+1} EXACT={same} "
          f"sha={hashlib.sha256(c.strip().encode()).hexdigest()[:16]}")
print("ALL EXACT:", ok)
