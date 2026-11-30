# DTFT 常用变换对与性质（背诵版）

[[章节/变换方法|章节入口]] · [[概念/傅里叶分析/离散序列的傅里叶分析/DTFT常用变换对与性质_自查版|自查版]]

> 按所提供的三张教材图片重新整理：表 5.1 的性质及续表、表 5.2 的基本变换对及续表。性质保留教材节号，15 组变换对按图片顺序编号。

定义与条件见 [[概念/傅里叶分析/离散序列的傅里叶分析/离散时间傅里叶变换|DTFT]]；周期序列的系数见 [[概念/傅里叶分析/离散序列的傅里叶分析/离散时间周期信号的傅里叶级数|DTFS]]。相关理解：[[理解/傅里叶分析的思想与四种工具的联系]]；连续时间对照：[[概念/傅里叶分析/连续信号的傅里叶分析/傅里叶变换对与性质_背诵版|连续时间公式表]]。

## 变换约定与符号

采用图片中的数字角频率 $\omega$（rad/采样点），$n$ 为整数：

$$
X(e^{j\omega})=\sum_{n=-\infty}^{\infty}x[n]e^{-j\omega n},\qquad
x[n]=\frac1{2\pi}\int_{\alpha}^{\alpha+2\pi}X(e^{j\omega})e^{j\omega n}\,d\omega.
$$

- 默认 $x[n]\longleftrightarrow X(e^{j\omega})$、$y[n]\longleftrightarrow Y(e^{j\omega})$；逆变换及频域卷积可积分任意一个 $2\pi$ 区间，如 $[-\pi,\pi]$。图片中的 $\int_{2\pi}$ 就表示积分一个完整频率周期。
- $j^2=-1$；上标 $*$ 表示复共轭，序列间的 $*$ 表示卷积。$\delta[n]$ 是离散单位样值，$\delta(\omega)$ 是连续频率变量的冲激。
- $u[n]=1$（$n\ge0$）、$u[n]=0$（$n<0$），包括 $u[0]=1$。
- $\operatorname{PV}$ 表示周期主值；图片中 $1/(1-e^{-j\omega})$ 的奇点按主值处理。记 $\Delta_{2\pi}(\omega)=\sum_{\ell\in\mathbb Z}\delta(\omega-2\pi\ell)$，正文表格保留完整冲激串。
- 周期序列取正整数周期 $N$，$\omega_N=2\pi/N$；$a_k$ 是 DTFS 系数，并按 $a_{k+N}=a_k$ 延伸。单个正弦、余弦、复指数的频率另记为 $\omega_0$；谐波编号 $m$ 为整数。
- 定义 $\delta_N[k]=1$（$k$ 为 $N$ 的整数倍），其他位置为 $0$。这是周期单位样值串，用于简洁表示级数系数；例如 $\delta_N[k-m]$ 只在 $k\equiv m\pmod N$ 时为 $1$。
- $\operatorname{sinc}(v)=\sin(\pi v)/(\pi v)$，$\operatorname{sinc}(0)=1$。
- $\sum_n|x[n]|<\infty$ 是普通 DTFT 存在的常用充分条件。常数、阶跃、正弦、余弦和周期序列的频谱按广义函数理解；运算性质须满足相应存在条件。

## 表 5.1：傅里叶变换性质

### 频谱的周期性

若 $x[n]\longleftrightarrow X(e^{j\omega})$、$y[n]\longleftrightarrow Y(e^{j\omega})$，则两者的 DTFT 都以 $2\pi$ 为周期：

$$
X(e^{j(\omega+2\pi)})=X(e^{j\omega}),\qquad
Y(e^{j(\omega+2\pi)})=Y(e^{j\omega}).
$$

