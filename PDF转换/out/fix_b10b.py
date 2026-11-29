fp = r'D:\考研\政治\核心考案\02-第二节-毛泽东思想和中国特色社会主义理论体系概论\08-核心考案-第八章-科学发展观.md'
t = open(fp, encoding='utf-8').read()
old = '\u201c总钥匙' + "'" + '\uff0c'
new = '\u2018总钥匙\u2019\uff0c'
print(t.count(old))
t = t.replace(old, new, 1)
open(fp, 'w', encoding='utf-8').write(t)
i = t.find('总钥匙')
print(repr(t[i - 12:i + 8]))
