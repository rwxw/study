import json, os, sys

out = r'D:\考研\PDF转换\out'
base = r'D:\考研\政治\核心考案\02-第二节-毛泽东思想和中国特色社会主义理论体系概论'
pages = json.load(open(os.path.join(out, 'pages.json'), encoding='utf-8'))

path = sys.argv[1]
fixes = json.load(open(path, encoding='utf-8'))

# group by file, keep page order
by_file = {}
for f in fixes:
    info = pages[str(f['pdf'])]
    by_file.setdefault(info['file'], []).append(f)

report = []
applied = 0
for fname, items in by_file.items():
    fp = os.path.join(base, fname)
    txt = open(fp, encoding='utf-8').read()
    items.sort(key=lambda x: x['pdf'])
    for it in items:
        old, new = it['md_text'], it['fix']
        c = txt.count(old)
        if c == 1:
            txt = txt.replace(old, new, 1)
            applied += 1
            report.append(('OK', it))
        else:
            report.append((f'SKIP({c})', it))
    open(fp, 'w', encoding='utf-8').write(txt)

json.dump(report, open(os.path.join(out, 'apply_report.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('applied', applied, 'of', len(fixes))
for s, it in report:
    print(s, it['pdf'], '|', it['md_text'][:30], '=>', it['fix'][:30])
