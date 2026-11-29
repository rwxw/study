import pymupdf, os, re, glob, json

pdf = r'D:\BaiduNetdiskDownload\2027考研1--核心考案--徐涛.pdf'
base = r'D:\考研\政治\核心考案\02-第二节-毛泽东思想和中国特色社会主义理论体系概论'
out = r'D:\考研\PDF转换\out'
imgdir = os.path.join(out, 'pages')
pat = re.compile(r'<!--\s*=+\s*PDF 第 (\d+) 页 / 书本第 (\d+) 页\s*=+\s*-->')

pages = {}
for f in sorted(glob.glob(os.path.join(base, '0*.md'))):
    txt = open(f, encoding='utf-8').read()
    marks = list(pat.finditer(txt))
    for i, m in enumerate(marks):
        s = m.end()
        e = marks[i + 1].start() if i + 1 < len(marks) else len(txt)
        p = int(m.group(1))
        pages[p] = dict(pdf=p, book=int(m.group(2)), file=os.path.basename(f), text=txt[s:e].strip('\n'))

d = pymupdf.open(pdf)
todo = list(range(135, 164))
for p in todo:
    fp = os.path.join(imgdir, f'pdf{p:03d}.png')
    if not os.path.exists(fp):
        d[p - 1].get_pixmap(dpi=200).save(fp)

batches = [todo[i:i + 3] for i in range(0, len(todo), 3)]
manifest = {}
for idx, ps in enumerate(batches, 1):
    parts = []
    for p in ps:
        info = pages[p]
        parts.append(f"--- 以下为 PDF 第 {p} 页（书第 {info['book']} 页），来源文件：{info['file']} ---\n{info['text']}")
    fp = os.path.join(out, f'b{idx:02d}_md.txt')
    open(fp, 'w', encoding='utf-8').write('\n\n'.join(parts))
    manifest[idx] = ps
    print(idx, ps, sum(len(pages[p]['text']) for p in ps), 'chars ->', os.path.basename(fp))

json.dump({str(k): v for k, v in manifest.items()}, open(os.path.join(out, 'manifest2.json'), 'w'), ensure_ascii=False)
print('done, pages rendered total', len(os.listdir(imgdir)))
