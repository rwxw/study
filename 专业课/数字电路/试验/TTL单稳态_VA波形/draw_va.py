"""绘制题给 TTL 电路的 VI、VA 定性波形。

仅作本题的静态波形示意，不作器件仿真。
题干保证 VA 的稳态为高电平；不将其认定为 VOH 或 VCC。
曲线用指数函数造形，恢复速度为绘图选择，不能据此认定实际时间常数为 RdCd。
忽略输入钳位，输入跳变瞬间用 delta(VA)=delta(VI) 标明电容耦合方向。
依赖 Pillow。图片生成到脚本所在目录。
"""
from pathlib import Path
from math import exp, atan2, sin, cos
from PIL import Image, ImageDraw, ImageFont

OUT=Path(__file__).resolve().parent
S=2
W,H=1800,1320
im=Image.new('RGB',(W*S,H*S),'#f5f7fb')
d=ImageDraw.Draw(im)
INK='#24354a'
BLUE='#176ab4'
ORANGE='#b36218'
GRAY='#596f86'
LIGHT='#cbd7e3'
FONT='C:/Windows/Fonts/msyh.ttc'


def text(x,y,value,size=29,color=INK,anchor='lt'):
    f=ImageFont.truetype(FONT,round(size*S))
    d.text((round(x*S),round(y*S)),value,font=f,fill=color,anchor=anchor)


def line(points,color=INK,width=2.5):
    d.line([(round(x*S),round(y*S)) for x,y in points],
           fill=color,width=max(1,round(width*S)),joint='curve')


def dashed(p,q,color=LIGHT,width=1.5,dash=10,gap=9):
    dx,dy=q[0]-p[0],q[1]-p[1]
    length=(dx*dx+dy*dy)**.5
    step=0
    while step<length:
        end=min(length,step+dash)
        line([(p[0]+dx*step/length,p[1]+dy*step/length),
              (p[0]+dx*end/length,p[1]+dy*end/length)],color,width)
        step+=dash+gap


def arrow(p,q,color=INK,width=2.5,both=False):
    line([p,q],color,width)
    def head(a,b):
        v=atan2(b[1]-a[1],b[0]-a[0])
        points=[b,(b[0]-14*cos(v-.4),b[1]-14*sin(v-.4)),
                (b[0]-14*cos(v+.4),b[1]-14*sin(v+.4))]
        d.polygon([(round(x*S),round(y*S)) for x,y in points],fill=color)
    head(p,q)
    if both:head(q,p)


def card(box):
    d.rounded_rectangle(tuple(round(a*S) for a in box),radius=16*S,fill='white')


def voltage_label(x,y,sub):
    text(x,y,'V',39)
    text(x+26,y+23,sub,25)


# 时间仅用于布局，无物理单位；变化方向、跳变与恢复终点依据题意。
events=[(.75,-1.45),(1.8,1.45),(3.45,-1.45),(4.25,1.45)]
end=5.8
tau=.22
base=1.0
threshold=.55
X=lambda t:260+t/end*1410
Y=lambda v:990-v*135


def va(t,include_edge=True):
    return base+sum(delta*exp(-(t-ti)/tau) for ti,delta in events
                    if ti<t or (include_edge and ti==t))


text(70,43,'TTL 单稳态电路：输入 VI 与节点 VA 的定性波形',43)
text(73,111,'关键：题干保证 VA 稳态为高电平；下降沿向下耦合，上升沿向上耦合。',29,GRAY)
card((50,185,1750,530))
card((50,560,1750,1165))

for ti,_ in events:
    dashed((X(ti),237),(X(ti),1107),LIGHT)

# 输入，依照题图的高→低→高→低→高顺序。
vi_low,vi_high=450,315
arrow((260,vi_low),(1710,vi_low),GRAY)
arrow((260,482),(260,245),GRAY)
voltage_label(115,345,'I')
text(235,vi_high,'高',27,GRAY,'rm')
text(235,vi_low,'低',27,GRAY,'rm')
points=[(X(0),vi_high)]
level=vi_high
for ti,delta in events:
    points.append((X(ti),level))
    level=vi_low if delta<0 else vi_high
    points.append((X(ti),level))
points.append((X(end),level))
line(points,INK,3.5)
text(1670,482,'时间 t',25,GRAY,'rt')

# VA 的恢复基准与门限。
arrow((260,Y(0)),(1710,Y(0)),GRAY)
arrow((260,1108),(260,615),GRAY)
voltage_label(112,815,'A')
dashed((260,Y(base)),(1690,Y(base)),GRAY,1.7)
dashed((260,Y(threshold)),(1690,Y(threshold)),ORANGE,1.7)
text(236,Y(base),'VA∞',28,GRAY,'rm')
text(236,Y(threshold),'VTH',28,ORANGE,'rm')
text(236,Y(0),'0',28,GRAY,'rm')
text(1660,Y(base)-28,'稳态高电平',26,GRAY,'rt')
text(1660,Y(threshold)+14,'门的转换电压',25,ORANGE,'rt')

# 各跳变画竖线，段间用恢复曲线连接；避免将边沿采样后连成斜线。
previous=0.0
for ti,delta in events:
    line([(X(previous+(ti-previous)*k/450),Y(va(previous+(ti-previous)*k/450,
          include_edge=(k!=450)))) for k in range(451)],BLUE,3.7)
    before=va(ti,False)
    after=before+delta
    line([(X(ti),Y(before)),(X(ti),Y(after))],BLUE,3.7)
    previous=ti
line([(X(previous+(end-previous)*k/550),Y(va(previous+(end-previous)*k/550)))
      for k in range(551)],BLUE,3.7)

# 两种边沿的跳变量。
t1,t2=events[0][0],events[1][0]
v1pre,v1post=va(t1,False),va(t1)
v2pre,v2post=va(t2,False),va(t2)
arrow((X(t1)-33,Y(v1pre)),(X(t1)-33,Y(v1post)),ORANGE,2.5)
text(X(t1)-48,(Y(v1pre)+Y(v1post))/2,'−ΔVI',26,ORANGE,'rm')
arrow((X(t2)+34,Y(v2pre)),(X(t2)+34,Y(v2post)),ORANGE,2.5)
text(X(t2)+50,(Y(v2pre)+Y(v2post))/2,'+ΔVI',26,ORANGE,'lm')

text(660,1040,'下降沿：先下降，再恢复到高电平',27,BLUE,'mm')
arrow((590,1012),(X(t1+.18),Y(va(t1+.18))),BLUE,2)
text(1070,630,'上升沿：先上跳，再恢复到高电平',27,BLUE,'mm')
arrow((977,670),(X(t2+.10),Y(va(t2+.10))),BLUE,2)

for i,(ti,_) in enumerate(events,1):
    line([(X(ti),1104),(X(ti),1115)],GRAY,1.5)
    text(X(ti),1127,'t'+str(i),27,GRAY,'mt')
text(1690,1129,'时间 t',25,GRAY,'rt')

text(75,1200,'ΔVI 为输入高、低电平之差；VA∞ 表示题干给定的稳态高电平，不直接等同于 VOH。',27)
text(75,1250,'元件数值和 TTL 输入特性未给出；恢复速度、相对高度仅作示意，未计输入钳位。',25,GRAY)
im=im.resize((W,H),Image.Resampling.LANCZOS)
im.save(OUT/'VA电压波形.png')
print(OUT/'VA电压波形.png')
