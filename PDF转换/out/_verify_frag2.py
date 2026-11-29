# -*- coding: utf-8 -*-
import io
t = io.open(r'D:\考研\PDF转换\out\batch_E_md.txt', encoding='utf-8').read()
frags = [
 "在中国的正确运用和创造性发展的结果。它不仅再次证明了\n**理论。**",
 "证明了\n**理论。**",
]
for f in frags:
    print(f in t, len(f))
