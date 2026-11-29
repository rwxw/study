import glob, re
fp = r'D:\考研\政治\核心考案\02-第二节-毛泽东思想和中国特色社会主义理论体系概论\06-核心考案-第六章-邓小平理论.md'
t = open(fp, encoding='utf-8').read()

reps = [
 ('东西当\n义复辟”加以反对。',
  '东西当作“社会主义原则”加以固守，把许多在社会主义条件下有利于生产力发展的东西当作“资本主义复辟”加以反对。'),
 ('“社会主义\n联袭微信193637日日\n', '“社会主义\n'),
 ('一是共同富裕。”一方面', '邓小平说：“在改革中，我们始终坚持两条根本原则，一是以社会主义公有制经济为主体，一是共同富裕。”一方面'),
 ('体现了发展手段和发展目的统一', '体现了发展手段和发展目的的统一'),
 ('（单选题19)）', '（单选题[9]）'),
]
for old, new in reps:
    c = t.count(old)
    print(c, '|', old[:24].replace('\n', '/'))
    if c == 1:
        t = t.replace(old, new, 1)
open(fp, 'w', encoding='utf-8').write(t)

# scan all files for leftover watermark text
print('--- watermark scan ---')
pat = re.compile(r'微信|公众号|扫码|二维码|研大')
for f in sorted(glob.glob(r'D:\考研\政治\核心考案\02-第二节-毛泽东思想和中国特色社会主义理论体系概论\0*.md')):
    for i, l in enumerate(open(f, encoding='utf-8'), 1):
        if pat.search(l):
            print(f.split('\\')[-1][:6], i, l.strip()[:60])
print('done')
