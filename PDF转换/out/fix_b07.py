import re, glob

fp = r'D:\考研\政治\核心考案\02-第二节-毛泽东思想和中国特色社会主义理论体系概论\06-核心考案-第六章-邓小平理论.md'
t = open(fp, encoding='utf-8').read()

reps = [
 ('我国的基本国情\n邓小平关于社会主义初级阶段的论断',
  '我国的基本国情。\n邓小平关于社会主义初级阶段的论断'),
 ('逐步达到共同富裕的思想，\n\n### 考点 37',
  '逐步达到共同富裕的思想。\n\n### 考点 37'),
 ('产力、上层建筑和经济基础之间的矛盾，正是这些矛盾推动了社会主义社会的发展。',
  '（2）改革是社会主义社会发展的直接动力：社会主义社会的基本矛盾仍然是生产关系和生产力、上层建筑和经济基础之间的矛盾，正是这些矛盾推动了社会主义社会的发展。'),
]
for old, new in reps:
    c = t.count(old)
    print(c, '|', old[:26].replace('\n', '/'))
    if c == 1:
        t = t.replace(old, new, 1)
open(fp, 'w', encoding='utf-8').write(t)

# 全库统一半角编号括号
print('--- normalizing (N) ---')
for f in sorted(glob.glob(r'D:\考研\政治\核心考案\02-第二节-毛泽东思想和中国特色社会主义理论体系概论\0*.md')):
    s = open(f, encoding='utf-8').read()
    n = len(re.findall(r'\(\d+\)', s))
    if n:
        s2 = re.sub(r'\((\d+)\)', r'（\1）', s)
        open(f, 'w', encoding='utf-8').write(s2)
        print(n, f.split('\\')[-1])
print('done')
