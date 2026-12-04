# p15-q7-1-circuit

源裁图已打开，保持原有反馈门单稳网络，不补答案。

元件 | 端口 | 节点
--- | --- | ---
Ci | 左/右 | VI / VIprime
R1 | 上/下 | VDD / VIprime
G1 NAND | 上输入/下输入/反输出 | D / VIprime / A
C 0.47µF | 左/右 | A / B
R 510kΩ | 上/下 | B / GND
G2 INV | 输入/反输出 | B / D

VC箭头从A侧指向B侧（水平向右）；D反馈经顶部回G1上输入，无其他交点。G1、G2标号保留。无仿真。
