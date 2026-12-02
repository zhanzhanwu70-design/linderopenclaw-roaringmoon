#!/usr/bin/env python3
"""Read specific Discord messages from the intel channel via mrmime's account and
print author / timestamp / length. Token is read from config at runtime and never printed.

Usage: python3 scripts/inspect_intel_messages.py <id1> [id2 ...]
"""
import json, sys, urllib.request

CH = '1482069603512221927'
cfg = json.load(open('/home/amr/.openclaw/openclaw.json'))
tok = cfg['channels']['discord']['accounts']['mrmime']['token']


def api(path):
    req = urllib.request.Request(
        'https://discord.com/api/v10' + path,
        headers={'Authorization': f'Bot {tok}', 'User-Agent': 'DiscordBot (x,1)'})
    return json.load(urllib.request.urlopen(req, timeout=25))


me = api('/users/@me')
print('reader account: id=%s username=%s' % (me['id'], me['username']))
for mid in sys.argv[1:]:
    try:
        m = api(f'/channels/{CH}/messages/{mid}')
    except Exception as e:
        print(f'{mid} FETCH FAILED: {e}')
        continue
    c = m.get('content') or ''
    print(f"{mid} | author={m['author']['username']}({m['author']['id']}, bot={m['author'].get('bot')}) "
          f"| ts={m.get('timestamp')} | len={len(c)} | lines={c.count(chr(10))+1}")
    print('   head:', c[:90].replace('\n', ' / '))
