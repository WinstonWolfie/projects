---
mathLink: $\mathrm {GF} (4)$
---

${\displaystyle \mathrm {GF} (4)}$ or ${\displaystyle \mathbb {F} _{4}}$ is the [[finite field]] with four elements, which is also the smallest non-prime [[field]].

$$\mathbb{F}_4=\{0, 1, \alpha, \alpha + 1\}$$

$$
\begin{array}{r|cccc}
+ & 0 & 1 & \alpha & 1 + \alpha \\
\hline
0 & 0 & 1 & \alpha & 1 + \alpha \\
1 & 1 & 0 & 1 + \alpha & \alpha \\
\alpha & \alpha & 1 + \alpha & 0 & 1 \\
1 + \alpha & 1 + \alpha & \alpha & 1 & 0
\end{array}
$$

$$
\begin{array}{r|cccc}
\cdot & 0 & 1 & \alpha & 1 + \alpha \\
\hline
0 & 0 & 0 & 0 & 0 \\
1 & 0 & 1 & \alpha & 1 + \alpha \\
\alpha & 0 & \alpha & 1 + \alpha & 1 \\
1 + \alpha & 0 & 1 + \alpha & 1 & \alpha
\end{array}
$$

$\mathbb F_4$ has [[characteristic]] 2.

## Construction

Over [[finite field of order 2]], there is only one [[irreducible polynomial]] of degree 2:[^1]

$$
{\displaystyle X^{2}+X+1}
$$

Therefore, for ${\displaystyle \mathrm {GF} (4)}$ the construction must involve this polynomial, and

$$
{\displaystyle \mathrm {GF} (4)=\mathrm {GF} (2)[X]/(X^{2}+X+1).}
$$

Let ${\displaystyle \alpha }$ denote a root of this polynomial in ${\displaystyle \mathrm {GF} (4)}.$[^2] This implies that

$$
{\displaystyle \alpha ^{2}=1+\alpha ,}
$$

and that ${\displaystyle \alpha }$ and ${\displaystyle 1+\alpha }$ are the elements of ${\displaystyle \mathrm {GF} (4)}$ that are not in ${\displaystyle \mathrm {GF} (2)}.$

Compare how you can construct the [[complex number]]s as a [[quotient ring]]: $\mathbb{C} \cong \mathbb{R}[\alpha]/\langle \alpha^2 + 1 \rangle.$

[^1]: since

	- $\alpha^2 = \alpha \cdot \alpha$
	- $\alpha^2+1=\alpha^2+2\alpha+1=(\alpha+1)^2$
	- $\alpha^2+\alpha=\alpha(\alpha+1)$

[^2]: ie, this polynomial equals 0: $\alpha^2+\alpha+1=0$
