---
title: Gaussian integer
source: https://en.wikipedia.org/wiki/Gaussian_integer
author:
  - "[[Wikipedia]]"
published: 2002-04-11
created: 2026-08-27
description:
tags:
  - clippings
---

In [number theory](https://en.wikipedia.org/wiki/Number_theory "Number theory"), [[Gaussian integer]] [^1]

Gaussian integers share many properties with integers: they form a [Euclidean domain](https://en.wikipedia.org/wiki/Euclidean_domain "Euclidean domain"), and thus have a [Euclidean division](https://en.wikipedia.org/wiki/Euclidean_division "Euclidean division") and a [Euclidean algorithm](https://en.wikipedia.org/wiki/Euclidean_algorithm "Euclidean algorithm"); this implies [unique factorization](https://en.wikipedia.org/wiki/Unique_factorization "Unique factorization") and many related properties. However, Gaussian integers do not have a [total order](https://en.wikipedia.org/wiki/Total_order "Total order") that respects arithmetic.

Gaussian integers are [algebraic integers](https://en.wikipedia.org/wiki/Algebraic_integer "Algebraic integer") and form the simplest ring of [quadratic integers](https://en.wikipedia.org/wiki/Quadratic_integer "Quadratic integer").

Gaussian integers are named after the German mathematician [Carl Friedrich Gauss](https://en.wikipedia.org/wiki/Carl_Friedrich_Gauss "Carl Friedrich Gauss").

![](https://upload.wikimedia.org/wikipedia/commons/thumb/9/9e/Gaussian_integer_lattice.svg/250px-Gaussian_integer_lattice.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Gaussian integers as integer lattice points in the complex plane

## Basic definitions

[[Gausian integer]] Since the Gaussian integers are closed under addition and multiplication, they form a [commutative ring](https://en.wikipedia.org/wiki/Commutative_ring "Commutative ring"), which is a [subring](https://en.wikipedia.org/wiki/Subring "Subring") of the field of complex numbers. It is thus an [integral domain](https://en.wikipedia.org/wiki/Integral_domain "Integral domain"). When considered within the [complex plane](https://en.wikipedia.org/wiki/Complex_plane "Complex plane"), the Gaussian integers constitute the 2-dimensional [square lattice](https://en.wikipedia.org/wiki/Square_lattice "Square lattice").

The *[conjugate](https://en.wikipedia.org/wiki/Complex_conjugate "Complex conjugate")* of a complex number *a* + *bi* is the complex number *a* − *bi*. The [*norm*](https://en.wikipedia.org/wiki/Field_norm "Field norm") ${\displaystyle N(a+bi)}$ of a Gaussian integer *a* + *bi* is its product with its conjugate:

${\displaystyle N(a+bi)=(a+bi)(a-bi)=a^{2}+b^{2}.}$

The norm of a Gaussian integer is thus the square of its [absolute value](https://en.wikipedia.org/wiki/Absolute_value "Absolute value") as a complex number. The norm of a Gaussian integer is a nonnegative integer, which is a sum of two [squares](https://en.wikipedia.org/wiki/Square_number "Square number"). By the [sum of two squares theorem](https://en.wikipedia.org/wiki/Sum_of_two_squares_theorem "Sum of two squares theorem"), a norm cannot have a factor ${\displaystyle p^{k}}$ in its [prime decomposition](https://en.wikipedia.org/wiki/Prime_decomposition "Prime decomposition") where ${\displaystyle p\equiv 3{\pmod {4}}}$ and ${\displaystyle k}$ is odd (in particular, a norm is not itself congruent to 3 modulo 4).

The norm is [multiplicative](https://en.wikipedia.org/wiki/Completely_multiplicative_function "Completely multiplicative function"), that is, one has [^3]

${\displaystyle N(zw)=N(z)N(w),}$

for every pair of Gaussian integers *z*, *w*. This can be shown directly, or by using the multiplicative property of the modulus of complex numbers.

The [units](https://en.wikipedia.org/wiki/Unit_(ring_theory) "Unit (ring theory)") of the ring of Gaussian integers (that is the Gaussian integers whose [multiplicative inverse](https://en.wikipedia.org/wiki/Multiplicative_inverse "Multiplicative inverse") is also a Gaussian integer) are precisely the Gaussian integers with norm 1, that is, 1, −1, *i* and − *i*.[^4]

## Euclidean division

![](https://upload.wikimedia.org/wikipedia/commons/thumb/b/bb/Gauss-euklid.svg/250px-Gauss-euklid.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Visualization of maximal distance to some Gaussian integer

Gaussian integers have a [Euclidean division](https://en.wikipedia.org/wiki/Euclidean_division "Euclidean division") (division with remainder) similar to that of [integers](https://en.wikipedia.org/wiki/Integer "Integer") and [polynomials](https://en.wikipedia.org/wiki/Polynomial "Polynomial"). This makes the Gaussian integers a [Euclidean domain](https://en.wikipedia.org/wiki/Euclidean_domain "Euclidean domain"), and implies that Gaussian integers share with integers and polynomials many important properties such as the existence of a [Euclidean algorithm](https://en.wikipedia.org/wiki/Euclidean_algorithm "Euclidean algorithm") for computing [greatest common divisors](https://en.wikipedia.org/wiki/Greatest_common_divisor "Greatest common divisor"), [Bézout's identity](https://en.wikipedia.org/wiki/B%C3%A9zout's_identity "Bézout's identity"), the [principal ideal property](https://en.wikipedia.org/wiki/Principal_ideal_domain "Principal ideal domain"), [Euclid's lemma](https://en.wikipedia.org/wiki/Euclid's_lemma "Euclid's lemma"), the [unique factorization theorem](https://en.wikipedia.org/wiki/Unique_factorization_theorem "Unique factorization theorem"), and the [Chinese remainder theorem](https://en.wikipedia.org/wiki/Chinese_remainder_theorem "Chinese remainder theorem"), all of which can be proved using only Euclidean division.

A Euclidean division algorithm takes, in the ring of Gaussian integers, a dividend *a* and divisor *b* ≠ 0, and produces a quotient *q* and remainder *r* such that

${\displaystyle a=bq+r\quad {\text{and}}\quad N(r)<N(b).}$

In fact, one may make the remainder smaller:

${\displaystyle a=bq+r\quad {\text{and}}\quad N(r)\leq {\frac {N(b)}{2}}.}$

Even with this better inequality, the quotient and the remainder are not necessarily unique, but one may refine the choice to ensure uniqueness.

To prove this, one may consider the [complex number](https://en.wikipedia.org/wiki/Complex_number "Complex number") quotient *x* + *iy* = ⁠ *a* *b* ⁠. There are unique integers *m* and *n* such that −⁠12⁠ < *x* − *m* ≤ ⁠12⁠ and −⁠12⁠ < *y* − *n* ≤ ⁠12⁠, and thus *N* (*x* − *m* + *i* (*y* − *n*)) ≤ ⁠12⁠. Taking *q* = *m* + *in*, one has

${\displaystyle a=bq+r,}$

with

${\displaystyle r=b{\bigl (}x-m+i(y-n){\bigr )},}$

and

${\displaystyle N(r)\leq {\frac {N(b)}{2}}.}$

The choice of *x* − *m* and *y* − *n* in a [semi-open interval](https://en.wikipedia.org/wiki/Semi-open_interval "Semi-open interval") is required for uniqueness. This definition of Euclidean division may be interpreted geometrically in the complex plane (see the figure), by remarking that the distance from a complex number ξ to the closest Gaussian integer is at most ⁠√22⁠.[^5]

## Principal ideals

Since the ring *G* of Gaussian integers is a Euclidean domain, *G* is a [principal ideal domain](https://en.wikipedia.org/wiki/Principal_ideal_domain "Principal ideal domain"), which means that every [ideal](https://en.wikipedia.org/wiki/Ideal_(ring_theory) "Ideal (ring theory)") of G is [principal](https://en.wikipedia.org/wiki/Principal_ideal "Principal ideal"). Explicitly, an [ideal](https://en.wikipedia.org/wiki/Ideal_(ring_theory) "Ideal (ring theory)") I is a subset of a ring R such that every sum of elements of I and every product of an element of I by an element of R belong to I. An ideal is [principal](https://en.wikipedia.org/wiki/Principal_ideal "Principal ideal") if it consists of all multiples of a single element *g*, that is, it has the form

${\displaystyle \{gx\mid x\in G\}.}$

In this case, one says that the ideal is *generated* by *g* or that *g* is a *generator* of the ideal.

Every ideal *I* in the ring of the Gaussian integers is principal, because, if one chooses in *I* a nonzero element *g* of minimal norm, for every element *x* of *I*, the remainder of Euclidean division of *x* by *g* belongs also to *I* and has a norm that is smaller than that of *g*; because of the choice of *g*, this norm is zero, and thus the remainder is also zero. That is, one has *x* = *qg*, where *q* is the quotient.

For any *g*, the ideal generated by *g* is also generated by any *associate* of *g*, that is, *g*, *gi*, − *g*, − *gi*; no other element generates the same ideal. As all the generators of an ideal have the same norm, the *norm of an ideal* is the norm of any of its generators.

In some circumstances, it is useful to choose, once for all, a generator for each ideal. There are two classical ways for doing that, both considering first the ideals of odd norm. If the *g* = *a* + *bi* has an odd norm *a* <sup>2</sup> + *b* <sup>2</sup>, then one of *a* and *b* is odd, and the other is even. Thus *g* has exactly one associate with a real part *a* that is odd and positive. In his original paper, [Gauss](https://en.wikipedia.org/wiki/Gauss "Gauss") made another choice, by choosing the unique associate such that the remainder of its division by 2 + 2 *i* is one. In fact, as *N* (2 + 2 *i*) = 8, the norm of the remainder is not greater than 4. As this norm is odd, and 3 is not the norm of a Gaussian integer, the norm of the remainder is one, that is, the remainder is a unit. Multiplying *g* by the inverse of this unit, one finds an associate that has one as a remainder, when divided by 2 + 2 *i*.

If the norm of *g* is even, then either *g* = 2 <sup><i>k</i></sup> *h* or *g* = 2 <sup><i>k</i></sup> *h* (1 + *i*), where *k* is a positive integer, and *N* (*h*) is odd. Thus, one chooses the associate of *g* for getting a *h* which fits the choice of the associates for elements of odd norm.

## Gaussian primes

As the Gaussian integers form a [principal ideal domain](https://en.wikipedia.org/wiki/Principal_ideal_domain "Principal ideal domain"), they also form a [unique factorization domain](https://en.wikipedia.org/wiki/Unique_factorization_domain "Unique factorization domain"). This implies that a Gaussian integer is [irreducible](https://en.wikipedia.org/wiki/Irreducible_element "Irreducible element") (that is, it is not the product of two [non-units](https://en.wikipedia.org/wiki/Unit_(ring_theory) "Unit (ring theory)")) if and only if it is [prime](https://en.wikipedia.org/wiki/Prime_element "Prime element") (that is, it generates a [prime ideal](https://en.wikipedia.org/wiki/Prime_ideal "Prime ideal")).

The [prime elements](https://en.wikipedia.org/wiki/Prime_element "Prime element") of **Z** \[*i*\] are also known as **Gaussian primes**. An associate of a Gaussian prime is also a Gaussian prime. The conjugate of a Gaussian prime is also a Gaussian prime (this implies that Gaussian primes are symmetric about the real and imaginary axes).

A positive integer is a Gaussian prime if and only if it is a [prime number](https://en.wikipedia.org/wiki/Prime_number "Prime number") that is [congruent to](https://en.wikipedia.org/wiki/Congruence_class "Congruence class") 3 [modulo](https://en.wikipedia.org/wiki/Modulo_operator "Modulo operator") 4 (that is, it may be written 4 *n* + 3, with *n* a nonnegative integer) (sequence [A002145](https://oeis.org/A002145 "oeis:A002145") in the [OEIS](https://en.wikipedia.org/wiki/On-Line_Encyclopedia_of_Integer_Sequences "On-Line Encyclopedia of Integer Sequences")). The other prime numbers are not Gaussian primes, but each is the product of two conjugate Gaussian primes.

A Gaussian integer *a* + *bi* is a Gaussian prime if and only if either:

- one of *a*, *b* is zero and the [absolute value](https://en.wikipedia.org/wiki/Absolute_value "Absolute value") of the other is a prime number of the form 4 *n* + 3 (with n a nonnegative integer), or
- both are nonzero and *a* <sup>2</sup> + *b* <sup>2</sup> is a prime number (which will *never* be of the form 4 *n* + 3).

In other words, a Gaussian integer *m* is a Gaussian prime if and only if either its norm is a prime number, or *m* is the product of a unit (±1, ± *i*) and a prime number of the form 4 *n* + 3.

It follows that there are three cases for the factorization of a prime natural number *p* in the Gaussian integers:

- If *p* is congruent to 3 modulo 4, then it is a Gaussian prime; in the language of [algebraic number theory](https://en.wikipedia.org/wiki/Algebraic_number_theory "Algebraic number theory"), *p* is said to be [inert](https://en.wikipedia.org/wiki/Inert_prime "Inert prime") in the Gaussian integers.
- If *p* is congruent to 1 modulo 4, then it is the product of a Gaussian prime by its conjugate, both of which are non-associated Gaussian primes (neither is the product of the other by a unit); *p* is said to be a [decomposed prime](https://en.wikipedia.org/wiki/Decomposed_prime "Decomposed prime") in the Gaussian integers. For example, 5 = (2 + *i*)(2 − *i*) and 13 = (3 + 2 *i*)(3 − 2 *i*).
- If *p* = 2, we have 2 = (1 + *i*)(1 − *i*) = *i* (1 − *i*) <sup>2</sup>; that is, 2 is the product of the square of a Gaussian prime by a unit; it is the unique [ramified prime](https://en.wikipedia.org/wiki/Ramification_(mathematics)#In_algebraic_number_theory "Ramification (mathematics)") in the Gaussian integers.

## Unique factorization

As for every [unique factorization domain](https://en.wikipedia.org/wiki/Unique_factorization_domain "Unique factorization domain"), every Gaussian integer may be factored as a product of a [unit](https://en.wikipedia.org/wiki/Unit_(ring_theory) "Unit (ring theory)") and Gaussian primes, and this factorization is unique up to the order of the factors, and the replacement of any prime by any of its associates (together with a corresponding change of the unit factor).

If one chooses, once for all, a fixed Gaussian prime for each [equivalence class](https://en.wikipedia.org/wiki/Equivalence_class "Equivalence class") of associated primes, and if one takes only these selected primes in the factorization, then one obtains a prime factorization which is unique up to the order of the factors. With the [choices described above](#selected_associates), the resulting unique factorization has the form

${\displaystyle u(1+i)^{e_{0}}{p_{1}}^{e_{1}}\cdots {p_{k}}^{e_{k}},}$

where *u* is a unit (that is, *u* ∈ {1, −1, *i*, − *i* }), *e* <sub>0</sub> and *k* are nonnegative integers, *e* <sub>1</sub>, …, *e <sub>k</sub>* are positive integers, and *p* <sub>1</sub>, …, *p <sub>k</sub>* are distinct Gaussian primes such that, depending on the choice of selected associates,

- either *p <sub>k</sub>* = *a <sub>k</sub>* + *ib <sub>k</sub>* with *a* odd and positive, and *b* even,
- or the remainder of the Euclidean division of *p <sub>k</sub>* by 2 + 2 *i* equals 1 (this is Gauss's original choice [^6]).

An advantage of the second choice is that the selected associates behave well under products for Gaussian integers of odd norm. On the other hand, the selected associate for the real Gaussian primes are negative integers. For example, the factorization of 231 in the integers, and with the first choice of associates is 3 × 7 × 11, while it is (−1) × (−3) × (−7) × (−11) with the second choice.

## Gaussian rationals

The [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)") of [Gaussian rationals](https://en.wikipedia.org/wiki/Gaussian_rational "Gaussian rational") is the [field of fractions](https://en.wikipedia.org/wiki/Field_of_fractions "Field of fractions") of the ring of Gaussian integers. It consists of the complex numbers whose real and imaginary part are both [rational](https://en.wikipedia.org/wiki/Rational_number "Rational number").

The ring of Gaussian integers is the [integral closure](https://en.wikipedia.org/wiki/Integral_closure "Integral closure") of the integers in the Gaussian rationals.

This implies that Gaussian integers are [quadratic integers](https://en.wikipedia.org/wiki/Quadratic_integer "Quadratic integer") and that a Gaussian rational is a Gaussian integer, if and only if it is a solution of an equation

${\displaystyle x^{2}+cx+d=0,}$

with *c* and *d* integers. In fact *a* + *bi* is solution of the equation

${\displaystyle x^{2}-2ax+a^{2}+b^{2},}$

and this equation has integer coefficients if and only if *a* and *b* are both integers.

## Greatest common divisor

As for any [unique factorization domain](https://en.wikipedia.org/wiki/Unique_factorization_domain "Unique factorization domain"), a *[greatest common divisor](https://en.wikipedia.org/wiki/Greatest_common_divisor "Greatest common divisor") (gcd)* of two Gaussian integers *a*, *b* is a Gaussian integer *d* that is a common divisor of *a* and *b*, which has all common divisors of *a* and *b* as divisor. That is (where | denotes the [divisibility](https://en.wikipedia.org/wiki/Divisibility "Divisibility") relation),

- *d* | *a* and *d* | *b*, and
- *c* | *a* and *c* | *b* implies *c* | *d*.

Thus, *greatest* is meant relatively to the divisibility relation, and not for an ordering of the ring (for integers, both meanings of *greatest* coincide).

More technically, a greatest common divisor of *a* and *b* is a [generator](https://en.wikipedia.org/wiki/Ideal_(ring_theory)#Ideal_generated_by_a_set "Ideal (ring theory)") of the [ideal](https://en.wikipedia.org/wiki/Ideal_(ring_theory) "Ideal (ring theory)") generated by *a* and *b* (this characterization is valid for [principal ideal domains](https://en.wikipedia.org/wiki/Principal_ideal_domain "Principal ideal domain"), but not, in general, for unique factorization domains).

The greatest common divisor of two Gaussian integers is not unique, but is defined up to the multiplication by a [unit](https://en.wikipedia.org/wiki/Unit_(ring_theory) "Unit (ring theory)"). That is, given a greatest common divisor *d* of *a* and *b*, the greatest common divisors of *a* and *b* are *d*, − *d*, *id*, and − *id*.

There are several ways for computing a greatest common divisor of two Gaussian integers *a* and *b*. When one knows the prime factorizations of *a* and *b*,

${\displaystyle a=i^{k}\prod _{m}{p_{m}}^{\nu _{m}},\quad b=i^{n}\prod _{m}{p_{m}}^{\mu _{m}},}$

where the primes *p <sub>m</sub>* are pairwise non associated, and the exponents *μ <sub>m</sub>* non-associated, a greatest common divisor is

${\displaystyle \prod _{m}{p_{m}}^{\lambda _{m}},}$

with

${\displaystyle \lambda _{m}=\min(\nu _{m},\mu _{m}).}$

Unfortunately, except in simple cases, the prime factorization is difficult to compute, and [Euclidean algorithm](https://en.wikipedia.org/wiki/Euclidean_algorithm "Euclidean algorithm") leads to a much easier (and faster) computation. This algorithm consists of replacing of the input (*a*, *b*) by (*b*, *r*), where *r* is the remainder of the Euclidean division of *a* by *b*, and repeating this operation until getting a zero remainder, that is a pair (*d*, 0). This process terminates, because, at each step, the norm of the second Gaussian integer decreases. The resulting *d* is a greatest common divisor, because (at each step) *b* and *r* = *a* − *bq* have the same divisors as *a* and *b*, and thus the same greatest common divisor.

This method of computation works always, but is not as simple as for integers because Euclidean division is more complicated. Therefore, a third method is often preferred for hand-written computations. It consists in remarking that the norm *N* (*d*) of the greatest common divisor of *a* and *b* is a common divisor of *N* (*a*), *N* (*b*), and *N* (*a* + *b*). When the greatest common divisor *D* of these three integers has few factors, then it is easy to test, for common divisor, all Gaussian integers with a norm dividing *D*.

For example, if *a* = 5 + 3 *i*, and *b* = 2 − 8 *i*, one has *N* (*a*) = 34, *N* (*b*) = 68, and *N* (*a* + *b*) = 74. As the greatest common divisor of the three norms is 2, the greatest common divisor of *a* and *b* has 1 or 2 as a norm. As a gaussian integer of norm 2 is necessarily associated to 1 + *i*, and as 1 + *i* divides *a* and *b*, then the greatest common divisor is 1 + *i*.

If *b* is replaced by its conjugate *b* = 2 + 8 *i*, then the greatest common divisor of the three norms is 34, the norm of *a*, thus one may guess that the greatest common divisor is *a*, that is, that *a* | *b*. In fact, one has 2 + 8 *i* = (5 + 3 *i*)(1 + *i*).

## Congruences and residue classes

Given a Gaussian integer *z* <sub>0</sub>, called a *modulus*, two Gaussian integers *z* <sub>1</sub>,*z* <sub>2</sub> are *congruent modulo* *z* <sub>0</sub>, if their difference is a multiple of *z* <sub>0</sub>, that is if there exists a Gaussian integer *q* such that *z* <sub>1</sub> − *z* <sub>2</sub> = *qz* <sub>0</sub>. In other words, two Gaussian integers are congruent modulo *z* <sub>0</sub>, if their difference belongs to the [ideal](https://en.wikipedia.org/wiki/Ideal_(ring_theory) "Ideal (ring theory)") generated by *z* <sub>0</sub>. This is denoted as *z* <sub>1</sub> ≡ *z* <sub>2</sub> (mod *z* <sub>0</sub>).

The congruence modulo *z* <sub>0</sub> is an [equivalence relation](https://en.wikipedia.org/wiki/Equivalence_relation "Equivalence relation") (also called a [congruence relation](https://en.wikipedia.org/wiki/Congruence_relation "Congruence relation")), which defines a [partition](https://en.wikipedia.org/wiki/Partition_of_a_set "Partition of a set") of the Gaussian integers into [equivalence classes](https://en.wikipedia.org/wiki/Equivalence_class "Equivalence class"), called here [congruence classes](https://en.wikipedia.org/wiki/Congruence_class "Congruence class") or *residue classes*. The set of the residue classes is usually denoted **Z** \[*i*\]/ *z* <sub>0</sub> **Z** \[*i*\], or **Z** \[*i*\]/⟨ *z* <sub>0</sub> ⟩, or simply **Z** \[*i*\]/ *z* <sub>0</sub>.

The residue class of a Gaussian integer *a* is the set

${\displaystyle {\bar {a}}:=\left\{z\in \mathbf {Z} [i]\mid z\equiv a{\pmod {z_{0}}}\right\}}$

of all Gaussian integers that are congruent to *a*. It follows that *a* = *b* [if and only if](https://en.wikipedia.org/wiki/If_and_only_if "If and only if") *a* ≡ *b* (mod *z* <sub>0</sub>).

Addition and multiplication are compatible with congruences. This means that *a* <sub>1</sub> ≡ *b* <sub>1</sub> (mod *z* <sub>0</sub>) and *a* <sub>2</sub> ≡ *b* <sub>2</sub> (mod *z* <sub>0</sub>) imply *a* <sub>1</sub> + *a* <sub>2</sub> ≡ *b* <sub>1</sub> + *b* <sub>2</sub> (mod *z* <sub>0</sub>) and *a* <sub>1</sub> *a* <sub>2</sub> ≡ *b* <sub>1</sub> *b* <sub>2</sub> (mod *z* <sub>0</sub>). This defines well-defined [operations](https://en.wikipedia.org/wiki/Operation_(mathematics) "Operation (mathematics)") (that is independent of the choice of representatives) on the residue classes:

${\displaystyle {\bar {a}}+{\bar {b}}:={\overline {a+b}}\quad {\text{and}}\quad {\bar {a}}\cdot {\bar {b}}:={\overline {ab}}.}$

With these operations, the residue classes form a [commutative ring](https://en.wikipedia.org/wiki/Commutative_ring "Commutative ring"), the [quotient ring](https://en.wikipedia.org/wiki/Quotient_ring "Quotient ring") of the Gaussian integers by the ideal generated by *z* <sub>0</sub>, which is also traditionally called the *residue class ring modulo* *z* <sub>0</sub> (for more details, see [Quotient ring](https://en.wikipedia.org/wiki/Quotient_ring "Quotient ring")).

### Examples

- There are exactly two residue classes for the modulus 1 + *i*, namely 0 = {0, ±2, ±4,…,±1 ± *i*, ±3 ± *i*,…} (all multiples of 1 + *i*), and 1 = {±1, ±3, ±5,…, ± *i*, ±2 ± *i*,…}, which form a checkerboard pattern in the complex plane. These two classes form thus a ring with two elements, which is, in fact, a [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)"), the unique (up to an isomorphism) field with two elements, and may thus be identified with the [integers modulo 2](https://en.wikipedia.org/wiki/Modular_arithmetic "Modular arithmetic"). These two classes may be considered as a generalization of the partition of integers into even and odd integers. Thus one may speak of *even* and *odd* Gaussian integers (Gauss divided further even Gaussian integers into *even*, that is divisible by 2, and *half-even*).
- For the modulus 2 there are four residue classes, namely 0, 1, *i*, 1 + *i*. These form a ring with four elements, in which *x* = − *x* for every *x*. Thus this ring is not [isomorphic](https://en.wikipedia.org/wiki/Isomorphic "Isomorphic") with the ring of integers modulo 4, another ring with four elements. One has 1 + *i* <sup>2</sup> = 0, and thus this ring is not the [finite field](https://en.wikipedia.org/wiki/Finite_field "Finite field") with four elements, nor the [direct product](https://en.wikipedia.org/wiki/Direct_product "Direct product") of two copies of the ring of integers modulo 2.
- For the modulus 2 + 2i = (*i* − 1) <sup>3</sup> there are eight residue classes, namely 0, ±1, ± *i*, 1 ± *i*, 2, whereof four contain only even Gaussian integers and four contain only odd Gaussian integers.

### Describing residue classes

![](https://en.wikipedia.org/wiki/File:Gauss-Restklassen-wiki.png)

All 13 residue classes with their minimal residues (blue dots) in the square Q 00 (light green background) for the modulus z 0 = 3 + 2 i. One residue class with = 2 − 4 ≡ − (mod ) is highlighted with yellow/orange dots.

Given a modulus *z* <sub>0</sub>, all elements of a residue class have the same remainder for the Euclidean division by *z* <sub>0</sub>, provided one uses the division with unique quotient and remainder, which is described [above](#unique_remainder). Thus enumerating the residue classes is equivalent with enumerating the possible remainders. This can be done geometrically in the following way.

In the [complex plane](https://en.wikipedia.org/wiki/Complex_plane "Complex plane"), one may consider a [square grid](https://en.wikipedia.org/wiki/Square_grid "Square grid"), whose squares are delimited by the two lines

${\displaystyle {\begin{aligned}V_{s}&=\left\{\left.z_{0}\left(s-{\tfrac {1}{2}}+ix\right)\right\vert x\in \mathbf {R} \right\}\quad {\text{and}}\\H_{t}&=\left\{\left.z_{0}\left(x+i\left(t-{\tfrac {1}{2}}\right)\right)\right\vert x\in \mathbf {R} \right\},\end{aligned}}}$

with *s* and *t* integers (blue lines in the figure). These divide the plane in [semi-open](https://en.wikipedia.org/wiki/Semi-open_interval "Semi-open interval") squares (where *m* and *n* are integers)

${\displaystyle Q_{mn}=\left\{(s+it)z_{0}\left\vert s\in \left[m-{\tfrac {1}{2}},m+{\tfrac {1}{2}}\right),t\in \left[n-{\tfrac {1}{2}},n+{\tfrac {1}{2}}\right)\right.\right\}.}$

The semi-open intervals that occur in the definition of *Q <sub>mn</sub>* have been chosen in order that every complex number belong to exactly one square; that is, the squares *Q <sub>mn</sub>* form a [partition](https://en.wikipedia.org/wiki/Partition_(set_theory) "Partition (set theory)") of the complex plane. One has

${\displaystyle Q_{mn}=(m+in)z_{0}+Q_{00}=\left\{(m+in)z_{0}+z\mid z\in Q_{00}\right\}.}$

This implies that every Gaussian integer is congruent modulo *z* <sub>0</sub> to a unique Gaussian integer in *Q* <sub>00</sub> (the green square in the figure), which is its remainder for the division by *z* <sub>0</sub>. In other words, every residue class contains exactly one element in *Q* <sub>00</sub>.

The Gaussian integers in *Q* <sub>00</sub> (or in its [boundary](https://en.wikipedia.org/wiki/Boundary_(topology) "Boundary (topology)")) are sometimes called *minimal residues* because their norm are not greater than the norm of any other Gaussian integer in the same residue class (Gauss called them *absolutely smallest residues*).

From this one can deduce by geometrical considerations, that the number of residue classes modulo a Gaussian integer *z* <sub>0</sub> = *a* + *bi* equals its norm *N* (*z* <sub>0</sub>) = *a* <sup>2</sup> + *b* <sup>2</sup> (see below for a proof; similarly, for integers, the number of residue classes modulo *n* is its absolute value | *n* |).

**Proof**

The relation *Q <sub>mn</sub>* = (*m* + *in*) *z* <sub>0</sub> + *Q* <sub>00</sub> means that all *Q <sub>mn</sub>* are obtained from *Q* <sub>00</sub> by [translating](https://en.wikipedia.org/wiki/Translation_(geometry) "Translation (geometry)") it by a Gaussian integer. This implies that all *Q <sub>mn</sub>* have the same area *N* = *N* (*z* <sub>0</sub>), and contain the same number *n <sub>g</sub>* of Gaussian integers.

Generally, the number of grid points (here the Gaussian integers) in an arbitrary square with the area *A* is *A* + *Θ* (√ *A*) (see [Big theta](https://en.wikipedia.org/wiki/Big_theta "Big theta") for the notation). If one considers a big square consisting of *k* × *k* squares *Q <sub>mn</sub>*, then it contains *k* <sup>2</sup> *N* + *O* (*k* √ *N*) grid points. It follows *k* <sup>2</sup> *n <sub>g</sub>* = *k* <sup>2</sup> *N* + *Θ* (*k* √ *N*), and thus *n <sub>g</sub>* = *N* + *Θ* (⁠√ *N* *k* ⁠), after a division by *k* <sup>2</sup>. Taking the limit when *k* tends to the infinity gives *n <sub>g</sub>* = *N* = *N* (*z* <sub>0</sub>).

### Residue class fields

The residue class ring modulo a Gaussian integer *z* <sub>0</sub> is a [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)") if and only if ${\displaystyle z_{0}}$ is a Gaussian prime.

If *z* <sub>0</sub> is a decomposed prime or the ramified prime 1 + *i* (that is, if its norm *N* (*z* <sub>0</sub>) is a prime number, which is either 2 or a prime congruent to 1 modulo 4), then the residue class field has a prime number of elements (that is, *N* (*z* <sub>0</sub>)). It is thus [isomorphic](https://en.wikipedia.org/wiki/Isomorphic "Isomorphic") to the field of the integers modulo *N* (*z* <sub>0</sub>).

If, on the other hand, *z* <sub>0</sub> is an inert prime (that is, *N* (*z* <sub>0</sub>) = *p* <sup>2</sup> is the square of a prime number, which is congruent to 3 modulo 4), then the residue class field has *p* <sup>2</sup> elements, and it is an [extension](https://en.wikipedia.org/wiki/Field_extension "Field extension") of degree 2 (unique, up to an isomorphism) of the [prime field](https://en.wikipedia.org/wiki/Prime_field "Prime field") with *p* elements (the integers modulo *p*).

## Primitive residue class group and Euler's totient function

Many theorems (and their proofs) for moduli of integers can be directly transferred to moduli of Gaussian integers, if one replaces the absolute value of the modulus by the norm. This holds especially for the *primitive residue class group* (also called [multiplicative group of integers modulo *n*](https://en.wikipedia.org/wiki/Multiplicative_group_of_integers_modulo_n "Multiplicative group of integers modulo n")) and [Euler's totient function](https://en.wikipedia.org/wiki/Euler's_totient_function "Euler's totient function"). The primitive residue class group of a modulus *z* is defined as the subset of its residue classes, which contains all residue classes *a* that are coprime to *z*, i.e. (*a*,*z*) = 1. Obviously, this system builds a [multiplicative group](https://en.wikipedia.org/wiki/Multiplicative_group "Multiplicative group"). The number of its elements shall be denoted by *ϕ* (*z*) (analogously to Euler's totient function *φ* (*n*) for integers *n*).

For Gaussian primes it immediately follows that *ϕ* (*p*) = | *p* | <sup>2</sup> − 1 and for arbitrary composite Gaussian integers

${\displaystyle z=i^{k}\prod _{m}{p_{m}}^{\nu _{m}}}$

[Euler's product formula](https://en.wikipedia.org/wiki/Euler's_totient_function "Euler's totient function") can be derived as

${\displaystyle \phi (z)=\prod _{m\,(\nu _{m}>0)}{\bigl |}{p_{m}}^{\nu _{m}}{\bigr |}^{2}\left(1-{\frac {1}{|p_{m}|{}^{2}}}\right)=|z|^{2}\prod _{p_{m}|z}\left(1-{\frac {1}{|p_{m}|{}^{2}}}\right)}$

where the product is to build over all prime divisors *p <sub>m</sub>* of *z* (with *ν <sub>m</sub>* > 0). Also the important [theorem of Euler](https://en.wikipedia.org/wiki/Euler's_theorem "Euler's theorem") can be directly transferred:

For all *a* with (*a*,*z*) = 1, it holds that *a* <sup><i>ϕ</i> (<i>z</i>)</sup> ≡ 1 (mod *z*).

## Historical background

The ring of Gaussian integers was introduced by [Carl Friedrich Gauss](https://en.wikipedia.org/wiki/Carl_Friedrich_Gauss "Carl Friedrich Gauss") in his second monograph on [quartic reciprocity](https://en.wikipedia.org/wiki/Quartic_reciprocity "Quartic reciprocity") (1832).[^7] The theorem of [quadratic reciprocity](https://en.wikipedia.org/wiki/Quadratic_reciprocity "Quadratic reciprocity") (which he had first succeeded in proving in 1796) relates the solvability of the congruence *x* <sup>2</sup> ≡ *q* (mod *p*) to that of *x* <sup>2</sup> ≡ *p* (mod *q*). Similarly, cubic reciprocity relates the solvability of *x* <sup>3</sup> ≡ *q* (mod *p*) to that of *x* <sup>3</sup> ≡ *p* (mod *q*), and biquadratic (or quartic) reciprocity is a relation between *x* <sup>4</sup> ≡ *q* (mod *p*) and *x* <sup>4</sup> ≡ *p* (mod *q*). Gauss discovered that the law of biquadratic reciprocity and its supplements were more easily stated and proved as statements about "whole complex numbers" (i.e. the Gaussian integers) than they are as statements about ordinary whole numbers (i.e. the integers).

In a footnote he notes that the [Eisenstein integers](https://en.wikipedia.org/wiki/Eisenstein_integer "Eisenstein integer") are the natural domain for stating and proving results on [cubic reciprocity](https://en.wikipedia.org/wiki/Cubic_reciprocity "Cubic reciprocity") and indicates that similar extensions of the integers are the appropriate domains for studying higher reciprocity laws.

This paper not only introduced the Gaussian integers and proved they are a unique factorization domain, it also introduced the terms norm, unit, primary, and associate, which are now standard in algebraic number theory.

## Unsolved problems

![](https://en.wikipedia.org/wiki/File:Gauss-primes-768x768.png)

The distribution of the small Gaussian primes in the complex plane

Most of the unsolved problems are related to distribution of Gaussian primes in the plane.

- [Gauss's circle problem](https://en.wikipedia.org/wiki/Gauss's_circle_problem "Gauss's circle problem") does not deal with the Gaussian integers per se, but instead asks for the number of [integer lattice points](https://en.wikipedia.org/wiki/Integer_lattice_point "Integer lattice point") inside a circle of a given radius centered at the origin. This is equivalent to determining the number of Gaussian integers with norm less than a given value.

There are also conjectures and unsolved problems about the Gaussian primes. Two of them are:

- The real and imaginary axes have the infinite set of Gaussian primes 3, 7, 11, 19,... and their associates. Are there any other lines that have infinitely many Gaussian primes on them? In particular, are there infinitely many Gaussian primes of the form 1 + *ki*?[^8]
- Is it possible to walk to infinity using the Gaussian primes as stepping stones and taking steps of a uniformly bounded length? This is known as the [Gaussian moat](https://en.wikipedia.org/wiki/Gaussian_moat "Gaussian moat") problem; it was posed in 1962 by [Basil Gordon](https://en.wikipedia.org/wiki/Basil_Gordon "Basil Gordon") and remains unsolved.[^9] [^10]

[^1]: [Fraleigh (1976](#CITEREFFraleigh1976), p. 286)

[^2]: Stein, Robert G. "Exploring the Gaussian Integers". *The Two-Year College Mathematics Journal*. **7** (4): 4–10. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1080/00494925.1976.11974454](https://doi.org/10.1080%2F00494925.1976.11974454).

[^3]: [Fraleigh (1976](#CITEREFFraleigh1976), p. 289)

[^4]: [Fraleigh (1976](#CITEREFFraleigh1976), p. 288)

[^5]: [Fraleigh (1976](#CITEREFFraleigh1976), p. 287)

[^6]: [Gauss (1831](#CITEREFGauss1831), p. 546)

[^7]: [Kleiner (1998)](#CITEREFKleiner1998)

[^8]: Ribenboim, Ch.III.4.D Ch. 6.II, Ch. 6.IV (Hardy & Littlewood's conjecture E and F)

[^9]: Gethner, Ellen; [Wagon, Stan](https://en.wikipedia.org/wiki/Stan_Wagon "Stan Wagon"); Wick, Brian (1998). "A stroll through the Gaussian primes". *[The American Mathematical Monthly](https://en.wikipedia.org/wiki/The_American_Mathematical_Monthly "The American Mathematical Monthly")*. **105** (4): 327–337. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.2307/2589708](https://doi.org/10.2307%2F2589708). [JSTOR](https://en.wikipedia.org/wiki/JSTOR_(identifier) "JSTOR (identifier)") [2589708](https://www.jstor.org/stable/2589708). [MR](https://en.wikipedia.org/wiki/MR_(identifier) "MR (identifier)") [1614871](https://mathscinet.ams.org/mathscinet-getitem?mr=1614871). [Zbl](https://en.wikipedia.org/wiki/Zbl_(identifier) "Zbl (identifier)") [0946.11002](https://zbmath.org/?format=complete&q=an:0946.11002).

[^10]: [Guy, Richard K.](https://en.wikipedia.org/wiki/Richard_K._Guy "Richard K. Guy") (2004). *Unsolved problems in number theory* (3rd ed.). [Springer-Verlag](https://en.wikipedia.org/wiki/Springer-Verlag "Springer-Verlag"). pp. 55–57. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-387-20860-2](https://en.wikipedia.org/wiki/Special:BookSources/978-0-387-20860-2 "Special:BookSources/978-0-387-20860-2"). [Zbl](https://en.wikipedia.org/wiki/Zbl_(identifier) "Zbl (identifier)") [1058.11001](https://zbmath.org/?format=complete&q=an:1058.11001).
