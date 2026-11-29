fp = r'D:\考研\政治\核心考案\02-第二节-毛泽东思想和中国特色社会主义理论体系概论\08-核心考案-第八章-科学发展观.md'
t = open(fp, encoding='utf-8').read()

reps = [
 ('发展是解决中国一切问题的“总钥匙\',', '发展是解决中国一切问题的‘总钥匙’，'),
 ('**科学发展观的历史地位**', '## 第二节　科学发展观的历史地位'),
]
for old, new in reps:
    c = t.count(old)
    print(c, '|', old[:24])
    if c == 1:
        t = t.replace(old, new, 1)
open(fp, 'w', encoding='utf-8').write(t)
print('done')
