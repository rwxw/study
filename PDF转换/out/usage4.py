import zstandard as zstd, json, os, glob

sess_root = os.path.expanduser(r'~\.dsh\sessions\--D-~8003~7814-PDF~8F6C~6362--')

def read(path):
    with open(path, 'rb') as f:
        d = zstd.ZstdDecompressor()
        with d.stream_reader(f) as r:
            return r.read().decode('utf-8', 'replace')

paths = sorted(glob.glob(os.path.join(sess_root, '*', 'session.v4.jsonl.zstd')), key=os.path.getmtime)
main = paths[-1]
print('MAIN', os.path.basename(os.path.dirname(main)))

import collections
agg = collections.defaultdict(lambda: collections.Counter())
first_usage = None
for p in paths[-8:]:
    sid = os.path.basename(os.path.dirname(p))
    if sid.startswith('0') or sid.startswith('a') or sid.startswith('d') or sid.startswith('4'):
        continue
    calls = 0
    tot = collections.Counter()
    for ln in read(p).splitlines():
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
        if first_usage is None:
            first_usage = u
        for k, v in u.items():
            if isinstance(v, (int, float)):
                tot[k] += v
    agg[sid] = tot
    print(f'{sid[:12]:14s} calls={calls:4d}  ' + '  '.join(f'{k}={v}' for k, v in tot.items()))

print('\nfirst usage object:', json.dumps(first_usage, ensure_ascii=False))
print('\nGRAND:')
g = collections.Counter()
for t in agg.values():
    g.update(t)
print(dict(g))
