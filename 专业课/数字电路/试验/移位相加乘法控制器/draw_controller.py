"""绘制移位相加乘法控制器的 ASM、卡诺图和 D 触发器接线。

这只是静态绘图源文件，不运行乘法器仿真。依赖 Pillow；图像写入本目录。
采用五状态独热编码，另设处理位数计数器；具体约定见同题理解笔记。
"""
from pathlib import Path
from math import atan2, cos, sin
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent
S = 2
FONT = 'C:/Windows/Fonts/msyh.ttc'
INK, MUTED = '#22344b', '#586c83'
BLUE, ORANGE, GREEN = '#1767ad', '#aa5b13', '#18775b'
BG, BORDER = '#f4f7fb', '#cbd7e6'


class Canvas:
    def __init__(self, w, h):
        self.im = Image.new('RGB', (w*S, h*S), BG)
        self.d = ImageDraw.Draw(self.im)

    def text(self, x, y, value, size=29, color=INK, anchor='lt'):
        font = ImageFont.truetype(FONT, round(size*S))
        self.d.text((round(x*S), round(y*S)), value, font=font, fill=color, anchor=anchor)

    def line(self, pts, color=INK, width=3):
        self.d.line([(round(x*S), round(y*S)) for x, y in pts], fill=color,
                    width=round(width*S), joint='curve')

    def box(self, box, fill='white', stroke=BORDER, radius=12, width=2):
        box = tuple(round(a*S) for a in box)
        self.d.rounded_rectangle(box, radius=radius*S, fill=fill, outline=stroke, width=width*S)

    def arrow(self, pts, color=INK, width=3):
        self.line(pts, color, width)
        p, q = pts[-2:]
        a = atan2(q[1]-p[1], q[0]-p[0])
        head = [q, (q[0]-16*cos(a-.4), q[1]-16*sin(a-.4)),
                (q[0]-16*cos(a+.4), q[1]-16*sin(a+.4))]
        self.d.polygon([(round(x*S),round(y*S)) for x,y in head], fill=color)

    def dot(self, x, y, color=INK):
        self.d.ellipse(((x-5)*S,(y-5)*S,(x+5)*S,(y+5)*S),fill=color)

    def save(self, name):
        self.im.save(OUT/name)
        print(name)


def asm():
    c = Canvas(1600, 2300)
    c.text(70,42,'移位相加乘法控制器：ASM 流程图',45)
    c.text(73,116,'n 位无符号输入 M、N；处理 n 位；复位进入 S0，完成后停在 S4。',28,MUTED)
    c.text(73,164,'X = b 的最低位；E = (k = n−1)，表示即将处理完最后一位。',28,MUTED)

    def state(y0,y1,title,lines):
        c.box((490,y0,1130,y1),'#edf5fe',BLUE,10,3)
        c.text(810,y0+19,title,33,BLUE,'mt')
        for i, value in enumerate(lines):
            c.text(810,y0+73+i*39,value,27,INK,'mt')

    def diamond(cx,cy,rx,ry,lines):
        p=[(cx,cy-ry),(cx+rx,cy),(cx,cy+ry),(cx-rx,cy),(cx,cy-ry)]
        c.d.polygon([(round(x*S),round(y*S)) for x,y in p[:-1]], fill='#fff4e6')
        c.line(p,ORANGE,3)
        for i,value in enumerate(lines):
            c.text(cx,cy+(i-(len(lines)-1)/2)*39,value,29,ORANGE,'mm')

    c.text(810,237,'复位 RST',29,BLUE,'mm')
    c.arrow([(810,265),(810,300)])
    state(300,470,'S0  初始化 / Q0 = 1',[
        'LDA = LDB = CLR = 1；KCLR = 1',
        'a ← M，b ← N，p ← 0，k ← 0'])
    c.arrow([(810,470),(810,570)])
    state(570,720,'S1  判断 / Q1 = 1',[
        '数据寄存器与计数器保持',
        '组合判断读取已装入的 b 最低位'])
    c.arrow([(810,720),(810,775)])
    diamond(810,890,190,115,['X = 1 ?'])
    c.arrow([(810,1005),(810,1070)])
    c.text(853,1023,'1：需要相加',25,ORANGE)
    state(1070,1240,'S2  相加 / Q2 = 1',[
        'AD = LDP = 1', 'p ← p + a'])
    c.arrow([(810,1240),(810,1370)])
    c.arrow([(1000,890),(1370,890),(1370,1300),(810,1300)],ORANGE)
    c.dot(810,1300)
    c.text(1145,841,'0：跳过相加',26,ORANGE)
    state(1370,1540,'S3  移位 / Q3 = 1',[
        'LF = RF = 1；KEN = 1',
        'a ← a << 1，b ← b >> 1，k ← k + 1'])
    c.arrow([(810,1540),(810,1600)])
    diamond(810,1720,215,120,['E = 1 ?', '本拍移位后完成？'])
    c.arrow([(595,1720),(175,1720),(175,520),(810,520),(810,570)],ORANGE)
    c.text(230,1670,'0：还有位未处理',26,ORANGE)
    c.dot(810,520)
    c.arrow([(810,1840),(810,1930)])
    c.text(855,1866,'1：最后一轮移位',25,ORANGE)
    state(1930,2090,'S4  完成 / Q4 = 1',[
        'DONE = 1；题目中的七个控制信号全为 0',
        'p 保持乘积，等待下一次复位'])
    c.arrow([(1130,2010),(1370,2010),(1370,1905),(810,1905),(810,1930)],BLUE)
    c.dot(810,1905)
    c.text(1195,1945,'保持',26,BLUE)
    c.box((60,2150,1540,2260),'white')
    c.text(85,2170,'时序：状态框内的数据操作在离开该状态的时钟上升沿执行。',27)
    c.text(85,2217,'E 用边沿前的 k 判断；该边沿同时移位、计数，并进入 S1 或 S4。',27,ORANGE)
    c.save('ASM流程图.png')


