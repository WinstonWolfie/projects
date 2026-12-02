---
title: Bézout's identity
source: https://en.wikipedia.org/wiki/B%C3%A9zout%27s_identity
author:
  - "[[Wikipedia]]"
published: 2002-01-09
created: 2026-08-29
description:
tags:
  - clippings
  - number-theory
---

In [mathematics](https://en.wikipedia.org/wiki/Mathematics "Mathematics"), **Bézout's identity** (also called **Bézout's lemma**), named after [Étienne Bézout](https://en.wikipedia.org/wiki/%C3%89tienne_B%C3%A9zout "Étienne Bézout") who proved it for polynomials, is a [theorem](https://en.wikipedia.org/wiki/Theorem "Theorem") which relates two arbitrary [integers](https://en.wikipedia.org/wiki/Integers "Integers") with their [greatest common divisor](https://en.wikipedia.org/wiki/Greatest_common_divisor "Greatest common divisor"). The theorem's statement is as follows:

**Bézout's identity** —[[Bézout's identity]] Moreover, the integers of the form *az* + *bt* are exactly the multiples of *d*.

(The greatest common divisor of 0 and 0 is taken to be 0.) The integers *x* and *y* are called **Bézout coefficients** for (*a*, *b*); they are not unique. The [extended Euclidean algorithm](https://en.wikipedia.org/wiki/Extended_Euclidean_algorithm "Extended Euclidean algorithm") can be used to compute a minimal pair of Bézout coefficients, meaning they satisfy ${\displaystyle |x|\leq |b/d|}$ and ${\displaystyle |y|<|a/d|}$; equality occurs only if one of *a* and *b* is a multiple of the other, and otherwise there exist exactly two minimal pairs.

As an example, the greatest common divisor of ${\displaystyle a=15}$ and ${\displaystyle b=69}$ is ${\displaystyle d=3}$, which can be written as the linear combination ${\displaystyle ax+by=15(-9)+69(2)=3}$ with Bézout coefficients ${\displaystyle (x,y)=(-9,2)}$, which are minimal since ${\displaystyle 9<69/3=23}$ and ${\displaystyle 2<15/3=5}$. The other minimal Bézout coefficients are ${\displaystyle (x,y)=(-9+23,2-5)=(14,-3)}$.

Many other theorems in [elementary number theory](https://en.wikipedia.org/wiki/Elementary_number_theory "Elementary number theory"), such as [Euclid's lemma](https://en.wikipedia.org/wiki/Euclid's_lemma "Euclid's lemma") or the [Chinese remainder theorem](https://en.wikipedia.org/wiki/Chinese_remainder_theorem "Chinese remainder theorem"), can be formally deduced from Bézout's identity.

A [Bézout domain](https://en.wikipedia.org/wiki/B%C3%A9zout_domain "Bézout domain") is an [integral domain](https://en.wikipedia.org/wiki/Integral_domain "Integral domain") in which Bézout's identity holds. In particular, Bézout's identity holds in [principal ideal domains](https://en.wikipedia.org/wiki/Principal_ideal_domain "Principal ideal domain"). Every theorem that results from Bézout's identity is thus true in all principal ideal domains.

## Structure of solutions

If *a* and *b* are not both zero and one pair of Bézout coefficients (*x*, *y*) has been computed (for example, using the [extended Euclidean algorithm](https://en.wikipedia.org/wiki/Extended_Euclidean_algorithm "Extended Euclidean algorithm")), all pairs can be represented in the form

$$
{\displaystyle \left(x-k{\frac {b}{d}},\ y+k{\frac {a}{d}}\right),}
$$

 where *k* is an arbitrary integer, *d* is the greatest common divisor of *a* and *b*, and the fractions simplify to integers.

If a and b are both nonzero and none of them divides the other, then exactly two of the pairs of Bézout coefficients satisfy

$$
{\displaystyle |x|<\left|{\frac {b}{d}}\right|\quad {\text{and}}\quad |y|<\left|{\frac {a}{d}}\right|.}
$$

 If a and b are both positive, one has ${\displaystyle x>0}$ and ${\displaystyle y<0}$ for one of these pairs, and ${\displaystyle x<0}$ and ${\displaystyle y>0}$ for the other. If *a* > 0 is a divisor of b (including the case ${\displaystyle b=0}$), then one pair of Bézout coefficients is (1, 0).

This relies on a property of [Euclidean division](https://en.wikipedia.org/wiki/Euclidean_division "Euclidean division"): given two non-zero integers *c* and *d*, if d does not divide c, there is exactly one pair (*q*, *r*) such that *c* = *dq* + *r* and 0 < *r* < | *d* |, and another one such that *c* = *dq* + *r* and −| *d* | < *r* < 0.

The two pairs of minimal Bézout coefficients are obtained from the given one (*x*, *y*) by choosing for k in the above formula either of the two integers nearest to ⁠ *x* *b* / *d* ⁠.

The extended Euclidean algorithm always produces one of these two minimal pairs.

### Example

Let *a* = 12 and *b* = 42, then gcd (12, 42) = 6. Then the following Bézout's identities are \[had\] held, with the Bézout coefficients written in red for the minimal pairs and in blue for the other ones.

$$
{\displaystyle {\begin{aligned}\vdots \\12&\times ({\color {blue}{-10}})&+\;\;42&\times \color {blue}{3}&=6\\12&\times ({\color {red}{-3}})&+\;\;42&\times \color {red}{1}&=6\\12&\times \color {red}{4}&+\;\;42&\times ({\color {red}{-1}})&=6\\12&\times \color {blue}{11}&+\;\;42&\times ({\color {blue}{-3}})&=6\\12&\times \color {blue}{18}&+\;\;42&\times ({\color {blue}{-5}})&=6\\\vdots \end{aligned}}}
$$

If (*x*, *y*) = (18, −5) is the original pair of Bézout coefficients, then ⁠1842/6⁠ ∈ \[2, 3\] yields the minimal pairs via *k* = 2, respectively *k* = 3; that is, (18 − 2 ⋅ 7, −5 + 2 ⋅ 2) = (4, −1), and (18 − 3 ⋅ 7, −5 + 3 ⋅ 2) = (−3, 1).

[[Bézout's identity]]

## Corollaries

### Writing any integer as a linear combination

An immediate [corollary](https://en.wikipedia.org/wiki/Corollary "Corollary") of Bézout's identity is that *any* integer n can be written as a [linear combination](https://en.wikipedia.org/wiki/Linear_combination "Linear combination") of *any* two [coprime](https://en.wikipedia.org/wiki/Coprime_integers "Coprime integers") integers.[^1] Indeed, if a and b are coprime, then Bézout's identity guarantees the existence of integers x and y such that *ax* + *by* = 1. Multiplying both sides by n gives ${\displaystyle a(xn)+b(yn)=n}$.

## Generalizations

### For three or more integers

Bézout's identity can be extended to more than two integers: if

$$
{\displaystyle \gcd(a_{1},a_{2},\ldots ,a_{n})=d}
$$

 then there are integers ${\displaystyle x_{1},x_{2},\ldots ,x_{n}}$ such that

$$
{\displaystyle d=a_{1}x_{1}+a_{2}x_{2}+\cdots +a_{n}x_{n}}
$$

 has the following properties:

- *d* is the smallest positive integer of this form
- every number of this form is a multiple of *d*

### For polynomials

Bézout's identity does not always hold for polynomials with coefficients in a ring. For example, when working in the [polynomial ring](https://en.wikipedia.org/wiki/Polynomial_ring "Polynomial ring") with integer coefficients: the greatest common divisor of 2 *x* and *x* <sup>2</sup> is *x*, but there are no integer-coefficient polynomials ${\displaystyle p(x)}$ and ${\displaystyle q(x)}$ satisfying ${\displaystyle 2xp(x)+x^{2}q(x)=x}$.

However, Bézout's identity works for [univariate polynomials](https://en.wikipedia.org/wiki/Univariate_polynomial "Univariate polynomial") with coefficients in a [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)"), exactly as for the original case of integers. In particular the Bézout's coefficients and the greatest common divisor may be computed with the [extended Euclidean algorithm](https://en.wikipedia.org/wiki/Extended_Euclidean_algorithm "Extended Euclidean algorithm").

As the common [roots](https://en.wikipedia.org/wiki/Root_of_a_polynomial "Root of a polynomial") of two polynomials are the roots of their greatest common divisor, Bézout's identity and the [fundamental theorem of algebra](https://en.wikipedia.org/wiki/Fundamental_theorem_of_algebra "Fundamental theorem of algebra") imply the following result:

For univariate polynomials ${\displaystyle a(x)}$ and ${\displaystyle b(x)}$ with coefficients in a field, there exist polynomials ${\displaystyle p(x)}$ and ${\displaystyle q(x)}$ such that ${\displaystyle a(x)p(x)+b(x)q(x)=1}$ if and only if ${\displaystyle a(x)}$ and ${\displaystyle b(x)}$ have no common root in any [algebraically closed field](https://en.wikipedia.org/wiki/Algebraically_closed_field "Algebraically closed field") (commonly the field of [complex numbers](https://en.wikipedia.org/wiki/Complex_number "Complex number")).

The generalization of this result to any number of polynomials and indeterminates is [Hilbert's Nullstellensatz](https://en.wikipedia.org/wiki/Hilbert's_Nullstellensatz "Hilbert's Nullstellensatz").

### For principal ideal domains

As noted in the introduction, Bézout's identity works not only in the [ring](https://en.wikipedia.org/wiki/Ring_(algebra) "Ring (algebra)") of integers, but also in any other [principal ideal domain](https://en.wikipedia.org/wiki/Principal_ideal_domain "Principal ideal domain") (PID). That is, if *R* is a PID, and a and b are elements of *R*, and d is a greatest common divisor of a and b, then there are elements *x* and *y* in *R* such that *ax* + *by* = *d*. The reason is that the [ideal](https://en.wikipedia.org/wiki/Ideal_(ring_theory) "Ideal (ring theory)") *Ra* + *Rb* is principal and equal to *Rd*.

An integral domain in which Bézout's identity holds is called a [Bézout domain](https://en.wikipedia.org/wiki/B%C3%A9zout_domain "Bézout domain").

## History and attribution

The French mathematician [Étienne Bézout](https://en.wikipedia.org/wiki/%C3%89tienne_B%C3%A9zout "Étienne Bézout") (1730–1783) proved this identity for polynomials.[^2] The statement for integers can be found already in the work of an earlier French mathematician, [Claude Gaspard Bachet de Méziriac](https://en.wikipedia.org/wiki/Claude_Gaspard_Bachet_de_M%C3%A9ziriac "Claude Gaspard Bachet de Méziriac") (1581–1638).[^3] [^4] [^5] [Andrew Granville](https://en.wikipedia.org/wiki/Andrew_Granville "Andrew Granville") traced the association of Bézout's name with the identity to [Bourbaki](https://en.wikipedia.org/wiki/Nicolas_Bourbaki "Nicolas Bourbaki"), arguing that it is a misattribution since the identity is implicit in [Euclid's *Elements*](https://en.wikipedia.org/wiki/Euclid's_Elements "Euclid's Elements").[^6]

[^1]: Bressoud, David (2022-02-01). ["My Mathematical Journey: The Stamp Problem"](https://maa.org/math-values/my-mathematical-journey-the-stamp-problem/#:~:text=if%20a%20and%20b%20are%20relatively%20prime%2C%20then%20every%20integer%20is%20a%20linear%20combination%20of%20a%20and%20b.). *[Mathematical Association of America](https://en.wikipedia.org/wiki/Mathematical_Association_of_America "Mathematical Association of America")*. [Archived](https://web.archive.org/web/20260125061928/https://maa.org/math-values/my-mathematical-journey-the-stamp-problem/) from the original on 2026-01-25. Retrieved 2026-03-09.

[^2]: [Bézout, É.](https://en.wikipedia.org/wiki/%C3%89tienne_B%C3%A9zout "Étienne Bézout") (1779). [*Théorie générale des équations algébriques*](https://archive.org/details/bub_gb_RDEVAAAAQAAJ). Paris, France: Ph.-D. Pierres.

[^3]: [Tignol, Jean-Pierre](https://en.wikipedia.org/wiki/Jean-Pierre_Tignol "Jean-Pierre Tignol") (2001). *Galois' Theory of Algebraic Equations*. Singapore: World Scientific. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [981-02-4541-6](https://en.wikipedia.org/wiki/Special:BookSources/981-02-4541-6 "Special:BookSources/981-02-4541-6").

[^4]: Claude Gaspard Bachet (sieur de Méziriac) (1624). [*Problèmes plaisants & délectables qui se font par les nombres*](http://www.bsb-muenchen-digital.de/~web/web1008/bsb10081407/images/index.html?digID=bsb10081407&pimage=38&v=100&nav=0&l=de) (2nd ed.). Lyon, France: Pierre Rigaud & Associates. pp. 18–33. On these pages, Bachet proves (without equations) "Proposition XVIII. Deux nombres premiers entre eux estant donnez, treuver le moindre multiple de chascun d’iceux, surpassant de l'unité un multiple de l'autre." (Given two numbers \[which are\] relatively prime, find the lowest multiple of each of them \[such that\] one multiple exceeds the other by unity (1).) This problem (namely, *ax* − *by* = 1) is a special case of Bézout's equation and was used by Bachet to solve the problems appearing on pages 199 ff.

[^5]: See also: Maarten Bullynck (February 2009). ["Modular arithmetic before C.F. Gauss: Systematizations and discussions on remainder problems in 18th-century Germany"](http://hal.inria.fr/docs/00/66/32/92/PDF/Gauss_Modular_Oct2008.pdf) (PDF). *Historia Mathematica*. **36** (1): 48–72. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1016/j.hm.2008.08.009](https://doi.org/10.1016%2Fj.hm.2008.08.009). [Archived](https://ghostarchive.org/archive/20221009/http://hal.inria.fr/docs/00/66/32/92/PDF/Gauss_Modular_Oct2008.pdf) (PDF) from the original on 2022-10-09.

[^6]: Granville, Andrew (2024). "It is not "Bézout's identity"". [arXiv](https://en.wikipedia.org/wiki/ArXiv_(identifier) "ArXiv (identifier)"):[2406.15642](https://arxiv.org/abs/2406.15642) \[[math.HO](https://arxiv.org/archive/math.HO)\].
