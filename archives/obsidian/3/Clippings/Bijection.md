---
title: "Bijection"
source: "https://en.wikipedia.org/wiki/Bijection"
author:
  - "[[Wikipedia]]"
published: 2001-01-27
created: 2026-09-02
description:
tags:
  - "clippings"
---

![](https://upload.wikimedia.org/wikipedia/commons/thumb/a/a5/Bijection.svg/250px-Bijection.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

A bijective function, f: X → Y, where set X is {1, 2, 3, 4} and set Y is {D, C, B, A}. For example, (1) = D.

In [mathematics](https://en.wikipedia.org/wiki/Mathematics "Mathematics"), [[bijection]]

A function is bijective if and only if it is [invertible](https://en.wikipedia.org/wiki/Inverse_function "Inverse function"); that is, a function ${\displaystyle f:X\to Y}$ is bijective if and only if there is a function ${\displaystyle g:Y\to X,}$ the *inverse* of f, such that each of the two ways for [composing](https://en.wikipedia.org/wiki/Function_composition "Function composition") the two functions produces an [identity function](https://en.wikipedia.org/wiki/Identity_function "Identity function"): ${\displaystyle g(f(x))=x}$ for each ${\displaystyle x}$ in ${\displaystyle X}$ and ${\displaystyle f(g(y))=y}$ for each ${\displaystyle y}$ in ${\displaystyle Y.}$

For example, the *multiplication by two* defines a bijection from the [integers](https://en.wikipedia.org/wiki/Integer "Integer") to the [even numbers](https://en.wikipedia.org/wiki/Even_number "Even number"), which has the *division by two* as its inverse function.

A function is bijective if and only if it is both [injective](https://en.wikipedia.org/wiki/Injective "Injective") (or *one-to-one*)—meaning that each element in the codomain is mapped from at most one element of the domain—and [surjective](https://en.wikipedia.org/wiki/Surjective "Surjective") (or *onto*)—meaning that each element of the codomain is mapped from at least one element of the domain. The term *one-to-one correspondence* must not be confused with *[one-to-one function](https://en.wikipedia.org/wiki/One-to-one_function "One-to-one function")*, which means injective but not necessarily surjective.

The elementary operation of [counting](https://en.wikipedia.org/wiki/Counting "Counting") establishes a bijection from some [finite set](https://en.wikipedia.org/wiki/Finite_set "Finite set") to the first [natural numbers](https://en.wikipedia.org/wiki/Natural_number "Natural number") (1, 2, 3,...), up to the number of elements in the counted set. It results that two finite sets have the same number of elements if and only if there exists a bijection between them. More generally, two sets are said to have the same [cardinal number](https://en.wikipedia.org/wiki/Cardinal_number "Cardinal number") if there exists a bijection between them.

A bijective function from a set to itself is also called a [permutation](https://en.wikipedia.org/wiki/Permutation "Permutation"),[^1] and the set of all permutations of a set forms its [symmetric group](https://en.wikipedia.org/wiki/Symmetric_group "Symmetric group").

Some bijections with further properties have received specific names, which include [automorphisms](https://en.wikipedia.org/wiki/Automorphism "Automorphism"), [isomorphisms](https://en.wikipedia.org/wiki/Isomorphism "Isomorphism"), [homeomorphisms](https://en.wikipedia.org/wiki/Homeomorphism "Homeomorphism"), [diffeomorphisms](https://en.wikipedia.org/wiki/Diffeomorphism "Diffeomorphism"), [permutations](https://en.wikipedia.org/wiki/Permutation "Permutation"), and most [geometric transformations](https://en.wikipedia.org/wiki/Geometric_transformation "Geometric transformation"). [Galois correspondences](https://en.wikipedia.org/wiki/Galois_correspondence "Galois correspondence") are bijections between sets of [mathematical objects](https://en.wikipedia.org/wiki/Mathematical_object "Mathematical object") of apparently very different nature.

## Definition

For a [binary relation](https://en.wikipedia.org/wiki/Binary_relation "Binary relation") pairing elements of set *X* with elements of set *Y* to be a bijection, four properties must hold:

1. each element of *X* must be paired with at least one element of *Y*,
2. no element of *X* may be paired with more than one element of *Y*,
3. each element of *Y* must be paired with at least one element of *X*, and
4. no element of *Y* may be paired with more than one element of *X*.

Satisfying properties (1) and (2) means that a pairing is a [function](https://en.wikipedia.org/wiki/Function_(mathematics) "Function (mathematics)") with [domain](https://en.wikipedia.org/wiki/Domain_of_a_function "Domain of a function") *X*. It is more common to see properties (1) and (2) written as a single statement: Every element of *X* is paired with exactly one element of *Y*. Functions which satisfy property (3) are said to be " [onto](https://en.wikipedia.org/wiki/Onto "Onto") *Y* " and are called [surjections](https://en.wikipedia.org/wiki/Surjective_function "Surjective function") (or *surjective functions*). Functions which satisfy property (4) are said to be " [one-to-one functions](https://en.wikipedia.org/wiki/One-to-one_function "One-to-one function") " and are called [injections](https://en.wikipedia.org/wiki/Injective_function "Injective function") (or *injective functions*).[^2] With this terminology, a bijection is a function which is both a surjection and an injection, or using other words, a bijection is a function which is both "one-to-one" and "onto".[^3]

## Examples

Every map from [the empty set](https://en.wikipedia.org/wiki/Empty_set "Empty set") to itself is a bijection.

### Batting line-up of a baseball or cricket team

Consider the [batting line-up](https://en.wikipedia.org/wiki/Batting_order_(baseball) "Batting order (baseball)") of a baseball or [cricket](https://en.wikipedia.org/wiki/Cricket "Cricket") team (or any list of all the players of any sports team where every player holds a specific spot in a line-up). The set *X* will be the players on the team (of size nine in the case of baseball) and the set *Y* will be the positions in the batting order (1st, 2nd, 3rd, etc.) The "pairing" is given by which player is in what position in this order. Property (1) is satisfied since each player is somewhere in the list. Property (2) is satisfied since no player bats in two (or more) positions in the order. Property (3) says that for each position in the order, there is some player batting in that position and property (4) states that two or more players are never batting in the same position in the list.

### Seats and students of a classroom

In a classroom, there are a certain number of seats. A group of students enter the room and the instructor asks them to be seated. After a quick look around the room, the instructor declares that there is a bijection between the set of students and the set of seats, where each student is paired with the seat they are sitting in. What the instructor observed in order to reach this conclusion was that:

1. Every student was in a seat (there was no one standing),
2. No student was in more than one seat,
3. Every seat had someone sitting there (there were no empty seats), and
4. No seat had more than one student in it.

The instructor was able to conclude that there were just as many seats as there were students, without having to count either set.

### Fingerprints

Consider a sample of 100 distinct individuals and the corresponding set of their [fingerprints](https://en.wikipedia.org/wiki/Fingerprint "Fingerprint"). Assuming that no two individuals in that sample share the same fingerprint, the set is one-to-one (injective). Furthermore, there aren’t any fingerprints without an individual; the set is onto (surjective). Since both sets have the same [cardinality](https://en.wikipedia.org/wiki/Cardinality "Cardinality") and the sets are injective and surjective, then it follows there’s a bijection between the set of individuals and their fingerprints.

## More mathematical examples

![n mod 2 + (-1)^(n+1) n](https://en.wikipedia.org/wiki/File:A_bijection_from_N_to_Z.png)

Bijection from the natural numbers to the integers, which maps 2 n to − and 2 + 1 to n+1, for ≥ 0.

- For any set *X*, the [identity function](https://en.wikipedia.org/wiki/Identity_function "Identity function") **1** <sub><i>X</i></sub>: *X* → *X*, **1** <sub><i>X</i></sub> (*x*) = *x* is bijective.
- The [multiplicative inverse](https://en.wikipedia.org/wiki/Multiplicative_inverse "Multiplicative inverse") function gives a bijection of the [unit interval](https://en.wikipedia.org/wiki/Unit_interval "Unit interval") (0, 1) with the semi-infinite interval (1, +∞).
- The function *f*: **R** → **R**, *f* (*x*) = 2 *x* + 1 is bijective, since for each *y* there is a unique *x* = (*y* − 1)/2 such that *f* (*x*) = *y*. More generally, any [linear function](https://en.wikipedia.org/wiki/Linear_function "Linear function") over the reals, *f*: **R** → **R**, *f* (*x*) = *ax* + *b* (where *a* is non-zero) is a bijection. Each real number *y* is obtained from (or paired with) the real number *x* = (*y* − *b*)/ *a*.
- The function *f*: **R** → (−π/2, π/2), given by *f* (*x*) = arctan(*x*) is bijective, since each real number *x* is paired with exactly one angle *y* in the interval (−π/2, π/2) so that tan(*y*) = *x* (that is, *y* = arctan(*x*)). If the [codomain](https://en.wikipedia.org/wiki/Codomain "Codomain") (−π/2, π/2) was made larger to include an integer multiple of π/2, then this function would no longer be onto (surjective), since there is no real number which could be paired with the multiple of π/2 by this arctan function.
- The [exponential function](https://en.wikipedia.org/wiki/Exponential_function "Exponential function"), *g*: **R** → **R**, *g* (*x*) = e <sup><i>x</i></sup>, is not bijective: for instance, there is no *x* in **R** such that *g* (*x*) = −1, showing that *g* is not onto (surjective). However, if the codomain is restricted to the positive real numbers ${\displaystyle \mathbb {R} ^{+}\equiv \left(0,\infty \right)}$, then *g* would be bijective; its inverse (see below) is the [natural logarithm](https://en.wikipedia.org/wiki/Natural_logarithm "Natural logarithm") function ln.
- The function *h*: **R** → **R** <sup>+</sup>, *h* (*x*) = *x* <sup>2</sup> is not bijective: for instance, *h* (−1) = *h* (1) = 1, showing that *h* is not one-to-one (injective). However, if the [domain](https://en.wikipedia.org/wiki/Domain_of_a_function "Domain of a function") is restricted to ${\displaystyle \mathbb {R} _{0}^{+}\equiv \left[0,\infty \right)}$, then *h* would be bijective; its inverse is the positive square root function.
- By [Schröder–Bernstein theorem](https://en.wikipedia.org/wiki/Schr%C3%B6der%E2%80%93Bernstein_theorem "Schröder–Bernstein theorem"), given any two sets *X* and *Y*, and two injective functions *f*: *X → Y* and *g*: *Y → X*, there exists a bijective function *h*: *X → Y*.

## Inverses

A bijection *f* with domain *X* (indicated by *f*: *X → Y* in [functional notation](https://en.wikipedia.org/wiki/Function_(mathematics)#Notation "Function (mathematics)")) also defines a [converse relation](https://en.wikipedia.org/wiki/Converse_relation "Converse relation") starting in *Y* and going to *X* (by turning the arrows around). The process of "turning the arrows around" for an arbitrary function does not, *in general*, yield a function, but properties (3) and (4) of a bijection say that this inverse relation is a function with domain *Y*. Moreover, properties (1) and (2) then say that this inverse *function* is a surjection and an injection, that is, the [inverse function](https://en.wikipedia.org/wiki/Inverse_function "Inverse function") exists and is also a bijection. Functions that have inverse functions are said to be [invertible](https://en.wikipedia.org/wiki/Invertible_function "Invertible function"). A function is invertible if and only if it is a bijection.

Stated in concise mathematical notation, a function *f*: *X → Y* is bijective if and only if it satisfies the condition

for every *y* in *Y* there is a unique *x* in *X* with *y* = *f* (*x*).

Continuing with the baseball batting line-up example, the function that is being defined takes as input the name of one of the players and outputs the position of that player in the batting order. Since this function is a bijection, it has an inverse function which takes as input a position in the batting order and outputs the player who will be batting in that position.

## Composition

![](https://upload.wikimedia.org/wikipedia/commons/thumb/a/a2/Bijective_composition.svg/330px-Bijective_composition.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

A bijection composed of an injection (X → Y) and a surjection (Y → Z).

The [composition](https://en.wikipedia.org/wiki/Function_composition "Function composition") ${\displaystyle g\,\circ \,f}$ of two bijections ${\displaystyle f:X\to Y}$ and ${\displaystyle g:Y\to Z}$ is a bijection, whose inverse is given by ${\displaystyle g\,\circ \,f}$ is ${\displaystyle (g\,\circ \,f)^{-1}\;=\;(f^{-1})\,\circ \,(g^{-1})}$.

Conversely, if the composition ${\displaystyle g\,\circ \,f}$ of two functions is bijective, it only follows that *f* is [injective](https://en.wikipedia.org/wiki/Injective_function "Injective function") and *g* is [surjective](https://en.wikipedia.org/wiki/Surjective_function "Surjective function").

## Cardinality

If *X* and *Y* are [finite sets](https://en.wikipedia.org/wiki/Finite_set "Finite set"), then there exists a bijection between the two sets *X* and *Y* [if and only if](https://en.wikipedia.org/wiki/If_and_only_if "If and only if") *X* and *Y* have the same number of elements. Indeed, in [axiomatic set theory](https://en.wikipedia.org/wiki/Axiomatic_set_theory "Axiomatic set theory"), this is taken as the definition of "same number of elements" ([equinumerosity](https://en.wikipedia.org/wiki/Equinumerosity "Equinumerosity")), and generalizing this definition to [infinite sets](https://en.wikipedia.org/wiki/Infinite_set "Infinite set") leads to the concept of [cardinal number](https://en.wikipedia.org/wiki/Cardinal_number "Cardinal number"), a way to distinguish the various sizes of infinite sets.

Any [infinite set](https://en.wikipedia.org/wiki/Infinite_set "Infinite set") that has a bijection to the [natural numbers](https://en.wikipedia.org/wiki/Natural_number "Natural number") is said to be countably infinite. Likewise, any infinite set that has a bijection with the [integers](https://en.wikipedia.org/wiki/Integer "Integer") or the [rational numbers](https://en.wikipedia.org/wiki/Rational_number "Rational number") is also countably infinite, since they also have a bijection to the natural numbers. This concept is integral to determining if some functions are countable.

For example, the set of all even integers f(n)=2n is countably infinite because there’s a bijection between the even integers and the natural numbers.

[[bijection]]

## Category theory

[[bijection]] However, the bijections are not always the isomorphisms for more complex categories. For example, in the category *[Grp](https://en.wikipedia.org/wiki/Category_of_groups "Category of groups")* of [groups](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)"), the morphisms must be [homomorphisms](https://en.wikipedia.org/wiki/Homomorphism "Homomorphism") since they must preserve the group structure, so the isomorphisms are *group isomorphisms* which are bijective homomorphisms.

## Generalization to partial functions

The notion of one-to-one correspondence generalizes to [partial functions](https://en.wikipedia.org/wiki/Partial_functions "Partial functions"), where they are called *partial bijections*, although partial bijections are only required to be injective. The reason for this relaxation is that a (proper) partial function is already undefined for a portion of its domain; thus there is no compelling reason to constrain its inverse to be a [total function](https://en.wikipedia.org/wiki/Total_function "Total function"), i.e. defined everywhere on its domain. The set of all partial bijections on a given base set is called the [symmetric inverse semigroup](https://en.wikipedia.org/wiki/Symmetric_inverse_semigroup "Symmetric inverse semigroup").[^4]

Another way of defining the same notion is to say that a partial bijection from *A* to *B* is any relation *R* (which turns out to be a partial function) with the property that *R* is the [graph of](https://en.wikipedia.org/wiki/Graph_of_a_function "Graph of a function") a bijection *f*:*A′* → *B′*, where *A′* is a [subset](https://en.wikipedia.org/wiki/Subset "Subset") of *A* and *B′* is a subset of *B*.[^5]

When the partial bijection is on the same set, it is sometimes called a *one-to-one partial [transformation](https://en.wikipedia.org/wiki/Transformation_(function) "Transformation (function)")*.[^6] An example is the [Möbius transformation](https://en.wikipedia.org/wiki/M%C3%B6bius_transformation "Möbius transformation") simply defined on the complex plane, rather than its completion to the extended complex plane.[^7]

## Gallery

- ![The sets X = {1, 2, 3} and Y = {A, B, C, D}, and a function mapping 1 to D, 2 to B, and 3 to A.](https://upload.wikimedia.org/wikipedia/commons/thumb/0/02/Injection.svg/250px-Injection.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)
	The sets X = {1, 2, 3} and Y = {A, B, C, D}, and a function mapping 1 to D, 2 to B, and 3 to A.
	An injective non-surjective function (injection, not a bijection)
- ![The sets X = {1, 2, 3, 4} and Y = {A, B, C, D}, and a function mapping 1 to D, 2 to B, 3 to C, and 4 to A.](https://upload.wikimedia.org/wikipedia/commons/thumb/a/a5/Bijection.svg/250px-Bijection.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)
	The sets X = {1, 2, 3, 4} and Y = {A, B, C, D}, and a function mapping 1 to D, 2 to B, 3 to C, and 4 to A.
	An injective surjective function (**bijection**)
- ![The sets X = {1, 2, 3, 4} and Y = {B, C, D}, and a function mapping 1 to D, 2 to B, 3 to C, and 4 to C.](https://upload.wikimedia.org/wikipedia/commons/thumb/6/6c/Surjection.svg/250px-Surjection.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)
	The sets X = {1, 2, 3, 4} and Y = {B, C, D}, and a function mapping 1 to D, 2 to B, 3 to C, and 4 to C.
	A non-injective surjective function (surjection, not a bijection)
- ![The sets X = {1, 2, 3, 4} and Y = {A, B, C, D}, and a function mapping 1 to D, 2 to B, 3 to C, and 4 to C.](https://upload.wikimedia.org/wikipedia/commons/thumb/d/d1/Not-Injection-Surjection.svg/250px-Not-Injection-Surjection.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)
	The sets X = {1, 2, 3, 4} and Y = {A, B, C, D}, and a function mapping 1 to D, 2 to B, 3 to C, and 4 to C.
	A non-injective non-surjective function (also not a bijection)

[^1]: [Hall 1959](#CITEREFHall1959), p. 3

[^2]: There are names associated to properties (1) and (2) as well. A relation which satisfies property (1) is called a *total relation* and a relation satisfying (2) is a *single valued relation*.

[^3]: ["Bijection, Injection, And Surjection | Brilliant Math & Science Wiki"](https://brilliant.org/wiki/bijection-injection-and-surjection/). *brilliant.org*. Retrieved 7 December 2019.

[^4]: Christopher Hollings (16 July 2014). [*Mathematics across the Iron Curtain: A History of the Algebraic Theory of Semigroups*](https://books.google.com/books?id=O9wJBAAAQBAJ&pg=PA251). American Mathematical Society. p. 251. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-1-4704-1493-1](https://en.wikipedia.org/wiki/Special:BookSources/978-1-4704-1493-1 "Special:BookSources/978-1-4704-1493-1").

[^5]: Francis Borceux (1994). [*Handbook of Categorical Algebra: Volume 2, Categories and Structures*](https://books.google.com/books?id=5i2v9q0m5XAC&pg=PA289). Cambridge University Press. p. 289. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-521-44179-7](https://en.wikipedia.org/wiki/Special:BookSources/978-0-521-44179-7 "Special:BookSources/978-0-521-44179-7").

[^6]: Pierre A. Grillet (1995). [*Semigroups: An Introduction to the Structure Theory*](https://books.google.com/books?id=yM544W1N2UUC&pg=PA228). CRC Press. p. 228. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-8247-9662-4](https://en.wikipedia.org/wiki/Special:BookSources/978-0-8247-9662-4 "Special:BookSources/978-0-8247-9662-4").

[^7]: John Meakin (2007). "Groups and semigroups: connections and contrasts". In C.M. Campbell; M.R. Quick; E.F. Robertson; G.C. Smith (eds.). *Groups St Andrews 2005 Volume 2*. Cambridge University Press. p. 367. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-521-69470-4](https://en.wikipedia.org/wiki/Special:BookSources/978-0-521-69470-4 "Special:BookSources/978-0-521-69470-4"). [preprint](https://www.math.unl.edu/~jmeakin2/groups%20and%20semigroups.pdf) citing Lawson, M. V. (1998). ["The Möbius Inverse Monoid"](https://doi.org/10.1006%2Fjabr.1997.7242). *Journal of Algebra*. **200** (2): 428–438. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1006/jabr.1997.7242](https://doi.org/10.1006%2Fjabr.1997.7242).
