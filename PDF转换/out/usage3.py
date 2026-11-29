import zstandard as zstd, json, os, glob

sess_root = os.path.expanduser(r'~\.dsh\sessions\--D-~8003~7814-PDF~8F6C~6362--')

def read(path):
    with open(path, 'rb') as f:
        d = zstd.ZstdDecompressor()
        with d.stream_reader(f) as r:
            return r.read().decode('utf-8', 'replace')

p = sorted(glob.glob(os.path.join(sess_root, '*', 'session.v4.jsonl.zstd')), key=os.path.getmtime)[-1]
want = ['assistant/message', 'step/end', 'session-log-deepseek/delivery-accepted', 'step/start']
seen = set()
for ln in read(p).splitlines():
    try:
        o = json.loads(ln)
    except Exception:
        continue
    t = o.get('type')
    if t in want and t not in seen:
        seen.add(t)
        s = json.dumps(o, ensure_ascii=False)
        print('=====', t, 'len', len(s))
        print(s[:900])
        print()
