import pymupdf, os, re, glob, json

pdf = r'D:\BaiduNetdiskDownload\2027考研1--核心考案--徐涛.pdf'
base = r'D:\考研\政治\核心考案\02-第二节-毛泽东思想和中国特色社会主义理论体系概论'
out = r'D:\考研\PDF转换\out'
imgdir = os.path.join(out, 'pages')
os.makedirs(imgdir, exist_ok=True)

# backup md files first
bakdir = os.path.join(base, '_backup_before_calib')
os.makedirs(bakdir, exist_ok=True)

files = sorted(f for f in glob.glob(os.path.join(base, '*.md')) if '合订本' not in f)
pat = re.compile(r'<!--\s*=+\s*PDF 第 (\d+) 页 / 书本第 (\d+) 页\s*=+\s*-->')

pages = {}   # pdf page -> dict(text, book, file, seg)
for f in files:
    txt = open(f, encoding='utf-8').read()
    name = os.path.basename(f)
    if not os.path.exists(os.path.join(bakdir, name)):
        open(os.path.join(bakdir, name), 'w', encoding='utf-8').write(txt)
    marks = list(pat.finditer(txt))
    for i, m in enumerate(marks):
        s = m.end()
        e = marks[i + 1].start() if i + 1 < len(marks) else len(txt)
        p = int(m.group(1))
        pages[p] = dict(pdf=p, book=int(m.group(2)), file=name, text=txt[s:e].strip('\n'))

d = pymupdf.open(pdf)
for p in range(107, 135):
    fp = os.path.join(imgdir, f'pdf{p:03d}.png')
    if not os.path.exists(fp):
        d[p - 1].get_pixmap(dpi=200).save(fp)

batches = {
    'A': list(range(107, 113)),
    'B': list(range(113, 119)),
    'C': list(range(119, 125)),
    'D': list(range(125, 131)),
    'E': list(range(131, 135)),
}
for key, ps in batches.items():
    parts = []
    for p in ps:
        info = pages[p]
        parts.append(f"--- 以下为 PDF 第 {p} 页（书第 {info['book']} 页），来源文件：{info['file']} ---\n{info['text']}")
    open(os.path.join(out, f'batch_{key}_md.txt'), 'w', encoding='utf-8').write('\n\n'.join(parts))

print('pages rendered', len(os.listdir(imgdir)))
for k, ps in batches.items():
    n = sum(len(pages[p]['text']) for p in ps)
    print(k, ps[0], '-', ps[-1], 'pages', len(ps), 'chars', n)
