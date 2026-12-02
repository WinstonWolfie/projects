---
mathLink: $P(n,k)$
---

A $k$-permutation of $n$ (aka [partial permutation](https://en.wikipedia.org/wiki/Partial_permutation#Restricted_partial_permutations "Partial permutation")) means an ordered arrangement of a $k$-element subset of an $n$-set. The number of such $k$-permutations of $n$ is computed by the formula:

$$
P(n,k)=\underbrace {n\cdot (n-1)\cdot (n-2)\cdots (n-k+1)} _{k\ \mathrm {factors} } =  {\frac {n!}{(n-k)!}}. \tag{1}
$$

This usage of the term *[[permutation]]* is closely associated with the term *[[combination]]* to mean a subset: that is, a $k$-combination of a set $S$ is a $k$-element (unordered) subset of $S.$ Ordering the $k$-combinations of $S$ in all possible ways produces the $k$-permutations of $S.$ The number of $k$-combinations of an $n$-set, $C(n, k),$ is therefore related to the number of $k$-permutations of $n$ by:

$$
{\displaystyle C(n,k)={\frac {P(n,k)}{P(k,k)}}={\frac {n^{\underline {k}}}{k!}}={\frac {n!}{(n-k)!\,k!}}.} \tag{2}
$$

These numbers are also known as [[binomial coefficient]]s, usually denoted ${\displaystyle {\tbinom {n}{k}}}:$

$$
{\displaystyle C(n,k)={_{n}}C_{k}={\binom {n}{k}}.}
$$

Compare $\ref{eq:1}$ and $\ref{eq:2},$ the latter divides an extra $k!.$ A simple way to understand is there is only one way to retrieve unordered (ie, [[combination]]) $n$ elements from a $n$-set, but if it's ordered (ie, [[permutation]]), there are $n!$ ways, so we can calculate combination from permutation by dividing out the repeats.
