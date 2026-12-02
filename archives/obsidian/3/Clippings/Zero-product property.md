---
title: "Zero-product property"
source: "https://en.wikipedia.org/wiki/Zero-product_property"
author:
  - "[[Wikipedia]]"
published: 2006-02-14
created: 2026-08-27
description:
tags:
  - "clippings"
---

![](https://upload.wikimedia.org/wikipedia/commons/thumb/4/44/Zero_product_property.svg/250px-Zero_product_property.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

A zero product equation with three solutions

In [algebra](https://en.wikipedia.org/wiki/Algebra "Algebra"), [[zero-product property]]

This property is also known as the **rule of zero product**, the **null factor law**, the **multiplication property of zero**, the **nonexistence of nonzero [zero divisors](https://en.wikipedia.org/wiki/Zero_divisor "Zero divisor")**, or one of the two **zero-factor properties**.[^1] All of the [number systems](https://en.wikipedia.org/wiki/Number_system "Number system") studied in [elementary mathematics](https://en.wikipedia.org/wiki/Elementary_mathematics "Elementary mathematics") — the [integers](https://en.wikipedia.org/wiki/Integer "Integer") ${\displaystyle \mathbb {Z} }$, the [rational numbers](https://en.wikipedia.org/wiki/Rational_number "Rational number") ${\displaystyle \mathbb {Q} }$, the [real numbers](https://en.wikipedia.org/wiki/Real_number "Real number") ${\displaystyle \mathbb {R} }$, and the [complex numbers](https://en.wikipedia.org/wiki/Complex_number "Complex number") ${\displaystyle \mathbb {C} }$ — satisfy the zero-product property. In general, a [ring](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)") which satisfies the zero-product property is called a [domain](https://en.wikipedia.org/wiki/Domain_(ring_theory) "Domain (ring theory)").

## Algebraic context

Suppose ${\displaystyle A}$ is an [algebraic structure](https://en.wikipedia.org/wiki/Algebraic_structure "Algebraic structure"). We might ask, does ${\displaystyle A}$ have the zero-product property? In order for this question to have meaning, ${\displaystyle A}$ must have both additive structure and multiplicative structure.[^2] Usually one assumes that ${\displaystyle A}$ is a [ring](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)"), though it could be something else, e.g. the set of nonnegative integers ${\displaystyle \{0,1,2,\ldots \}}$ with ordinary addition and multiplication, which is only a (commutative) [semiring](https://en.wikipedia.org/wiki/Semiring "Semiring").

Note that if ${\displaystyle A}$ satisfies the zero-product property, and if ${\displaystyle B}$ is a subset of ${\displaystyle A}$, then ${\displaystyle B}$ also satisfies the zero product property: if ${\displaystyle a}$ and ${\displaystyle b}$ are elements of ${\displaystyle B}$ such that ${\displaystyle ab=0}$, then either ${\displaystyle a=0}$ or ${\displaystyle b=0}$ because ${\displaystyle a}$ and ${\displaystyle b}$ can also be considered as elements of ${\displaystyle A}$.

[[zero-product property]]

- The ring of 2×2 [matrices](https://en.wikipedia.org/wiki/Matrix_(mathematics) "Matrix (mathematics)") with [integer](https://en.wikipedia.org/wiki/Integer "Integer") entries does not satisfy the zero-product property: if
	$$
	{\displaystyle M={\begin{pmatrix}1&-1\\0&0\end{pmatrix}}}
	$$

	 and ${\displaystyle N={\begin{pmatrix}0&1\\0&1\end{pmatrix}},}$ then

	$$
	{\displaystyle MN={\begin{pmatrix}1&-1\\0&0\end{pmatrix}}{\begin{pmatrix}0&1\\0&1\end{pmatrix}}={\begin{pmatrix}0&0\\0&0\end{pmatrix}}=0,}
	$$

	 yet neither ${\displaystyle M}$ nor ${\displaystyle N}$ is zero.

- The ring of all [functions](https://en.wikipedia.org/wiki/Function_(mathematics) "Function (mathematics)") ${\displaystyle f:[0,1]\to \mathbb {R} }$, from the [unit interval](https://en.wikipedia.org/wiki/Unit_interval "Unit interval") to the [real numbers](https://en.wikipedia.org/wiki/Real_number "Real number"), has nontrivial zero divisors: there are pairs of functions which are not identically equal to zero yet whose product is the zero function. In fact, it is not hard to construct, for any *n* ≥ 2, functions ${\displaystyle f_{1},\ldots ,f_{n}}$, none of which is identically zero, such that ${\displaystyle f_{i}\,f_{j}}$ is identically zero whenever ${\displaystyle i\neq j}$.
- The same is true even if we consider only continuous functions, or only even infinitely [smooth functions](https://en.wikipedia.org/wiki/Smooth_function "Smooth function"). On the other hand, [analytic functions](https://en.wikipedia.org/wiki/Analytic_function "Analytic function") have the zero-product property.

## Application to finding roots of polynomials

Suppose ${\displaystyle P}$ and ${\displaystyle Q}$ are univariate polynomials with real coefficients, and ${\displaystyle x}$ is a real number such that ${\displaystyle P(x)Q(x)=0}$. (Actually, we may allow the coefficients and ${\displaystyle x}$ to come from any integral domain.) By the zero-product property, it follows that either ${\displaystyle P(x)=0}$ or ${\displaystyle Q(x)=0}$. In other words, the roots of ${\displaystyle PQ}$ are precisely the roots of ${\displaystyle P}$ together with the roots of ${\displaystyle Q}$.

Thus, one can use [factorization](https://en.wikipedia.org/wiki/Factorization_of_polynomials "Factorization of polynomials") to find the roots of a polynomial. For example, the polynomial ${\displaystyle x^{3}-2x^{2}-5x+6}$ factorizes as ${\displaystyle (x-3)(x-1)(x+2)}$; hence, its roots are precisely 3, 1, and −2.

In general, suppose ${\displaystyle R}$ is an integral domain and ${\displaystyle f}$ is a [monic](https://en.wikipedia.org/wiki/Monic_polynomial "Monic polynomial") univariate polynomial of degree ${\displaystyle d\geq 1}$ with coefficients in ${\displaystyle R}$. Suppose also that ${\displaystyle f}$ has ${\displaystyle d}$ distinct roots ${\displaystyle r_{1},\ldots ,r_{d}\in R}$. It follows (but we do not prove here) that ${\displaystyle f}$ factorizes as ${\displaystyle f(x)=(x-r_{1})\cdots (x-r_{d})}$. By the zero-product property, it follows that ${\displaystyle r_{1},\ldots ,r_{d}}$ are the *only* roots of ${\displaystyle f}$: any root of ${\displaystyle f}$ must be a root of ${\displaystyle (x-r_{i})}$ for some ${\displaystyle i}$. In particular, ${\displaystyle f}$ has at most ${\displaystyle d}$ distinct roots.

If however ${\displaystyle R}$ is not an integral domain, then the conclusion need not hold. For example, the cubic polynomial ${\displaystyle x^{3}+3x^{2}+2x}$ has six roots in ${\displaystyle \mathbb {Z} _{6}}$ (though it has only three roots in ${\displaystyle \mathbb {Z} }$).

## More properties

In a [ring](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)") or, more generally, in a [rng](https://en.wikipedia.org/wiki/Rng_(algebra) "Rng (algebra)") (ring without [multiplicative identity](https://en.wikipedia.org/wiki/Multiplicative_identity "Multiplicative identity")) ⁠ ${\displaystyle R}$ ⁠, the multiplication has the (left) [cancellation property](https://en.wikipedia.org/wiki/Cancellation_property "Cancellation property") if, for every nonzero element ⁠ ${\displaystyle a\in R}$ ⁠ one has

$$
{\displaystyle ab=ac\implies b=c}
$$

 for every ⁠ ${\displaystyle b\in R}$ ⁠ and ⁠ ${\displaystyle c\in R}$ ⁠. The [distributive property](https://en.wikipedia.org/wiki/Distributive_property "Distributive property") ⁠ ${\displaystyle a(b-c)=ab-ac}$ ⁠ implies that a ring or rng has the zero product property [if and only if](https://en.wikipedia.org/wiki/If_and_only_if "If and only if") its multiplication has the left cancellation.

If ⁠ ${\displaystyle R}$ ⁠ is a [commutative ring](https://en.wikipedia.org/wiki/Commutative_ring "Commutative ring") or a commutative rng with the zero-product property, one can define *fractions* similarly as for the [definition of rational number](https://en.wikipedia.org/wiki/Rational_number#Formal_construction "Rational number"). These fractions form a [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)") called the [field of fractions](https://en.wikipedia.org/wiki/Field_of_fractions "Field of fractions") of ⁠ ${\displaystyle R}$ ⁠.

It follows that *a commutative ring or rng has the zero-product property is and only if it is a subring or sub-rng of a field.*

[^1]: The other being a⋅0 = 0⋅a = 0. Mustafa A. Munem and David J. Foulis, *Algebra and Trigonometry with Applications* (New York: Worth Publishers, 1982), p. 4.

[^2]: There must be a notion of zero (the [additive identity](https://en.wikipedia.org/wiki/Additive_identity "Additive identity")) and a notion of products, i.e., multiplication.
