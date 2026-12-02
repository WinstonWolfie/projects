---
title: "Domain (ring theory)"
source: "https://en.wikipedia.org/wiki/Domain_(ring_theory)"
author:
  - "[[Wikipedia]]"
published: 2004-02-25
created: 2026-08-27
description:
tags:
  - "clippings"
---

In [algebra](https://en.wikipedia.org/wiki/Algebra "Algebra"), [[domain]][^1] [^2] Mathematical literature contains multiple variants of the definition of "domain".[^3]

[[domain]]

- A *finite* domain is automatically a [finite field](https://en.wikipedia.org/wiki/Finite_field "Finite field"), by [Wedderburn's little theorem](https://en.wikipedia.org/wiki/Wedderburn's_little_theorem "Wedderburn's little theorem").
[[domain]]
- The set of all [Lipschitz quaternions](https://en.wikipedia.org/wiki/Lipschitz_quaternion "Lipschitz quaternion"), that is, quaternions of the form ${\displaystyle a+bi+cj+dk}$ where *a*, *b*, *c*, *d* are integers, is a noncommutative subring of the quaternions, hence a noncommutative domain.
- Similarly, the set of all [Hurwitz quaternions](https://en.wikipedia.org/wiki/Hurwitz_quaternion "Hurwitz quaternion"), that is, quaternions of the form ${\displaystyle a+bi+cj+dk}$ where *a*, *b*, *c*, *d* are either all integers or all [half-integers](https://en.wikipedia.org/wiki/Half-integers "Half-integers"), is a noncommutative domain.
- A [matrix ring](https://en.wikipedia.org/wiki/Matrix_ring "Matrix ring") M <sub><i>n</i></sub> (*R*) for *n* ≥ 2 is never a domain: if *R* is nonzero, such a matrix ring has nonzero zero divisors and even [nilpotent](https://en.wikipedia.org/wiki/Nilpotent "Nilpotent") elements other than 0. For example, the square of the [matrix unit](https://en.wikipedia.org/wiki/Matrix_unit "Matrix unit") *E* <sub>12</sub> is 0.
- The [tensor algebra](https://en.wikipedia.org/wiki/Tensor_algebra "Tensor algebra") of a [vector space](https://en.wikipedia.org/wiki/Vector_space "Vector space"), or equivalently, the algebra of polynomials in noncommuting variables over a field, ${\displaystyle \mathbb {K} \langle x_{1},\ldots ,x_{n}\rangle ,}$ is a domain. This may be proved using an ordering on the noncommutative monomials.
- If *R* is a domain and *S* is an [Ore extension](https://en.wikipedia.org/wiki/Ore_extension "Ore extension") of *R* then *S* is a domain.
- The [Weyl algebra](https://en.wikipedia.org/wiki/Weyl_algebra "Weyl algebra") is a noncommutative domain.
- The [universal enveloping algebra](https://en.wikipedia.org/wiki/Universal_enveloping_algebra "Universal enveloping algebra") of any [Lie algebra](https://en.wikipedia.org/wiki/Lie_algebra "Lie algebra") over a field is a domain. The proof uses the standard filtration on the universal enveloping algebra and the [Poincaré–Birkhoff–Witt theorem](https://en.wikipedia.org/wiki/Poincar%C3%A9%E2%80%93Birkhoff%E2%80%93Witt_theorem "Poincaré–Birkhoff–Witt theorem").

## Group rings and the zero divisor problem

Suppose that *G* is a [group](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)") and *K* is a [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)"). Is the [group ring](https://en.wikipedia.org/wiki/Group_ring "Group ring") *R* = *K* \[*G*\] a domain? The identity

${\displaystyle (1-g)(1+g+\cdots +g^{n-1})=1-g^{n},}$

shows that an element *g* of finite [order](https://en.wikipedia.org/wiki/Order_(group_theory) "Order (group theory)") *n* > 1 induces a zero divisor 1 − *g* in *R*. The **zero divisor problem** asks whether this is the only obstruction; in other words,

Given a [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)") *K* and a [torsion-free group](https://en.wikipedia.org/wiki/Torsion-free_group "Torsion-free group") *G*, is it true that *K* \[*G*\] contains no zero divisors?

No counterexamples are known, but the problem remains open in general (as of 2017).

For many special classes of groups, the answer is affirmative. Farkas and Snider proved in 1976 that if *G* is a torsion-free [polycyclic-by-finite](https://en.wikipedia.org/wiki/Polycyclic_group "Polycyclic group") group and char *K* = 0 then the group ring *K* \[*G*\] is a domain. Later (1980) Cliff removed the restriction on the characteristic of the field. In 1988, Kropholler, Linnell and Moody generalized these results to the case of torsion-free [solvable](https://en.wikipedia.org/wiki/Solvable_group "Solvable group") and solvable-by-finite groups. Earlier (1965) work of [Michel Lazard](https://en.wikipedia.org/wiki/Michel_Lazard "Michel Lazard"), whose importance was not appreciated by the specialists in the field for about 20 years, had dealt with the case where *K* is the ring of [p-adic integers](https://en.wikipedia.org/wiki/P-adic_integers "P-adic integers") and *G* is the *p* th [congruence subgroup](https://en.wikipedia.org/wiki/Congruence_subgroup "Congruence subgroup") of GL(*n*, **Z**).

## Spectrum of an integral domain

Zero divisors have a topological interpretation, at least in the case of commutative rings: a ring *R* is an integral domain if and only if it is [reduced](https://en.wikipedia.org/wiki/Reduced_ring "Reduced ring") and its [spectrum](https://en.wikipedia.org/wiki/Spectrum_of_a_ring "Spectrum of a ring") Spec *R* is an [irreducible topological space](https://en.wikipedia.org/wiki/Irreducible_topological_space "Irreducible topological space"). The first property is often considered to encode some infinitesimal information, whereas the second one is more geometric.

An example: the ring *k* \[*x*, *y*\]/(*xy*), where *k* is a field, is not a domain, since the images of *x* and *y* in this ring are zero divisors. Geometrically, this corresponds to the fact that the spectrum of this ring, which is the union of the lines *x* = 0 and *y* = 0, is not irreducible. Indeed, these two lines are its irreducible components.

[^1]: Lam (2001), p. 3

[^2]: Rowen (1994), p. 99.

[^3]: Some authors also consider the [zero ring](https://en.wikipedia.org/wiki/Zero_ring "Zero ring") to be a domain: see Polcino M. & Sehgal (2002), p. 65. Some authors apply the term "domain" also to [rngs](https://en.wikipedia.org/wiki/Rng_(mathematics) "Rng (mathematics)") with the zero-product property; such authors consider *n* **Z** to be a domain for each positive integer *n*: see Lanski (2005), p. 343. But integral domains are always required to be nonzero and to have a 1.
