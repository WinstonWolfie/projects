---
title: "Integral domain"
source: "https://en.wikipedia.org/wiki/Integral_domain"
author:
  - "[[Wikipedia]]"
published: 2001-12-31
created: 2026-08-27
description:
tags:
  - "clippings"
---

In [mathematics](https://en.wikipedia.org/wiki/Mathematics "Mathematics"), [[integral domain]] Integral domains are generalizations of the [ring](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)") of [integers](https://en.wikipedia.org/wiki/Integer "Integer") and provide a setting that is useful for studying [divisibility](https://en.wikipedia.org/wiki/Divisibility_(ring_theory) "Divisibility (ring theory)").

"Integral domain" is defined almost universally as above, but there is some variation. This article follows the convention that rings have a [multiplicative identity](https://en.wikipedia.org/wiki/Multiplicative_identity "Multiplicative identity"), generally denoted 1, but some authors do not follow this, by not requiring integral domains to have a multiplicative identity.[^4] [^5] Noncommutative integral domains are sometimes admitted.[^6] This article, however, follows the much more usual convention of reserving the term "integral domain" for the commutative case and using " [domain](https://en.wikipedia.org/wiki/Domain_(ring_theory) "Domain (ring theory)") " for the general case including noncommutative rings.

Some sources, notably [Lang](https://en.wikipedia.org/wiki/Serge_Lang "Serge Lang"), use the term **entire ring** for integral domain.[^7]

Some specific kinds of integral domains are given with the following chain of [class inclusions](https://en.wikipedia.org/wiki/Subclass_(set_theory) "Subclass (set theory)"):

**[rngs](https://en.wikipedia.org/wiki/Rng_(algebra) "Rng (algebra)")** ⊃ **[rings](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)")** ⊃ **[commutative rings](https://en.wikipedia.org/wiki/Commutative_ring "Commutative ring")** ⊃ **[integral domains](https://en.wikipedia.org/wiki/Integral_domain)** ⊃ **[integrally closed domains](https://en.wikipedia.org/wiki/Integrally_closed_domain "Integrally closed domain")** ⊃ **[GCD domains](https://en.wikipedia.org/wiki/GCD_domain "GCD domain")** ⊃ **[unique factorization domains](https://en.wikipedia.org/wiki/Unique_factorization_domain "Unique factorization domain")** ⊃ **[principal ideal domains](https://en.wikipedia.org/wiki/Principal_ideal_domain "Principal ideal domain")** ⊃ **[Euclidean domains](https://en.wikipedia.org/wiki/Euclidean_domain "Euclidean domain")** ⊃ **[fields](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)")** ⊃ **[algebraically closed fields](https://en.wikipedia.org/wiki/Algebraically_closed_field "Algebraically closed field")**

## Definition

An *integral domain* is a [nonzero](https://en.wikipedia.org/wiki/Zero_ring "Zero ring") [commutative ring](https://en.wikipedia.org/wiki/Commutative_ring "Commutative ring") in which the product of any two nonzero elements is nonzero. Equivalently:

[[integral domain]]

## Examples

- The archetypical example is the ring ${\displaystyle \mathbb {Z} }$ of all [integers](https://en.wikipedia.org/wiki/Integer "Integer").
- Every [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)") is an integral domain. For example, the field ${\displaystyle \mathbb {R} }$ of all [real numbers](https://en.wikipedia.org/wiki/Real_number "Real number") is an integral domain. Conversely, every [Artinian](https://en.wikipedia.org/wiki/Artinian_ring "Artinian ring") integral domain is a field. In particular, all finite integral domains are [finite fields](https://en.wikipedia.org/wiki/Finite_field "Finite field") (more generally, by [Wedderburn's little theorem](https://en.wikipedia.org/wiki/Wedderburn's_little_theorem "Wedderburn's little theorem"), finite [domains](https://en.wikipedia.org/wiki/Domain_(ring_theory) "Domain (ring theory)") are [finite fields](https://en.wikipedia.org/wiki/Finite_field "Finite field")). The ring of integers ${\displaystyle \mathbb {Z} }$ provides an example of a non-Artinian infinite integral domain that is not a field, possessing infinite descending sequences of ideals such as:
	${\displaystyle \mathbb {Z} \supset 2\mathbb {Z} \supset \cdots \supset 2^{n}\mathbb {Z} \supset 2^{n+1}\mathbb {Z} \supset \cdots }$
- Rings of [polynomials](https://en.wikipedia.org/wiki/Polynomial "Polynomial") are integral domains if the coefficients come from an integral domain. For instance, the ring ${\displaystyle \mathbb {Z} [x]}$ of all polynomials in one variable with integer coefficients is an integral domain; so is the ring ${\displaystyle \mathbb {C} [x_{1},\ldots ,x_{n}]}$ of all polynomials in *n* -variables with [complex](https://en.wikipedia.org/wiki/Complex_number "Complex number") coefficients.
- The previous example can be further exploited by taking quotients from prime ideals. For example, the ring ${\displaystyle \mathbb {C} [x,y]/(y^{2}-x(x-1)(x-2))}$ corresponding to a plane [elliptic curve](https://en.wikipedia.org/wiki/Elliptic_curve "Elliptic curve") is an integral domain. Integrality can be checked by showing ${\displaystyle y^{2}-x(x-1)(x-2)}$ is an [irreducible polynomial](https://en.wikipedia.org/wiki/Irreducible_polynomial "Irreducible polynomial").
- The ring ${\displaystyle \mathbb {Z} [x]/(x^{2}-n)\cong \mathbb {Z} [{\sqrt {n}}]}$ is an integral domain for any non-square integer ${\displaystyle n}$. If ${\displaystyle n>0}$, then this ring is always a subring of ${\displaystyle \mathbb {R} }$, otherwise, it is a subring of ${\displaystyle \mathbb {C} .}$
- The ring of [*p* -adic integers](https://en.wikipedia.org/wiki/P-adic_number "P-adic number") ${\displaystyle \mathbb {Z} _{p}}$ is an integral domain.
- The ring of [formal power series](https://en.wikipedia.org/wiki/Formal_power_series "Formal power series") of an integral domain is an integral domain.
- If ${\displaystyle U}$ is a [connected](https://en.wikipedia.org/wiki/Connectedness "Connectedness") [open subset](https://en.wikipedia.org/wiki/Open_subset "Open subset") of the [complex plane](https://en.wikipedia.org/wiki/Complex_number "Complex number") ${\displaystyle \mathbb {C} }$, then the ring ${\displaystyle {\mathcal {H}}(U)}$ consisting of all [holomorphic functions](https://en.wikipedia.org/wiki/Holomorphic_function "Holomorphic function") is an integral domain. The same is true for rings of [analytic functions](https://en.wikipedia.org/wiki/Analytic_function "Analytic function") on connected open subsets of analytic [manifolds](https://en.wikipedia.org/wiki/Manifold "Manifold").
- A [regular local ring](https://en.wikipedia.org/wiki/Regular_local_ring "Regular local ring") is an integral domain. In fact, a regular local ring is a [UFD](https://en.wikipedia.org/wiki/Unique_factorization_domain "Unique factorization domain").[^8] [^9]

## Non-examples

The following rings are *not* integral domains.

- The [zero ring](https://en.wikipedia.org/wiki/Zero_ring "Zero ring") (the ring in which ${\displaystyle 0=1}$), by definition.
- The quotient ring ${\displaystyle \mathbb {Z} /m\mathbb {Z} }$ when *m* is a [composite number](https://en.wikipedia.org/wiki/Composite_number "Composite number"). To show this, choose a proper factorization ${\displaystyle m=xy}$ (meaning that ${\displaystyle x}$ and ${\displaystyle y}$ are not equal to ${\displaystyle 1}$ or ${\displaystyle m}$). Then ${\displaystyle x\not \equiv 0{\bmod {m}}}$ and ${\displaystyle y\not \equiv 0{\bmod {m}}}$, but ${\displaystyle xy\equiv 0{\bmod {m}}}$.
- A [product](https://en.wikipedia.org/wiki/Product_ring "Product ring") of two nonzero commutative rings. In such a product ${\displaystyle R\times S}$, one has ${\displaystyle (1,0)\cdot (0,1)=(0,0)}$.
- The quotient ring ${\displaystyle \mathbb {Z} [x]/(x^{2}-n^{2})}$ for any ${\displaystyle n\in \mathbb {Z} }$. The images of ${\displaystyle x+n}$ and ${\displaystyle x-n}$ are nonzero, while their product is 0 in this ring.
- The [ring](https://en.wikipedia.org/wiki/Matrix_ring "Matrix ring") of *n* × *n* [matrices](https://en.wikipedia.org/wiki/Matrix_(mathematics) "Matrix (mathematics)") over any [nonzero ring](https://en.wikipedia.org/wiki/Zero_ring "Zero ring") when *n* ≥ 2. If ${\displaystyle M}$ and ${\displaystyle N}$ are matrices such that the image of ${\displaystyle N}$ is contained in the kernel of ${\displaystyle M}$, then ${\displaystyle MN=0}$. For example, this happens for ${\displaystyle M=N=({\begin{smallmatrix}0&1\\0&0\end{smallmatrix}})}$.
- The quotient ring ${\displaystyle k[x_{1},\ldots ,x_{n}]/(fg)}$ for any field ${\displaystyle k}$ and any non-constant polynomials ${\displaystyle f,g\in k[x_{1},\ldots ,x_{n}]}$. The images of *f* and *g* in this quotient ring are nonzero elements whose product is 0. This argument shows, equivalently, that ${\displaystyle (fg)}$ is not a [prime ideal](https://en.wikipedia.org/wiki/Prime_ideal "Prime ideal"). The geometric interpretation of this result is that the [zeros](https://en.wikipedia.org/wiki/Zero_of_a_function "Zero of a function") of *fg* form an [affine algebraic set](https://en.wikipedia.org/wiki/Affine_algebraic_set "Affine algebraic set") that is not irreducible (that is, not an [algebraic variety](https://en.wikipedia.org/wiki/Algebraic_variety "Algebraic variety")) in general. The only case where this algebraic set may be irreducible is when *fg* is a power of an [irreducible polynomial](https://en.wikipedia.org/wiki/Irreducible_polynomial "Irreducible polynomial"), which defines the same algebraic set.
- The ring of [continuous functions](https://en.wikipedia.org/wiki/Continuous_function "Continuous function") on the [unit interval](https://en.wikipedia.org/wiki/Unit_interval "Unit interval"). Consider the functions
	${\displaystyle f(x)={\begin{cases}1-2x&x\in \left[0,{\tfrac {1}{2}}\right]\\0&x\in \left[{\tfrac {1}{2}},1\right]\end{cases}}\qquad g(x)={\begin{cases}0&x\in \left[0,{\tfrac {1}{2}}\right]\\2x-1&x\in \left[{\tfrac {1}{2}},1\right]\end{cases}}}$

Neither ${\displaystyle f}$ nor ${\displaystyle g}$ is everywhere zero, but ${\displaystyle fg}$ is.

- The [tensor product](https://en.wikipedia.org/wiki/Tensor_product_of_algebras "Tensor product of algebras") ${\displaystyle \mathbb {C} \otimes _{\mathbb {R} }\mathbb {C} }$. This ring has two non-trivial [idempotents](https://en.wikipedia.org/wiki/Idempotent_(ring_theory) "Idempotent (ring theory)"), ${\displaystyle e_{1}={\tfrac {1}{2}}(1\otimes 1)-{\tfrac {1}{2}}(i\otimes i)}$ and ${\displaystyle e_{2}={\tfrac {1}{2}}(1\otimes 1)+{\tfrac {1}{2}}(i\otimes i)}$. They are orthogonal, meaning that ${\displaystyle e_{1}e_{2}=0}$, and hence ${\displaystyle \mathbb {C} \otimes _{\mathbb {R} }\mathbb {C} }$ is not a domain. In fact, there is an isomorphism ${\displaystyle \mathbb {C} \times \mathbb {C} \to \mathbb {C} \otimes _{\mathbb {R} }\mathbb {C} }$ defined by ${\displaystyle (z,w)\mapsto z\cdot e_{1}+w\cdot e_{2}}$. Its inverse is defined by ${\displaystyle z\otimes w\mapsto (zw,z{\overline {w}})}$. This example shows that a [fiber product](https://en.wikipedia.org/wiki/Fiber_product_of_schemes "Fiber product of schemes") of irreducible affine schemes need not be irreducible.

## Divisibility, prime elements, and irreducible elements

In this section, *R* is an integral domain.

Given elements *a* and *b* of *R*, one says that *a* *divides* *b*, or that *a* is a *[divisor](https://en.wikipedia.org/wiki/Divisibility_(ring_theory) "Divisibility (ring theory)")* of *b*, or that *b* is a *multiple* of *a*, if there exists an element *x* in *R* such that *ax* = *b*.

The *[units](https://en.wikipedia.org/wiki/Unit_(ring_theory) "Unit (ring theory)")* of *R* are the elements that divide 1; these are precisely the invertible elements in *R*. Units divide all other elements.

If *a* divides *b* and *b* divides *a*, then *a* and *b* are **associated elements** or **associates**.[^10] Equivalently, *a* and *b* are associates if *a* = *ub* for some [unit](https://en.wikipedia.org/wiki/Unit_(ring_theory) "Unit (ring theory)") *u*.

An *[irreducible element](https://en.wikipedia.org/wiki/Irreducible_element "Irreducible element")* is a nonzero non-unit that cannot be written as a product of two non-units.

A nonzero non-unit *p* is a *[prime element](https://en.wikipedia.org/wiki/Prime_element "Prime element")* if, whenever *p* divides a product *ab*, then *p* divides *a* or *p* divides *b*. Equivalently, an element *p* is prime if and only if the [principal ideal](https://en.wikipedia.org/wiki/Principal_ideal "Principal ideal") (*p*) is a nonzero [prime ideal](https://en.wikipedia.org/wiki/Prime_ideal "Prime ideal").

Both notions of irreducible elements and prime elements generalize the ordinary definition of [prime numbers](https://en.wikipedia.org/wiki/Prime_number "Prime number") in the ring ${\displaystyle \mathbb {Z} ,}$ if one considers as prime the negative primes.

Every prime element is irreducible. The converse is not true in general: for example, in the [quadratic integer](https://en.wikipedia.org/wiki/Quadratic_integer "Quadratic integer") ring ${\displaystyle \mathbb {Z} \left[{\sqrt {-5}}\right]}$ the element 3 is irreducible (if it factored nontrivially, the factors would each have to have norm 3, but there are no norm 3 elements since ${\displaystyle a^{2}+5b^{2}=3}$ has no integer solutions), but not prime (since 3 divides ${\displaystyle \left(2+{\sqrt {-5}}\right)\left(2-{\sqrt {-5}}\right)}$ without dividing either factor). In a unique factorization domain (or more generally, a [GCD domain](https://en.wikipedia.org/wiki/GCD_domain "GCD domain")), an irreducible element is a prime element.

While [unique factorization](https://en.wikipedia.org/wiki/Fundamental_theorem_of_arithmetic "Fundamental theorem of arithmetic") does not hold in ${\displaystyle \mathbb {Z} \left[{\sqrt {-5}}\right]}$, there is unique factorization of [ideals](https://en.wikipedia.org/wiki/Ideal_(ring_theory) "Ideal (ring theory)"). See [Lasker–Noether theorem](https://en.wikipedia.org/wiki/Lasker%E2%80%93Noether_theorem "Lasker–Noether theorem").

## Properties

- A commutative ring *R* is an integral domain if and only if the ideal (0) of *R* is a prime ideal.
- If *R* is a commutative ring and *P* is an [ideal](https://en.wikipedia.org/wiki/Ideal_(ring_theory) "Ideal (ring theory)") in *R*, then the [quotient ring](https://en.wikipedia.org/wiki/Quotient_ring "Quotient ring") *R/P* is an integral domain if and only if *P* is a [prime ideal](https://en.wikipedia.org/wiki/Prime_ideal "Prime ideal").
- Let *R* be an integral domain. Then the [polynomial rings](https://en.wikipedia.org/wiki/Polynomial_ring "Polynomial ring") over *R* (in any number of indeterminates) are integral domains. This is in particular the case if *R* is a [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)").
- The cancellation property holds in any integral domain: for any *a*, *b*, and *c* in an integral domain, if *a* ≠ *0* and *ab* = *ac* then *b* = *c*. Another way to state this is that the function *x* ↦ *ax* is injective for any nonzero *a* in the domain.
- The cancellation property holds for ideals in any integral domain: if *xI* = *xJ*, then either *x* is zero or *I* = *J*.
- An integral domain is equal to the intersection of its [localizations](https://en.wikipedia.org/wiki/Localization_of_a_ring "Localization of a ring") at maximal ideals.
- An [inductive limit](https://en.wikipedia.org/wiki/Inductive_limit "Inductive limit") of integral domains is an integral domain.
- If *A*, *B* are integral domains over an algebraically closed field *k*, then *A* ⊗ <sub><i>k</i></sub> *B* is an integral domain. This is a consequence of [Hilbert's nullstellensatz](https://en.wikipedia.org/wiki/Hilbert's_nullstellensatz "Hilbert's nullstellensatz"),[^1] and, in algebraic geometry, it implies the statement that the coordinate ring of the product of two affine algebraic varieties over an algebraically closed field is again an integral domain.

## Field of fractions

The [field of fractions](https://en.wikipedia.org/wiki/Field_of_fractions "Field of fractions") *K* of an integral domain *R* is the set of fractions *a* / *b* with *a* and *b* in *R* and *b* ≠ 0 modulo an appropriate equivalence relation, equipped with the usual addition and multiplication operations. It is "the smallest field containing *R* " in the sense that there is an injective ring homomorphism *R* → *K* such that any injective ring homomorphism from *R* to a field factors through *K*. The field of fractions of the ring of integers ${\displaystyle \mathbb {Z} }$ is the field of [rational numbers](https://en.wikipedia.org/wiki/Rational_number "Rational number") ${\displaystyle \mathbb {Q} .}$ The field of fractions of a field is [isomorphic](https://en.wikipedia.org/wiki/Isomorphism "Isomorphism") to the field itself.

## Algebraic geometry

Integral domains are characterized by the condition that they are [reduced](https://en.wikipedia.org/wiki/Reduced_ring "Reduced ring") (that is *x* <sup>2</sup> = 0 implies *x* = 0) and [irreducible](https://en.wikipedia.org/wiki/Irreducible_ring "Irreducible ring") (that is there is only one [minimal prime ideal](https://en.wikipedia.org/wiki/Minimal_prime_ideal "Minimal prime ideal")). The former condition ensures that the [nilradical](https://en.wikipedia.org/wiki/Nilradical_of_a_ring "Nilradical of a ring") of the ring is zero, so that the intersection of all the ring's minimal primes is zero. The latter condition is that the ring have only one minimal prime. It follows that the unique minimal prime ideal of a reduced and irreducible ring is the zero ideal, so such rings are integral domains. The converse is clear: an integral domain has no nonzero nilpotent elements, and the zero ideal is the unique minimal prime ideal.

This translates, in [algebraic geometry](https://en.wikipedia.org/wiki/Algebraic_geometry "Algebraic geometry"), into the fact that the [coordinate ring](https://en.wikipedia.org/wiki/Coordinate_ring "Coordinate ring") of an [affine algebraic set](https://en.wikipedia.org/wiki/Affine_algebraic_set "Affine algebraic set") is an integral domain if and only if the algebraic set is an [algebraic variety](https://en.wikipedia.org/wiki/Algebraic_variety "Algebraic variety").

More generally, a commutative ring is an integral domain if and only if its [spectrum](https://en.wikipedia.org/wiki/Spectrum_of_a_ring "Spectrum of a ring") is an [integral](https://en.wikipedia.org/wiki/Integral_scheme "Integral scheme") [affine scheme](https://en.wikipedia.org/wiki/Affine_scheme "Affine scheme").

## Characteristic and homomorphisms

The [characteristic](https://en.wikipedia.org/wiki/Characteristic_(algebra) "Characteristic (algebra)") of an integral domain is either 0 or a [prime number](https://en.wikipedia.org/wiki/Prime_number "Prime number").

If *R* is an integral domain of prime characteristic *p*, then the [Frobenius endomorphism](https://en.wikipedia.org/wiki/Frobenius_endomorphism "Frobenius endomorphism") *x* ↦ *x* <sup><i>p</i></sup> is [injective](https://en.wikipedia.org/wiki/Injective "Injective").

[^1]: Proof: First assume *A* is finitely generated as a *k* -algebra and pick a *k* -basis ${\displaystyle g_{i}}$ of *B*. Suppose ${\textstyle \sum f_{i}\otimes g_{i}\sum h_{j}\otimes g_{j}=0}$ (only finitely many ${\displaystyle f_{i},h_{j}}$ are nonzero). For each maximal ideal ${\displaystyle {\mathfrak {m}}}$ of *A*, consider the ring homomorphism ${\displaystyle A\otimes _{k}B\to A/{\mathfrak {m}}\otimes _{k}B=k\otimes _{k}B\simeq B}$. Then the image is ${\textstyle \sum {\overline {f_{i}}}g_{i}\sum {\overline {h_{i}}}g_{i}=0}$ and thus either ${\textstyle \sum {\overline {f_{i}}}g_{i}=0}$ or ${\textstyle \sum {\overline {h_{i}}}g_{i}=0}$ and, by linear independence, ${\displaystyle {\overline {f_{i}}}=0}$ for all ${\displaystyle i}$ or ${\displaystyle {\overline {h_{i}}}=0}$ for all ${\displaystyle i}$. Since ${\displaystyle {\mathfrak {m}}}$ is arbitrary, we have ${\textstyle (\sum f_{i}A)(\sum h_{i}A)\subset \operatorname {Jac} (A)=}$ the intersection of all maximal ideals ${\displaystyle =(0)}$ where the last equality is by the Nullstellensatz. Since ${\displaystyle (0)}$ is a prime ideal, this implies either ${\textstyle \sum f_{i}A}$ or ${\textstyle \sum h_{i}A}$ is the zero ideal; i.e., either ${\displaystyle f_{i}}$ are all zero or ${\displaystyle h_{i}}$ are all zero. Finally, *A* is an inductive limit of finitely generated *k* -algebras that are integral domains and thus, using the previous property, ${\displaystyle A\otimes _{k}B=\varinjlim A_{i}\otimes _{k}B}$ is an integral domain. ${\displaystyle \square }$

[^2]: [Bourbaki 1998](#CITEREFBourbaki1998), p. 116

[^3]: [Dummit & Foote 2004](#CITEREFDummitFoote2004), p. 228

[^4]: [van der Waerden 1966](#CITEREFvan_der_Waerden1966), p. 36

[^5]: [Herstein 1964](#CITEREFHerstein1964), pp. 88–90

[^6]: [McConnell & Robson](#CITEREFMcConnellRobson)

[^7]: [Lang 1993](#CITEREFLang1993), pp. 91–92

[^8]: [Auslander & Buchsbaum 1959](#CITEREFAuslanderBuchsbaum1959)

[^9]: [Nagata 1958](#CITEREFNagata1958)

[^10]: [Durbin 1993](#CITEREFDurbin1993), p. 224, "Elements *a* and *b* of \[an integral domain\] are called *associates* if *a* | *b* and *b* | *a*."