def kmaps():
    c=Canvas(1700,1450)
    c.text(65,40,'由独热状态转换表推导 D 输入：卡诺图圈组',43)
    c.text(68,110,'格雷码列序为 00、01、11、10；d 表示两个状态位同时为 1 的非法组合。',27,MUTED)
    c.text(68,155,'只在约定复位后的一位有效状态中工作；不据此声称任意初态自启动。',27,MUTED)

    def map3(x,y,title,pair,row,values,groups,descs):
        c.box((x,y,x+765,y+510),'white')
        c.text(x+27,y+23,title,33,BLUE)
        gx,gy,cw,ch=x+155,y+160,125,90
        c.text(gx+2*cw,gy-65,pair,28,INK,'mm')
        c.text(gx-90,gy+ch,row,28,INK,'mm')
        for j,col in enumerate(('00','01','11','10')):
            c.text(gx+(j+.5)*cw,gy-24,col,27,INK,'mm')
        for i in range(2):
            c.text(gx-30,gy+(i+.5)*ch,str(i),28,INK,'mm')
            for j in range(4):
                c.box((gx+j*cw,gy+i*ch,gx+(j+1)*cw,gy+(i+1)*ch),stroke=BORDER,radius=0,width=1)
                c.text(gx+(j+.5)*cw,gy+(i+.5)*ch,values[i][j],35,INK,'mm')
        for r0,r1,j0,j1,color,inset in groups:
            box=((gx+j0*cw+inset)*S,(gy+r0*ch+inset)*S,
                 (gx+(j1+1)*cw-inset)*S,(gy+(r1+1)*ch-inset)*S)
            c.d.rounded_rectangle(box,radius=19*S,outline=color,width=4*S)
        for i,(value,color) in enumerate(descs):
            c.text(x+30,y+375+i*50,value,27,color)

    common=[['0','1','d','1'],['0','0','d','1']]
    map3(45,240,'D1：哪些状态进入 S1？','Q0 Q3','E',common,
         [(0,1,2,3,BLUE,8),(0,0,1,2,ORANGE,16)],
         [('蓝组：Q0 = 1 → Q0',BLUE),('橙组：Q3 = 1，E = 0 → Q3·nE',ORANGE)])
    map3(890,240,'D3：哪些状态进入 S3？','Q1 Q2','X',
         [['0','1','d','1'],['0','1','d','0']],
         [(0,1,1,2,BLUE,8),(0,0,2,3,ORANGE,16)],
         [('蓝组：Q2 = 1 → Q2',BLUE),('橙组：Q1 = 1，X = 0 → Q1·nX',ORANGE)])
    map3(45,795,'D4：哪些状态进入或保持 S4？','Q3 Q4','E',
         [['0','1','d','0'],['0','1','d','1']],
         [(0,1,1,2,BLUE,8),(1,1,2,3,ORANGE,16)],
         [('蓝组：Q4 = 1 → Q4',BLUE),('橙组：Q3 = 1，E = 1 → Q3·E',ORANGE)])
    x,y=890,795
    c.box((x,y,x+765,y+510),'white')
    c.text(x+27,y+23,'D2：仅 S1 且 X = 1 时进入 S2',31,BLUE)
    gx,gy,cw,ch=x+255,y+160,135,90
    c.text(gx+cw,gy-65,'X',28,INK,'mm')
    c.text(gx-95,gy+ch,'Q1',28,INK,'mm')
    for j in range(2):
        c.text(gx+(j+.5)*cw,gy-24,str(j),28,INK,'mm')
    for i in range(2):
        c.text(gx-30,gy+(i+.5)*ch,str(i),28,INK,'mm')
        for j in range(2):
            c.box((gx+j*cw,gy+i*ch,gx+(j+1)*cw,gy+(i+1)*ch),stroke=BORDER,radius=0,width=1)
            c.text(gx+(j+.5)*cw,gy+(i+.5)*ch,'1' if i==j==1 else '0',35,INK,'mm')
    c.d.rounded_rectangle(((gx+cw+8)*S,(gy+ch+8)*S,(gx+2*cw-8)*S,(gy+2*ch-8)*S),
                         radius=19*S,outline=BLUE,width=4*S)
    c.text(x+30,y+375,'单格：Q1 = 1，X = 1 → Q1·X',27,BLUE)
    c.text(x+30,y+425,'D0 恒为 0；S0 由复位置位进入。',27,ORANGE)
    c.text(70,1350,'nX 表示非 X，nE 表示非 E。圈组消去变化的变量，保留固定变量。',27,MUTED)
    c.text(70,1395,'完整方程及无关项适用条件见理解笔记。',27,MUTED)
    c.save('D输入卡诺图.png')


