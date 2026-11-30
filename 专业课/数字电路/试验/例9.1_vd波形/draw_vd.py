"""理想 RC 微分网络的解析波形。TAU=0.1 us 仅为形状示例，并非题目条件。
电压按输入幅度 Vm 归一化，忽略门输入电流和保护钳位。依赖 Pillow。
"""
from pathlib import Path
from math import exp, atan2, cos, sin
from PIL import Image, ImageDraw, ImageFont
OUT = Path(__file__).resolve().parent
S = 2
W, H = 1760, 1180
im = Image.new('RGB', (W*S, H*S), 'white')
d = ImageDraw.Draw(im)
INK, BLUE, GRAY, LIGHT = '#263441', '#1266a7', '#8b969f', '#c8cfd5'
FONT = 'C:/Windows/Fonts/msyh.ttc'
T, TAU = 1.0, 0.1

def text(x, y, s, size=29, fill=INK, anchor='lt'):
    f = ImageFont.truetype(FONT, int(size*S))
    d.text((int(x*S), int(y*S)), s, font=f, fill=fill, anchor=anchor)

def line(points, fill=INK, width=2):
    d.line([(round(x*S), round(y*S)) for x,y in points], fill=fill,
           width=max(1, round(width*S)), joint='curve')

def arrow(p, q, fill=INK, width=2, both=False):
    line([p,q], fill, width)
    def head(a,b):
        angle = atan2(b[1]-a[1],b[0]-a[0])
        pts = [b, (b[0]-13*cos(angle-.42),b[1]-13*sin(angle-.42)),
               (b[0]-13*cos(angle+.42),b[1]-13*sin(angle+.42))]
        d.polygon([(int(x*S),int(y*S)) for x,y in pts],fill=fill)
    head(p,q)
    if both: head(q,p)

def X(t): return 210+(t+.3)/2.4*1440

def label_voltage(x,y,sub):
    text(x,y,'v',40)
    text(x+23,y+23,sub,25)

text(110,42,'例 9.1：输入与 v_d 节点的波形',47)
text(110,116,'理想 RC 模型；Vm 表示输入脉冲幅度，τd = RdCd',30)
for t in (0,T):
    for y in range(222,955,16): line([(X(t),y),(X(t),min(y+8,955))],LIGHT,1.5)

# 输入正脉冲。
y0,amp = 405,145
arrow((210,y0),(1672,y0),GRAY)
arrow((210,435),(210,205),GRAY)
label_voltage(105,295,'i')
text(188,y0,'0',27,anchor='rm')
text(188,y0-amp,'Vm',30,anchor='rm')
line([(X(-.3),y0),(X(0),y0),(X(0),y0-amp),(X(T),y0-amp),(X(T),y0),(X(2.1),y0)],INK,3.5)
arrow((X(0),218),(X(T),218),both=True)
text((X(0)+X(T))/2,183,'T = 1 μs',30,anchor='mm')

# vd 的解析波形，两边沿显式绘出竖直跳变。
y0,amp = 755,185
arrow((210,y0),(1672,y0),GRAY)
arrow((210,956),(210,507),GRAY)
label_voltage(105,719,'d')
for v,label in [(1,'+Vm'),(0,'0'),(-1,'−Vm')]:
    y = y0-v*amp
    line([(202,y),(210,y)],GRAY)
    text(188,y,label,29,anchor='rm')
a = exp(-T/TAU)
line([(X(-.3),y0),(X(0),y0),(X(0),y0-amp)],BLUE,4)
line([(X(T*k/600),y0-amp*exp(-(T*k/600)/TAU)) for k in range(601)],BLUE,4)
line([(X(T),y0-amp*a),(X(T),y0-amp*(a-1))],BLUE,4)
line([(X(T+1.1*k/700),y0-amp*(a-1)*exp(-(1.1*k/700)/TAU)) for k in range(701)],BLUE,4)
text(500,535,'上升沿：向上跳变',30)
arrow((500,578),(X(0),y0-.88*amp))
text(590,650,'指数衰减至 0',30)
arrow((590,692),(X(.19),y0-amp*exp(-1.9)))
text(480,910,'下降沿：向下跳变',30)
arrow((780,925),(X(1),y0+.89*amp))
text(1190,860,'从负值逐渐回到 0',30)
arrow((1200,852),(X(1.17),y0-amp*(a-1)*exp(-1.7)))
for t,label in [(0,'t0 = 0'),(1,'t1 = T = 1 μs'),(2,'2 μs')]:
    line([(X(t),959),(X(t),968)],GRAY)
    text(X(t),983,label,28,anchor='mt')
text(1672,1027,'时间 t',28,anchor='rt')
text(110,1090,'形状示例取 τd = 0.1 μs << T；原题未给 Rd、Cd，实际衰减快慢不能确定。',27)
text(110,1134,'未计 CMOS 输入保护钳位；若存在对地保护钳位，负向尖峰会受到限制。',27)
im = im.resize((W,H),Image.Resampling.LANCZOS)
im.save(OUT/'vd波形.png')
print(OUT/'vd波形.png')

