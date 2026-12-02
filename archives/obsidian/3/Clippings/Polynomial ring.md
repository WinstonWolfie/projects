---
title: "Polynomial ring"
source: "https://en.wikipedia.org/wiki/Polynomial_ring"
author:
  - "[[Wikipedia]]"
published: 2003-11-20
created: 2026-08-27
description:
tags:
  - "clippings"
---

In [mathematics](https://en.wikipedia.org/wiki/Mathematics "Mathematics"), especially in the field of [algebra](https://en.wikipedia.org/wiki/Algebra "Algebra"), [[polynomial ring]]

Often, the term "polynomial ring" refers implicitly to the special case of a polynomial ring in one indeterminate over a field. The importance of such polynomial rings relies on the high number of properties that they have in common with the ring of the [integers](https://en.wikipedia.org/wiki/Integer#Algebraic_properties "Integer").

Polynomial rings occur and are often fundamental in many parts of mathematics such as [number theory](https://en.wikipedia.org/wiki/Number_theory "Number theory"), [commutative algebra](https://en.wikipedia.org/wiki/Commutative_algebra "Commutative algebra"), and [algebraic geometry](https://en.wikipedia.org/wiki/Algebraic_geometry "Algebraic geometry"). In [ring theory](https://en.wikipedia.org/wiki/Ring_theory "Ring theory"), many classes of rings, such as [unique factorization domains](https://en.wikipedia.org/wiki/Unique_factorization_domain "Unique factorization domain"), [regular rings](https://en.wikipedia.org/wiki/Regular_ring "Regular ring"), [group rings](https://en.wikipedia.org/wiki/Group_ring "Group ring"), [rings of formal power series](https://en.wikipedia.org/wiki/Formal_power_series "Formal power series"), [Ore polynomials](https://en.wikipedia.org/wiki/Ore_polynomial "Ore polynomial"), [graded rings](https://en.wikipedia.org/wiki/Graded_ring "Graded ring"), have been introduced for generalizing some properties of polynomial rings.

A closely related notion is that of the [ring of polynomial functions](https://en.wikipedia.org/wiki/Ring_of_polynomial_functions "Ring of polynomial functions") on a [vector space](https://en.wikipedia.org/wiki/Vector_space "Vector space"), and, more generally, [ring of regular functions](https://en.wikipedia.org/wiki/Ring_of_regular_functions "Ring of regular functions") on an [algebraic variety](https://en.wikipedia.org/wiki/Algebraic_variety "Algebraic variety").

[[polynomial ring]] The symbol *X* is called an indeterminate [^2] or variable.[^3] (The term of "variable" comes from the terminology of [polynomial functions](https://en.wikipedia.org/wiki/Polynomial_function "Polynomial function"). However, here, X has no value (other than itself), and cannot vary, being a *constant* in the polynomial ring.)

Two polynomials are equal when the corresponding coefficients of each *X* <sup><i>k</i></sup> are equal.

One can think of the ring *K* \[*X*\] as arising from *K* by adding one new element *X* that is external to *K*, commutes with all elements of *K*, and has no other specific properties. This can be used for an equivalent definition of polynomial rings.

The polynomial ring in *X* over *K* is equipped with an addition, a multiplication and a [scalar multiplication](https://en.wikipedia.org/wiki/Scalar_multiplication "Scalar multiplication") that make it a [commutative algebra](https://en.wikipedia.org/wiki/Commutative_algebra_(structure) "Commutative algebra (structure)"). These operations are defined according to the ordinary rules for manipulating algebraic expressions. Specifically, if

${\displaystyle p=p_{0}+p_{1}X+p_{2}X^{2}+\cdots +p_{m}X^{m},}$

and

${\displaystyle q=q_{0}+q_{1}X+q_{2}X^{2}+\cdots +q_{n}X^{n},}$

then

${\displaystyle p+q=r_{0}+r_{1}X+r_{2}X^{2}+\cdots +r_{k}X^{k},}$

and

${\displaystyle pq=s_{0}+s_{1}X+s_{2}X^{2}+\cdots +s_{l}X^{l},}$

where *k* = max(*m*, *n*), *l* = *m* + *n*,

${\displaystyle r_{i}=p_{i}+q_{i}}$

and

${\displaystyle s_{i}=p_{0}q_{i}+p_{1}q_{i-1}+\cdots +p_{i}q_{0}.}$

In these formulas, the polynomials *p* and *q* are extended by adding "dummy terms" with zero coefficients, so that all *p* <sub><i>i</i></sub> and *q* <sub><i>i</i></sub> that appear in the formulas are defined. Specifically, if *m* < *n*, then *p* <sub><i>i</i></sub> = 0 for *m* < *i* ≤ *n*.

The scalar multiplication is the special case of the multiplication where *p* = *p* <sub>0</sub> is reduced to its *constant term* (the term that is independent of *X*); that is

${\displaystyle p_{0}\left(q_{0}+q_{1}X+\dots +q_{n}X^{n}\right)=p_{0}q_{0}+\left(p_{0}q_{1}\right)X+\cdots +\left(p_{0}q_{n}\right)X^{n}}$

It is straightforward to verify that these three operations satisfy the axioms of a commutative algebra over K. Therefore, polynomial rings are also called *polynomial algebras*.

Another equivalent definition is often preferred, although less intuitive, because it is easier to make it completely rigorous, which consists in defining a polynomial as an infinite [sequence](https://en.wikipedia.org/wiki/Sequence "Sequence") (*p* <sub>0</sub>, *p* <sub>1</sub>, *p* <sub>2</sub>, …) of elements of *K*, having the property that only a finite number of the elements are nonzero, or equivalently, a sequence for which there is some *m* so that *p* <sub><i>n</i></sub> = 0 for *n* > *m*. In this case, *p* <sub>0</sub> and X are considered as alternate notations for the sequences (*p* <sub>0</sub>, 0, 0, …) and (0, 1, 0, 0, …), respectively. A straightforward use of the operation rules shows that the expression

${\displaystyle p_{0}+p_{1}X+p_{2}X^{2}+\cdots +p_{m}X^{m}}$

is then an alternate notation for the sequence

(*p* <sub>0</sub>, *p* <sub>1</sub>, *p* <sub>2</sub>, …, *p* <sub><i>m</i></sub>, 0, 0, …).

### Terminology

Let

${\displaystyle p=p_{0}+p_{1}X+p_{2}X^{2}+\cdots +p_{m-1}X^{m-1}+p_{m}X^{m},}$

be a nonzero polynomial with ${\displaystyle p_{m}\neq 0}$.

- The *constant term* of *p* is ${\displaystyle p_{0}.}$ It is zero in the case of the zero polynomial.
- The *degree* of *p*, written deg(*p*), is the largest number *k* such that the coefficient of *X* <sup><i>k</i></sup> is not zero.[^4]
- The *leading coefficient* of *p* is ${\displaystyle p_{m}.}$ [^5]
- In the special case of the zero polynomial, all of whose coefficients are zero, the leading coefficient is undefined, and the degree has been variously left undefined,[^6] defined to be −1,[^7] or defined to be a −∞.[^8]
- A *constant polynomial* is either the zero polynomial, or a polynomial of degree zero.
- A nonzero polynomial is [monic](https://en.wikipedia.org/wiki/Monic_polynomial "Monic polynomial") if its leading coefficient is ${\displaystyle 1.}$

Given two polynomials p and q, if the degree of the zero polynomial is defined to be ${\displaystyle -\infty ,}$ one has

${\displaystyle \deg(p+q)\leq \max(\deg(p),\deg(q)),}$

and, over a [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)"), or more generally an [integral domain](https://en.wikipedia.org/wiki/Integral_domain "Integral domain"),[^9]

${\displaystyle \deg(pq)=\deg(p)+\deg(q).}$

It follows immediately that, if *K* is an integral domain, then so is *K* \[*X*\].[^10]

It follows also that, if *K* is an integral domain, a polynomial is a [unit](https://en.wikipedia.org/wiki/Unit_(ring_theory) "Unit (ring theory)") (that is, it has a [multiplicative inverse](https://en.wikipedia.org/wiki/Multiplicative_inverse "Multiplicative inverse")) [if and only if](https://en.wikipedia.org/wiki/If_and_only_if "If and only if") it is constant and is a unit in K.

Two polynomials are [associated](https://en.wikipedia.org/wiki/Associated_element "Associated element") if either one is the product of the other by a unit.

Over a field, every nonzero polynomial is associated to a unique monic polynomial.

Given two polynomials, p and q, one says that p *divides* q, p is a *divisor* of q, or q is a multiple of p, if there is a polynomial r such that *q* = *pr*.

A polynomial is [irreducible](https://en.wikipedia.org/wiki/Irreducible_polynomial "Irreducible polynomial") if it is not the product of two non-constant polynomials, or equivalently, if its divisors are either constant polynomials or have the same degree.

### Polynomial evaluation

Let K be a field or, more generally, a [commutative ring](https://en.wikipedia.org/wiki/Commutative_ring "Commutative ring"), and R a ring containing K. For any polynomial P in *K* \[*X*\] and any element a in R, the substitution of X with a in P defines an element of *R*, which is [denoted](https://en.wikipedia.org/wiki/Polynomial_notation "Polynomial notation") *P* (*a*). This element is obtained by carrying on in R after the substitution the operations indicated by the expression of the polynomial. This computation is called the **evaluation** of *P* at *a*. For example, if we have

${\displaystyle P=X^{2}-1,}$

we have

${\displaystyle {\begin{aligned}P(3)&=3^{2}-1=8,\\P(X^{2}+1)&=\left(X^{2}+1\right)^{2}-1=X^{4}+2X^{2}\end{aligned}}}$

(in the first example *R* = *K*, and in the second one *R* = *K* \[*X*\]). Substituting *X* for itself results in

${\displaystyle P=P(X),}$

explaining why the sentences "Let P be a polynomial" and "Let *P* (*X*) be a polynomial" are equivalent.

The *polynomial function* defined by a polynomial P is the function from K into K that is defined by ${\displaystyle x\mapsto P(x).}$ If K is an infinite field, two different polynomials define different polynomial functions, but this property is false for finite fields. For example, if K is a field with q elements, then the polynomials 0 and *X* <sup><i>q</i></sup> − *X* both define the zero function.

For every *a* in *R*, the evaluation at a, that is, the map ${\displaystyle P\mapsto P(a)}$ defines an [algebra homomorphism](https://en.wikipedia.org/wiki/Algebra_homomorphism "Algebra homomorphism") from *K* \[*X*\] to *R*, which is the unique homomorphism from *K* \[*X*\] to *R* that fixes K, and maps X to a. In other words, *K* \[*X*\] has the following [universal property](https://en.wikipedia.org/wiki/Universal_property "Universal property"):

For every ring R containing K, and every element a of R, there is a unique algebra homomorphism from *K* \[*X*\] to R that fixes K, and maps X to a.

As for all universal properties, this defines the pair (*K* \[*X*\], *X*) up to a unique isomorphism, and can therefore be taken as a definition of *K* \[*X*\].

The [image](https://en.wikipedia.org/wiki/Image_(mathematics) "Image (mathematics)") of the map ${\displaystyle P\mapsto P(a)}$, that is, the subset of R obtained by substituting a for X in elements of *K* \[*X*\], is denoted *K* \[*a*\] and called the [adjunction](https://en.wikipedia.org/wiki/Subring#Adjoining "Subring") of *a* to *K*.[^11] For example, ${\displaystyle \mathbb {Z} [{\sqrt {2}}]=\{P({\sqrt {2}})\mid P(X)\in \mathbb {Z} [X]\}}$, and the simplification rules for the powers of a square root imply ${\displaystyle \mathbb {Z} [{\sqrt {2}}]=\{a+b{\sqrt {2}}\mid a\in \mathbb {Z} ,b\in \mathbb {Z} \}.}$

## Univariate polynomials over a field

If K is a [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)"), the polynomial ring *K* \[*X*\] has many properties that are similar to those of the [ring](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)") of integers ${\displaystyle \mathbb {Z} .}$ Most of these similarities result from the similarity between the [long division of integers](https://en.wikipedia.org/wiki/Long_division "Long division") and the [long division of polynomials](https://en.wikipedia.org/wiki/Polynomial_long_division "Polynomial long division").

Most of the properties of *K* \[*X*\] that are listed in this section do not remain true if K is not a field, or if one considers polynomials in several indeterminates.

Like for integers, the [Euclidean division of polynomials](https://en.wikipedia.org/wiki/Euclidean_division_of_polynomials "Euclidean division of polynomials") has a property of uniqueness. That is, given two polynomials a and *b* ≠ 0 in *K* \[*X*\], there is a unique pair (*q*, *r*) of polynomials such that *a* = *bq* + *r*, and either *r* = 0 or deg(*r*) < deg(*b*). This makes *K* \[*X*\] a [Euclidean domain](https://en.wikipedia.org/wiki/Euclidean_domain "Euclidean domain"). However, most other Euclidean domains (except integers) do not have any property of uniqueness for the division nor an easy algorithm (such as long division) for computing the Euclidean division.

The Euclidean division is the basis of the [Euclidean algorithm for polynomials](https://en.wikipedia.org/wiki/Euclidean_algorithm_for_polynomials "Euclidean algorithm for polynomials") that computes a [polynomial greatest common divisor](https://en.wikipedia.org/wiki/Polynomial_greatest_common_divisor "Polynomial greatest common divisor") of two polynomials. Here, "greatest" means "having a maximal degree" or, equivalently, being maximal for the [preorder](https://en.wikipedia.org/wiki/Preorder "Preorder") defined by the degree. Given a greatest common divisor of two polynomials, the other greatest common divisors are obtained by multiplication by a nonzero constant (that is, all greatest common divisors of a and b are associated). In particular, two polynomials that are not both zero have a unique greatest common divisor that is monic (leading coefficient equal to 1).

The [extended Euclidean algorithm](https://en.wikipedia.org/wiki/Extended_Euclidean_algorithm "Extended Euclidean algorithm") allows computing (and proving) [Bézout's identity](https://en.wikipedia.org/wiki/B%C3%A9zout's_identity "Bézout's identity"). In the case of *K* \[*X*\], it may be stated as follows. Given two polynomials p and q of respective degrees m and n, if their monic greatest common divisor g has the degree d, then there is a unique pair (*a*, *b*) of polynomials such that

${\displaystyle ap+bq=g,}$

and

${\displaystyle \deg(a)\leq n-d,\quad \deg(b)<m-d.}$

(For making this true in the limiting case where *m* = *d* or *n* = *d*, one has to define as negative the degree of the zero polynomial. Moreover, the equality ${\displaystyle \deg(a)=n-d}$ can occur only if p and q are associated.) The uniqueness property is rather specific to *K* \[*X*\]. In the case of the integers the same property is true, if degrees are replaced by absolute values, but, for having uniqueness, one must require *a* > 0.

[Euclid's lemma](https://en.wikipedia.org/wiki/Euclid's_lemma "Euclid's lemma") applies to *K* \[*X*\]. That is, if a divides bc, and is [coprime](https://en.wikipedia.org/wiki/Coprime "Coprime") with b, then a divides c. Here, *coprime* means that the monic greatest common divisor is 1. *Proof:* By hypothesis and Bézout's identity, there are e, p, and q such that *ae* = *bc* and 1 = *ap* + *bq*. So ${\displaystyle c=c(ap+bq)=cap+aeq=a(cp+eq).}$

The [unique factorization](https://en.wikipedia.org/wiki/Unique_factorization "Unique factorization") property results from Euclid's lemma. In the case of integers, this is the [fundamental theorem of arithmetic](https://en.wikipedia.org/wiki/Fundamental_theorem_of_arithmetic "Fundamental theorem of arithmetic"). In the case of *K* \[*X*\], it may be stated as: *every non-constant polynomial can be expressed in a unique way as the product of a constant, and one or several irreducible monic polynomials; this decomposition is unique up to the order of the factors.* In other terms *K* \[*X*\] is a [unique factorization domain](https://en.wikipedia.org/wiki/Unique_factorization_domain "Unique factorization domain"). If K is the field of complex numbers, the [fundamental theorem of algebra](https://en.wikipedia.org/wiki/Fundamental_theorem_of_algebra "Fundamental theorem of algebra") asserts that a univariate polynomial is irreducible if and only if its degree is one. In this case the unique factorization property can be restated as: *every non-constant univariate polynomial over the complex numbers can be expressed in a unique way as the product of a constant, and one or several polynomials of the form* *X* − *r*; *this decomposition is unique up to the order of the factors.* For each factor, r is a [root](https://en.wikipedia.org/wiki/Root_of_a_function "Root of a function") of the polynomial, and the number of occurrences of a factor is the [multiplicity](https://en.wikipedia.org/wiki/Multiplicity_(mathematics) "Multiplicity (mathematics)") of the corresponding root.

### Derivation

The [(formal) derivative](https://en.wikipedia.org/wiki/Formal_derivative "Formal derivative") of the polynomial

${\displaystyle a_{0}+a_{1}X+a_{2}X^{2}+\cdots +a_{n}X^{n}}$

is the polynomial

${\displaystyle a_{1}+2a_{2}X+\cdots +na_{n}X^{n-1}.}$

In the case of polynomials with [real](https://en.wikipedia.org/wiki/Real_number "Real number") or [complex](https://en.wikipedia.org/wiki/Complex_number "Complex number") coefficients, this is the standard [derivative](https://en.wikipedia.org/wiki/Derivative "Derivative"). The above formula defines the derivative of a polynomial even if the coefficients belong to a ring on which no notion of [limit](https://en.wikipedia.org/wiki/Limit_(mathematics) "Limit (mathematics)") is defined. The derivative makes the polynomial ring a [differential algebra](https://en.wikipedia.org/wiki/Differential_algebra "Differential algebra").

The existence of the derivative is one of the main properties of a polynomial ring that is not shared with integers, and makes some computations easier on a polynomial ring than on integers.

#### Square-free factorization

A polynomial with coefficients in a field or integral domain is *square-free* if it does not have a [multiple root](https://en.wikipedia.org/wiki/Multiple_root "Multiple root") in the [algebraically closed field](https://en.wikipedia.org/wiki/Algebraically_closed_field "Algebraically closed field") containing its coefficients. In particular, a polynomial of degree n with real or complex coefficients is square-free if it has n distinct complex roots. Equivalently, a polynomial over a field is square-free if and only if the [greatest common divisor](https://en.wikipedia.org/wiki/Polynomial_greatest_common_divisor "Polynomial greatest common divisor") of the polynomial and its derivative is 1.

A *square-free factorization* of a polynomial is an expression for that polynomial as a product of powers of [pairwise relatively prime](https://en.wikipedia.org/wiki/Pairwise_relatively_prime "Pairwise relatively prime") square-free factors. Over the real numbers (or any other field of [characteristic 0](https://en.wikipedia.org/wiki/Characteristic_0 "Characteristic 0")), such a factorization can be computed efficiently by [Yun's algorithm](https://en.wikipedia.org/wiki/Yun's_algorithm "Yun's algorithm"). Less efficient algorithms are known for [square-free factorization of polynomials over finite fields](https://en.wikipedia.org/wiki/Factorization_of_polynomials_over_finite_fields#Square-free_factorization "Factorization of polynomials over finite fields").

#### Lagrange interpolation

Given a [finite set](https://en.wikipedia.org/wiki/Finite_set "Finite set") of ordered pairs ${\displaystyle (x_{j},y_{j})}$ with entries in a field and distinct values ${\displaystyle x_{j}}$, among the polynomials ${\displaystyle f(x)}$ that interpolate these points (so that ${\displaystyle f(x_{j})=y_{j}}$ for all ${\displaystyle j}$), there is a unique polynomial of smallest degree. This is the *Lagrange interpolation polynomial* ${\displaystyle L(x)}$. If there are ${\displaystyle k}$ ordered pairs, the degree of ${\displaystyle L(x)}$ is at most ${\displaystyle k-1}$. The polynomial ${\displaystyle L(x)}$ can be computed explicitly in terms of the input data ${\displaystyle (x_{j},y_{j})}$.

#### Polynomial decomposition

A *decomposition* of a polynomial is a way of expressing it as a [composition](https://en.wikipedia.org/wiki/Function_composition "Function composition") of other polynomials of degree larger than 1. A polynomial that cannot be decomposed is *indecomposable*. [Ritt's polynomial decomposition theorem](https://en.wikipedia.org/wiki/Ritt's_polynomial_decomposition_theorem "Ritt's polynomial decomposition theorem") asserts that if ${\displaystyle f=g_{1}\circ g_{2}\circ \cdots \circ g_{m}=h_{1}\circ h_{2}\circ \cdots \circ h_{n}}$ are two different decompositions of the polynomial ${\displaystyle f}$, then ${\displaystyle m=n}$ and the degrees of the indecomposables in one decomposition are the same as the degrees of the indecomposables in the other decomposition (though not necessarily in the same order).

### Factorization

Except for factorization, all previous properties of *K* \[*X*\] are [effective](https://en.wikipedia.org/wiki/Effective_proof "Effective proof"), since their proofs, as sketched above, are associated with [algorithms](https://en.wikipedia.org/wiki/Algorithm "Algorithm") for testing the property and computing the polynomials whose existence are asserted. Moreover these algorithms are efficient, as their [computational complexity](https://en.wikipedia.org/wiki/Computational_complexity "Computational complexity") is a [quadratic](https://en.wikipedia.org/wiki/Quadratic_time "Quadratic time") function of the input size.

The situation is completely different for factorization: the proof of the unique factorization does not give any hint for a method for factorizing. Already for the integers, there is no known algorithm running on a classical (non-quantum) computer for factorizing them in [polynomial time](https://en.wikipedia.org/wiki/Polynomial_time "Polynomial time"). This is the basis of the [RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem "RSA cryptosystem"), widely used for secure Internet communications.

In the case of *K* \[*X*\], the factors, and the methods for computing them, depend strongly on K. Over the complex numbers, the irreducible factors (those that cannot be factorized further) are all of degree one, while, over the real numbers, there are irreducible polynomials of degree 2, and, over the [rational numbers](https://en.wikipedia.org/wiki/Rational_number "Rational number"), there are irreducible polynomials of any degree. For example, the polynomial ${\displaystyle X^{4}-2}$ is irreducible over the rational numbers, but is factored as ${\displaystyle (X-{\sqrt[{4}]{2}})(X+{\sqrt[{4}]{2}})(X^{2}+{\sqrt {2}})}$ over the real numbers and as ${\displaystyle (X-{\sqrt[{4}]{2}})(X+{\sqrt[{4}]{2}})(X-i{\sqrt[{4}]{2}})(X+i{\sqrt[{4}]{2}})}$ over the complex numbers.

The existence of a factorization algorithm depends also on the ground field. In the case of the real or complex numbers, [Abel–Ruffini theorem](https://en.wikipedia.org/wiki/Abel%E2%80%93Ruffini_theorem "Abel–Ruffini theorem") shows that the roots of some polynomials, and thus the irreducible factors, cannot be computed exactly. Therefore, a factorization algorithm can compute only approximations of the factors. Various algorithms have been designed for computing such approximations, see [Root finding of polynomials](https://en.wikipedia.org/wiki/Root_finding_of_polynomials "Root finding of polynomials").

There is an example of a field *K* such that there exist exact algorithms for the arithmetic operations of *K*, but there cannot exist any algorithm for deciding whether a polynomial of the form ${\displaystyle X^{p}-a}$ is [irreducible](https://en.wikipedia.org/wiki/Irreducible_polynomial "Irreducible polynomial") or is a product of polynomials of lower degree.[^12]

On the other hand, over the rational numbers and over finite fields, the situation is better than for [integer factorization](https://en.wikipedia.org/wiki/Integer_factorization "Integer factorization"), as there are [factorization algorithms](https://en.wikipedia.org/wiki/Factorization_of_polynomials "Factorization of polynomials") that have a [polynomial complexity](https://en.wikipedia.org/wiki/Polynomial_complexity "Polynomial complexity"). They are implemented in most general purpose [computer algebra systems](https://en.wikipedia.org/wiki/Computer_algebra_system "Computer algebra system").

### Minimal polynomial

If *θ* is an element of an [associative K-algebra](https://en.wikipedia.org/wiki/Associative_algebra "Associative algebra") *L*, the [polynomial evaluation](#Polynomial_evaluation) at *θ* is the unique [algebra homomorphism](https://en.wikipedia.org/wiki/Algebra_homomorphism "Algebra homomorphism") *φ* from *K* \[*X*\] into *L* that maps *X* to *θ* and does not affect the elements of *K* itself (it is the [identity map](https://en.wikipedia.org/wiki/Identity_function "Identity function") on *K*). It consists of *substituting* *X* with *θ* in every polynomial. That is,

${\displaystyle \varphi \left(a_{m}X^{m}+a_{m-1}X^{m-1}+\cdots +a_{1}X+a_{0}\right)=a_{m}\theta ^{m}+a_{m-1}\theta ^{m-1}+\cdots +a_{1}\theta +a_{0}.}$

The image of this *evaluation homomorphism* is the subalgebra generated by θ, which is necessarily commutative. If *φ* is injective, the subalgebra generated by θ is isomorphic to *K* \[*X*\]. In this case, this subalgebra is often denoted by *K* \[*θ*\]. The notation ambiguity is generally harmless, because of the isomorphism.

If the evaluation homomorphism is not injective, this means that its [kernel](https://en.wikipedia.org/wiki/Kernel_(algebra) "Kernel (algebra)") is a nonzero [ideal](https://en.wikipedia.org/wiki/Ideal_(ring_theory) "Ideal (ring theory)"), consisting of all polynomials that become zero when X is substituted with θ. This ideal consists of all multiples of some monic polynomial, that is called the **minimal polynomial** of θ. The term *minimal* is motivated by the fact that its degree is minimal among the degrees of the elements of the ideal.

There are two main cases where minimal polynomials are considered.

In [field theory](https://en.wikipedia.org/wiki/Field_theory_(mathematics) "Field theory (mathematics)") and [number theory](https://en.wikipedia.org/wiki/Number_theory "Number theory"), an element θ of an [extension field](https://en.wikipedia.org/wiki/Extension_field "Extension field") L of K is [algebraic](https://en.wikipedia.org/wiki/Algebraic_element "Algebraic element") over K if it is a root of some polynomial with coefficients in K. The [minimal polynomial](https://en.wikipedia.org/wiki/Minimal_polynomial_(field_theory) "Minimal polynomial (field theory)") over K of θ is thus the monic polynomial of minimal degree that has θ as a root. Because L is a field, this minimal polynomial is necessarily [irreducible](https://en.wikipedia.org/wiki/Irreducible_polynomial "Irreducible polynomial") over K. For example, the minimal polynomial (over the reals as well as over the rationals) of the [complex number](https://en.wikipedia.org/wiki/Complex_number "Complex number") i is ${\displaystyle X^{2}+1}$. The [cyclotomic polynomials](https://en.wikipedia.org/wiki/Cyclotomic_polynomial "Cyclotomic polynomial") are the minimal polynomials of the [roots of unity](https://en.wikipedia.org/wiki/Roots_of_unity "Roots of unity").

In [linear algebra](https://en.wikipedia.org/wiki/Linear_algebra "Linear algebra"), the *n* × *n* [square matrices](https://en.wikipedia.org/wiki/Square_matrices "Square matrices") over K form an [associative K-algebra](https://en.wikipedia.org/wiki/Associative_algebra "Associative algebra") of finite dimension (as a vector space). Therefore the evaluation homomorphism cannot be injective, and every matrix has a [minimal polynomial](https://en.wikipedia.org/wiki/Minimal_polynomial_(linear_algebra) "Minimal polynomial (linear algebra)") (not necessarily irreducible). By [Cayley–Hamilton theorem](https://en.wikipedia.org/wiki/Cayley%E2%80%93Hamilton_theorem "Cayley–Hamilton theorem"), the evaluation homomorphism maps to zero the [characteristic polynomial](https://en.wikipedia.org/wiki/Characteristic_polynomial "Characteristic polynomial") of a matrix. It follows that the minimal polynomial divides the characteristic polynomial, and therefore that the degree of the minimal polynomial is at most n.

### Quotient ring

In the case of *K* \[*X*\], the [quotient ring](https://en.wikipedia.org/wiki/Quotient_ring "Quotient ring") by an ideal can be built, as in the general case, as a set of [equivalence classes](https://en.wikipedia.org/wiki/Equivalence_class "Equivalence class"). However, as each equivalence class contains exactly one polynomial of minimal degree, another construction is often more convenient.

Given a polynomial p of degree d, the *quotient ring* of *K* \[*X*\] by the [ideal](https://en.wikipedia.org/wiki/Ideal_(ring_theory) "Ideal (ring theory)") generated by p can be identified with the [vector space](https://en.wikipedia.org/wiki/Vector_space "Vector space") of the polynomials of degrees less than d, with the "multiplication modulo p" as a multiplication, the *multiplication modulo* p consisting of the remainder under the division by p of the (usual) product of polynomials. This quotient ring is variously denoted as ${\displaystyle K[X]/pK[X],}$ ${\displaystyle K[X]/\langle p\rangle ,}$ ${\displaystyle K[X]/(p),}$ or simply ${\displaystyle K[X]/p.}$

The ring ${\displaystyle K[X]/(p)}$ is a field if and only if p is an [irreducible polynomial](https://en.wikipedia.org/wiki/Irreducible_polynomial "Irreducible polynomial"). In fact, if p is irreducible, every nonzero polynomial q of lower degree is coprime with p, and [Bézout's identity](https://en.wikipedia.org/wiki/B%C3%A9zout's_identity "Bézout's identity") allows computing r and s such that *sp* + *qr* = 1; so, r is the [multiplicative inverse](https://en.wikipedia.org/wiki/Multiplicative_inverse "Multiplicative inverse") of q modulo p. Conversely, if p is reducible, then there exist polynomials a, b of degrees lower than deg(*p*) such that *ab* = *p*; so a, b are nonzero [zero divisors](https://en.wikipedia.org/wiki/Zero_divisor "Zero divisor") modulo p, and cannot be invertible.

For example, the standard definition of the field of the complex numbers can be summarized by saying that it is the quotient ring

${\displaystyle \mathbb {C} =\mathbb {R} [X]/(X^{2}+1),}$

and that the image of X in ${\displaystyle \mathbb {C} }$ is denoted by i. In fact, by the above description, this quotient consists of all polynomials of degree one in i, which have the form *a* + *bi*, with a and b in ${\displaystyle \mathbb {R} .}$ The remainder of the Euclidean division that is needed for multiplying two elements of the quotient ring is obtained by replacing *i* <sup>2</sup> by −1 in their product as polynomials (this is exactly the usual definition of the product of complex numbers). This construction of ${\displaystyle \mathbb {C} }$ illustrates the more general construction of [quadratic algebras](https://en.wikipedia.org/wiki/Quadratic_algebra "Quadratic algebra") as quotient rings over a monic, quadratic polynomial.[^13]

Let *θ* be an [algebraic element](https://en.wikipedia.org/wiki/Algebraic_element "Algebraic element") in a K-algebra A. By *algebraic*, one means that *θ* has a minimal polynomial p. The [first ring isomorphism theorem](https://en.wikipedia.org/wiki/First_ring_isomorphism_theorem "First ring isomorphism theorem") asserts that the substitution homomorphism induces an [isomorphism](https://en.wikipedia.org/wiki/Isomorphism "Isomorphism") of ${\displaystyle K[X]/(p)}$ onto the image *K* \[*θ*\] of the substitution homomorphism. In particular, if A is a [simple extension](https://en.wikipedia.org/wiki/Simple_extension "Simple extension") of K generated by *θ*, this allows identifying A and ${\displaystyle K[X]/(p).}$ This identification is widely used in [algebraic number theory](https://en.wikipedia.org/wiki/Algebraic_number_theory "Algebraic number theory").

### Modules

The [structure theorem for finitely generated modules over a principal ideal domain](https://en.wikipedia.org/wiki/Structure_theorem_for_finitely_generated_modules_over_a_principal_ideal_domain "Structure theorem for finitely generated modules over a principal ideal domain") applies to *K* \[*X*\], when *K* is a field. This means that every finitely generated module over *K* \[*X*\] may be decomposed into a [direct sum](https://en.wikipedia.org/wiki/Direct_sum "Direct sum") of a [free module](https://en.wikipedia.org/wiki/Free_module "Free module") and finitely many modules of the form ${\displaystyle K[X]/\left\langle P^{k}\right\rangle }$, where *P* is an [irreducible polynomial](https://en.wikipedia.org/wiki/Irreducible_polynomial "Irreducible polynomial") over *K* and *k* a positive integer.

## Definition (multivariate case)

Given n symbols ${\displaystyle X_{1},\dots ,X_{n},}$ called [indeterminates](https://en.wikipedia.org/wiki/Indeterminate_(variable) "Indeterminate (variable)"), a [monomial](https://en.wikipedia.org/wiki/Monomial "Monomial") (also called *power product*)

${\displaystyle X_{1}^{\alpha _{1}}\cdots X_{n}^{\alpha _{n}}}$

is a formal product of these indeterminates, possibly raised to a nonnegative power. As usual, exponents equal to one and factors with a zero exponent can be omitted. In particular, ${\displaystyle X_{1}^{0}\cdots X_{n}^{0}=1.}$

The [tuple](https://en.wikipedia.org/wiki/Tuple "Tuple") of exponents *α* = (*α* <sub>1</sub>, …, *α* <sub><i>n</i></sub>) is called the *multidegree* or *exponent vector* of the monomial. For a less cumbersome notation, the abbreviation

${\displaystyle X^{\alpha }=X_{1}^{\alpha _{1}}\cdots X_{n}^{\alpha _{n}}}$

is often used. The *degree* of a monomial *X* <sup><i>α</i></sup>, frequently denoted deg *α* or | *α* |, is the sum of its exponents:

${\displaystyle \deg \alpha =\sum _{i=1}^{n}\alpha _{i}.}$

A *polynomial* in these indeterminates, with coefficients in a field K, or more generally a [ring](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)"), is a finite [linear combination](https://en.wikipedia.org/wiki/Linear_combination "Linear combination") of monomials

${\displaystyle p=\sum _{\alpha }p_{\alpha }X^{\alpha },}$

where the coefficients ${\displaystyle p_{\alpha }}$ are elements of K. The *degree* of a nonzero polynomial is the maximum of the degrees of its monomials with nonzero coefficients.

The set of polynomials in ${\displaystyle X_{1},\dots ,X_{n},}$ denoted ${\displaystyle K[X_{1},\dots ,X_{n}],}$ is thus a [vector space](https://en.wikipedia.org/wiki/Vector_space "Vector space") (or a [free module](https://en.wikipedia.org/wiki/Free_module "Free module"), if K is a ring) that has the monomials as a basis.

${\displaystyle K[X_{1},\dots ,X_{n}]}$ is naturally equipped (see below) with a multiplication that makes a [ring](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)"), and an [associative algebra](https://en.wikipedia.org/wiki/Associative_algebra "Associative algebra") over K, called *the polynomial ring in n indeterminates* over K (the definite article *the* reflects that it is uniquely defined up to the name and the order of the indeterminates). If the ring K is [commutative](https://en.wikipedia.org/wiki/Commutative_ring "Commutative ring"), ${\displaystyle K[X_{1},\dots ,X_{n}]}$ is also a commutative ring.

### Operations in K\[X1,..., Xn\]

*Addition* and *scalar multiplication* of polynomials are those of a [vector space](https://en.wikipedia.org/wiki/Vector_space "Vector space") or [free module](https://en.wikipedia.org/wiki/Free_module "Free module") equipped by a specific basis (here the basis of the monomials). Explicitly, let ${\displaystyle p=\sum _{\alpha \in I}p_{\alpha }X^{\alpha },\quad q=\sum _{\beta \in J}q_{\beta }X^{\beta },}$ where I and J are finite sets of exponent vectors.

The scalar multiplication of p and a scalar ${\displaystyle c\in K}$ is

${\displaystyle cp=\sum _{\alpha \in I}cp_{\alpha }X^{\alpha }.}$

The addition of p and q is

${\displaystyle p+q=\sum _{\alpha \in I\cup J}(p_{\alpha }+q_{\alpha })X^{\alpha },}$

where ${\displaystyle p_{\alpha }=0}$ if ${\displaystyle \alpha \not \in I,}$ and ${\displaystyle q_{\beta }=0}$ if ${\displaystyle \beta \not \in J.}$ Moreover, if one has ${\displaystyle p_{\alpha }+q_{\alpha }=0}$ for some ${\displaystyle \alpha \in I\cap J,}$ the corresponding zero term is removed from the result.

The multiplication is

${\displaystyle pq=\sum _{\gamma \in I+J}\left(\sum _{\alpha ,\beta \mid \alpha +\beta =\gamma }p_{\alpha }q_{\beta }\right)X^{\gamma },}$

where ${\displaystyle I+J}$ is the set of the sums of one exponent vector in I and one other in J (usual sum of vectors). In particular, the product of two monomials is a monomial whose exponent vector is the sum of the exponent vectors of the factors.

The verification of the axioms of an [associative algebra](https://en.wikipedia.org/wiki/Associative_algebra "Associative algebra") is straightforward.

### Polynomial expression

A **polynomial expression** is an [expression](https://en.wikipedia.org/wiki/Expression_(mathematics) "Expression (mathematics)") built with scalars (elements of K), indeterminates, and the operators of addition, multiplication, and exponentiation to nonnegative integer powers.

As all these operations are defined in ${\displaystyle K[X_{1},\dots ,X_{n}]}$ a polynomial expression represents a polynomial, that is an element of ${\displaystyle K[X_{1},\dots ,X_{n}].}$ The definition of a polynomial as a linear combination of monomials is a particular polynomial expression, which is often called the *canonical form*, *normal form*, or *expanded form* of the polynomial [^14]. Given a polynomial expression, one can compute the *expanded* form of the represented polynomial by *expanding* with the [distributive law](https://en.wikipedia.org/wiki/Distributive_law "Distributive law") all the products that have a sum among their factors, and then using [commutativity](https://en.wikipedia.org/wiki/Commutativity "Commutativity") (except for the product of two scalars), and [associativity](https://en.wikipedia.org/wiki/Associativity "Associativity") for transforming the terms of the resulting sum into products of a scalar and a monomial; then one gets the canonical form by regrouping the [like terms](https://en.wikipedia.org/wiki/Like_terms "Like terms").

The distinction between a polynomial expression and the polynomial that it represents is relatively recent, and mainly motivated by the rise of [computer algebra](https://en.wikipedia.org/wiki/Computer_algebra "Computer algebra"), where, for example, the test whether two polynomial expressions represent the same polynomial may be a nontrivial computation.

### Categorical characterization

If K is a commutative ring, the polynomial ring *K* \[*X* <sub>1</sub>, …, *X* <sub><i>n</i></sub>\] has the following [universal property](https://en.wikipedia.org/wiki/Universal_property "Universal property"): for every [commutative K-algebra](https://en.wikipedia.org/wiki/Commutative_algebra_(structure) "Commutative algebra (structure)") A, and every n- [tuple](https://en.wikipedia.org/wiki/Tuple "Tuple") (*x* <sub>1</sub>, …, *x* <sub><i>n</i></sub>) of elements of A, there is a unique [algebra homomorphism](https://en.wikipedia.org/wiki/Algebra_homomorphism "Algebra homomorphism") from *K* \[*X* <sub>1</sub>, …, *X* <sub><i>n</i></sub>\] to A that maps each ${\displaystyle X_{i}}$ to the corresponding ${\displaystyle x_{i}.}$ This homomorphism is the *evaluation homomorphism* that consists in substituting ${\displaystyle X_{i}}$ with ${\displaystyle x_{i}}$ in every polynomial.

As it is the case for every universal property, this characterizes the pair ${\displaystyle (K[X_{1},\dots ,X_{n}],(X_{1},\dots ,X_{n}))}$ up to a unique [isomorphism](https://en.wikipedia.org/wiki/Isomorphism "Isomorphism").

This may also be interpreted in terms of [adjoint functors](https://en.wikipedia.org/wiki/Adjoint_functor "Adjoint functor"). More precisely, let SET and ALG be respectively the [categories](https://en.wikipedia.org/wiki/Category_(mathematics) "Category (mathematics)") of sets and commutative K-algebras (here, and in the following, the morphisms are trivially defined). There is a [forgetful functor](https://en.wikipedia.org/wiki/Forgetful_functor "Forgetful functor") ${\displaystyle \mathrm {F}$ that maps algebras to their underlying sets. On the other hand, the map ${\displaystyle X\mapsto K[X]}$ defines a functor ${\displaystyle \mathrm {POL}$ in the other direction. (If X is infinite, *K* \[*X*\] is the set of all polynomials in a finite number of elements of X.)

The universal property of the polynomial ring means that F and POL are [adjoint functors](https://en.wikipedia.org/wiki/Adjoint_functors "Adjoint functors"). That is, there is a [bijection](https://en.wikipedia.org/wiki/Bijection "Bijection")

${\displaystyle \operatorname {Hom} _{\mathrm {SET} }(X,\operatorname {F} (A))\cong \operatorname {Hom} _{\mathrm {ALG} }(K[X],A).}$

This may be expressed also by saying that polynomial rings are **free commutative algebras**, since they are [free objects](https://en.wikipedia.org/wiki/Free_object "Free object") in the category of commutative algebras. Similarly, a polynomial ring with integer coefficients is the **free commutative ring** over its set of variables, since commutative rings and commutative algebras over the integers are the same thing.

### Formal partial derivatives

Similarly to the [formal derivative](https://en.wikipedia.org/wiki/Formal_derivative "Formal derivative") in the univariate case, one can also consider formal [partial derivatives](https://en.wikipedia.org/wiki/Partial_derivatives "Partial derivatives") in the multivariate case for polynomials. Given a [ground field](https://en.wikipedia.org/wiki/Ground_field "Ground field") ${\displaystyle K}$ and the polynomial ring ${\displaystyle K[X_{1},\ldots ,X_{n}]}$ in ${\displaystyle n}$ variables, for a natural number ${\displaystyle 1\leq i\leq n}$, the multivariate polynomial ring is equivalent to the univariate polynomial ring ${\displaystyle K[X_{1},\ldots ,X_{i-1},X_{i+1}\ldots X_{n}][X_{i}]}$ whose ground ring is ${\displaystyle K[X_{1},\ldots ,X_{i-1},X_{i+1}\ldots X_{n}]}$. Hence, for each ${\displaystyle 1\leq i\leq n}$, one can define the formal partial derivative with respect to the variable ${\displaystyle X_{i}}$:

${\displaystyle {\frac {\partial }{\partial X_{i}}}(a_{0}+a_{1}X_{i}+a_{2}X_{i}^{2}+\cdots +a_{n}X_{i}^{n})=a_{1}+2a_{2}X_{i}+\cdots +na_{n}X_{i}^{n-1},}$

where ${\displaystyle a_{0},a_{1},a_{2}\ldots a_{n}}$ are polynomials in the polynomial ring ${\displaystyle K[X_{1},\ldots ,X_{i-1},X_{i+1}\ldots X_{n}]}$.

These formal partial derivatives are important for defining the [Jacobian matrix](https://en.wikipedia.org/wiki/Jacobian_matrix "Jacobian matrix") and [Jacobian determinant](https://en.wikipedia.org/wiki/Jacobian_determinant "Jacobian determinant") for the [Jacobian conjecture](https://en.wikipedia.org/wiki/Jacobian_conjecture "Jacobian conjecture") (see [Polynomial ring § Jacobian conjecture](#Jacobian_conjecture) for more details).

## Graded structure

Every polynomial ring is a [graded ring](https://en.wikipedia.org/wiki/Graded_ring "Graded ring"): one can write the polynomial ring ${\displaystyle R=K[X_{1},\ldots ,X_{n}]}$ as a [direct sum](https://en.wikipedia.org/wiki/Direct_sum "Direct sum")

$$
{\displaystyle R=\bigoplus _{i=0}^{\infty }R_{i}}
$$

 where ${\displaystyle R_{i}}$ is the subspace consisting of all [homogeneous polynomials](https://en.wikipedia.org/wiki/Homogeneous_polynomial "Homogeneous polynomial") of degree ${\displaystyle i}$ (along with the zero polynomial); then for any elements ${\displaystyle f\in R_{i}}$ and ${\displaystyle g\in R_{j}}$, their product ${\displaystyle fg}$ belongs to ${\displaystyle R_{i+j}}$.

## Univariate over a ring vs. multivariate

A polynomial in ${\displaystyle K[X_{1},\ldots ,X_{n}]}$ can be considered as a univariate polynomial in the indeterminate ${\displaystyle X_{n}}$ over the ring ${\displaystyle K[X_{1},\ldots ,X_{n-1}]}$ by regrouping the terms that contain the same power of ${\displaystyle X_{n},}$ that is, by using the identity

${\displaystyle \sum _{(\alpha _{1},\ldots ,\alpha _{n})\in I}c_{\alpha _{1},\ldots ,\alpha _{n}}X_{1}^{\alpha _{1}}\cdots X_{n}^{\alpha _{n}}=\sum _{i}\left(\sum _{(\alpha _{1},\ldots ,\alpha _{n-1})\mid (\alpha _{1},\ldots ,\alpha _{n-1},i)\in I}c_{\alpha _{1},\ldots ,\alpha _{n-1}}X_{1}^{\alpha _{1}}\cdots X_{n-1}^{\alpha _{n-1}}\right)X_{n}^{i},}$

which results from the distributivity and associativity of ring operations.[^15]

This means that one has an [algebra isomorphism](https://en.wikipedia.org/wiki/Algebra_isomorphism "Algebra isomorphism")

${\displaystyle K[X_{1},\ldots ,X_{n}]\cong (K[X_{1},\ldots ,X_{n-1}])[X_{n}]}$

that maps each indeterminate to itself. (This isomorphism is often written as an equality, which is justified by the fact that polynomial rings are defined up to a *unique* isomorphism.)

In other words, a multivariate polynomial ring can be considered as a univariate polynomial over a smaller polynomial ring. This is commonly used for proving properties of multivariate polynomial rings, by [induction](https://en.wikipedia.org/wiki/Mathematical_induction "Mathematical induction") on the number of indeterminates.

The main such properties are listed below.

### Properties that pass from R to R\[X\]

In this section, R is a commutative ring, K is a field, X denotes a single indeterminate, and, as usual, ${\displaystyle \mathbb {Z} }$ is the ring of integers. Here is the list of the main ring properties that remain true when passing from R to *R* \[*X*\].

- If R is an [integral domain](https://en.wikipedia.org/wiki/Integral_domain "Integral domain") then the same holds for *R* \[*X*\] (since the leading coefficient of a product of polynomials is, if not zero, the product of the leading coefficients of the factors).
	- In particular, ${\displaystyle K[X_{1},\ldots ,X_{n}]}$ and ${\displaystyle \mathbb {Z} [X_{1},\ldots ,X_{n}]}$ are integral domains.
- If R is a [unique factorization domain](https://en.wikipedia.org/wiki/Unique_factorization_domain "Unique factorization domain") then the same holds for *R* \[*X*\]. This results from [Gauss's lemma](https://en.wikipedia.org/wiki/Gauss's_lemma_(polynomial) "Gauss's lemma (polynomial)") and the unique factorization property of ${\displaystyle L[X],}$ where L is the [field of fractions](https://en.wikipedia.org/wiki/Field_of_fractions "Field of fractions") of R.
	- In particular, ${\displaystyle K[X_{1},\ldots ,X_{n}]}$ and ${\displaystyle \mathbb {Z} [X_{1},\ldots ,X_{n}]}$ are unique factorization domains.
- If R is a [Noetherian ring](https://en.wikipedia.org/wiki/Noetherian_ring "Noetherian ring"), then the same holds for *R* \[*X*\].
	- In particular, ${\displaystyle K[X_{1},\ldots ,X_{n}]}$ and ${\displaystyle \mathbb {Z} [X_{1},\ldots ,X_{n}]}$ are Noetherian rings; this is [Hilbert's basis theorem](https://en.wikipedia.org/wiki/Hilbert's_basis_theorem "Hilbert's basis theorem").
- If R is a Noetherian ring, then ${\displaystyle \dim R[X]=1+\dim R,}$ where " ${\displaystyle \dim }$ " denotes the [Krull dimension](https://en.wikipedia.org/wiki/Krull_dimension "Krull dimension").
	- In particular, ${\displaystyle \dim K[X_{1},\ldots ,X_{n}]=n}$ and ${\displaystyle \dim \mathbb {Z} [X_{1},\ldots ,X_{n}]=n+1.}$
- If R is a [regular ring](https://en.wikipedia.org/wiki/Regular_ring "Regular ring"), then the same holds for *R* \[*X*\]; in this case, one has
	$$
	{\displaystyle \operatorname {gl} \,\dim R[X]=\dim R[X]=1+\operatorname {gl} \,\dim R=1+\dim R,}
	$$

	 where " ${\displaystyle \operatorname {gl} \,\dim }$ " denotes the [global dimension](https://en.wikipedia.org/wiki/Global_dimension "Global dimension").

	- In particular, ${\displaystyle K[X_{1},\ldots ,X_{n}]}$ and ${\displaystyle \mathbb {Z} [X_{1},\ldots ,X_{n}]}$ are regular rings, ${\displaystyle \operatorname {gl} \,\dim \mathbb {Z} [X_{1},\ldots ,X_{n}]=n+1,}$ and ${\displaystyle \operatorname {gl} \,\dim K[X_{1},\ldots ,X_{n}]=n.}$ The latter equality is [Hilbert's syzygy theorem](https://en.wikipedia.org/wiki/Hilbert's_syzygy_theorem "Hilbert's syzygy theorem").

## Several indeterminates over a field

Polynomial rings in several variables over a field are fundamental in [invariant theory](https://en.wikipedia.org/wiki/Invariant_theory "Invariant theory") and [algebraic geometry](https://en.wikipedia.org/wiki/Algebraic_geometry "Algebraic geometry"). Some of their properties, such as those described above can be reduced to the case of a single indeterminate, but this is not always the case. In particular, because of the geometric applications, many interesting properties must be invariant under [affine](https://en.wikipedia.org/wiki/Affine_transformation "Affine transformation") or [projective](https://en.wikipedia.org/wiki/Projective_transformation "Projective transformation") transformations of the indeterminates. This often implies that one cannot select one of the indeterminates for a recurrence on the indeterminates.

[Bézout's theorem](https://en.wikipedia.org/wiki/B%C3%A9zout's_theorem "Bézout's theorem"), [Hilbert's Nullstellensatz](https://en.wikipedia.org/wiki/Hilbert's_Nullstellensatz "Hilbert's Nullstellensatz") and [Jacobian conjecture](https://en.wikipedia.org/wiki/Jacobian_conjecture "Jacobian conjecture") are among the most famous properties that are specific to multivariate polynomials over a field.

### Hilbert's Nullstellensatz

The Nullstellensatz (German for "zero-locus theorem") is a theorem, first proved by [David Hilbert](https://en.wikipedia.org/wiki/David_Hilbert "David Hilbert"), which extends to the multivariate case some aspects of the [fundamental theorem of algebra](https://en.wikipedia.org/wiki/Fundamental_theorem_of_algebra "Fundamental theorem of algebra"). It is foundational for [algebraic geometry](https://en.wikipedia.org/wiki/Algebraic_geometry "Algebraic geometry"), as establishing a strong link between the algebraic properties of ${\displaystyle K[X_{1},\ldots ,X_{n}]}$ and the geometric properties of [algebraic varieties](https://en.wikipedia.org/wiki/Algebraic_varieties "Algebraic varieties"), that are (roughly speaking) set of points defined by [implicit polynomial equations](https://en.wikipedia.org/wiki/Implicit_equation "Implicit equation").

The Nullstellensatz, has three main versions, each being a corollary of any other. Two of these versions are given below. For the third version, the reader is referred to the main article on the Nullstellensatz.

The first version generalizes the fact that a nonzero univariate polynomial has a [complex](https://en.wikipedia.org/wiki/Complex_number "Complex number") zero if and only if it is not a constant. The statement is: *a set of polynomials S in ${\displaystyle K[X_{1},\ldots ,X_{n}]}$ has a common zero in an [algebraically closed field](https://en.wikipedia.org/wiki/Algebraically_closed_field "Algebraically closed field") containing K, if and only if* 1 *does not belong to the [ideal](https://en.wikipedia.org/wiki/Ideal_(ring_theory) "Ideal (ring theory)") generated by S, that is, if* 1 *is not a [linear combination](https://en.wikipedia.org/wiki/Linear_combination "Linear combination") of elements of S with polynomial coefficients*.

The second version generalizes the fact that the [irreducible univariate polynomials](https://en.wikipedia.org/wiki/Irreducible_polynomial "Irreducible polynomial") over the complex numbers are [associate](https://en.wikipedia.org/wiki/Associate_elements "Associate elements") to a polynomial of the form ${\displaystyle X-\alpha .}$ The statement is: *If K is algebraically closed, then the [maximal ideals](https://en.wikipedia.org/wiki/Maximal_ideal "Maximal ideal") of ${\displaystyle K[X_{1},\ldots ,X_{n}]}$ have the form ${\displaystyle \langle X_{1}-\alpha _{1},\ldots ,X_{n}-\alpha _{n}\rangle .}$*

### Bézout's theorem

Bézout's theorem may be viewed as a multivariate generalization of the version of the [fundamental theorem of algebra](https://en.wikipedia.org/wiki/Fundamental_theorem_of_algebra "Fundamental theorem of algebra") that asserts that a univariate polynomial of degree n has n complex roots, if they are counted with their multiplicities.

In the case of [bivariate polynomials](https://en.wikipedia.org/wiki/Bivariate_polynomial "Bivariate polynomial"), it states that two polynomials of degrees d and e in two variables, which have no common factors of positive degree, have exactly de common zeros in an [algebraically closed field](https://en.wikipedia.org/wiki/Algebraically_closed_field "Algebraically closed field") containing the coefficients, if the zeros are counted with their multiplicity and include the [zeros at infinity](https://en.wikipedia.org/wiki/Point_at_infinity "Point at infinity").

For stating the general case, and not considering "zero at infinity" as special zeros, it is convenient to work with [homogeneous polynomials](https://en.wikipedia.org/wiki/Homogeneous_polynomial "Homogeneous polynomial"), and consider zeros in a [projective space](https://en.wikipedia.org/wiki/Projective_space "Projective space"). In this context, a *projective zero* of a homogeneous polynomial ${\displaystyle P(X_{0},\ldots ,X_{n})}$ is, up to a scaling, a (*n* + 1)- [tuple](https://en.wikipedia.org/wiki/Tuple "Tuple") ${\displaystyle (x_{0},\ldots ,x_{n})}$ of elements of K that is different from (0, …, 0), and such that ${\displaystyle P(x_{0},\ldots ,x_{n})=0}$. Here, "up to a scaling" means that ${\displaystyle (x_{0},\ldots ,x_{n})}$ and ${\displaystyle (\lambda x_{0},\ldots ,\lambda x_{n})}$ are considered as the same zero for any nonzero ${\displaystyle \lambda \in K.}$ In other words, a zero is a set of [homogeneous coordinates](https://en.wikipedia.org/wiki/Homogeneous_coordinates "Homogeneous coordinates") of a point in a projective space of dimension n.

Then, Bézout's theorem states: Given n homogeneous polynomials of degrees ${\displaystyle d_{1},\ldots ,d_{n}}$ in *n* + 1 indeterminates, which have only a finite number of common projective zeros in an [algebraically closed extension](https://en.wikipedia.org/wiki/Algebraically_closed_extension "Algebraically closed extension") of K, the sum of the [multiplicities](https://en.wikipedia.org/wiki/Multiplicity_(mathematics)#Intersection_multipliicty "Multiplicity (mathematics)") of these zeros is the product ${\displaystyle d_{1}\cdots d_{n}.}$

### Jacobian conjecture

Let ${\displaystyle n>1}$ be a fixed integer and consider polynomials ${\displaystyle f_{1},\dots ,f_{n}}$ in variables ${\displaystyle X_{1},\dots ,X_{n}}$ with [coefficients](https://en.wikipedia.org/wiki/Coefficient "Coefficient") in a field ${\displaystyle K}$. Then we define a vector-valued function ${\displaystyle F:K^{n}\to K^{n}}$ by setting:

$$
{\displaystyle F(X_{1},\dots ,X_{n})=(f_{1}(X_{1},\dots ,X_{n}),\dots ,f_{n}(X_{1},\dots ,X_{n}))}
$$

Any map ${\displaystyle F:K^{n}\to K^{n}}$ arising in this way is called a [polynomial mapping](https://en.wikipedia.org/wiki/Polynomial_mapping "Polynomial mapping").

The [Jacobian determinant](https://en.wikipedia.org/wiki/Jacobian_matrix_and_determinant "Jacobian matrix and determinant") of the polynomial mapping ${\displaystyle F}$, denoted by ${\displaystyle J_{F}}$, is defined as the [determinant](https://en.wikipedia.org/wiki/Determinant "Determinant") of the ${\displaystyle n\times n}$ [Jacobian matrix](https://en.wikipedia.org/wiki/Jacobian_matrix "Jacobian matrix") consisting of the formal partial derivatives of ${\displaystyle f_{i}}$ with respect to ${\displaystyle X_{j}}$:

${\displaystyle J_{F}=\left|{\begin{matrix}{\frac {\partial f_{1}}{\partial X_{1}}}&\cdots &{\frac {\partial f_{1}}{\partial X_{n}}}\\\vdots &\ddots &\vdots \\{\frac {\partial f_{n}}{\partial X_{1}}}&\cdots &{\frac {\partial f_{n}}{\partial X_{n}}}\end{matrix}}\right|,}$

then ${\displaystyle J_{F}}$ is itself a polynomial function of the ${\displaystyle n}$ variables ${\displaystyle X_{1},\dots ,X_{n}}$. The [Jacobian conjecture](https://en.wikipedia.org/wiki/Jacobian_conjecture "Jacobian conjecture") says that:

Let ${\displaystyle K}$ have [characteristic](https://en.wikipedia.org/wiki/Characteristic_(algebra) "Characteristic (algebra)") ${\displaystyle 0}$. If ${\displaystyle J_{F}}$ is a non-zero constant, then ${\displaystyle F}$ has an inverse function ${\displaystyle G:K^{n}\to K^{n}}$ that is [regular](https://en.wikipedia.org/wiki/Regular_map_(algebraic_geometry) "Regular map (algebraic geometry)"), meaning its components are polynomials.

The Jacobian conjecture is true for ${\displaystyle n=1}$, false for ${\displaystyle n>2}$, and still open for ${\displaystyle n=2}$.

## Generalizations

Polynomial rings can be generalized in a great many ways, including polynomial rings with generalized exponents, power series rings, [noncommutative polynomial rings](https://en.wikipedia.org/wiki/Noncommutative_polynomial_ring "Noncommutative polynomial ring"), [skew polynomial rings](https://en.wikipedia.org/wiki/Skew_polynomial_ring "Skew polynomial ring"), and polynomial [rigs](https://en.wikipedia.org/wiki/Rig_(mathematics) "Rig (mathematics)").

### Infinitely many variables

One slight generalization of polynomial rings is to allow for infinitely many indeterminates. Each monomial still involves only a finite number of indeterminates (so that its degree remains finite), and each polynomial is a still a (finite) linear combination of monomials. Thus, any individual polynomial involves only finitely many indeterminates, and any finite computation involving polynomials remains inside some subring of polynomials in finitely many indeterminates. This generalization has the same property of usual polynomial rings, of being the [free commutative algebra](https://en.wikipedia.org/wiki/Free_commutative_algebra "Free commutative algebra"), the only difference is that it is a [free object](https://en.wikipedia.org/wiki/Free_object "Free object") over an infinite set.

One can also consider a strictly larger ring, by defining as a generalized polynomial an infinite (or finite) formal sum of monomials with a bounded degree. This ring is larger than the usual polynomial ring, as it includes infinite sums of variables. However, it is smaller than the [ring of power series in infinitely many variables](https://en.wikipedia.org/wiki/Power_series_ring#Power_series_in_several_variables "Power series ring"). Such a ring is used for constructing the [ring of symmetric functions](https://en.wikipedia.org/wiki/Ring_of_symmetric_functions "Ring of symmetric functions") over an infinite set.

### Generalized exponents

A simple generalization only changes the set from which the exponents on the variable are drawn. The formulas for addition and multiplication make sense as long as one can add exponents: *X* <sup><i>i</i></sup> ⋅ *X* <sup><i>j</i></sup> = *X* <sup><i>i</i> + <i>j</i></sup>. A set for which addition makes sense (is closed and associative) is called a [monoid](https://en.wikipedia.org/wiki/Monoid "Monoid"). The set of functions from a monoid *N* to a ring *R* which are nonzero at only finitely many places can be given the structure of a ring known as *R* \[*N*\], the **monoid ring** of *N* with coefficients in *R*. The addition is defined component-wise, so that if *c* = *a* + *b*, then *c* <sub><i>n</i></sub> = *a* <sub><i>n</i></sub> + *b* <sub><i>n</i></sub> for every *n* in *N*. The multiplication is defined as the Cauchy product, so that if *c* = *a* ⋅ *b*, then for each *n* in *N*, *c* <sub><i>n</i></sub> is the sum of all *a* <sub><i>i</i></sub> *b* <sub><i>j</i></sub> where *i*, *j* range over all pairs of elements of *N* which sum to *n*.

When *N* is commutative, it is convenient to denote the function *a* in *R* \[*N*\] as the formal sum:

${\displaystyle \sum _{n\in N}a_{n}X^{n}}$

and then the formulas for addition and multiplication are the familiar:

${\displaystyle \left(\sum _{n\in N}a_{n}X^{n}\right)+\left(\sum _{n\in N}b_{n}X^{n}\right)=\sum _{n\in N}\left(a_{n}+b_{n}\right)X^{n}}$

and

${\displaystyle \left(\sum _{n\in N}a_{n}X^{n}\right)\cdot \left(\sum _{n\in N}b_{n}X^{n}\right)=\sum _{n\in N}\left(\sum _{i+j=n}a_{i}b_{j}\right)X^{n}}$

where the latter sum is taken over all *i*, *j* in *N* that sum to *n*.

Some authors go so far as to take this monoid definition as the starting point, and regular single variable polynomials are the special case where *N* is the monoid of non-negative integers.[^16] Polynomials in several variables simply take *N* to be the direct product of several copies of the monoid of non-negative integers.

Several interesting examples of rings and groups are formed by taking *N* to be the additive monoid of non-negative rational numbers.[^17]

### Power series

Power series generalize the choice of exponent in a different direction by allowing infinitely many nonzero terms. This requires various hypotheses on the monoid *N* used for the exponents, to ensure that the sums in the Cauchy product are finite sums. Alternatively, a topology can be placed on the ring, and then one restricts to convergent infinite sums. For the standard choice of *N*, the non-negative integers, there is no trouble, and the ring of formal power series is defined as the set of functions from *N* to a ring *R* with addition component-wise, and multiplication given by the Cauchy product. The ring of power series can also be seen as the [ring completion](https://en.wikipedia.org/wiki/Completion_of_a_ring "Completion of a ring") of the polynomial ring with respect to the ideal generated by x.

### Noncommutative polynomial rings

For polynomial rings of more than one variable, the products *X* ⋅ *Y* and *Y* ⋅ *X* are simply defined to be equal. A more general notion of polynomial ring is obtained when the distinction between these two formal products is maintained. Formally, the polynomial ring in *n* noncommuting variables with coefficients in the ring *R* is the [monoid ring](https://en.wikipedia.org/wiki/Monoid_ring "Monoid ring") *R* \[*N*\], where the monoid *N* is the [free monoid](https://en.wikipedia.org/wiki/Free_monoid "Free monoid") on *n* letters, also known as the set of all strings over an alphabet of *n* symbols, with multiplication given by concatenation. Neither the coefficients nor the variables need commute amongst themselves, but the coefficients and variables commute with each other.

Just as the polynomial ring in *n* variables with coefficients in the commutative ring *R* is the free commutative *R* -algebra of rank *n*, the noncommutative polynomial ring in *n* variables with coefficients in the commutative ring *R* is the free associative, unital *R* -algebra on *n* generators, which is noncommutative when *n* > 1.

### Differential and skew-polynomial rings

Other generalizations of polynomials are differential and skew-polynomial rings.

A **differential polynomial ring** is a ring of [differential operators](https://en.wikipedia.org/wiki/Differential_operator "Differential operator") formed from a ring *R* and a [derivation](https://en.wikipedia.org/wiki/Derivation_(abstract_algebra) "Derivation (abstract algebra)") *δ* of *R* into *R*. This derivation operates on *R*, and will be denoted *X*, when viewed as an operator. The elements of *R* also operate on *R* by multiplication. The [composition of operators](https://en.wikipedia.org/wiki/Function_composition "Function composition") is denoted as the usual multiplication. It follows that the relation *δ* (*ab*) = *aδ* (*b*) + *δ* (*a*) *b* may be rewritten as

${\displaystyle X\cdot a=a\cdot X+\delta (a).}$

This relation may be extended to define a skew multiplication between two polynomials in *X* with coefficients in *R*, which make them a [noncommutative ring](https://en.wikipedia.org/wiki/Noncommutative_ring "Noncommutative ring").

The standard example, called a [Weyl algebra](https://en.wikipedia.org/wiki/Weyl_algebra "Weyl algebra"), takes *R* to be a (usual) polynomial ring *k* \[*Y*  \], and *δ* to be the standard polynomial derivative ${\displaystyle {\tfrac {\partial }{\partial Y}}}$. Taking *a* = *Y* in the above relation, one gets the [canonical commutation relation](https://en.wikipedia.org/wiki/Canonical_commutation_relation "Canonical commutation relation"), *X* ⋅ *Y* − *Y* ⋅ *X* = 1. Extending this relation by associativity and distributivity allows explicitly constructing the [Weyl algebra](https://en.wikipedia.org/wiki/Weyl_algebra "Weyl algebra"). ([Lam 2001](#CITEREFLam2001), §1,ex1.9).

The **skew-polynomial ring** is defined similarly for a ring *R* and a ring [endomorphism](https://en.wikipedia.org/wiki/Endomorphism "Endomorphism") *f* of *R*, by extending the multiplication from the relation *X* ⋅ *r* = *f* (*r*)⋅ *X* to produce an associative multiplication that distributes over the standard addition. More generally, given a homomorphism *F* from the monoid **N** of the positive integers into the [endomorphism ring](https://en.wikipedia.org/wiki/Endomorphism_ring "Endomorphism ring") of *R*, the formula *X* <sup><i>n</i></sup> ⋅ *r* = *F* (*n*)(*r*)⋅ *X* <sup><i>n</i></sup> allows constructing a skew-polynomial ring. ([Lam 2001](#CITEREFLam2001), §1,ex 1.11) Skew polynomial rings are closely related to [crossed product](https://en.wikipedia.org/wiki/Crossed_product "Crossed product") algebras.

### Polynomial rigs

The definition of a polynomial ring can be generalised by relaxing the requirement that the algebraic structure *R* be a [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)") or a [ring](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)") to the requirement that *R* only be a [semifield](https://en.wikipedia.org/wiki/Semifield "Semifield") or [rig](https://en.wikipedia.org/wiki/Rig_(mathematics) "Rig (mathematics)"); the resulting polynomial structure/extension *R* \[*X*\] is a **polynomial rig**. For example, the set of all multivariate polynomials with [natural number](https://en.wikipedia.org/wiki/Natural_number "Natural number") coefficients is a polynomial rig.

[^1]: [Herstein 1975](#CITEREFHerstein1975), p. 153

[^2]: Herstein, Hall p. 73

[^3]: [Lang 2002](#CITEREFLang2002), p. 97

[^4]: [Herstein 1975](#CITEREFHerstein1975), p. 154

[^5]: [Lang 2002](#CITEREFLang2002), p. 100

[^6]: Anton, Howard; Bivens, Irl C.; Davis, Stephen (2012), [*Calculus Single Variable*](https://books.google.com/books?id=U2uv84cpJHQC&pg=RA1-PA31), Wiley, p. 31, [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [9780470647707](https://en.wikipedia.org/wiki/Special:BookSources/9780470647707 "Special:BookSources/9780470647707").

[^7]: Sendra, J. Rafael; Winkler, Franz; Pérez-Diaz, Sonia (2007), [*Rational Algebraic Curves: A Computer Algebra Approach*](https://books.google.com/books?id=puWxs7KG2D0C&pg=PA250), Algorithms and Computation in Mathematics, vol. 22, Springer, p. 250, [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [9783540737247](https://en.wikipedia.org/wiki/Special:BookSources/9783540737247 "Special:BookSources/9783540737247").

[^8]: [Eves, Howard Whitley](https://en.wikipedia.org/wiki/Howard_Eves "Howard Eves") (1980), [*Elementary Matrix Theory*](https://books.google.com/books?id=ayVxeUNbZRAC&pg=PA183), Dover, p. 183, [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [9780486150277](https://en.wikipedia.org/wiki/Special:BookSources/9780486150277 "Special:BookSources/9780486150277").

[^9]: [Herstein 1975](#CITEREFHerstein1975), pp. 155, 162

[^10]: [Herstein 1975](#CITEREFHerstein1975), p. 162

[^11]: Knapp, Anthony W. (2006), *Basic Algebra*, [Birkhäuser](https://en.wikipedia.org/wiki/Birkh%C3%A4user "Birkhäuser"), p. 121.

[^12]: [Fröhlich, A.](https://en.wikipedia.org/wiki/Albrecht_Fr%C3%B6hlich "Albrecht Fröhlich"); Shepherson, J. C. (1955), "On the factorisation of polynomials in a finite number of steps", *Mathematische Zeitschrift*, **62** (1): 331–334, [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1007/BF01180640](https://doi.org/10.1007%2FBF01180640), [ISSN](https://en.wikipedia.org/wiki/ISSN_(identifier) "ISSN (identifier)") [0025-5874](https://search.worldcat.org/issn/0025-5874), [S2CID](https://en.wikipedia.org/wiki/S2CID_(identifier) "S2CID (identifier)") [119955899](https://api.semanticscholar.org/CorpusID:119955899)

[^13]: K. Kitamura (1973) "Quadratic extensions of a commutative ring", *Osaka Journal of Mathematics* 10: 15 to 20, available via [Project Euclid](https://en.wikipedia.org/wiki/Project_Euclid "Project Euclid")

[^14]: Koepf, Wolfram (2021), "Chapter 6: Polynomial Arithmetic", *Computer Algebra: An Algorithm-Oriented Introduction*, Springer Undergraduate Texts in Mathematics and Technology (SUMAT), Springer, [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-3-030-78016-6](https://en.wikipedia.org/wiki/Special:BookSources/978-3-030-78016-6 "Special:BookSources/978-3-030-78016-6")

[^15]: [Herstein 1975](#CITEREFHerstein1975), p. 123.

[^16]: [Lang 2002](#CITEREFLang2002), II,§3

[^17]: [Osborne 2000](#CITEREFOsborne2000), §4.4. See also [Puiseux series](https://en.wikipedia.org/wiki/Puiseux_series "Puiseux series").
