import zstandard as zstd, json, os, glob, datetime

sess_root = os.path.expanduser(r'~\.dsh\sessions\--D-~8003~7814-PDF~8F6C~6362--')

def read(path):
    with open(path, 'rb') as f:
        d = zstd.ZstdDecompressor()
        with d.stream_reader(f) as r:
            return r.read().decode('utf-8', 'replace')

rows = []
for p in sorted(glob.glob(os.path.join(sess_root, '*', 'session.v4.jsonl.zstd')), key=os.path.getmtime)[-8:]:
    sid = os.path.basename(os.path.dirname(p))
    if sid.startswith('session-2b2c'):
        continue
    times = []
    for ln in read(p).splitlines()[:1]:
        pass
    txt = read(p).splitlines()
    for ln in txt:
        try:
            o = json.loads(ln)
        except Exception:
            continue
        t = o.get('time')
        if t:
            times.append(t)
    if not times:
        continue
    a, b = min(times), max(times)
    rows.append((sid, a, b, (b - a) / 1000))

for sid, a, b, d in sorted(rows, key=lambda x: x[1]):
    f = lambda ms: datetime.datetime.fromtimestamp(ms / 1000).strftime('%H:%M:%S')
    print(f'{sid[:12]:14s} {f(a)} -> {f(b)}  {d/60:6.1f} min')

print('Span of all:', datetime.datetime.fromtimestamp(min(r[1] for r in rows)/1000).strftime('%H:%M:%S'),
      '->', datetime.datetime.fromtimestamp(max(r[2] for r in rows)/1000).strftime('%H:%M:%S'))