def circuit():
    c=Canvas(1600,2150)
    c.text(65,40,'第一问：五个 D 触发器构成的独热控制器',43)
    c.text(68,110,'同名网络直接相连；所有 CLK 共用一个时钟；RST 使 Q0 = 1，其余 Q = 0。',26,MUTED)
    c.text(68,155,'计数器与 a、b、p 属于数据通路；它们不是下面五个状态触发器。',26,MUTED)

    def inv(x,y,name):
        c.text(x-55,y,name,31,INK,'mm')
        c.line([(x-20,y),(x,y)])
        p=[(x,y-25),(x,y+25),(x+45,y),(x,y-25)]
        c.line(p,INK,3)
        c.d.ellipse(((x+45)*S,(y-7)*S,(x+59)*S,(y+7)*S),fill='white',outline=INK,width=2*S)
        c.line([(x+59,y),(x+100,y)])
        c.text(x+125,y,'n'+name,31,INK,'mm')
    inv(390,260,'X')
    inv(1010,260,'E')
    c.text(68,305,'X = b0（RBO）；E = (k = n−1)。nX 表示非 X，nE 表示非 E。',26,MUTED)

    def gate(x,y,label):
        c.box((x,y-57,x+90,y+57),'white',INK,0,3)
        c.text(x+45,y,label,40,INK,'mm')

    def ff(y,i):
        x=1005
        c.box((x,y-85,x+225,y+95),'#edf5fe',BLUE,4,3)
        c.text(x+112,y-45,'D 触发器',28,BLUE,'mm')
        c.text(x+112,y+2,'状态 S'+str(i),26,INK,'mm')
        c.text(x+15,y,'D',26,INK,'lm')
        c.text(x+205,y,'Q',26,INK,'rm')
        c.line([(x+225,y),(1430,y)])
        c.text(1340,y-48,'Q'+str(i),32,BLUE)
        c.line([(920,y+62),(x,y+62)])
        c.line([(x,y+50),(x+15,y+62),(x,y+74)],BLUE,2)
        c.text(915,y+83,'CLK',22,MUTED)
        c.line([(x+112,y-85),(x+112,y-120)])
        c.text(x+112,y-150,'RST：置'+('1' if i==0 else '0'),23,ORANGE,'mt')
        c.text(850,y-43,'D'+str(i),29,BLUE)

    ys=[510,790,1070,1350,1630]
    for i,y in enumerate(ys):
        ff(y,i)
    c.text(245,ys[0],'逻辑 0',31,INK,'mm')
    c.line([(325,ys[0]),(1005,ys[0])])
    c.text(335,ys[0]+45,'D0 = 0（复位可独立把 Q0 置 1）',25,MUTED)

    specs=[(1,'Q3','nE','Q0'),(2,'Q1','X',None),
           (3,'Q1','nX','Q2'),(4,'Q3','E','Q4')]
    for i,a,b,extra in specs:
        y=ys[i]
        gate(380,y,'&')
        for name,yy in ((a,y-25),(b,y+25)):
            c.text(230,yy,name,31,INK,'mm')
            c.line([(270,yy),(380,yy)])
        if extra:
            gate(680,y,'≥1')
            c.line([(470,y),(555,y),(555,y+25),(680,y+25)])
            c.text(590,y-58,extra,30,INK,'mm')
            c.line([(590,y-35),(590,y-25),(680,y-25)])
            c.line([(770,y),(1005,y)])
        else:
            c.line([(470,y),(1005,y)])

    c.box((60,1810,1540,2080),'white')
    c.text(85,1830,'控制输出直接由状态位给出（下列同组信号各接相应数据通路端）：',27)
    c.text(90,1890,'Q0 → LDA、LDB、CLR、KCLR',28,BLUE)
    c.text(865,1890,'Q2 → AD、LDP',28,BLUE)
    c.text(90,1950,'Q3 → LF、RF、KEN',28,BLUE)
    c.text(865,1950,'Q4 → DONE',28,BLUE)
    c.text(90,2012,'KCLR：计数器清零；KEN：计数器加 1；E 由计数器当前值比较产生。',25,MUTED)
    c.save('D触发器控制器接线.png')


if __name__ == '__main__':
    asm()
    kmaps()
    circuit()
