import zstandard as zstd, json, io, os, sys, glob

sess_root = os.path.expanduser(r'~\.dsh\sessions\--D-~8003~7814-PDF~8F6C~6362--')

def read(path):
    with open(path, 'rb') as f:
        d = zstd.ZstdDecompressor()
        with d.stream_reader(f) as r:
            data = r.read()
    return data.decode('utf-8', 'replace')

files = sorted(glob.glob(os.path.join(sess_root, '*', 'session.v4.jsonl.zstd')),
               key=os.path.getmtime)
print('sessions', len(files))
allkeys = {}
for p in files[-3:]:
    name = os.path.basename(os.path.dirname(p))
    txt = read(p)
    lines = txt.splitlines()
    print('==', name, 'lines', len(lines), 'bytes', len(txt))
    for ln in lines[:2]:
        try:
            o = json.loads(ln)
        except Exception:
            print('  raw:', ln[:200]); continue
        print('  keys:', list(o.keys()))
        print('  sample:', json.dumps(o, ensure_ascii=False)[:300])
