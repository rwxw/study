import re, glob, os

base = r'D:\考研\政治\核心考案\02-第二节-毛泽东思想和中国特色社会主义理论体系概论'
# 1. 清掉全角编号后的多余空格
n_fix = 0
for f in sorted(glob.glob(os.path.join(base, '0*.md'))):
    t = open(f, encoding='utf-8').read()
    t2 = re.sub(r'(（\d+）)[ \u3000]+(?=[\u4e00-\u9fff])', r'\1', t)
    if t2 != t:
        open(f, 'w', encoding='utf-8').write(t2)
        n_fix += 1
print('spacing cleaned in', n_fix, 'files')

# 2. 表格列数校验
for f in sorted(glob.glob(os.path.join(base, '0*.md'))):
    lines = open(f, encoding='utf-8').read().split('\n')
    bad = []
    for i in range(len(lines) - 1):
        if lines[i].lstrip().startswith('|') and set(lines[i + 1].replace(' ', '')) <= set('|-:'):
            n = lines[i].count('|')
            j = i + 2
            while j < len(lines) and lines[j].lstrip().startswith('|'):
                if lines[j].count('|') != n:
                    bad.append(j + 1)
                j += 1
    if bad:
        print('  !! 列数不一致', os.path.basename(f)[:6], bad)
print('table check done')

# 3. 重新合并
exec(open(r'D:\考研\PDF转换\out\merge.py', encoding='utf-8').read())
