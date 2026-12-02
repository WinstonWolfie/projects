---
title: "Irreducible polynomial"
source: "https://en.wikipedia.org/wiki/Irreducible_polynomial"
author:
  - "[[Wikipedia]]"
published: 2003-02-26
created: 2026-09-22
description:
tags:
  - "clippings"
---

In [mathematics](https://en.wikipedia.org/wiki/Mathematics "Mathematics"), an **irreducible polynomial** is, roughly speaking, a [polynomial](https://en.wikipedia.org/wiki/Polynomial "Polynomial") that cannot be [factored](https://en.wikipedia.org/wiki/Factored "Factored") into the product of two [non-constant polynomials](https://en.wikipedia.org/wiki/Constant_polynomial "Constant polynomial"). The property of irreducibility depends on the nature of the [coefficients](https://en.wikipedia.org/wiki/Coefficient "Coefficient") that are accepted for the possible factors, that is, the [ring](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)") to which the [coefficients](https://en.wikipedia.org/wiki/Coefficient "Coefficient") of the polynomial and its possible factors are supposed to belong. For example, [[irreducible polynomial]]

Polynomial irreducibility can be considered for polynomials with coefficients in an [integral domain](https://en.wikipedia.org/wiki/Integral_domain "Integral domain"), and there are two common definitions. Most often, a polynomial over an integral domain R is said to be *irreducible* if it is not the product of two polynomials that have their coefficients in R, and that are not [unit](https://en.wikipedia.org/wiki/Unit_(ring_theory) "Unit (ring theory)") in R. Equivalently, for this definition, an irreducible polynomial is an [irreducible element](https://en.wikipedia.org/wiki/Irreducible_element "Irreducible element") in a ring of polynomials over R. If R is a field, the two definitions of irreducibility are equivalent. For the second definition, a polynomial is irreducible if it cannot be factored into polynomials with coefficients in the same domain that both have a positive degree. Equivalently, a polynomial is irreducible if it is irreducible over the [field of fractions](https://en.wikipedia.org/wiki/Field_of_fractions "Field of fractions") of the integral domain. For example, the polynomial ${\displaystyle 2(x^{2}-2)\in \mathbb {Z} [x]}$ is irreducible for the second definition, and not for the first one. On the other hand, ${\displaystyle x^{2}-2}$ is irreducible in ${\displaystyle \mathbb {Z} [x]}$ for the two definitions, while it is reducible in ${\displaystyle \mathbb {R} [x].}$

A polynomial that is irreducible over any field containing the coefficients is [absolutely irreducible](https://en.wikipedia.org/wiki/Absolutely_irreducible "Absolutely irreducible"). By the [fundamental theorem of algebra](https://en.wikipedia.org/wiki/Fundamental_theorem_of_algebra "Fundamental theorem of algebra"), a [univariate polynomial](https://en.wikipedia.org/wiki/Univariate_polynomial "Univariate polynomial") is absolutely irreducible if and only if its degree is one. On the other hand, with several [indeterminates](https://en.wikipedia.org/wiki/Indeterminate_(variable) "Indeterminate (variable)"), there are absolutely irreducible polynomials of any degree, such as ${\displaystyle x^{2}+y^{n}-1,}$ for any positive integer *n*.

A polynomial that is not irreducible is sometimes said to be a **reducible polynomial**.[^1] [^2]

Irreducible polynomials appear naturally in the study of [polynomial factorization](https://en.wikipedia.org/wiki/Polynomial_factorization "Polynomial factorization") and [algebraic field extensions](https://en.wikipedia.org/wiki/Algebraic_field_extension "Algebraic field extension").

It is helpful to compare irreducible polynomials to [prime numbers](https://en.wikipedia.org/wiki/Prime_number "Prime number"): prime numbers (together with the corresponding negative numbers of equal magnitude) are the irreducible [integers](https://en.wikipedia.org/wiki/Integer "Integer"). They exhibit many of the general properties of the concept of "irreducibility" that equally apply to irreducible polynomials, such as the essentially unique factorization into prime or irreducible factors. When the coefficient ring is a field or other [unique factorization domain](https://en.wikipedia.org/wiki/Unique_factorization_domain "Unique factorization domain"), an irreducible polynomial is also called a **prime polynomial**, because it generates a [prime ideal](https://en.wikipedia.org/wiki/Prime_ideal "Prime ideal").

## Definition

If *F* is a field, a non-constant polynomial is **irreducible over *F*** if its coefficients belong to *F* and it cannot be factored into the product of two non-constant polynomials with coefficients in *F*.

A polynomial with integer coefficients, or, more generally, with coefficients in a [unique factorization domain](https://en.wikipedia.org/wiki/Unique_factorization_domain "Unique factorization domain") *R*, is sometimes said to be *irreducible* (or *irreducible over R*) if it is an [irreducible element](https://en.wikipedia.org/wiki/Irreducible_element "Irreducible element") of the [polynomial ring](https://en.wikipedia.org/wiki/Polynomial_ring "Polynomial ring"), that is, it is not [invertible](https://en.wikipedia.org/wiki/Unit_(ring_theory) "Unit (ring theory)"), not zero, and cannot be factored into the product of two non-invertible polynomials with coefficients in *R*. This definition generalizes the definition given for the case of coefficients in a field, because, over a field, the non-constant polynomials are exactly the polynomials that are non-invertible and non-zero.

Another definition is frequently used, saying that a polynomial is *irreducible over R* if it is irreducible over the [field of fractions](https://en.wikipedia.org/wiki/Field_of_fractions "Field of fractions") of *R* (the field of [rational numbers](https://en.wikipedia.org/wiki/Rational_number "Rational number"), if *R* is the integers). This second definition is not used in this article. The equivalence of the two definitions depends on *R*.

[[irreducible polynomial]]

## Over the complex numbers

Over the [complex field](https://en.wikipedia.org/wiki/Complex_field "Complex field"), and, more generally, over an [algebraically closed field](https://en.wikipedia.org/wiki/Algebraically_closed_field "Algebraically closed field"), a [univariate polynomial](https://en.wikipedia.org/wiki/Univariate_polynomial "Univariate polynomial") is irreducible if and only if its [degree](https://en.wikipedia.org/wiki/Degree_of_a_polynomial "Degree of a polynomial") is one. This fact is known as the [fundamental theorem of algebra](https://en.wikipedia.org/wiki/Fundamental_theorem_of_algebra "Fundamental theorem of algebra") in the case of the complex numbers and, in general, as the condition of being algebraically closed.

It follows that every nonconstant univariate polynomial can be factored as

${\displaystyle a\left(x-z_{1}\right)\cdots \left(x-z_{n}\right)}$

where ${\displaystyle n}$ is the degree, ${\displaystyle a}$ is the leading coefficient and ${\displaystyle z_{1},\dots ,z_{n}}$ are the zeros of the polynomial (not necessarily distinct, and not necessarily having explicit [algebraic expressions](https://en.wikipedia.org/wiki/Algebraic_expression "Algebraic expression")).

There are irreducible [multivariate polynomials](https://en.wikipedia.org/wiki/Multivariate_polynomial "Multivariate polynomial") of every degree over the complex numbers. For example, the polynomial

${\displaystyle x^{n}+y^{n}-1,}$

which defines a [Fermat curve](https://en.wikipedia.org/wiki/Fermat_curve "Fermat curve"), is irreducible for every positive *n*.

## Over the reals

Over the [field of reals](https://en.wikipedia.org/wiki/Real_number "Real number"), the [degree](https://en.wikipedia.org/wiki/Degree_of_a_polynomial "Degree of a polynomial") of an irreducible univariate polynomial is either one or two. More precisely, the irreducible polynomials are the polynomials of degree one and the [quadratic polynomials](https://en.wikipedia.org/wiki/Quadratic_polynomial "Quadratic polynomial") ${\displaystyle ax^{2}+bx+c}$ that have a negative [discriminant](https://en.wikipedia.org/wiki/Discriminant "Discriminant") ${\displaystyle b^{2}-4ac.}$ It follows that every non-constant univariate polynomial can be factored as a product of polynomials of degree at most two. For example, ${\displaystyle x^{4}+1}$ factors over the real numbers as ${\displaystyle \left(x^{2}+{\sqrt {2}}x+1\right)\left(x^{2}-{\sqrt {2}}x+1\right),}$ and it cannot be factored further, as both factors have a negative discriminant: ${\displaystyle \left(\pm {\sqrt {2}}\right)^{2}-4=-2<0.}$

## Unique factorization property

Every polynomial over a field *F* may be factored into a product of a non-zero constant and a finite number of irreducible (over *F*) polynomials. This decomposition is unique [up to](https://en.wikipedia.org/wiki/Up_to "Up to") the order of the factors and the multiplication of the factors by non-zero constants whose product is 1.

Over a [unique factorization domain](https://en.wikipedia.org/wiki/Unique_factorization_domain "Unique factorization domain") the same theorem is true, but is more accurately formulated by using the notion of primitive polynomial. A [primitive polynomial](https://en.wikipedia.org/wiki/Primitive_polynomial_(ring_theory) "Primitive polynomial (ring theory)") is a polynomial over a unique factorization domain, such that 1 is a [greatest common divisor](https://en.wikipedia.org/wiki/Greatest_common_divisor "Greatest common divisor") of its coefficients.

Let *F* be a unique factorization domain. A non-constant irreducible polynomial over *F* is primitive. A primitive polynomial over *F* is irreducible over *F* if and only if it is irreducible over the [field of fractions](https://en.wikipedia.org/wiki/Field_of_fractions "Field of fractions") of *F*. Every polynomial over *F* may be decomposed into the product of a non-zero constant and a finite number of non-constant irreducible primitive polynomials. The non-zero constant may itself be decomposed into the product of a [unit](https://en.wikipedia.org/wiki/Unit_(ring_theory) "Unit (ring theory)") of *F* and a finite number of [irreducible elements](https://en.wikipedia.org/wiki/Irreducible_element "Irreducible element") of *F*. Both factorizations are unique up to the order of the factors and the multiplication of the factors by a unit of *F*.

This is this theorem which motivates that the definition of *irreducible polynomial over a unique factorization domain* often supposes that the polynomial is non-constant.

All [algorithms](https://en.wikipedia.org/wiki/Algorithm "Algorithm") which are presently [implemented](https://en.wikipedia.org/wiki/Implementation#Computer_science "Implementation") for factoring polynomials over the [integers](https://en.wikipedia.org/wiki/Integer "Integer") and over the [rational numbers](https://en.wikipedia.org/wiki/Rational_number "Rational number") use this result (see [Factorization of polynomials](https://en.wikipedia.org/wiki/Factorization_of_polynomials "Factorization of polynomials")).

## Over the integers and finite fields

The irreducibility of a polynomial over the integers ${\displaystyle \mathbb {Z} }$ is related to that over the field ${\displaystyle \mathbb {F} _{p}}$ of ${\displaystyle p}$ elements (for a prime ${\displaystyle p}$). In particular, if a univariate polynomial *f* over ${\displaystyle \mathbb {Z} }$ is irreducible over ${\displaystyle \mathbb {F} _{p}}$ for some prime ${\displaystyle p}$ that does not divide the leading coefficient of *f* (the coefficient of the highest power of the variable), then *f* is irreducible over ${\displaystyle \mathbb {Z} }$ (that is, it is not the product of two non-constant polynomials with integer coefficients). [Eisenstein's criterion](https://en.wikipedia.org/wiki/Eisenstein's_criterion "Eisenstein's criterion") is a variant of this property where irreducibility over ${\displaystyle p^{2}}$ is also involved.

The converse, however, is not true: there are polynomials of arbitrarily large degree that are irreducible over the integers and reducible over every finite field.[^3] A simple example of such a polynomial is ${\displaystyle x^{4}+1.}$

The relationship between irreducibility over the integers and irreducibility modulo *p* is deeper than the previous result: to date, all implemented algorithms for factorization and irreducibility over the integers and over the rational numbers use the factorization over finite fields as a [subroutine](https://en.wikipedia.org/wiki/Subroutine "Subroutine").

The number of degree *n* irreducible [monic polynomials](https://en.wikipedia.org/wiki/Monic_polynomial "Monic polynomial") over a field ${\displaystyle \mathbb {F} _{q}}$ for *q* a prime power is given by [Moreau's necklace-counting function](https://en.wikipedia.org/wiki/Necklace_polynomial "Necklace polynomial"):[^4] [^5]

${\displaystyle M(q,n)={\frac {1}{n}}\sum _{d\mid n}\mu (d)q^{\frac {n}{d}},}$

where *μ* is the [Möbius function](https://en.wikipedia.org/wiki/M%C3%B6bius_function "Möbius function"). For *q* = 2, such polynomials are commonly used to generate [pseudorandom binary sequences](https://en.wikipedia.org/wiki/Pseudorandom_binary_sequence "Pseudorandom binary sequence").

In some sense, almost all polynomials with coefficients zero or one are irreducible over the integers. More precisely, if a version of the [Riemann hypothesis](https://en.wikipedia.org/wiki/Riemann_hypothesis "Riemann hypothesis") for [Dedekind zeta functions](https://en.wikipedia.org/wiki/Dedekind_zeta_function "Dedekind zeta function") is assumed, the probability of being irreducible over the integers for a polynomial with [random](https://en.wikipedia.org/wiki/Independent_and_identically_distributed_random_variables "Independent and identically distributed random variables") coefficients in {0, 1} tends to one when the degree increases.[^6] [^7]

## Algorithms

The unique factorization property of polynomials does not mean that the factorization of a given polynomial may always be computed. Even the irreducibility of a polynomial may not always be proved by a computation: there are fields over which no [algorithm](https://en.wikipedia.org/wiki/Algorithm "Algorithm") can exist for [deciding](https://en.wikipedia.org/wiki/Decision_procedure "Decision procedure") the irreducibility of arbitrary polynomials.[^8]

Algorithms for factoring polynomials and deciding irreducibility are known and implemented in [computer algebra systems](https://en.wikipedia.org/wiki/Computer_algebra_system "Computer algebra system") for polynomials over the integers, the rational numbers, [finite fields](https://en.wikipedia.org/wiki/Finite_field "Finite field") and [finitely generated field extension](https://en.wikipedia.org/wiki/Finitely_generated_field_extension "Finitely generated field extension") of these fields. All these algorithms use the algorithms for [factorization of polynomials over finite fields](https://en.wikipedia.org/wiki/Factorization_of_polynomials_over_finite_fields "Factorization of polynomials over finite fields").

## Field extension

The notions of irreducible polynomial and of [algebraic field extension](https://en.wikipedia.org/wiki/Algebraic_field_extension "Algebraic field extension") are strongly related, in the following way.

Let *x* be an element of an [extension](https://en.wikipedia.org/wiki/Field_extension "Field extension") *L* of a field *K*. This element is said to be *algebraic* if it is a [root](https://en.wikipedia.org/wiki/Zero_of_a_function "Zero of a function") of a nonzero polynomial with coefficients in *K*. Among the polynomials of which *x* is a root, there is exactly one which is [monic](https://en.wikipedia.org/wiki/Monic_polynomial "Monic polynomial") and of minimal degree, called the [minimal polynomial](https://en.wikipedia.org/wiki/Minimal_polynomial_(field_theory) "Minimal polynomial (field theory)") of *x*. The minimal polynomial of an algebraic element *x* of *L* is irreducible, and is the unique monic irreducible polynomial of which *x* is a root. The minimal polynomial of *x* divides every polynomial which has *x* as a root (this is [Abel's irreducibility theorem](https://en.wikipedia.org/wiki/Abel's_irreducibility_theorem "Abel's irreducibility theorem")).

Conversely, if ${\displaystyle P(X)\in K[X]}$ is a univariate polynomial over a field *K*, let ${\displaystyle L=K[X]/P(X)}$ be the [quotient ring](https://en.wikipedia.org/wiki/Quotient_ring "Quotient ring") of the polynomial ring ${\displaystyle K[X]}$ by the [ideal generated](https://en.wikipedia.org/wiki/Ideal_(ring_theory)#Ideal_generated_by_a_set "Ideal (ring theory)") by *P*. Then *L* is a field if and only if *P* is irreducible over *K*. In this case, if *x* is the image of *X* in *L*, the minimal polynomial of *x* is the quotient of *P* by its [leading coefficient](https://en.wikipedia.org/wiki/Leading_coefficient "Leading coefficient").

An example of the above is the standard definition of the [complex numbers](https://en.wikipedia.org/wiki/Complex_number "Complex number") as ${\displaystyle \mathbb {C} =\mathbb {R} [X]\;/\left(X^{2}+1\right).}$

If a polynomial *P* has an irreducible factor *Q* over *K*, which has a degree greater than one, one may apply to *Q* the preceding construction of an algebraic extension, to get an extension in which *P* has at least one more root than in *K*. Iterating this construction, one gets eventually a field over which *P* factors into linear factors. This field, unique [up to](https://en.wikipedia.org/wiki/Up_to "Up to") a [field isomorphism](https://en.wikipedia.org/wiki/Ring_isomorphism "Ring isomorphism"), is called the [splitting field](https://en.wikipedia.org/wiki/Splitting_field "Splitting field") of *P*.

## Over an integral domain

If *R* is an [integral domain](https://en.wikipedia.org/wiki/Integral_domain "Integral domain"), an element *f* of *R* that is neither zero nor a unit is called [irreducible](https://en.wikipedia.org/wiki/Irreducible_element "Irreducible element") if there are no non-units *g* and *h* with *f* = *gh*. One can show that every [prime element](https://en.wikipedia.org/wiki/Prime_element "Prime element") is irreducible;[^9] the converse is not true in general but holds in [unique factorization domains](https://en.wikipedia.org/wiki/Unique_factorization_domain "Unique factorization domain"). The [polynomial ring](https://en.wikipedia.org/wiki/Polynomial_ring "Polynomial ring") *F* \[*x*\] over a field *F* (or any unique-factorization domain) is again a unique factorization domain. Inductively, this means that the polynomial ring in *n* indeterminates (over a ring *R*) is a unique factorization domain if the same is true for *R*.

[^1]: [Gallian 2012](#CITEREFGallian2012), p. 311

[^2]: [Mac Lane & Birkhoff 1999](#CITEREFMac_LaneBirkhoff1999) do not explicitly define "reducible", but they use it in several places. For example: "For the present, we note only that any reducible quadratic or cubic polynomial must have a linear factor." (p. 268).

[^3]: David Dummit; Richard Foote (2004). "ch. 9, Proposition 12". [*Abstract Algebra*](https://archive.org/details/abstractalgebra00dumm_304). Wiley. p. [309](https://archive.org/details/abstractalgebra00dumm_304/page/n322). [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [0-471-43334-9](https://en.wikipedia.org/wiki/Special:BookSources/0-471-43334-9 "Special:BookSources/0-471-43334-9").

[^4]: [Jacobson, Nathan](https://en.wikipedia.org/wiki/Nathan_Jacobson "Nathan Jacobson") (1985). "4.13 Finite Fields". [*Basic Algebra I*](http://www.math.toronto.edu/~ila/Jacobson-Basic_algebra_I%20(1).pdf) (PDF). New York: W. H. Freeman and Company. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [0-7167-1480-9](https://en.wikipedia.org/wiki/Special:BookSources/0-7167-1480-9 "Special:BookSources/0-7167-1480-9").

[^5]: Chebolu, Sunil; Mináč, Ján (2011). ["Counting Irreducible Polynomials over Finite Fields Using the Inclusion-Exclusion Principle"](https://web.archive.org/web/20240418170601/https://maa.org/sites/default/files/Chebolu11739.pdf) (PDF). *Mathematics Magazine*. **84** (5): 369–371. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.4169/math.mag.84.5.369](https://doi.org/10.4169%2Fmath.mag.84.5.369). Archived from [the original](https://www.maa.org/sites/default/files/Chebolu11739.pdf) (PDF) on 2024-04-18. Retrieved 2023-04-03.

[^6]: Breuillard, Emmanuel; Varjú, Péter P. (2018). ["Irreducibility of random polynomials of large degree"](https://doi.org/10.4310%2FACTA.2019.v223.n2.a1). *Acta Mathematica*. **223** (2): 195–249. [arXiv](https://en.wikipedia.org/wiki/ArXiv_(identifier) "ArXiv (identifier)"):[1810.13360](https://arxiv.org/abs/1810.13360). [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.4310/ACTA.2019.v223.n2.a1](https://doi.org/10.4310%2FACTA.2019.v223.n2.a1). [S2CID](https://en.wikipedia.org/wiki/S2CID_(identifier) "S2CID (identifier)") [119173838](https://api.semanticscholar.org/CorpusID:119173838).

[^7]: Hartnett, Kevin (10 December 2018). ["In the Universe of Equations, Virtually All Are Prime"](https://www.quantamagazine.org/in-the-universe-of-equations-virtually-all-are-prime-20181210/). *Quanta Magazine*. Retrieved 2019-01-13.

[^8]: [Fröhlich, A.](https://en.wikipedia.org/wiki/Albrecht_Fr%C3%B6hlich "Albrecht Fröhlich"); Shepherson, J.C. (1955), "On the factorisation of polynomials in a finite number of steps", *Mathematische Zeitschrift*, **62** (1): 331–4, [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1007/BF01180640](https://doi.org/10.1007%2FBF01180640), [ISSN](https://en.wikipedia.org/wiki/ISSN_(identifier) "ISSN (identifier)") [0025-5874](https://search.worldcat.org/issn/0025-5874), [S2CID](https://en.wikipedia.org/wiki/S2CID_(identifier) "S2CID (identifier)") [119955899](https://api.semanticscholar.org/CorpusID:119955899)

[^9]: Consider *p* a prime that is reducible: *p* = *ab*. Then *p* | *ab* ⇒ *p* | *a* or *p* | *b*. Say *p* | *a* ⇒ *a* = *pc*, then we have: *p* = *ab* = *pcb* ⇒ *p* (1 − *cb*) = 0. Because *R* is a domain, we have *cb* = 1. So *b* is a unit, and *p* is irreducible.
