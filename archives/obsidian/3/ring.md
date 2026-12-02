![[number-line.webp]]

Figure: [[integer]]s.

A ring is a set $R$ equipped with two [[binary operation]]s $+$ (addition) and $\cdot$ (multiplication) satisfying the following three sets of axioms, called the ring axioms:

1. $R$ is an [[abelian group]] under addition, meaning that:
	- $(a + b) + c = a + (b + c)$ for all $a, b, c$ in $R$ (that is, $+$ is [[associativity|associative]]).
		- $a + b = b + a$ for all $a, b$ in $R$ (that is, $+$ is [[commutativity|commutative]]).
		- There is an element 0 in $R$ such that $a + 0 = a$ for all $a$ in $R$ (that is, 0 is an [additive identity](https://en.wikipedia.org/wiki/Additive_identity "Additive identity")).
		- For each $a$ in $R$ there exists $-a$ in $R$ such that $a + (-a) = 0$ (that is, $-a$ is the [additive inverse](https://en.wikipedia.org/wiki/Additive_inverse "Additive inverse") of $a).$
2. $R$ is a [[monoid]] under multiplication, meaning that:
	- $(a \cdot b) \cdot c = a \cdot (b \cdot c)$ for all $a, b, c$ in $R$ (that is, $\cdot$ is associative).
		- There is an element 1 in $R$ such that $a \cdot 1 = a$ and $1 \cdot a = a$ for all $a$ in $R$ (that is, 1 is a [multiplicative identity](https://en.wikipedia.org/wiki/Multiplicative_identity "Multiplicative identity")).
			- Without a multiplicative identity, it's a [[rng]].
		- [[Multiplicative inverse]] is not required (implied by monoid). See [[defining a field from a ring]].
3. Multiplication is [distributive](https://en.wikipedia.org/wiki/Distributive_law "Distributive law") with respect to addition, meaning that:
	- $a \cdot (b + c) = (a \cdot b) + (a \cdot c)$ for all $a, b, c$ in $R$ (left distributivity).
		- $(b + c) \cdot a = (b \cdot a) + (c \cdot a)$ for all $a, b, c$ in $R$ (right distributivity).

In notation, the multiplication symbol $\cdot$ is often omitted, in which case $a \cdot b$ is written as $ab.$

## Non-example: natural numbers

The set of [[natural number]]s ${\displaystyle \mathbb {N} }$ with the usual operations is not a ring, since ${\displaystyle (\mathbb {N} ,+)}$ is not even a [[group]] (not all the elements are [[inverse element|invertible]] with respect to addition – for instance, there is no natural number which can be added to 3 to get 0 as a result). There is a natural way to enlarge it to a ring, by including negative numbers to produce the ring of integers ${\displaystyle \mathbb {Z} .}$ The natural numbers (including 0) form an algebraic structure known as a [semiring](https://en.wikipedia.org/wiki/Semiring "Semiring") (which has all of the axioms of a ring excluding that of an additive inverse).
