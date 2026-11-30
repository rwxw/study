"""绘制原电路与输出暂时固定时的 RC 支路；只作接线示意，不作仿真。

运行后在脚本所在目录生成 PNG。依赖 Pillow，采用 Windows 微软雅黑字体。
示例选取 vo1=5 V、vo2=0 V，忽略门输入电流。
"""
from pathlib import Path
from math import atan2, cos, sin
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent
S = 2
W, H = 1680, 1570
image = Image.new('RGB', (W*S, H*S), '#f5f7fb')
d = ImageDraw.Draw(image)
INK = '#203047'
GRAY = '#596b80'
BLUE = '#1469bb'
ORANGE = '#bd581e'
PALE = '#dce4ef'
FONT = 'C:/Windows/Fonts/msyh.ttc'


def text(x, y, value, size=30, color=INK, anchor='lt'):
    font = ImageFont.truetype(FONT, round(size*S))
    d.text((round(x*S), round(y*S)), value, font=font, fill=color, anchor=anchor)


def line(points, color=INK, width=3):
    d.line([(round(x*S), round(y*S)) for x, y in points],
           fill=color, width=round(width*S), joint='curve')


def rect(box, fill='white', outline=None, width=2, radius=0):
    box = tuple(round(v*S) for v in box)
    if radius:
        d.rounded_rectangle(box, radius=radius*S, fill=fill, outline=outline, width=width*S)
    else:
        d.rectangle(box, fill=fill, outline=outline, width=width*S)


def dot(x, y, color=INK, r=6):
    d.ellipse(((x-r)*S, (y-r)*S, (x+r)*S, (y+r)*S), fill=color)


def arrow(p, q, color=INK, width=3):
    line([p, q], color, width)
    a = atan2(q[1]-p[1], q[0]-p[0])
    points = [q, (q[0]-16*cos(a-.42), q[1]-16*sin(a-.42)),
              (q[0]-16*cos(a+.42), q[1]-16*sin(a+.42))]
    d.polygon([(round(x*S), round(y*S)) for x, y in points], fill=color)


def resistor(x, y, name, color=INK, width=160):
    rect((x-width/2, y-19, x+width/2, y+19), outline=color, width=3)
    text(x, y-64, name, 32, color, 'mt')


def capacitor(x, y, name, color=INK):
    for offset in (-11, 11):
        line([(x+offset, y-35), (x+offset, y+35)], color, 4)
    text(x, y-85, name, 32, color, 'mt')


def inverter(x, y, name):
    # x 是三角形左边的位置，输出圆圈的右侧位于 x+120。
    vertices = [(x, y-44), (x, y+44), (x+98, y)]
    d.polygon([(round(a*S), round(b*S)) for a,b in vertices], fill='white')
    line(vertices+[vertices[0]], INK, 3)
    d.ellipse(((x+98)*S, (y-11)*S, (x+120)*S, (y+11)*S),
              fill='white', outline=INK, width=3*S)
    text(x+47, y-95, name, 33, INK, 'mt')


def vlabel(x, y, sub, color=INK, size=35):
    # 下标独立绘制，保持与教材符号相同。
    text(x, y, 'v', size, color)
    text(x+size*.54, y+size*.46, sub, round(size*.60), color)


text(70, 40, '对称式多谐振荡器：两条 RC 支路在哪里？', 45)
text(73, 115, '选取一个暂稳阶段：vo1 = 5 V，vo2 = 0 V；先忽略门输入电流。', 28, GRAY)

# A：忠实保留元件及其节点连接，只重新排布位置。
rect((50, 180, 1630, 730), radius=20)
text(85, 205, 'A  原电路：两个输入节点分别取自两条 RC 支路', 32)
y = 440
xi1, xo1, xi2, xo2 = 230, 670, 1000, 1450
line([(xi1,y), (xi1,325), (834,325)])
capacitor(845,325,'C2')
line([(856,325), (xo2,325), (xo2,y)])
line([(xi1,y), (455,y)])
inverter(455,y,'G1')
line([(575,y), (xo1,y), (834,y)])
capacitor(845,y,'')
text(890,382,'C1',32)
line([(856,y), (xi2,y), (1190,y)])
inverter(1190,y,'G2')
line([(1310,y), (1530,y)])

line([(xi1,y), (xi1,625), (370,625)])
resistor(450,625,'RF1')
line([(530,625), (xo1,625), (xo1,y)])
line([(xi2,y), (xi2,625), (1140,625)])
resistor(1220,625,'RF2')
line([(1300,625), (xo2,625), (xo2,y)])
for x in (xi1,xo1,xi2,xo2):
    dot(x,y)
vlabel(xi1+30,470,'i1')
vlabel(xo1+30,470,'o1',BLUE)
vlabel(xi2+30,470,'i2')
vlabel(xo2+30,470,'o2',ORANGE)
text(xo1+30,526,'高电平 5 V',25,BLUE)
text(xo2+30,526,'低电平 0 V',25,ORANGE)
text(85,678,'下面只展开 RC 网络；G1、G2 的输入仍接在 vi1、vi2，输出仍接在 vo1、vo2。',25,GRAY)

# B：输出在两个翻转之间固定时，抽取两个并联的串联 RC 支路。
rect((50,760,1630,1465), radius=20)
text(85,787,'B  展开接线：两条支路都跨接在 vo1 与 vo2 之间',32)
text(85,845,'这一步把门输出暂时当作固定电位；不是另外增加两个电源。',26,GRAY)
left,right=230,1450
y1,y2=1040,1270
line([(left,940),(left,y2)],INK)
line([(right,940),(right,y2)],INK)
dot(left,940,BLUE)
dot(right,940,ORANGE)
text(left,899,'vo1 = 5 V',31,BLUE,'mt')
text(right,899,'vo2 = 0 V',31,ORANGE,'mt')

# RF1-C2：输入取在电阻之后。
line([(left,y1),(490,y1)],BLUE)
resistor(570,y1,'RF1',BLUE)
line([(650,y1),(1089,y1)],BLUE)
capacitor(1100,y1,'C2',BLUE)
line([(1111,y1),(right,y1)],BLUE)
dot(850,y1,BLUE)
arrow((315,969),(420,969),BLUE)
text(435,945,'充电电流',24,BLUE)
vlabel(815,1082,'i1',BLUE,39)
text(905,1084,'逐渐上升，趋向 5 V',28,BLUE)

# C1-RF2：输入取在电容之后。
line([(left,y2),(559,y2)],ORANGE)
capacitor(570,y2,'C1',ORANGE)
line([(581,y2),(1020,y2)],ORANGE)
resistor(1100,y2,'RF2',ORANGE)
line([(1180,y2),(right,y2)],ORANGE)
dot(850,y2,ORANGE)
arrow((315,1199),(420,1199),ORANGE)
text(435,1175,'充电电流',24,ORANGE)
vlabel(815,1312,'i2',ORANGE,39)
text(905,1314,'逐渐下降，趋向 0 V',28,ORANGE)
for x in (left,right):
    dot(x,y1)
    dot(x,y2)
text(85,1404,'箭头表示该示例阶段的充电电流方向；到达门限会提前翻转，不必等到 5 V 或 0 V。',25,GRAY)
text(74,1500,'翻转后：vo1 = 0 V，vo2 = 5 V，两条支路电流反向；vi1 下降、vi2 上升。',28)

image.save(OUT/'对称式多谐振荡器_RC支路.png')
print(OUT/'对称式多谐振荡器_RC支路.png')
