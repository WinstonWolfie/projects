---
title: "Absorbing element"
source: "https://en.wikipedia.org/wiki/Absorbing_element"
author:
  - "[[Wikipedia]]"
published: 2007-11-12
created: 2026-08-31
description:
tags:
  - "clippings"
---

In [mathematics](https://en.wikipedia.org/wiki/Mathematics "Mathematics"), an **absorbing element** (or **annihilating element**) is a special type of element of a [set](https://en.wikipedia.org/wiki/Set_(mathematics) "Set (mathematics)") with respect to a [binary operation](https://en.wikipedia.org/wiki/Binary_operation "Binary operation") on that set. The result of combining an absorbing element with any element of the set is the absorbing element itself. In [semigroup](https://en.wikipedia.org/wiki/Semigroup "Semigroup") theory, the absorbing element is called a **[zero element](https://en.wikipedia.org/wiki/Semigroup#Identity_and_zero "Semigroup")** [^1] [^2] because there is no risk of confusion with [other notions of zero](https://en.wikipedia.org/wiki/Zero_element "Zero element"), with the notable exception: under additive notation *zero* may, quite naturally, denote the neutral element of a monoid. In this article "zero element" and "absorbing element" are synonymous.

## Definition

Formally, let ${\displaystyle (S,*)}$ be a set ${\displaystyle S}$ with a closed binary operation ${\displaystyle *}$ on it (known as a [magma](https://en.wikipedia.org/wiki/Magma_(algebra) "Magma (algebra)")). A **zero element** (or an **absorbing** / **annihilating element**) is an element ${\displaystyle z}$ such that for all ${\displaystyle s}$ in ${\displaystyle S}$, ${\displaystyle z*s=s*z=z}$. This notion can be refined to the notions of **left zero**, where one requires only that ${\displaystyle z*s=z}$, and **right zero**, where ${\displaystyle s*z=z}$.[^2]

Absorbing elements are particularly interesting for [semigroups](https://en.wikipedia.org/wiki/Semigroup "Semigroup"), especially the multiplicative semigroup of a [semiring](https://en.wikipedia.org/wiki/Semiring "Semiring"). In the case of a semiring with ${\displaystyle 0}$, the definition of an absorbing element is sometimes relaxed so that it is not required to absorb ${\displaystyle 0}$; otherwise, ${\displaystyle 0}$ would be the only absorbing element.[^3]

## Properties

- If a magma has both a left zero ${\displaystyle z}$ and a right zero ${\displaystyle z'}$, then it has a zero, since ${\displaystyle z=z*z'=z'}$.
- A magma can have at most one zero element.

## Examples

[[absorbing element]]

- [Floating point](https://en.wikipedia.org/wiki/Floating_point "Floating point") arithmetics as defined in IEEE-754 standard contains a special value called Not-a-Number (${\displaystyle \mathrm {NaN} }$). It is an absorbing element for every operation; i.e., ${\displaystyle x+\mathrm {NaN} =\mathrm {NaN} +x=\mathrm {NaN} }$, ${\displaystyle x-\mathrm {NaN} =\mathrm {NaN} -x=\mathrm {NaN} }$, etc.
- The set of [binary relations](https://en.wikipedia.org/wiki/Binary_relations "Binary relations") over a set ${\displaystyle X}$, together with the [composition of relations](https://en.wikipedia.org/wiki/Composition_of_relations "Composition of relations") forms a [monoid](https://en.wikipedia.org/wiki/Monoid "Monoid") with zero, where the zero element is the [empty relation](https://en.wikipedia.org/wiki/Empty_relation "Empty relation") ([empty set](https://en.wikipedia.org/wiki/Empty_set "Empty set")).
- The closed interval ${\displaystyle H=[0,1]}$ with ${\displaystyle x*y=\min(x,y)}$ is also a monoid with zero, and the zero element is ${\displaystyle 0}$.
- More examples:

<table><tbody><tr><th>Domain</th><th colspan="2">Operation</th><th colspan="2">Absorber</th></tr><tr><td><a href="https://en.wikipedia.org/wiki/Real_number">real numbers</a></td><td><math>{\displaystyle \cdot }</math></td><td>multiplication</td><td><a href="https://en.wikipedia.org/wiki/0_(number)">0</a></td><td></td></tr><tr><td><a href="https://en.wikipedia.org/wiki/Integer">integers</a></td><td><math>{\displaystyle \gcd }</math></td><td><a href="https://en.wikipedia.org/wiki/Greatest_common_divisor">greatest common divisor</a></td><td>1</td><td></td></tr><tr><td><math>{\displaystyle n}</math> -by- <math>{\displaystyle n}</math> square <a href="https://en.wikipedia.org/wiki/Matrix_(mathematics)">matrices</a></td><td></td><td><a href="https://en.wikipedia.org/wiki/Matrix_multiplication">matrix multiplication</a></td><td></td><td><a href="https://en.wikipedia.org/wiki/Zero_matrix">matrix of all zeroes</a></td></tr><tr><td rowspan="2"><a href="https://en.wikipedia.org/wiki/Extended_real_number_line">extended real numbers</a></td><td><math>{\displaystyle \min,\inf }</math></td><td>minimum/infimum</td><td><math>{\displaystyle -\infty }</math></td><td></td></tr><tr><td><math>{\displaystyle \max,\sup }</math></td><td>maximum/supremum</td><td><math>{\displaystyle +\infty }</math></td><td></td></tr><tr><td><a href="https://en.wikipedia.org/wiki/Set_(mathematics)">sets</a></td><td><math>{\displaystyle \cap }</math></td><td>intersection</td><td><math>{\displaystyle \varnothing }</math></td><td><a href="https://en.wikipedia.org/wiki/Empty_set">empty set</a></td></tr><tr><td>subsets of a set <math>{\displaystyle M}</math></td><td><math>{\displaystyle \cup }</math></td><td>union</td><td><math>{\displaystyle M}</math></td><td></td></tr><tr><td rowspan="2"><a href="https://en.wikipedia.org/wiki/Boolean_algebra">Boolean logic</a></td><td><math>{\displaystyle \land }</math></td><td><a href="https://en.wikipedia.org/wiki/Logical_conjunction">logical and</a></td><td><math>{\displaystyle \bot }</math></td><td>falsity</td></tr><tr><td><math>{\displaystyle \lor }</math></td><td><a href="https://en.wikipedia.org/wiki/Logical_disjunction">logical or</a></td><td><math>{\displaystyle \top }</math></td><td>truth</td></tr></tbody></table>

[^1]: [Howie 1995](#CITEREFHowie1995), pp. 2–3

[^2]: [Kilp, Knauer & Mikhalev 2000](#CITEREFKilpKnauerMikhalev2000), pp. 14–15

[^3]: [Golan 1999](#CITEREFGolan1999), p. 67
