---
title: Galois extension
source: https://en.wikipedia.org/wiki/Galois_extension
author:
  - "[[Wikipedia]]"
published: 2004-02-06
created: 2026-08-31
description:
tags:
  - clippings
  - galois-theory
---

In [mathematics](https://en.wikipedia.org/wiki/Mathematics "Mathematics"), [[Galois extension]] The significance of being a Galois extension is that the extension has a [Galois group](https://en.wikipedia.org/wiki/Galois_group "Galois group") and obeys the [fundamental theorem of Galois theory](https://en.wikipedia.org/wiki/Fundamental_theorem_of_Galois_theory "Fundamental theorem of Galois theory").[^1]

A result of [Emil Artin](https://en.wikipedia.org/wiki/Emil_Artin "Emil Artin") allows one to construct Galois extensions as follows: If *E* is a given field, and *G* is a finite group of automorphisms of *E* with fixed field *F*, then *E* / *F* is a Galois extension.[^3]

The property of an extension being Galois behaves well with respect to [field composition and intersection](https://en.wikipedia.org/wiki/Composite_field_(mathematics) "Composite field (mathematics)").[^4]

## Characterization of Galois extensions

An important theorem of [Emil Artin](https://en.wikipedia.org/wiki/Emil_Artin "Emil Artin") states that for a [finite extension](https://en.wikipedia.org/wiki/Finite_extension "Finite extension") ${\displaystyle E/F}$, each of the following statements is equivalent to the statement that ${\displaystyle E/F}$ is Galois:

- ${\displaystyle E/F}$ is a [normal extension](https://en.wikipedia.org/wiki/Normal_extension "Normal extension") and a [separable extension](https://en.wikipedia.org/wiki/Separable_extension "Separable extension").
- ${\displaystyle E}$ is a [splitting field](https://en.wikipedia.org/wiki/Splitting_field "Splitting field") of a set of [separable polynomials](https://en.wikipedia.org/wiki/Separable_polynomial "Separable polynomial") with coefficients in ${\displaystyle F}$.
- ${\displaystyle |\!\operatorname {Aut} (E/F)|=[E:F]}$, that is, the number of automorphisms equals the [degree](https://en.wikipedia.org/wiki/Degree_(field_theory) "Degree (field theory)") of the extension.

Other equivalent statements are:

- Every irreducible polynomial in ${\displaystyle F[x]}$ with at least one root in ${\displaystyle E}$ splits over ${\displaystyle E}$ and is separable.
- ${\displaystyle |\!\operatorname {Aut} (E/F)|\geq [E:F]}$, that is, the number of automorphisms is at least the degree of the extension.
- ${\displaystyle F}$ is the fixed field of a subgroup of ${\displaystyle \operatorname {Aut} (E)}$.
- ${\displaystyle F}$ is the fixed field of ${\displaystyle \operatorname {Aut} (E/F)}$.
- There is a one-to-one [correspondence](https://en.wikipedia.org/wiki/Fundamental_theorem_of_Galois_theory#Explicit_description_of_the_correspondence "Fundamental theorem of Galois theory") between subfields of ${\displaystyle E/F}$ and subgroups of ${\displaystyle \operatorname {Aut} (E/F)}$.

An infinite field extension ${\displaystyle E/F}$ is Galois if and only if ${\displaystyle E}$ is the union of finite Galois subextensions ${\displaystyle E_{i}/F}$ indexed by an (infinite) index set ${\displaystyle I}$, i.e. ${\displaystyle E=\bigcup _{i\in I}E_{i}}$ and the Galois group is an [inverse limit](https://en.wikipedia.org/wiki/Inverse_limit "Inverse limit") ${\displaystyle \operatorname {Aut} (E/F)=\varprojlim _{i\in I}{\operatorname {Aut} (E_{i}/F)}}$ where the inverse system is ordered by field inclusion ${\displaystyle E_{i}\subset E_{j}}$.[^5]

## Examples

There are two basic ways to construct examples of Galois extensions.

- Take any field ${\displaystyle E}$, any finite subgroup of ${\displaystyle \operatorname {Aut} (E)}$, and let ${\displaystyle F}$ be the fixed field.
- Take any field ${\displaystyle F}$, any separable polynomial in ${\displaystyle F[x]}$, and let ${\displaystyle E}$ be its [splitting field](https://en.wikipedia.org/wiki/Splitting_field "Splitting field").

[Adjoining](https://en.wikipedia.org/wiki/Adjunction_(field_theory) "Adjunction (field theory)") to the [rational number field](https://en.wikipedia.org/wiki/Rational_number_field "Rational number field") the [square root of 2](https://en.wikipedia.org/wiki/Square_root_of_2 "Square root of 2") gives a Galois extension, while adjoining the cubic root of 2 gives a non-Galois extension. Both these extensions are separable, because they have [characteristic zero](https://en.wikipedia.org/wiki/Characteristic_zero "Characteristic zero"). The first of them is the splitting field of ${\displaystyle x^{2}-2}$; the second has [normal closure](https://en.wikipedia.org/wiki/Normal_extension "Normal extension") that includes the complex [cubic roots of unity](https://en.wikipedia.org/wiki/Root_of_unity "Root of unity"), and so is not a splitting field. In fact, it has no automorphism other than the identity, because it is contained in the real numbers and ${\displaystyle x^{3}-2}$ has just one real root. For more detailed examples, see the page on the [fundamental theorem of Galois theory](https://en.wikipedia.org/wiki/Fundamental_theorem_of_Galois_theory "Fundamental theorem of Galois theory").

An [algebraic closure](https://en.wikipedia.org/wiki/Algebraic_closure "Algebraic closure") ${\displaystyle {\bar {K}}}$ of an arbitrary field ${\displaystyle K}$ is Galois over ${\displaystyle K}$ if and only if ${\displaystyle K}$ is a [perfect field](https://en.wikipedia.org/wiki/Perfect_field "Perfect field").

## Notes

## Citations

## References

- [Lang, Serge](https://en.wikipedia.org/wiki/Serge_Lang "Serge Lang") (2002), *[Algebra](https://en.wikipedia.org/wiki/Algebra_(Lang) "Algebra (Lang)")*, [Graduate Texts in Mathematics](https://en.wikipedia.org/wiki/Graduate_Texts_in_Mathematics "Graduate Texts in Mathematics"), vol. 211 (Revised third ed.), New York: Springer-Verlag, [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-387-95385-4](https://en.wikipedia.org/wiki/Special:BookSources/978-0-387-95385-4 "Special:BookSources/978-0-387-95385-4"), [MR](https://en.wikipedia.org/wiki/MR_(identifier) "MR (identifier)") [1878556](https://mathscinet.ams.org/mathscinet-getitem?mr=1878556)

[^1]: See the article [Galois group](https://en.wikipedia.org/wiki/Galois_group "Galois group") for definitions of some of these terms and some examples.

[^2]: [Lang 2002](#CITEREFLang2002), p. 262.

[^3]: [Lang 2002](#CITEREFLang2002), p. 264, Theorem 1.8.

[^4]: [Milne 2022](#CITEREFMilne2022), p. 40f, ch. 3 and 7.

[^5]: [Milne 2022](#CITEREFMilne2022), p. 102, example 7.26.
