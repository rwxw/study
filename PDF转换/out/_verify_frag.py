# -*- coding: utf-8 -*-
import io
t = io.open(r'D:\考研\PDF转换\out\batch_E_md.txt', encoding='utf-8').read()
frags = [
"第一部 1/4，资本主义的剥削受到限制",
"国家对资方在职人员和资方代理人采取“包下来的政策",
"| 社会主义萌芽性质/半社会主义性质行业 | 完全的社会主义性质 |",
"| 个别企业的公私合营初级形式的国家资本主义资本主义工商业 | 全行业的公私合营 |",
"在中国的正确运用和创造性发展的结果。它不仅再次证明了",
"### 考点 20 确立社会主义基本制度的重大意义（多选题16)）",
"**[9]** 以毛泽东同志为核心的党的第一代中央领导集体",
"进行了社会主义改造 确立了社会主义基本制度",
"资方红利大体占",
]
out = []
for f in frags:
    out.append('%s\t%d\t%s' % (str(f in t), len(f), f[:40]))
io.open(r'D:\考研\PDF转换\out\_verify_frag.txt','w',encoding='utf-8').write('\n'.join(out))
print('\n'.join(out))