| 教材节号 | 性质 | 时域序列 / 条件 | 傅里叶变换 |
|---|---|---|---|
| 5.3.2 | 线性 | $ax[n]+by[n]$ | $aX(e^{j\omega})+bY(e^{j\omega})$ |
| 5.3.3 | 时移 | $x[n-n_0]$，$n_0\in\mathbb Z$ | $e^{-j\omega n_0}X(e^{j\omega})$ |
| 5.3.3 | 频移 | $e^{j\omega_0n}x[n]$ | $X(e^{j(\omega-\omega_0)})$ |
| 5.3.4 | 共轭 | $x^*[n]$ | $X^*(e^{-j\omega})$ |
| 5.3.6 | 时间反转 | $x[-n]$ | $X(e^{-j\omega})$ |
| 5.3.7 | 时域扩展 | $x_{(k)}[n]=\begin{cases}x[n/k],&n\text{ 为 }k\text{ 的倍数}\\0,&\text{其他}\end{cases}$，$k\ge1$ 为整数 | $X(e^{jk\omega})$ |
| 5.4 | 卷积 | $x[n]*y[n]$ | $X(e^{j\omega})Y(e^{j\omega})$ |
| 5.5 | 相乘 | $x[n]y[n]$ | $\dfrac1{2\pi}\displaystyle\int_{\alpha}^{\alpha+2\pi}X(e^{j\theta})Y(e^{j(\omega-\theta)})\,d\theta$ |
| 5.3.5 | 时域差分 | $x[n]-x[n-1]$ | $(1-e^{-j\omega})X(e^{j\omega})$ |
| 5.3.5 | 累加 | $\displaystyle\sum_{m=-\infty}^{n}x[m]$ | $\operatorname{PV}\!\dfrac{X(e^{j\omega})}{1-e^{-j\omega}}+\pi X(e^{j0})\displaystyle\sum_{\ell=-\infty}^{\infty}\delta(\omega-2\pi\ell)$ |
| 5.3.8 | 频域微分 | $nx[n]$ | $j\dfrac{d}{d\omega}X(e^{j\omega})$ |

### 实信号的对称与奇偶分解（5.3.4）

| 性质 | 条件 / 时域序列 | 频域结论 |
|---|---|---|
| 实信号的共轭对称 | $x[n]$ 为实序列 | $X(e^{j\omega})=X^*(e^{-j\omega})$；$\operatorname{Re}X(e^{j\omega})=\operatorname{Re}X(e^{-j\omega})$；$\operatorname{Im}X(e^{j\omega})=-\operatorname{Im}X(e^{-j\omega})$；$\lvert X(e^{j\omega})\rvert=\lvert X(e^{-j\omega})\rvert$；$\arg X(e^{j\omega})\equiv-\arg X(e^{-j\omega})\pmod{2\pi}$ |
| 实偶信号的对称 | $x[n]$ 为实偶序列 | $X(e^{j\omega})$ 为实偶函数 |
| 实奇信号的对称 | $x[n]$ 为实奇序列 | $X(e^{j\omega})$ 为纯虚奇函数 |
| 实信号的奇偶分解 | $x_e[n]=\dfrac{x[n]+x[-n]}2$；$x_o[n]=\dfrac{x[n]-x[-n]}2$，$x[n]$ 为实序列 | $x_e[n]\longleftrightarrow\operatorname{Re}X(e^{j\omega})$；$x_o[n]\longleftrightarrow j\operatorname{Im}X(e^{j\omega})$ |

### 非周期序列的帕塞瓦尔定理（5.3.9）

对有限能量序列：

$$
\boxed{\sum_{n=-\infty}^{\infty}|x[n]|^2
=\frac1{2\pi}\int_{\alpha}^{\alpha+2\pi}|X(e^{j\omega})|^2\,d\omega.}
$$

时域统计所有样值的能量，频域只积分一个完整的 $2\pi$ 周期。

## 表 5.2：基本傅里叶变换对

### 两种矩形序列的定义

第 6 项为周期方波。$N_1\ge0$ 为整数，$N>2N_1$ 为整数；在中心周期的整数位置上定义

$$
p_N[n]=
\begin{cases}
1,&|n|\le N_1,\\
0,&N_1<|n|\le N/2,
\end{cases}
\qquad p_N[n+N]=p_N[n].
$$

第 9 项为非周期矩形序列：

$$
b[n]=
\begin{cases}
1,&|n|\le N_1,\\
0,&|n|>N_1,
\end{cases}
\qquad N_1\ge0\text{ 为整数}.
$$

矩形内均有 $2N_1+1$ 个非零样值，端点 $n=\pm N_1$ 包含在内。

