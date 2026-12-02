Let $a$ and $b$ be integers with greatest common divisor $d.$ Then there exist integers $x$ and $y$ such that $ax + by = d.$

## Existence proof

Given any nonzero integers a and b, let *S* = { *ax* + *by* | *x*, *y* ∈ **Z** and *ax* + *by* > 0}. The set S is nonempty since it contains either a or – *a* (with *x* = ±1 and *y* = 0). Since S is a nonempty set of positive integers, it has a minimum element *d* = *as* + *bt*, by the [well-ordering principle](https://en.wikipedia.org/wiki/Well-ordering_principle "Well-ordering principle"). To prove that d is the greatest common divisor of a and b, it must be proven that d is a common divisor of a and b, and that for any other common divisor c, one has *c* ≤ *d*.

The [Euclidean division](https://en.wikipedia.org/wiki/Euclidean_division "Euclidean division") of a by d may be written as

$$
{\displaystyle a=dq+r\quad {\text{with}}\quad 0\leq r<d.}
$$

 The remainder r is in *S* ∪ {0}, because

$$
{\displaystyle {\begin{aligned}r&=a-qd\\&=a-q(as+bt)\\&=a(1-qs)-bqt.\end{aligned}}}
$$

 Thus r is of the form *ax* + *by*, and hence *r* ∈ *S* ∪ {0}. However, 0 ≤ *r* < *d*, and d is the smallest positive integer in S: the remainder r can therefore not be in S, making r necessarily 0. This implies that d is a divisor of a. Similarly d is also a divisor of b, and therefore d is a common divisor of a and b.

Now, let c be any common divisor of a and b; that is, there exist u and v such that *a* = *cu* and *b* = *cv*. One has thus

$$
{\displaystyle {\begin{aligned}d&=as+bt\\&=cus+cvt\\&=c(us+vt).\end{aligned}}}
$$

 That is, c is a divisor of d. Since *d* > 0, this implies *c* ≤ *d*.

### In logic symbols

See video: [[How to Prove Bezout's Identity]].

$$\exists x, y \in \mathbb{Z} \text{ s.t. } \gcd(a,b) = ax + by$$

### Prerequisites

[[Well-ordered principle]]: $\forall \emptyset \neq S \subseteq \mathbb{N}, \exists \min \{S\}$

[[Division algorithm]]: $\forall a \in \mathbb{Z}, \forall d \in \mathbb{N}, \exists q, r \in \mathbb{Z} \text{ s.t. } a = dq + r, 0 \le r < d$

### Proof

$$\exists x, y \in \mathbb{Z} \text{ s.t. } ax + by = \min \{as + bt \in \mathbb{N} \mid s, t \in \mathbb{Z}\} \tag{1}$$

$$\gcd (a, b) \mid (ax + by) \implies \gcd (a, b) \le ax + by \tag{2}$$

$$\exists q, r \in \mathbb{Z} \text{ s.t. } a = (ax + by)q + r, 0 \le r < ax + by$$

$$\implies 0 \le r = a(1 - xq) + b(-yq) < ax + by$$

note that $a(1 - xq) + b(-yq)$ is in the form $ax + by,$ and we established in $\ref{eq:1}$ that $ax + by$ is the smallest in $\mathbb N,$ so

$$r = 0$$

$$\implies (ax + by) \mid a, \text{ and similarly, } (ax + by) \mid b \implies \gcd (a, b) \ge ax + by$$

combine with $\ref{eq:2},$ we get

$$\gcd (a, b) = ax + by.$$
