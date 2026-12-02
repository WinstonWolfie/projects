---
title: "Subset"
source: "https://en.wikipedia.org/wiki/Subset"
author:
  - "[[Wikipedia]]"
published: 2001-07-13
created: 2026-09-09
description:
tags:
  - "clippings"
---

![Set A is entirely within the larger set B.](https://upload.wikimedia.org/wikipedia/commons/thumb/b/b0/Venn_A_subset_B.svg/250px-Venn_A_subset_B.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Euler diagram showing A is a subset of B (denoted {\\displaystyle A\\subseteq B} ) and, conversely, is a superset of {\\displaystyle B\\supseteq A} )

In mathematics, [[subset]] The relationship of one set being a subset of another is called **inclusion** (or sometimes **containment**). *A* is a subset of *B* may also be expressed as *B* includes (or contains) *A* or *A* is included (or contained) in *B*. A ***k* -subset** is a subset with *k* elements.

When quantified, ${\displaystyle A\subseteq B}$ is represented as ${\displaystyle \forall x\left(x\in A\Rightarrow x\in B\right).}$ [^1]

One can prove the statement ${\displaystyle A\subseteq B}$ by applying a proof technique known as the element argument [^2]:

> Let sets *A* and *B* be given. To prove that ${\displaystyle A\subseteq B,}$
>
> 1. **suppose** that *a* is a particular but arbitrarily chosen element of A
> 2. **show** that *a* is an element of *B*.

The validity of this technique can be seen as a consequence of [universal generalization](https://en.wikipedia.org/wiki/Universal_generalization "Universal generalization"): the technique shows ${\displaystyle (c\in A)\Rightarrow (c\in B)}$ for an arbitrarily chosen element *c*. Universal generalisation then implies ${\displaystyle \forall x\left(x\in A\Rightarrow x\in B\right),}$ which is equivalent to ${\displaystyle A\subseteq B,}$ as stated above.

## Definition

If *A* and *B* are sets and every [element](https://en.wikipedia.org/wiki/Element_(mathematics) "Element (mathematics)") of *A* is also an element of *B*, then:

- *A* is a **subset** of *B*, denoted by ${\displaystyle A\subseteq B}$, or equivalently,
- *B* is a **superset** of *A*, denoted by ${\displaystyle B\supseteq A.}$

If *A* is a subset of *B*, but *A* is not [equal](https://en.wikipedia.org/wiki/Equal_(math) "Equal (math)") to *B* (i.e. [there exists](https://en.wikipedia.org/wiki/There_exists "There exists") at least one element of B which is not an element of *A*), then:

- *A* is a **proper** (or **strict**) **subset** of *B*, denoted by ${\displaystyle A\subsetneq B}$, or equivalently,
- *B* is a **proper** (or **strict**) **superset** of *A*, denoted by ${\displaystyle B\supsetneq A.}$

The [empty set](https://en.wikipedia.org/wiki/Empty_set "Empty set"), written ${\displaystyle \{\}}$ or ${\displaystyle \varnothing ,}$ has no elements, and therefore is [vacuously](https://en.wikipedia.org/wiki/Vacuous_truth "Vacuous truth") a subset of any set *X*.

## Basic properties

![Euler diagram: A ⊆ B ⊆ C](https://upload.wikimedia.org/wikipedia/commons/thumb/d/df/Subset_with_expansion.svg/250px-Subset_with_expansion.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

{\\displaystyle A\\subseteq B} and {\\displaystyle B\\subseteq C} implies {\\displaystyle A\\subseteq C.}

![](https://upload.wikimedia.org/wikipedia/commons/thumb/c/cd/The_11_logical_relations_between_two_sets.svg/500px-The_11_logical_relations_between_two_sets.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Topological variety of proper subsets. While {\\displaystyle A\\subsetneq B} is a single logical relation, it can be realized as a tangential or non-tangential containment, as shown in these 11 exhaustive cases.

- *[Reflexivity](https://en.wikipedia.org/wiki/Reflexive_relation "Reflexive relation")*: Given any set ${\displaystyle A}$, ${\displaystyle A\subseteq A}$ [^3]
- *[Transitivity](https://en.wikipedia.org/wiki/Transitive_relation "Transitive relation")*: If ${\displaystyle A\subseteq B}$ and ${\displaystyle B\subseteq C}$, then ${\displaystyle A\subseteq C}$
- *[Antisymmetry](https://en.wikipedia.org/wiki/Antisymmetric_relation "Antisymmetric relation")*: If ${\displaystyle A\subseteq B}$ and ${\displaystyle B\subseteq A}$, then ${\displaystyle A=B}$.

### Proper subset

- *[Irreflexivity](https://en.wikipedia.org/wiki/Reflexive_relation "Reflexive relation")*: Given any set ${\displaystyle A}$, ${\displaystyle A\subsetneq A}$ is False.
- *[Transitivity](https://en.wikipedia.org/wiki/Transitive_relation "Transitive relation")*: If ${\displaystyle A\subsetneq B}$ and ${\displaystyle B\subsetneq C}$, then ${\displaystyle A\subsetneq C}$
- *[Asymmetry](https://en.wikipedia.org/wiki/Asymmetric_relation "Asymmetric relation")*: If ${\displaystyle A\subsetneq B}$ then ${\displaystyle B\subsetneq A}$ is False.

## ⊂ and ⊃ symbols

Some authors use the symbols ${\displaystyle \subset }$ and ${\displaystyle \supset }$ to indicate *subset* and *superset* respectively; that is, with the same meaning as and instead of the symbols ${\displaystyle \subseteq }$ and ${\displaystyle \supseteq }$.[^4] For example, for these authors, it is true of every set *A* that ${\displaystyle A\subset A.}$ (a [reflexive relation](https://en.wikipedia.org/wiki/Reflexive_relation "Reflexive relation")).

Other authors prefer to use the symbols ${\displaystyle \subset }$ and ${\displaystyle \supset }$ to indicate *proper* (also called strict) subset and *proper* superset respectively; that is, with the same meaning as and instead of the symbols ${\displaystyle \subsetneq }$ and ${\displaystyle \supsetneq .}$ [^5] This usage makes ${\displaystyle \subseteq }$ and ${\displaystyle \subset }$ analogous to the [inequality](https://en.wikipedia.org/wiki/Inequality_(mathematics) "Inequality (mathematics)") symbols ${\displaystyle \leq }$ and ${\displaystyle <.}$ For example, if ${\displaystyle x\leq y,}$ then *x* may or may not equal *y*, but if ${\displaystyle x<y,}$ then *x* definitely does not equal *y*, and *is* less than *y* (an [irreflexive relation](https://en.wikipedia.org/wiki/Irreflexive_relation "Irreflexive relation")). Similarly, using the convention that ${\displaystyle \subset }$ is proper subset, if ${\displaystyle A\subseteq B,}$ then *A* may or may not equal *B*, but if ${\displaystyle A\subset B,}$ then *A* definitely does not equal *B*.

## Examples of subsets

![](https://upload.wikimedia.org/wikipedia/commons/thumb/d/de/PolygonsSet_EN.svg/250px-PolygonsSet_EN.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

The regular polygons form a subset of the polygons.

- The set A = {1, 2} is a proper subset of B = {1, 2, 3}, thus both expressions ${\displaystyle A\subseteq B}$ and ${\displaystyle A\subsetneq B}$ are true.
- The set D = {1, 2, 3} is a subset (but *not* a proper subset) of E = {1, 2, 3}, thus ${\displaystyle D\subseteq E}$ is true, and ${\displaystyle D\subsetneq E}$ is not true (false).
- The set { *x*: *x* is a [prime number](https://en.wikipedia.org/wiki/Prime_number "Prime number") greater than 10} is a proper subset of { *x*: *x* is an odd number greater than 10}
- The set of [natural numbers](https://en.wikipedia.org/wiki/Natural_number "Natural number") is a proper subset of the set of [rational numbers](https://en.wikipedia.org/wiki/Rational_number "Rational number"); likewise, the set of points in a [line segment](https://en.wikipedia.org/wiki/Line_segment "Line segment") is a proper subset of the set of points in a [line](https://en.wikipedia.org/wiki/Line_(mathematics) "Line (mathematics)"). These are two examples in which both the subset and the whole set are infinite, and the subset has the same [cardinality](https://en.wikipedia.org/wiki/Cardinality#Infinite_sets "Cardinality") (the concept that corresponds to size, that is, the number of elements, of a finite set) as the whole; such cases can run counter to one's initial intuition.
- The set of [rational numbers](https://en.wikipedia.org/wiki/Rational_number "Rational number") is a proper subset of the set of [real numbers](https://en.wikipedia.org/wiki/Real_number "Real number"). In this example, both sets are infinite, but the latter set has a larger cardinality (or *power*) than the former set.

Another example in an [Euler diagram](https://en.wikipedia.org/wiki/Euler_diagram "Euler diagram"):

- ![Euler diagram: A = {1, 9, 11}; B = {1, 4, 8, 9, 11}](https://upload.wikimedia.org/wikipedia/commons/thumb/5/56/Example_of_A_is_a_proper_subset_of_B.svg/250px-Example_of_A_is_a_proper_subset_of_B.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)
	Euler diagram: A = {1, 9, 11}; B = {1, 4, 8, 9, 11}
	A is a proper subset of B.
- ![Euler diagram: C = B = {1, 4, 8, 9, 11}](https://upload.wikimedia.org/wikipedia/commons/thumb/5/59/Example_of_C_is_no_proper_subset_of_B.svg/250px-Example_of_C_is_no_proper_subset_of_B.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)
	Euler diagram: C = B = {1, 4, 8, 9, 11}
	C is a subset but not a proper subset of B.

## Power set

The set of all subsets of ${\displaystyle S}$ is called its [power set](https://en.wikipedia.org/wiki/Power_set "Power set"), and is denoted by ${\displaystyle {\mathcal {P}}(S)}$.[^6]

The inclusion [relation](https://en.wikipedia.org/wiki/Binary_relation "Binary relation") ${\displaystyle \subseteq }$ is a [partial order](https://en.wikipedia.org/wiki/Partial_order "Partial order") on the set ${\displaystyle {\mathcal {P}}(S)}$ defined by ${\displaystyle A\leq B\iff A\subseteq B}$. We may also partially order ${\displaystyle {\mathcal {P}}(S)}$ by reverse set inclusion by defining ${\displaystyle A\leq B{\text{ if and only if }}B\subseteq A.}$

For the power set ${\displaystyle \operatorname {\mathcal {P}} (S)}$ of a set *S*, the inclusion partial order is—up to an [order isomorphism](https://en.wikipedia.org/wiki/Order_isomorphism "Order isomorphism") —the [Cartesian product](https://en.wikipedia.org/wiki/Cartesian_product "Cartesian product") of ${\displaystyle k=|S|}$ (the [cardinality](https://en.wikipedia.org/wiki/Cardinality "Cardinality") of *S*) copies of the partial order on ${\displaystyle \{0,1\}}$ for which ${\displaystyle 0<1.}$ This can be illustrated by enumerating ${\displaystyle S=\left\{s_{1},s_{2},\ldots ,s_{k}\right\},}$, and associating with each subset ${\displaystyle T\subseteq S}$ (i.e., each element of ${\displaystyle 2^{S}}$) the *k* -tuple from ${\displaystyle \{0,1\}^{k},}$ of which the *i* th coordinate is 1 if and only if ${\displaystyle s_{i}}$ is a [member](https://en.wikipedia.org/wiki/Set_membership "Set membership") of *T*.

The set of all ${\displaystyle k}$ -subsets of ${\displaystyle A}$ is denoted by ${\displaystyle {\tbinom {A}{k}}}$, in analogue with the notation for [binomial coefficients](https://en.wikipedia.org/wiki/Binomial_coefficients "Binomial coefficients"), which count the number of ${\displaystyle k}$ -subsets of an ${\displaystyle n}$ -element set. In [set theory](https://en.wikipedia.org/wiki/Set_theory "Set theory"), the notation ${\displaystyle [A]^{k}}$ is also common, especially when ${\displaystyle k}$ is a [transfinite](https://en.wikipedia.org/wiki/Transfinite_number "Transfinite number") [cardinal number](https://en.wikipedia.org/wiki/Cardinal_number "Cardinal number").

## Other properties of inclusion

- A set *A* is a **subset** of *B* [if and only if](https://en.wikipedia.org/wiki/If_and_only_if "If and only if") their intersection is equal to A. Formally:

${\displaystyle A\subseteq B{\text{ if and only if }}A\cap B=A.}$

- A set *A* is a **subset** of *B* if and only if their union is equal to B. Formally:

${\displaystyle A\subseteq B{\text{ if and only if }}A\cup B=B.}$

- A **finite** set *A* is a **subset** of *B*, if and only if the [cardinality](https://en.wikipedia.org/wiki/Cardinality "Cardinality") of their intersection is equal to the cardinality of A. Formally:

${\displaystyle A\subseteq B{\text{ if and only if }}|A\cap B|=|A|.}$

- The subset relation defines a [partial order](https://en.wikipedia.org/wiki/Partial_order "Partial order") on sets. In fact, the subsets of a given set form a [Boolean algebra](https://en.wikipedia.org/wiki/Boolean_algebra_(structure) "Boolean algebra (structure)") under the subset relation, in which the [join and meet](https://en.wikipedia.org/wiki/Join_and_meet "Join and meet") are given by [intersection](https://en.wikipedia.org/wiki/Intersection_(set_theory) "Intersection (set theory)") and [union](https://en.wikipedia.org/wiki/Union_(set_theory) "Union (set theory)"), and the subset relation itself is the [Boolean inclusion relation](https://en.wikipedia.org/wiki/Inclusion_(Boolean_algebra) "Inclusion (Boolean algebra)").
- Inclusion is the canonical [partial order](https://en.wikipedia.org/wiki/Partial_order "Partial order"), in the sense that every partially ordered set ${\displaystyle (X,\preceq )}$ is [isomorphic](https://en.wikipedia.org/wiki/Isomorphic "Isomorphic") to some collection of sets ordered by inclusion. The [ordinal numbers](https://en.wikipedia.org/wiki/Ordinal_number "Ordinal number") are a simple example: if each ordinal *n* is identified with the set ${\displaystyle [n]}$ of all ordinals less than or equal to *n*, then ${\displaystyle a\leq b}$ if and only if ${\displaystyle [a]\subseteq [b].}$

[^1]: Rosen, Kenneth H. (2012). [*Discrete Mathematics and Its Applications*](https://ia800601.us.archive.org/31/items/schaums-outline-of-basic-mathematics-with-applications-to-science-and-technology-2ed/Discrete%20mathematics%20and%20its%20applications%E2%80%9D%20%288th%20ed%29.pdf) (PDF) (7th ed.). New York: McGraw-Hill. p. 119. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-07-338309-5](https://en.wikipedia.org/wiki/Special:BookSources/978-0-07-338309-5 "Special:BookSources/978-0-07-338309-5").

[^2]: Epp, Susanna S. (2011). *Discrete Mathematics with Applications* (Fourth ed.). Cengage Learning. p. 337. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-495-39132-6](https://en.wikipedia.org/wiki/Special:BookSources/978-0-495-39132-6 "Special:BookSources/978-0-495-39132-6").

[^3]: Stoll, Robert R. (1 January 1968). *Set Theory and Logic*. San Francisco, CA: Dover Publications. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-486-63829-4](https://en.wikipedia.org/wiki/Special:BookSources/978-0-486-63829-4 "Special:BookSources/978-0-486-63829-4").

[^4]: [Rudin, Walter](https://en.wikipedia.org/wiki/Walter_Rudin "Walter Rudin") (1987), *Real and complex analysis* (3rd ed.), New York: [McGraw-Hill](https://en.wikipedia.org/wiki/McGraw-Hill "McGraw-Hill"), p. 6, [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-07-054234-1](https://en.wikipedia.org/wiki/Special:BookSources/978-0-07-054234-1 "Special:BookSources/978-0-07-054234-1"), [MR](https://en.wikipedia.org/wiki/MR_(identifier) "MR (identifier)") [0924157](https://mathscinet.ams.org/mathscinet-getitem?mr=0924157)

[^5]: [*Subsets and Proper Subsets*](https://web.archive.org/web/20130123202559/http://it.edgecombe.edu/homepage/killorant/MAT140/Module1/Subsets.pdf) (PDF), archived from [the original](http://it.edgecombe.edu/homepage/killorant/MAT140/Module1/Subsets.pdf) (PDF) on 2013-01-23, retrieved 2012-09-07

[^6]: Weisstein, Eric W. ["Subset"](https://mathworld.wolfram.com/Subset.html). *mathworld.wolfram.com*. Retrieved 2020-08-23.
