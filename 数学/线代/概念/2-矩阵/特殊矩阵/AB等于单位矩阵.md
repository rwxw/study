# AB=E

所属章节：[[章节/矩阵|矩阵]]。

## 条件与一侧逆

设 $A$ 为 $m\times n$ 矩阵，$B$ 为 $n\times m$ 矩阵，满足

$$
AB=E_m.
$$

称 $B$ 为 $A$ 的右逆，$A$ 为 $B$ 的左逆。这里 $AB=E_m$ 是两个矩阵之间的关系，不要求二者都是方阵。

## 几何意义：先变换再恢复

$$
\mathbb R^m\xrightarrow{B}\mathbb R^n\xrightarrow{A}\mathbb R^m,
\qquad A(Bx)=x.
$$

先经过 $B$，再经过 $A$，每个输入都能恢复成原来的向量。

- $B$ 不能先把两个不同输入映成同一个输出，否则后面的 $A$ 无法分别恢复它们。因此 $B$ 是单射。
- 每个目标 $y\in\mathbb R^m$ 都能由 $By$ 经过 $A$ 得到。因此 $A$ 是满射。

这里 $A$ 在 $B$ 的列空间上能恢复输入，但在其他方向上仍可能有零空间。

## 秩与零空间

$$
r(A)=r(B)=m,\qquad m\le n.
$$

$A$ 行满秩，$B$ 列满秩，并且

$$
\ker B=\{0\},\qquad \dim\ker A=n-m.
$$

代数验证：

$$
Bx=0\Longrightarrow x=ABx=0,
\qquad A(By)=y.
$$

## 矩形矩阵与方阵的区别

矩形情形不能由 $AB=E_m$ 推出 $BA=E_n$。例如

$$
A=\begin{pmatrix}1&0\end{pmatrix},\qquad
B=\begin{pmatrix}1\\0\end{pmatrix}.
$$

有 $AB=1$，但

$$
BA=\begin{pmatrix}1&0\\0&0\end{pmatrix}\ne E_2.
$$

如果 $m=n$，二者都是同阶方阵，$AB=E$ 则意味着

$$
B=A^{-1},\qquad A=B^{-1},\qquad BA=E.
$$