| 序号 | 信号名称 | 序列 $x[n]$ | 傅里叶变换 $X(e^{j\omega})$ | 傅里叶级数系数（若为周期序列） |
|---|---|---|---|---|
| 1 | 一般周期序列 | $\displaystyle\sum_{k=0}^{N-1}a_ke^{jk(2\pi/N)n}$ | $2\pi\displaystyle\sum_{k=-\infty}^{\infty}a_k\delta\!\left(\omega-\dfrac{2\pi k}{N}\right)$ | $a_k$，按 $a_{k+N}=a_k$ 延伸 |
| 2 | 复指数 | $e^{j\omega_0n}$ | $2\pi\displaystyle\sum_{\ell=-\infty}^{\infty}\delta(\omega-\omega_0-2\pi\ell)$ | 若 $\omega_0=2\pi m/N$，$a_k=\delta_N[k-m]$；若 $\omega_0/(2\pi)$ 为无理数，则序列非周期，无 DTFS 系数 |
| 3 | 余弦 | $\cos(\omega_0n)$ | $\pi\displaystyle\sum_{\ell=-\infty}^{\infty}[\delta(\omega-\omega_0-2\pi\ell)+\delta(\omega+\omega_0-2\pi\ell)]$ | 若 $\omega_0=2\pi m/N$，$a_k=\dfrac12(\delta_N[k-m]+\delta_N[k+m])$；若 $\omega_0/(2\pi)$ 为无理数，则序列非周期 |
| 4 | 正弦 | $\sin(\omega_0n)$ | $\dfrac{\pi}{j}\displaystyle\sum_{\ell=-\infty}^{\infty}[\delta(\omega-\omega_0-2\pi\ell)-\delta(\omega+\omega_0-2\pi\ell)]$ | 若 $\omega_0=2\pi m/N$，$a_k=\dfrac1{2j}(\delta_N[k-m]-\delta_N[k+m])$；若 $\omega_0/(2\pi)$ 为无理数，则序列非周期 |
| 5 | 常数序列 | $x[n]=1$ | $2\pi\displaystyle\sum_{\ell=-\infty}^{\infty}\delta(\omega-2\pi\ell)$ | $a_k=\delta_N[k]$；可选任意正整数周期 $N$ |
| 6 | 周期方波 | $p_N[n]$（定义见上） | $2\pi\displaystyle\sum_{k=-\infty}^{\infty}a_k\delta\!\left(\omega-\dfrac{2\pi k}{N}\right)$ | $a_k=\dfrac{\sin[(2\pi k/N)(N_1+1/2)]}{N\sin(\pi k/N)}$，$k\notin N\mathbb Z$；$k\in N\mathbb Z$ 时 $a_k=\dfrac{2N_1+1}{N}$ |
| 7 | 周期单位样值串 | $\displaystyle\sum_{m=-\infty}^{\infty}\delta[n-mN]$ | $\dfrac{2\pi}{N}\displaystyle\sum_{k=-\infty}^{\infty}\delta\!\left(\omega-\dfrac{2\pi k}{N}\right)$ | $a_k=\dfrac1N$，对全部 $k$ |
| 8 | 右边衰减指数 | $a^nu[n]$，$\lvert a\rvert<1$ | $\dfrac1{1-ae^{-j\omega}}$ | — |
| 9 | 非周期矩形序列 | $b[n]$（定义见上） | $\dfrac{\sin[\omega(N_1+1/2)]}{\sin(\omega/2)}$；$\omega=2\pi\ell$ 时取 $2N_1+1$ | — |
| 10 | 理想低通对应序列 | $\dfrac{\sin(Wn)}{\pi n}=\dfrac W\pi\operatorname{sinc}(Wn/\pi)$，$0<W<\pi$；$n=0$ 取 $W/\pi$ | 在 $[-\pi,\pi]$ 内：$X(e^{j\omega})=\begin{cases}1,&\lvert\omega\rvert<W\\0,&W<\lvert\omega\rvert\le\pi\end{cases}$；按 $2\pi$ 周期延伸，边缘可取 $1/2$ | — |
| 11 | 单位样值 | $\delta[n]$ | $1$ | — |
| 12 | 单位阶跃 | $u[n]$ | $\operatorname{PV}\dfrac1{1-e^{-j\omega}}+\pi\displaystyle\sum_{\ell=-\infty}^{\infty}\delta(\omega-2\pi\ell)$ | — |
| 13 | 移位单位样值 | $\delta[n-n_0]$，$n_0\in\mathbb Z$ | $e^{-j\omega n_0}$ | — |
| 14 | 线性因子乘衰减指数 | $(n+1)a^nu[n]$，$\lvert a\rvert<1$ | $\dfrac1{(1-ae^{-j\omega})^2}$ | — |
| 15 | 二项式因子乘衰减指数 | $\dfrac{(n+r-1)!}{n!\,(r-1)!}a^nu[n]$，$\lvert a\rvert<1$，$r\ge1$ 为整数；阶乘式仅用于 $n\ge0$，$n<0$ 时序列为 $0$ | $\dfrac1{(1-ae^{-j\omega})^r}$ | — |

