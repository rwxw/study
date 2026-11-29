import zstandard as zstd, json, os, glob, collections

sess_root = os.path.expanduser(r'~\.dsh\sessions\--D-~8003~7814-PDF~8F6C~6362--')
MAIN = 'session-7d29db70-a195-4dfe-a5b0-6646b018c14f'

def read(path):
    with open(path, 'rb') as f:
        d = zstd.ZstdDecompressor()
        with d.stream_reader(f) as r:
            return r.read().decode('utf-8', 'replace')

rows = []
for p in glob.glob(os.path.join(sess_root, '*', 'session.v4.jsonl.zstd')):
    sid = os.path.basename(os.path.dirname(p))
    txt = read(p)
    first = json.loads(txt.splitlines()[0])
    parent = first.get('parentSession')
    if sid != MAIN and parent != MAIN:
        continue
    calls = 0
    tot = collections.Counter()
    for ln in txt.splitlines():
        try:
            o = json.loads(ln)
        except Exception:
            continue
        if o.get('type') != 'assistant/message':
            continue
        u = o.get('data', {}).get('usage')
        if not u:
            continue
        calls += 1
        for k, v in u.items():
            if isinstance(v, (int, float)):
                tot[k] += v
    rows.append((sid, calls, tot))

rows.sort(key=lambda r: (r[0] != MAIN, -r[2]['totalTokens']))
G = collections.Counter()
tc = 0
for sid, calls, tot in rows:
    tc += calls
    G.update(tot)
    tag = 'MAIN ' if sid == MAIN else 'child'
    print(f'{tag} {sid[:8]:10s} calls={calls:4d} in={tot["inputTokens"]:7d} out={tot["outputTokens"]:6d} cache={tot["cacheReadTokens"]:9d} total={tot["totalTokens"]:9d}')
print(f'\nTOTAL calls={tc} in={G["inputTokens"]} out={G["outputTokens"]} cache={G["cacheReadTokens"]} total={G["totalTokens"]}')
print('children:', len(rows) - 1)
