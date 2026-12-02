---
title: "Characteristic (algebra)"
source: "https://en.wikipedia.org/wiki/Characteristic_(algebra)"
author:
  - "[[Wikipedia]]"
published: 2001-11-28
created: 2026-09-10
description:
tags:
  - "clippings"
---

In [mathematics](https://en.wikipedia.org/wiki/Mathematics "Mathematics"), [[characteristic]]

## Motivation

The special definition of the characteristic zero is motivated by the equivalent definitions characterized in the next section, where the characteristic zero is not required to be considered separately.

The characteristic may also be taken to be the [exponent](https://en.wikipedia.org/wiki/Exponent_(group_theory) "Exponent (group theory)") of the ring's [additive group](https://en.wikipedia.org/wiki/Additive_group "Additive group"), that is, the smallest positive integer ${\displaystyle n}$ such that:[^3] <sup><span title="Page:  198, Def. 23.12">(p 198, Def. 23.12)</span></sup>

${\displaystyle \underbrace {a+\cdots +a} _{n{\text{ summands}}}=0}$

for every element ${\displaystyle a}$ of the ring (again, if ${\displaystyle n}$ exists; otherwise zero). This definition is equivalent for a ring, because of [distributivity](https://en.wikipedia.org/wiki/Distributivity "Distributivity"). For [rngs](https://en.wikipedia.org/wiki/Rng_(mathematics) "Rng (mathematics)") (rings without identity), the former definition is nonsensical, and the latter definition is generally used.

[Integers](https://en.wikipedia.org/wiki/Integer "Integer"), [rational numbers](https://en.wikipedia.org/wiki/Rational_number "Rational number") and [real numbers](https://en.wikipedia.org/wiki/Real_number "Real number") have characteristic 0.

The [integers modulo *n*](https://en.wikipedia.org/wiki/Modular_arithmetic#integers_modulo_m "Modular arithmetic") have characteristic ${\displaystyle n}$.

Every [Boolean ring](https://en.wikipedia.org/wiki/Boolean_ring "Boolean ring") has characteristic 2.

[[characteristic]]

## Equivalent characterizations

- The characteristic of a ring ${\displaystyle R}$ is the [natural number](https://en.wikipedia.org/wiki/Natural_number "Natural number") ${\displaystyle n}$ such that ${\displaystyle n\mathbb {Z} }$ is the [kernel](https://en.wikipedia.org/wiki/Kernel_(ring_theory) "Kernel (ring theory)") of the unique [ring homomorphism](https://en.wikipedia.org/wiki/Ring_homomorphism "Ring homomorphism") from ${\displaystyle \mathbb {Z} }$ to ${\displaystyle R}$.[^1]
- The characteristic is the [natural number](https://en.wikipedia.org/wiki/Natural_number "Natural number") ${\displaystyle n}$ such that ${\displaystyle R}$ contains a [subring](https://en.wikipedia.org/wiki/Subring "Subring") [isomorphic](https://en.wikipedia.org/wiki/Ring_homomorphism "Ring homomorphism") to the [factor ring](https://en.wikipedia.org/wiki/Factor_ring "Factor ring") ${\displaystyle \mathbb {Z} /n\mathbb {Z} }$, which is the [image](https://en.wikipedia.org/wiki/Image_(mathematics) "Image (mathematics)") of the above homomorphism.
- When the non-negative integers ${\displaystyle \{0,1,2,3,\dots \}}$ are [partially ordered](https://en.wikipedia.org/wiki/Partially_ordered_set "Partially ordered set") by divisibility, then ${\displaystyle 1}$ is the smallest and ${\displaystyle 0}$ is the largest. Then the characteristic of a ring is the smallest value of ${\displaystyle n}$ for which ${\displaystyle n\cdot 1=0}$. If nothing "smaller" (in this ordering) than 0 will suffice, then the characteristic is ${\displaystyle 0}$. This is the appropriate partial ordering because of such facts as that ${\displaystyle \operatorname {char} (A\times B)}$ is the [least common multiple](https://en.wikipedia.org/wiki/Least_common_multiple "Least common multiple") of ${\displaystyle \operatorname {char} (A)}$ and ${\displaystyle \operatorname {char} (B)}$, and that no ring homomorphism ${\displaystyle f:A\to B}$ exists unless ${\displaystyle \operatorname {char} (B)}$ divides ${\displaystyle \operatorname {char} (A)}$.
- The characteristic of a ring ${\displaystyle R}$ is ${\displaystyle n}$ precisely if the statement ${\displaystyle ka=0}$ for all ${\displaystyle a\in R}$ implies that ${\displaystyle k}$ is a multiple of ${\displaystyle n}$.

## Case of rings

If *R* and *S* are [rings](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)") and there exists a [ring homomorphism](https://en.wikipedia.org/wiki/Ring_homomorphism "Ring homomorphism") *R* → *S*, then the characteristic of *S* divides the characteristic of *R*. This can sometimes be used to exclude the possibility of certain ring homomorphisms. The only ring with characteristic 1 is the [zero ring](https://en.wikipedia.org/wiki/Zero_ring "Zero ring"), which has only a single element 0. If a nontrivial ring *R* does not have any nontrivial [zero divisors](https://en.wikipedia.org/wiki/Zero_divisor "Zero divisor"), then its characteristic is either 0 or [prime](https://en.wikipedia.org/wiki/Prime_number "Prime number"). In particular, this applies to all [fields](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)"), to all [integral domains](https://en.wikipedia.org/wiki/Integral_domain "Integral domain"), and to all [division rings](https://en.wikipedia.org/wiki/Division_ring "Division ring"). Any ring of characteristic zero is infinite.

The ring ${\displaystyle \mathbb {Z} /n\mathbb {Z} }$ of integers [modulo](https://en.wikipedia.org/wiki/Modular_arithmetic "Modular arithmetic") *n* has characteristic *n*. If *R* is a [subring](https://en.wikipedia.org/wiki/Subring "Subring") of *S*, then *R* and *S* have the same characteristic. For example, if *p* is prime and *q* (*X*) is an [irreducible polynomial](https://en.wikipedia.org/wiki/Irreducible_polynomial "Irreducible polynomial") with coefficients in the field ${\displaystyle \mathbb {F} _{p}}$ with p elements, then the [quotient ring](https://en.wikipedia.org/wiki/Quotient_ring "Quotient ring") ${\displaystyle \mathbb {F} _{p}[X]/(q(X))}$ is a field of characteristic *p*. Another example: The field ${\displaystyle \mathbb {C} }$ of [complex numbers](https://en.wikipedia.org/wiki/Complex_number "Complex number") contains ${\displaystyle \mathbb {Z} }$, so the characteristic of ${\displaystyle \mathbb {C} }$ is 0.

A ${\displaystyle \mathbb {Z} /n\mathbb {Z} }$ -algebra is equivalently a ring whose characteristic divides *n*. This is because for every ring *R* there is a ring homomorphism ${\displaystyle \mathbb {Z} \to R}$, and this map factors through ${\displaystyle \mathbb {Z} /n\mathbb {Z} }$ if and only if the characteristic of *R* divides *n*. In this case for any *r* in the ring, then adding *r* to itself *n* times gives *nr* = 0.

If a commutative ring *R* has *prime characteristic* *p*, then we have (*x* + *y*) <sup><i>p</i></sup> = *x* <sup><i>p</i></sup> + *y* <sup><i>p</i></sup> for all elements *x* and *y* in *R* – the normally incorrect " [freshman's dream](https://en.wikipedia.org/wiki/Freshman's_dream "Freshman's dream") " holds for power *p*. The map *x* ↦ *x* <sup><i>p</i></sup> then defines a [ring homomorphism](https://en.wikipedia.org/wiki/Ring_homomorphism "Ring homomorphism") *R* → *R*, which is called the *[Frobenius homomorphism](https://en.wikipedia.org/wiki/Frobenius_homomorphism "Frobenius homomorphism")*. If *R* is also an [integral domain](https://en.wikipedia.org/wiki/Integral_domain "Integral domain"), the homomorphism is [injective](https://en.wikipedia.org/wiki/Injective "Injective").

## Case of fields

As mentioned above, the characteristic of any [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)") is either 0 or a prime number. A field of non-zero characteristic is called a field of *finite characteristic* or *positive characteristic* or *prime characteristic*. The *characteristic exponent* is defined similarly, except that it is equal to 1 when the characteristic is 0; otherwise it has the same value as the characteristic.[^4]

Any field *F* has a unique minimal [subfield](https://en.wikipedia.org/wiki/Field_extension "Field extension"), also called its [prime field](https://en.wikipedia.org/wiki/Prime_field "Prime field"). This subfield is isomorphic to either the [rational number](https://en.wikipedia.org/wiki/Rational_number "Rational number") field ${\displaystyle \mathbb {Q} }$ or a finite field ${\displaystyle \mathbb {F} _{p}}$ of prime order. Two prime fields of the same characteristic are isomorphic, and this isomorphism is unique. In other words, there is essentially a unique prime field in each characteristic.

### Fields of characteristic zero

The fields of *characteristic zero* are those that have a subfield isomorphic to the field ⁠ ${\displaystyle \mathbb {Q} }$ ⁠ of the [rational numbers](https://en.wikipedia.org/wiki/Rational_number "Rational number"). The most common of such fields are the subfields of the field ⁠ ${\displaystyle \mathbb {C} }$ ⁠ of the [complex numbers](https://en.wikipedia.org/wiki/Complex_number "Complex number"); this includes the [real numbers](https://en.wikipedia.org/wiki/Real_number "Real number") ${\displaystyle \mathbb {R} }$ and all [algebraic number fields](https://en.wikipedia.org/wiki/Algebraic_number_field "Algebraic number field").

Other fields of characteristic zero are the [p-adic fields](https://en.wikipedia.org/wiki/P-adic_field "P-adic field") that are widely used in number theory.

Fields of [rational fractions](https://en.wikipedia.org/wiki/Rational_fraction "Rational fraction") over the integers or a field of characteristic zero are other common examples.

[Ordered fields](https://en.wikipedia.org/wiki/Ordered_field "Ordered field") always have characteristic zero; they include ${\displaystyle \mathbb {Q} }$ and ${\displaystyle \mathbb {R} .}$

### Fields of prime characteristic

The [finite field](https://en.wikipedia.org/wiki/Finite_field "Finite field") ${\displaystyle \mathbb {F} _{p^{n}}}$ has characteristic ${\displaystyle p}$.

There exist infinite fields of prime characteristic. For example, the field of all [rational functions](https://en.wikipedia.org/wiki/Rational_function "Rational function") over ${\displaystyle \mathbb {Z} /p\mathbb {Z} }$, the [algebraic closure](https://en.wikipedia.org/wiki/Algebraic_closure "Algebraic closure") of ${\displaystyle \mathbb {Z} /p\mathbb {Z} }$ or the field of [formal Laurent series](https://en.wikipedia.org/wiki/Formal_power_series "Formal power series") ${\displaystyle \mathbb {Z} /p\mathbb {Z} ((T))}$.

The size of any [finite ring](https://en.wikipedia.org/wiki/Finite_ring "Finite ring") of prime characteristic ${\displaystyle p}$ is a power of ${\displaystyle p}$. Since in that case it contains ${\displaystyle \mathbb {Z} /p\mathbb {Z} }$ it is also a [vector space](https://en.wikipedia.org/wiki/Vector_space "Vector space") over that field, and from [linear algebra](https://en.wikipedia.org/wiki/Linear_algebra "Linear algebra") we know that the sizes of finite vector spaces over finite fields are a power of the size of the field. This also shows that the size of any finite vector space is a prime power.[^2]

[^1]: The requirements of ring homomorphisms are such that there can be only one (in fact, exactly one) homomorphism from the ring of integers to any ring; in the language of [category theory](https://en.wikipedia.org/wiki/Category_theory "Category theory"), ${\displaystyle \mathbb {Z} }$ is an [initial object](https://en.wikipedia.org/wiki/Initial_object "Initial object") of the [category of rings](https://en.wikipedia.org/wiki/Category_of_rings "Category of rings"). Again this applies when a ring has a multiplicative identity element (which is preserved by ring homomorphisms).

[^2]: It is a vector space over a finite field, which we have shown to be of size ${\displaystyle p^{n}}$, so its size is ${\displaystyle (p^{n})^{m}=p^{nm}}$.

[^3]: Fraleigh, John B.; Brand, Neal E. (2020). [*A First Course in Abstract Algebra*](https://www.pearson.com/us/higher-education/program/Fraleigh-Pearson-e-Text-First-Course-in-Abstract-Algebra-A-Access-Card-8th-Edition/PGM282304.html) (8th ed.). [Pearson Education](https://en.wikipedia.org/wiki/Pearson_Education "Pearson Education").

[^4]: [Bourbaki, Nicolas](https://en.wikipedia.org/wiki/Nicolas_Bourbaki "Nicolas Bourbaki") (2003). ["5. Characteristic exponent of a field. Perfect fields"](https://books.google.com/books?id=GXT1CAAAQBAJ&pg=RA1-PA7). *Algebra II, Chapters 4–7*. Springer. p. A.V.7. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1007/978-3-642-61698-3](https://doi.org/10.1007%2F978-3-642-61698-3). [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-3-540-00706-7](https://en.wikipedia.org/wiki/Special:BookSources/978-3-540-00706-7 "Special:BookSources/978-3-540-00706-7").
