---
title: "Zero divisor"
source: "https://en.wikipedia.org/wiki/Zero_divisor"
author:
  - "[[Wikipedia]]"
published: 2002-01-10
created: 2026-08-27
description:
tags:
  - "clippings"
---

In [abstract algebra](https://en.wikipedia.org/wiki/Abstract_algebra "Abstract algebra"), an [element](https://en.wikipedia.org/wiki/Element_(mathematics) "Element (mathematics)") *a* of a [ring](https://en.wikipedia.org/wiki/Ring_(algebra) "Ring (algebra)") *R* is called a **left zero divisor** if there exists a nonzero *x* in *R* such that *ax* = 0,[^2] or equivalently if the [map](https://en.wikipedia.org/wiki/Function_(mathematics) "Function (mathematics)") from *R* to *R* that sends *x* to *ax* is not [injective](https://en.wikipedia.org/wiki/Injective "Injective").[^1] Similarly, an element *a* of a ring is called a **right zero divisor** if there exists a nonzero *y* in *R* such that *ya* = 0. This is a partial case of [divisibility in rings](https://en.wikipedia.org/wiki/Divisibility_(ring_theory) "Divisibility (ring theory)"). An element that is a left or a right zero divisor is simply called a **zero divisor**.[^3] An element *a* that is both a left and a right zero divisor is called a **two-sided zero divisor** (the nonzero *x* such that *ax* = 0 may be different from the nonzero *y* such that *ya* = 0). If the ring is [commutative](https://en.wikipedia.org/wiki/Commutative_ring "Commutative ring"), then the left and right zero divisors are the same.

An element of a ring that is not a left zero divisor (respectively, not a right zero divisor) is called **left regular** or **left cancellable** (respectively, **right regular** or **right cancellable**). An element of a ring that is left and right cancellable, and is hence not a zero divisor, is called **regular** or **cancellable**,[^4] or a **non-zero-divisor**. (*N.B.:* In "non-zero-divisor", the prefix "non-" is understood to modify "zero-divisor" as a whole rather than just the word "zero". In some texts, "zero divisor" is written as "zerodivisor" and "non-zero-divisor" as "nonzerodivisor" [^5] or "non-zerodivisor" [^6] for clarity). A zero divisor that is nonzero is called a **nonzero zero divisor** or a **nontrivial zero divisor**. A non- [zero ring](https://en.wikipedia.org/wiki/Zero_ring "Zero ring") with no nontrivial zero divisors is called a [domain](https://en.wikipedia.org/wiki/Domain_(ring_theory) "Domain (ring theory)").

## Examples

[[zero divisor]]

- A [nilpotent](https://en.wikipedia.org/wiki/Nilpotent "Nilpotent") element of a nonzero ring is always a two-sided zero divisor.
- An [idempotent element](https://en.wikipedia.org/wiki/Idempotent_element_(ring_theory) "Idempotent element (ring theory)") ${\displaystyle e\neq 1}$ of a ring is always a two-sided zero divisor, since ${\displaystyle e(1-e)=0=(1-e)e}.$
- The [ring of *n* × *n* matrices](https://en.wikipedia.org/wiki/Matrix_ring "Matrix ring") over a [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)") has nonzero zero divisors if *n* ≥ 2. Examples of zero divisors in the ring of 2 × 2 [matrices](https://en.wikipedia.org/wiki/Matrix_(mathematics) "Matrix (mathematics)") (over any nonzero ring) are shown here:

$$
{\displaystyle {\begin{pmatrix}1&1\\2&2\end{pmatrix}}{\begin{pmatrix}1&1\\-1&-1\end{pmatrix}}={\begin{pmatrix}-2&1\\-2&1\end{pmatrix}}{\begin{pmatrix}1&1\\2&2\end{pmatrix}}={\begin{pmatrix}0&0\\0&0\end{pmatrix}},}
$$

$$
{\displaystyle {\begin{pmatrix}1&0\\0&0\end{pmatrix}}{\begin{pmatrix}0&0\\0&1\end{pmatrix}}={\begin{pmatrix}0&0\\0&1\end{pmatrix}}{\begin{pmatrix}1&0\\0&0\end{pmatrix}}={\begin{pmatrix}0&0\\0&0\end{pmatrix}}.}
$$

- A [direct product](https://en.wikipedia.org/wiki/Product_of_rings "Product of rings") of two or more nonzero rings always has nonzero zero divisors. For example, in ${\displaystyle R_{1}\times R_{2}}$ with each ${\displaystyle R_{i}}$ nonzero, ${\displaystyle (1,0)(0,1)=(0,0)},$ so ${\displaystyle (1,0)}$ is a zero divisor.
- Let ${\displaystyle K}$ be a field and ${\displaystyle G}$ be a [group](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)"). Suppose that ${\displaystyle G}$ has an element ${\displaystyle g}$ of finite [order](https://en.wikipedia.org/wiki/Order_(group_theory) "Order (group theory)") ${\displaystyle n>1}.$ Then in the [group ring](https://en.wikipedia.org/wiki/Group_ring "Group ring") ${\displaystyle K[G]}$ one has ${\displaystyle (1-g)(1+g+\cdots +g^{n-1})=1-g^{n}=0},$ with neither factor being zero, so ${\displaystyle 1-g}$ is a nonzero zero divisor in ${\displaystyle K[G]}.$

### One-sided zero-divisor

- Consider the ring of (formal) matrices ${\displaystyle {\begin{pmatrix}x&y\\0&z\end{pmatrix}}}$ with ${\displaystyle x,z\in \mathbb {Z} }$ and ${\displaystyle y\in \mathbb {Z} /2\mathbb {Z} }.$ Then ${\displaystyle {\begin{pmatrix}x&y\\0&z\end{pmatrix}}{\begin{pmatrix}a&b\\0&c\end{pmatrix}}={\begin{pmatrix}xa&xb+yc\\0&zc\end{pmatrix}}}$ and ${\displaystyle {\begin{pmatrix}a&b\\0&c\end{pmatrix}}{\begin{pmatrix}x&y\\0&z\end{pmatrix}}={\begin{pmatrix}xa&ya+zb\\0&zc\end{pmatrix}}}.$ If ${\displaystyle x\neq 0\neq z},$ then ${\displaystyle {\begin{pmatrix}x&y\\0&z\end{pmatrix}}}$ is a left zero divisor [if and only if](https://en.wikipedia.org/wiki/If_and_only_if "If and only if") ${\displaystyle x}$ is [even](https://en.wikipedia.org/wiki/Parity_(mathematics) "Parity (mathematics)"), since ${\displaystyle {\begin{pmatrix}x&y\\0&z\end{pmatrix}}{\begin{pmatrix}0&1\\0&0\end{pmatrix}}={\begin{pmatrix}0&x\\0&0\end{pmatrix}}},$ and it is a right zero divisor if and only if ${\displaystyle z}$ is even for similar reasons. If either of ${\displaystyle x,z}$ is ${\displaystyle 0},$ then it is a two-sided zero-divisor.
- Here is another example of a ring with an element that is a zero divisor on one side only. Let ${\displaystyle S}$ be the [set](https://en.wikipedia.org/wiki/Set_(mathematics) "Set (mathematics)") of all [sequences](https://en.wikipedia.org/wiki/Sequence "Sequence") of integers ${\displaystyle (a_{1},a_{2},a_{3},...)}.$ Take for the ring all [additive maps](https://en.wikipedia.org/wiki/Additive_map "Additive map") from ${\displaystyle S}$ to ${\displaystyle S},$ with [pointwise](https://en.wikipedia.org/wiki/Pointwise "Pointwise") addition and [composition](https://en.wikipedia.org/wiki/Function_composition "Function composition") as the ring operations. (That is, our ring is ${\displaystyle \mathrm {End} (S)},$ the *[endomorphism ring](https://en.wikipedia.org/wiki/Endomorphism_ring "Endomorphism ring")* of the additive group ${\displaystyle S}.$) Three examples of elements of this ring are the **right shift** ${\displaystyle R(a_{1},a_{2},a_{3},...)=(0,a_{1},a_{2},...)},$ the **left shift** ${\displaystyle L(a_{1},a_{2},a_{3},...)=(a_{2},a_{3},a_{4},...)},$ and the **projection map** onto the first factor ${\displaystyle P(a_{1},a_{2},a_{3},...)=(a_{1},0,0,...)}.$ All three of these additive maps are not zero, and the composites ${\displaystyle LP}$ and ${\displaystyle PR}$ are both zero, so ${\displaystyle L}$ is a left zero divisor and ${\displaystyle R}$ is a right zero divisor in the ring of additive maps from ${\displaystyle S}$ to ${\displaystyle S}.$ However, ${\displaystyle L}$ is not a right zero divisor and ${\displaystyle R}$ is not a left zero divisor: the composite ${\displaystyle LR}$ is the identity. ${\displaystyle RL}$ is a two-sided zero-divisor since ${\displaystyle RLP=0=PRL},$ while ${\displaystyle LR=1}$ is not in any direction.

## Non-examples

- The ring of integers [modulo](https://en.wikipedia.org/wiki/Modular_arithmetic "Modular arithmetic") a [prime number](https://en.wikipedia.org/wiki/Prime_number "Prime number") has no nonzero zero divisors. Since every nonzero element is a [unit](https://en.wikipedia.org/wiki/Unit_(ring_theory) "Unit (ring theory)"), this ring is a [finite field](https://en.wikipedia.org/wiki/Finite_field "Finite field").
- More generally, a [division ring](https://en.wikipedia.org/wiki/Division_ring "Division ring") has no nonzero zero divisors.
- A nonzero commutative ring whose only zero divisor is 0 is called an [integral domain](https://en.wikipedia.org/wiki/Integral_domain "Integral domain").

## Properties

- In the ring of n × n matrices over a field, the left and right zero divisors coincide; they are precisely the [singular matrices](https://en.wikipedia.org/wiki/Singular_matrix "Singular matrix"). In the ring of n × n matrices over an [integral domain](https://en.wikipedia.org/wiki/Integral_domain "Integral domain"), the zero divisors are precisely the matrices with [determinant](https://en.wikipedia.org/wiki/Determinant "Determinant") zero.
- Left or right zero divisors can never be [units](https://en.wikipedia.org/wiki/Unit_(ring_theory) "Unit (ring theory)"), because if *a* is invertible and *ax* = 0 for some nonzero *x*, then 0 = *a* <sup>−1</sup> 0 = *a* <sup>−1</sup> *ax* = *x*, a contradiction.
- An element is [cancellable](https://en.wikipedia.org/wiki/Cancellation_property "Cancellation property") on the side on which it is regular. That is, if *a* is a left regular, *ax* = *ay* implies that *x* = *y*, and similarly for right regular.

## Zero as a zero divisor

There is no need for a separate convention for the case *a* = 0, because the definition applies also in this case:

- If *R* is a ring other than the [zero ring](https://en.wikipedia.org/wiki/Zero_ring "Zero ring"), then 0 is a (two-sided) zero divisor, because any nonzero element x satisfies 0 *x* = 0 = *x*  0.
- If *R* is the zero ring, in which 0 = 1, then 0 is not a zero divisor, because there is no *nonzero* element that when multiplied by 0 yields 0.

Some references include or exclude 0 as a zero divisor in *all* rings by convention, but they then suffer from having to introduce exceptions in statements such as the following:

- In a commutative ring *R*, the set of non-zero-divisors is a [multiplicative set](https://en.wikipedia.org/wiki/Multiplicative_set "Multiplicative set") in R. (This, in turn, is important for the definition of the [total quotient ring](https://en.wikipedia.org/wiki/Total_quotient_ring "Total quotient ring").) The same is true of the set of non-left-zero-divisors and the set of non-right-zero-divisors in an arbitrary ring, commutative or not.
- In a commutative [noetherian ring](https://en.wikipedia.org/wiki/Noetherian_ring "Noetherian ring") *R*, the set of zero divisors is the [union](https://en.wikipedia.org/wiki/Union_(set_theory) "Union (set theory)") of the [associated prime ideals](https://en.wikipedia.org/wiki/Associated_prime "Associated prime") of *R*.

## Zero divisor on a module

Let R be a commutative ring, let M be an R- [module](https://en.wikipedia.org/wiki/Module_(mathematics) "Module (mathematics)"), and let a be an element of R. One says that a is **M-regular** if the "multiplication by a" map ${\displaystyle M\,{\stackrel {a}{\to }}\,M}$ is injective, and that a is a **zero divisor on M** otherwise.[^7] The set of M-regular elements is a [multiplicative set](https://en.wikipedia.org/wiki/Multiplicative_set "Multiplicative set") in R.[^7]

Specializing the definitions of "M-regular" and "zero divisor on M" to the case *M* = *R* recovers the definitions of "regular" and "zero divisor" given earlier in this article.

[^1]: Since the map is not injective, we have *ax* = *ay*, in which *x* differs from *y*, and thus *a* (*x* − *y*) = 0.

[^2]: [N. Bourbaki](https://en.wikipedia.org/wiki/N._Bourbaki "N. Bourbaki") (1989), *Algebra I, Chapters 1–3*, Springer-Verlag, p. 98

[^3]: Charles Lanski (2005), *Concepts in Abstract Algebra*, American Mathematical Soc., p. 342

[^4]: Nicolas Bourbaki (1998). *Algebra I*. [Springer Science+Business Media](https://en.wikipedia.org/wiki/Springer_Science+Business_Media "Springer Science+Business Media"). p. 15.

[^5]: ["Non zero-divisors | Stacks Project Blog"](https://www.math.columbia.edu/~dejong/wordpress/?p=2380). 2012-05-10. Retrieved 2025-07-20.

[^6]: Reid, Miles (1995). *Undergraduate commutative algebra*. London Mathematical Society student texts. Cambridge; New York: Cambridge University Press. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-521-45255-7](https://en.wikipedia.org/wiki/Special:BookSources/978-0-521-45255-7 "Special:BookSources/978-0-521-45255-7").

[^7]: [Hideyuki Matsumura](https://en.wikipedia.org/wiki/Hideyuki_Matsumura "Hideyuki Matsumura") (1980), *Commutative algebra, 2nd edition*, The Benjamin/Cummings Publishing Company, Inc., p. 12
