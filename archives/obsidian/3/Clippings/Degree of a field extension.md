---
title: "Degree of a field extension"
source: "https://en.wikipedia.org/wiki/Degree_of_a_field_extension"
author:
  - "[[Wikipedia]]"
published: 2006-03-14
created: 2026-08-28
description:
tags:
  - "clippings"
---

In [mathematics](https://en.wikipedia.org/wiki/Mathematics "Mathematics"), more specifically [field theory](https://en.wikipedia.org/wiki/Field_theory_(mathematics) "Field theory (mathematics)"), the **degree of a field extension** is a rough measure of the "size" of the [field extension](https://en.wikipedia.org/wiki/Field_extension "Field extension"). The concept plays an important role in many parts of mathematics, including [algebra](https://en.wikipedia.org/wiki/Abstract_algebra "Abstract algebra") and [number theory](https://en.wikipedia.org/wiki/Number_theory "Number theory") —indeed in any area where [fields](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)") appear prominently.

## Definition and notation

[[degree of a field extension]]

The degree may be finite or infinite, the field being called a **finite extension** or **infinite extension** accordingly. An extension *E* / *F* is also sometimes said to be simply **finite** if it is a finite extension; this should not be confused with the fields themselves being [finite fields](https://en.wikipedia.org/wiki/Finite_field "Finite field") (fields with finitely many elements).

The degree should not be confused with the [transcendence degree](https://en.wikipedia.org/wiki/Transcendence_degree "Transcendence degree") of a field; for example, the field **Q** (*X*) of [rational functions](https://en.wikipedia.org/wiki/Rational_function "Rational function") has infinite degree over **Q**, but transcendence degree only equal to 1.

## The multiplicativity formula for degrees

Given three fields arranged in a [tower](https://en.wikipedia.org/wiki/Tower_of_fields "Tower of fields"), say *K* a subfield of *L* which is in turn a subfield of *M*, there is a simple relation between the degrees of the three extensions *L* / *K*, *M* / *L* and *M* / *K*:

${\displaystyle [M:K]=[M:L]\cdot [L:K].}$

In other words, the degree going from the "bottom" to the "top" field is just the product of the degrees going from the "bottom" to the "middle" and then from the "middle" to the "top". It is quite analogous to [Lagrange's theorem](https://en.wikipedia.org/wiki/Lagrange's_theorem_(group_theory) "Lagrange's theorem (group theory)") in [group theory](https://en.wikipedia.org/wiki/Group_theory "Group theory"), which relates the order of a group to the order and [index](https://en.wikipedia.org/wiki/Index_of_a_subgroup "Index of a subgroup") of a subgroup — indeed [Galois theory](https://en.wikipedia.org/wiki/Galois_theory "Galois theory") shows that this analogy is more than just a coincidence.

The formula holds for both finite and infinite degree extensions. In the infinite case, the product is interpreted in the sense of products of [cardinal numbers](https://en.wikipedia.org/wiki/Cardinal_number "Cardinal number"). In particular, this means that if *M* / *K* is finite, then both *M* / *L* and *L* / *K* are finite.

If *M* / *K* is finite, then the formula imposes strong restrictions on the kinds of fields that can occur between *M* and *K*, via simple arithmetical considerations. For example, if the degree \[*M*:*K*\] is a [prime number](https://en.wikipedia.org/wiki/Prime_number "Prime number") *p*, then for any intermediate field *L*, one of two things can happen: either \[*M*:*L*\] = *p* and \[*L*:*K*\] = 1, in which case *L* is equal to *K*, or \[*M*:*L*\] = 1 and \[*L*:*K*\] = *p*, in which case *L* is equal to *M*. Therefore, there are no intermediate fields (apart from *M* and *K* themselves).

### Proof of the multiplicativity formula in the finite case

Suppose that *K*, *L* and *M* form a tower of fields as in the degree formula above, and that both *d* = \[*L*:*K*\] and *e* = \[*M*:*L*\] are finite. This means that we may select a [basis](https://en.wikipedia.org/wiki/Basis_(linear_algebra) "Basis (linear algebra)") { *u* <sub>1</sub>,..., *u* <sub><i>d</i></sub> } for *L* over *K*, and a basis { *w* <sub>1</sub>,..., *w* <sub><i>e</i></sub> } for *M* over *L*. We will show that the elements *u* <sub><i>m</i></sub> *w* <sub><i>n</i></sub>, for *m* ranging through 1, 2,..., *d* and *n* ranging through 1, 2,..., *e*, form a basis for *M* / *K*; since there are precisely *de* of them, this proves that the dimension of *M* / *K* is *de*, which is the desired result.

First we check that they [span](https://en.wikipedia.org/wiki/Linear_span "Linear span") *M* / *K*. If *x* is any element of *M*, then since the *w* <sub><i>n</i></sub> form a basis for *M* over *L*, we can find elements *a* <sub><i>n</i></sub> in *L* such that

${\displaystyle x=\sum _{n=1}^{e}a_{n}w_{n}=a_{1}w_{1}+\cdots +a_{e}w_{e}.}$

Then, since the *u* <sub><i>m</i></sub> form a basis for *L* over *K*, we can find elements *b* <sub><i>m</i>,<i>n</i></sub> in *K* such that for each *n*,

${\displaystyle a_{n}=\sum _{m=1}^{d}b_{m,n}u_{m}=b_{1,n}u_{1}+\cdots +b_{d,n}u_{d}.}$

Then using the [distributive law](https://en.wikipedia.org/wiki/Distributive_law "Distributive law") and [associativity](https://en.wikipedia.org/wiki/Associativity "Associativity") of multiplication in *M* we have

${\displaystyle x=\sum _{n=1}^{e}\left(\sum _{m=1}^{d}b_{m,n}u_{m}\right)w_{n}=\sum _{n=1}^{e}\sum _{m=1}^{d}b_{m,n}(u_{m}w_{n}),}$

which shows that *x* is a [linear combination](https://en.wikipedia.org/wiki/Linear_combination "Linear combination") of the *u* <sub><i>m</i></sub> *w* <sub><i>n</i></sub> with coefficients from *K*; in other words they span *M* over *K*.

Secondly we must check that they are [linearly independent](https://en.wikipedia.org/wiki/Linear_independence "Linear independence") over *K*. So assume that

${\displaystyle 0=\sum _{n=1}^{e}\sum _{m=1}^{d}b_{m,n}(u_{m}w_{n})}$

for some coefficients *b* <sub><i>m</i>,<i>n</i></sub> in *K*. Using distributivity and associativity again, we can group the terms as

${\displaystyle 0=\sum _{n=1}^{e}\left(\sum _{m=1}^{d}b_{m,n}u_{m}\right)w_{n},}$

and we see that the terms in parentheses must be zero, because they are elements of *L*, and the *w* <sub><i>n</i></sub> are linearly independent over *L*. That is,

${\displaystyle 0=\sum _{m=1}^{d}b_{m,n}u_{m}}$

for each *n*. Then, since the *b* <sub><i>m</i>,<i>n</i></sub> coefficients are in *K*, and the *u* <sub><i>m</i></sub> are linearly independent over *K*, we must have that *b* <sub><i>m</i>,<i>n</i></sub> = 0 for all *m* and all *n*. This shows that the elements *u* <sub><i>m</i></sub> *w* <sub><i>n</i></sub> are linearly independent over *K*. This concludes the proof.

### Proof of the formula in the infinite case

In this case, we start with bases *u* <sub>α</sub> and *w* <sub>β</sub> of *L* / *K* and *M* / *L* respectively, where α is taken from an indexing set *A*, and β from an indexing set *B*. Using an entirely similar argument as the one above, we find that the products *u* <sub>α</sub> *w* <sub>β</sub> form a basis for *M* / *K*. These are indexed by the [Cartesian product](https://en.wikipedia.org/wiki/Cartesian_product "Cartesian product") *A* × *B*, which by definition has [cardinality](https://en.wikipedia.org/wiki/Cardinality "Cardinality") equal to the product of the cardinalities of *A* and *B*.

[[degree of a field extension]]

- The [finite field](https://en.wikipedia.org/wiki/Finite_field "Finite field") (or Galois field) **GF** (125) = **GF** (5 <sup>3</sup>) has degree 3 over its subfield **GF** (5). More generally, if *p* is a prime and *n*, *m* are positive integers with *n* dividing *m*, then \[**GF** (*p* <sup><i>m</i></sup>):**GF** (*p* <sup><i>n</i></sup>)\] = *m* / *n*.
- The field extension **C** (*T*)/ **C**, where **C** (*T*) is the field of [rational functions](https://en.wikipedia.org/wiki/Rational_function "Rational function") over **C**, has infinite degree (indeed it is a [purely transcendental](https://en.wikipedia.org/wiki/Purely_transcendental "Purely transcendental") extension). This can be seen by observing that the elements 1, *T*, *T* <sup>2</sup>, etc., are linearly independent over **C**.
- The field extension **C** (*T* <sup>2</sup>) also has infinite degree over **C**. However, if we view **C** (*T* <sup>2</sup>) as a subfield of **C** (*T*), then in fact \[**C** (*T*):**C** (*T* <sup>2</sup>)\] = 2. More generally, if *X* and *Y* are [algebraic curves](https://en.wikipedia.org/wiki/Algebraic_curve "Algebraic curve") over a field *K*, and *F*: *X* → *Y* is a surjective [morphism](https://en.wikipedia.org/wiki/Morphism "Morphism") between them of degree *d*, then the [function fields](https://en.wikipedia.org/wiki/Function_field_of_an_algebraic_variety "Function field of an algebraic variety") *K* (*X*) and *K* (*Y*) are both of infinite degree over *K*, but the degree \[*K* (*X*):*K* (*Y*)\] turns out to be equal to *d*.

## Generalization

Given two [division rings](https://en.wikipedia.org/wiki/Division_ring "Division ring") *E* and *F* with *F* contained in *E* and the multiplication and addition of *F* being the restriction of the operations in *E*, we can consider *E* as a vector space over *F* in two ways: having the scalars act on the left, giving a dimension \[*E*:*F*\] <sub>l</sub>, and having them act on the right, giving a dimension \[*E*:*F*\] <sub>r</sub>. The two dimensions need not agree. Both dimensions however satisfy a multiplication formula for towers of division rings; the proof above applies to left-acting scalars without change.

## References

- page 215, [Jacobson, N.](https://en.wikipedia.org/wiki/Nathan_Jacobson "Nathan Jacobson") (1985). *Basic Algebra I*. W. H. Freeman and Company. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [0-7167-1480-9](https://en.wikipedia.org/wiki/Special:BookSources/0-7167-1480-9 "Special:BookSources/0-7167-1480-9"). Proof of the multiplicativity formula.
- page 465, [Jacobson, N.](https://en.wikipedia.org/wiki/Nathan_Jacobson "Nathan Jacobson") (1989). *Basic Algebra II*. W. H. Freeman and Company. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [0-7167-1933-9](https://en.wikipedia.org/wiki/Special:BookSources/0-7167-1933-9 "Special:BookSources/0-7167-1933-9"). Briefly discusses the infinite dimensional case.
