---
mathLink: $\mathbb Z/p\mathbb Z$
---

$p$ is a [[prime number]].

$\mathbb Z/p\mathbb Z$ is a [[defining a field from a ring]]. Proof:

- $\mathbb Z/p\mathbb Z = \{0, 1, 2, \dots, p - 1\}$ is a [[commutative ring]]
- all nonzero elements being [[inverse element|invertible]] can be proven with [[Bézout's identity]] since $gcd(n, p) = 1, 1 \leq n < p$
	- note that in $\mathbb Z/n\mathbb Z$ where $n$ is composite, this doesn't work, eg, 3 has no [[multiplicative inverse]] in $\mathbb Z/9\mathbb Z$

We can show it is also an [[integral domain]]:

- it has no nonzero [[zero divisor]]s, eg, 2 in $\mathbb Z/7\mathbb Z:$ $7/2=3.5 \notin \mathbb Z/7\mathbb Z; 14/2=7 \equiv 0 \mod 7,$ etc
