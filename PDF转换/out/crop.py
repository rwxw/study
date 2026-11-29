import sys
from PIL import Image
p, x0, y0, x1, y1, out = sys.argv[1], *map(int, sys.argv[2:6]), sys.argv[6]
im = Image.open(p).convert('L')
c = im.crop((x0, y0, x1, y1))
w, h = c.size
s = max(1, int(1800 / w))
c = c.resize((w*s, h*s), Image.LANCZOS)
c.save(out)
print(out, c.size)
