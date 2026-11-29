import zstandard as zstd, json, os, glob, collections

sess_root = os.path.expanduser(r'~\.dsh\sessions\--D-~8003~7814-PDF~8F6C~6362--')

def read(path):
    with open(path, 'rb') as f:
        d = zstd.ZstdDecompressor()
        with d.stream_reader(f) as r:
            return r.read().decode('utf-8', 'replace')

types = collections.Counter()
sample_usage = None
for p in sorted(glob.glob(os.path.join(sess_root, '*', 'session.v4.jsonl.zstd')), key=os.path.getmtime)[-1:]:
    txt = read(p)
    for ln in txt.splitlines():
        try:
            o = json.loads(ln)
        except Exception:
            continue
        if 'type' not in o:
            continue
        types[o['type']] += 1
        s = json.dumps(o, ensure_ascii=False)
        if 'usage' in s.lower() or 'tokens' in s.lower():
            if sample_usage is None:
                sample_usage = s
for k, v in types.most_common():
    print(f'{v:5d}  {k}')
print('---- sample with usage ----')
print(sample_usage[:1500] if sample_usage else 'none')
