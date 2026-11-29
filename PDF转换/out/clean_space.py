import re, glob, os

base = r'D:\考研\政治\核心考案\02-第二节-毛泽东思想和中国特色社会主义理论体系概论'
pat = re.compile(r'(?<=[\u4e00-\u9fff])[ \u00a0]+(?=[\u4e00-\u9fff])')
total = 0
for f in sorted(glob.glob(os.path.join(base, '0*.md'))):
    t = open(f, encoding='utf-8').read()
    n = len(pat.findall(t))
    if n:
        t2 = pat.sub('', t)
        open(f, 'w', encoding='utf-8').write(t2)
        print(n, os.path.basename(f))
        total += n
print('cleaned', total)
