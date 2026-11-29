import glob, os

base = r'D:\考研\政治\核心考案\02-第二节-毛泽东思想和中国特色社会主义理论体系概论'
files = sorted(f for f in glob.glob(os.path.join(base, '0*.md')))

head = """# 核心考案 · 毛泽东思想和中国特色社会主义理论体系概论

> 来源：《2027 考研 1 · 核心考案》（徐涛）｜毛泽东思想和中国特色社会主义理论体系概论

## 目录

"""
for f in files:
    n = os.path.basename(f)
    title = open(f, encoding='utf-8').readline().lstrip('# ').strip()
    head += f'- {title}　`{n}`\n'
head += '\n---\n'

body = []
for f in files:
    txt = open(f, encoding='utf-8').read().rstrip() + '\n'
    assert txt.startswith('# '), f
    txt = '## ' + txt[2:]
    body.append(txt)

out = head + '\n' + '\n---\n\n'.join(body)
fp = os.path.join(base, '核心考案-第二部分-合订本.md')
open(fp, 'w', encoding='utf-8').write(out)
print('merged chars', len(out), 'files', len(files))
