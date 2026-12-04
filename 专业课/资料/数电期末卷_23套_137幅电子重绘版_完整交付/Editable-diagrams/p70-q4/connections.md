# p70-q4

主Agent依据实际源图记录的连接表：

RAM顶端源图裁开，无I/O外引线不补。I/O7..0顶标签；R/Wbar左接开端VCC，CSbar右接地；A7..4地，A3..0←74LS160 Q3..0；Q3经反相器→LDbar。160 EP/ET/VCC、RDbar=1，D3..0地，CP←555 VO。555顶VCC与RDbar同VCC，GND地，R1 VCC→7放电节点→R2→VI1/VI2公共计时点→C地；VO′回7节点，无CO或参数新增。

原开端/交叉/参数逐一保留；未做仿真。最终PNG待逐支路验收。

