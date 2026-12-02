#!/usr/bin/env python3
"""List the most recent messages in the intel channel (mrmime's channel) via the
mrmime Discord account.

Only the mrmime account can read channel 1482069603512221927 (roaringmoon -> 403),
so this is the read-side counterpart of scripts/verify_intel_publish.py.
The token is read from config at runtime and never printed.

Usage: python3 scripts/list_intel_recent.py [limit]
"""
import json
import sys
import urllib.request

CH = '1482069603512221927'
cfg = json.load(open('/home/amr/.openclaw/openclaw.json'))
tok = cfg['channels']['discord']['accounts']['mrmime']['token']


def api(path):
    req = urllib.request.Request(
        'https://discord.com/api/v10' + path,
        headers={'Authorization': f'Bot {tok}', 'User-Agent': 'DiscordBot (x,1)'})
    return json.load(urllib.request.urlopen(req, timeout=25))


limit = int(sys.argv[1]) if len(sys.argv) > 1 else 12
me = api('/users/@me')
print('reader account: id=%s username=%s' % (me['id'], me['username']))
msgs = api(f'/channels/{CH}/messages?limit={limit}')
for m in msgs:
    c = m.get('content') or ''
    print(f"{m['id']} | {m.get('timestamp')} | author={m['author']['username']}({m['author']['id']}) "
          f"| len={len(c)} lines={c.count(chr(10)) + 1}")
    print('   head:', c[:110].replace('\n', ' / '))