## 使用时注意

- **时间离散与时间周期**：时间离散使 DTFT 频谱以 $2\pi$ 为周期；时间周期使谱线落在谐波频率上。非周期序列的 DTFT 仍有 $2\pi$ 周期，非周期本身不保证普通变换存在。
- **级数的有限求和与冲激谱的无限延伸**：第 1 项的时域综合只取任意连续 $N$ 个 $k$；频域冲激谱用全部整数 $k$ 表示整个频率轴，并要求 $a_{k+N}=a_k$。每根冲激的权重是 $2\pi a_k$。
- **正弦、余弦的系数与重合情况**：若 $\omega_0=2\pi m/N$，通常余弦在 $k\equiv\pm m\pmod N$ 处各有系数 $1/2$；正弦分别为 $1/(2j)$、$-1/(2j)$。当两类索引重合，即 $2m\equiv0\pmod N$ 时，余弦系数相加为 $1$，正弦系数相消为 $0$。表中用 $\delta_N$ 的加减式统一涵盖这种情况，补足图片中分段写法的特殊情形。
- **方波系数的可去奇点**：第 6 项在 $k=0,\pm N,\pm2N,\ldots$ 处使用极限 $(2N_1+1)/N$，就是周期平均值；第 9 项在 $\omega=2\pi\ell$ 处取 $2N_1+1$，就是样值总和。
- **时域扩展是插零**：第 5.3.7 节的 $x_{(k)}[n]$ 将相邻样值之间插入 $k-1$ 个零，对应 $X(e^{jk\omega})$。这里 $k$ 是正整数扩展倍数；不能直接套用连续时间的任意实数尺度公式或 $1/|a|$ 系数。
- **卷积与相乘**：时域卷积对应频域相乘；时域相乘对应频域周期卷积，并乘 $1/(2\pi)$，只积分一个频率周期。
- **差分与累加**：差分对应乘 $(1-e^{-j\omega})$；从负无穷开始累加等于与 $u[n]$ 卷积。累加公式中的 $X(e^{j0})=\sum_nx[n]$（求和存在时），只有这个总和为零，附加冲激串才消失。有限支撑序列可直接使用该主值公式；更一般情况须保证累加和主值乘积有意义。
- **频域微分的条件**：例如 $\sum_n|nx[n]|<\infty$ 时，可逐项求导得到 $nx[n]\longleftrightarrow j\,dX(e^{j\omega})/d\omega$。
- **对称性的符号与相位**：续表中混用的 $X[n]$、$X(j\omega)$ 统一为 $x[n]$、$X(e^{j\omega})$。实序列的实部和幅度为偶函数，虚部为奇函数；相位关系在频谱非零且相位有定义处按模 $2\pi$ 理解。
- **低通频谱和冲激边界**：第 10 项必须按 $2\pi$ 周期延伸；在 $\omega=\pm W$ 等跳变点可取左右极限平均值 $1/2$。积分冲激谱时，周期两端的同一根谱线只计一次，可使用半开区间。
- **指数参数与阶乘**：第 8、14、15 项允许复数 $a$，条件为 $|a|<1$；$a=0$ 时可按 $a^0=1$ 理解。第 15 项的阶乘表达式只定义在 $n\ge0$，序列在负整数处直接定义为零；$r=1,2$ 分别退化为第 8、14 项。
- **能量关系**：帕塞瓦尔式用于有限能量序列，不对周期序列的冲激频谱直接平方积分；周期序列的平均功率关系查阅 DTFS 定义笔记。


