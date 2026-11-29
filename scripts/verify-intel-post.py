#!/usr/bin/env python3
"""驗證一則分段情報是否完整且無重複（以內容 sha 比對，不以「自己檔案的切片」對位）。

為什麼不用「切分後整段 sha」直接對位：切分邊界可能把一個字元留在前一段
（例：marker 寫 `**另附…` 而該行開頭是 `- **另附…` → 前導的 `- ` 留在前一段），
於是實際貼出的段與來源檔的切片差一個字元 → 對位失敗 → 誤判「缺這一段」
（2026-11-28 真的踩到，還因此多請代發者補貼，差點造成重複）。

本腳本：
  1. 以 marker 把來源檔切成 n 段（與 check_fixed.mjs 同一套規則）。
  2. 對每段算兩個指紋：raw（逐字）與 norm（去掉首尾空白與前導的 markdown 項目符號）。
  3. 從代發者 agent 的 transcript 取回「實際送出的文字」（toolCall arguments + toolResult），
     算出每個 sha 的出現次數。
  4. 判定：每段 norm 指紋至少命中 1 次（缺 → 真的缺）＋ **命中次數 > 1 → 有重複**。
     全部命中且次數皆為 1 → VERIFIED。

用法:
  python3 verify-intel-post.py <agentId> <source-file> <marker> [marker ...] [--since-epoch N]
例:
  python3 verify-intel-post.py mrmime /tmp/morning_intel_20261128.txt '**架構與開發工具（3）**' '**另附**'
"""
import hashlib
import json
import re
import sqlite3
import sys

NORM_PREFIX = re.compile(r'^[\s\-*•]+')


def norm(s):
    s = s.strip()
    s = NORM_PREFIX.sub('', s)
    return s.strip()


def sha(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()[:16]


def split_source(path, markers):
    src = open(path, encoding='utf-8').read()
    idx = []
    for m in markers:
        i = src.find(m)
        if i < 0:
            raise SystemExit('marker not found: %r' % m)
        idx.append(i)
    bounds = [0] + idx + [len(src)]
    return [src[bounds[i]:bounds[i + 1]] for i in range(len(bounds) - 1)], src


def sent_texts(agent, since):
    db = '/home/amr/.openclaw/agents/%s/agent/openclaw-agent.sqlite' % agent
    con = sqlite3.connect('file:%s?mode=ro' % db, uri=True)
    cur = con.cursor()
    cur.execute("SELECT event_json,created_at FROM transcript_events ORDER BY created_at DESC LIMIT 400")
    out = []
    for ej, ca in cur.fetchall():
        if since and ca < since:
            continue
        try:
            e = json.loads(ej)
        except Exception:
            continue
        m = e.get('message') or {}
        cont = m.get('content')
        if not isinstance(cont, list):
            continue
        for b in cont:
            if not isinstance(b, dict):
                continue
            if b.get('type') == 'toolCall' and b.get('name') == 'message':
                a = b.get('arguments')
                if isinstance(a, str):
                    try:
                        a = json.loads(a)
                    except Exception:
                        a = {}
                if isinstance(a, dict) and a.get('action') == 'send':
                    out.append(a.get('message') or '')
    return out


def main():
    args = sys.argv[1:]
    since = None
    if '--since-epoch' in args:
        i = args.index('--since-epoch')
        since = int(args[i + 1])
        args = args[:i] + args[i + 2:]
    if len(args) < 3:
        raise SystemExit(__doc__)
    agent, path = args[0], args[1]
    markers = args[2:]
    segs, src = split_source(path, markers)
    raw = [sha(s) for s in segs]
    nrm = [sha(norm(s)) for s in segs]
    texts = sent_texts(agent, since)
    counts = {}
    for t in texts:
        counts[sha(t.strip())] = counts.get(sha(t.strip()), 0) + 1
    counts_norm = {}
    for t in texts:
        k = sha(norm(t))
        counts_norm[k] = counts_norm.get(k, 0) + 1
    print('source: %s (%d chars) -> %d segments' % (path, len(src), len(segs)))
    missing = []
    dup = []
    for i, (r, n) in enumerate(zip(raw, nrm), 1):
        c_raw = counts.get(r, 0)
        c_norm = counts_norm.get(n, 0)
        tag = 'raw' if c_raw else ('norm' if c_norm else 'NONE')
        print('  seg%d: chars=%d raw_sha=%s norm_sha=%s  sent(raw)=%d sent(norm)=%d  [%s]'
              % (i, len(segs[i - 1]), r, n, c_raw, c_norm, tag))
        if c_raw == 0 and c_norm == 0:
            missing.append(i)
        elif max(c_raw, c_norm) > 1:
            dup.append((i, max(c_raw, c_norm)))
    if dup:
        print('VERDICT: DUPLICATE — segments %s appear more than once' % dup)
        sys.exit(3)
    if missing:
        print('VERDICT: INCOMPLETE — segments %s never sent (check the other agent before resending)' % missing)
        sys.exit(2)
    print('VERDICT: VERIFIED — all %d segments present exactly once, no duplicates' % len(segs))


if __name__ == '__main__':
    main()
