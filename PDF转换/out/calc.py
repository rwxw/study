import pymupdf, os, re, glob, json

pdf = r'D:\BaiduNetdiskDownload\2027考研1--核心考案--徐涛.pdf'
d = pymupdf.open(pdf)
r = d[113].rect
print('page rect', r, 'pages', d.page_count)

for dpi in (100, 120, 150, 180, 200, 250, 300):
    w = r.width / 72 * dpi
    h = r.height / 72 * dpi
    t = (int(w) // 28 + 1) * (int(h) // 28 + 1)
    print(f'dpi={dpi:4d} px={round(w)}x{round(h)} patch_tokens={t}')

# per-page char counts from md anchors
base = r'D:\考研\政治\核心考案\02-第二节-毛泽东思想和中国特色社会主义理论体系概论'
files = sorted(f for f in glob.glob(os.path.join(base, '*.md')) if '合订本' not in f)
pat = re.compile(r'<!--\s*=+\s*PDF 第 (\d+) 页 / 书本第 (\d+) 页\s*=+\s*-->')
rows = []
for f in files:
    txt = open(f, encoding='utf-8').read()
    marks = list(pat.finditer(txt))
    for i, m in enumerate(marks):
        s = m.end()
        e = marks[i + 1].start() if i + 1 < len(marks) else len(txt)
        seg = txt[s:e]
        body = re.sub(r'\s+', '', seg)
        rows.append((int(m.group(1)), int(m.group(2)), len(body), os.path.basename(f)))

rows.sort()
tot = sum(x[2] for x in rows)
print('pages covered', len(rows), 'first', rows[0][:2], 'last', rows[-1][:2])
print('total body chars', tot, 'avg', round(tot / len(rows), 1))
for p, b, c, n in rows:
    print(f'  PDF {p} / 书 {b}  chars={c:5d}  {n}')
