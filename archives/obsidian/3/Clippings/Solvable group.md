---
title: "Solvable group"
source: "https://en.wikipedia.org/wiki/Solvable_group"
author:
  - "[[Wikipedia]]"
published: 2002-10-15
created: 2026-09-02
description:
tags:
  - "clippings"
---
{% raw %}

In [mathematics](https://en.wikipedia.org/wiki/Mathematics "Mathematics"), more specifically in the field of [group theory](https://en.wikipedia.org/wiki/Group_theory "Group theory"), a **solvable group** or **soluble group** is a [group](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)") that can be constructed from [abelian groups](https://en.wikipedia.org/wiki/Abelian_group "Abelian group") using [extensions](https://en.wikipedia.org/wiki/Group_extension "Group extension"). Equivalently, a solvable group is a group whose [derived series](https://en.wikipedia.org/wiki/Derived_series "Derived series") terminates in the [trivial subgroup](https://en.wikipedia.org/wiki/Trivial_subgroup "Trivial subgroup").

## Motivation

Historically, the word "solvable" arose from [Galois theory](https://en.wikipedia.org/wiki/Galois_theory "Galois theory") and the proof of the general unsolvability of [quintic](https://en.wikipedia.org/wiki/Quintic "Quintic") equations. Specifically, a [polynomial equation](https://en.wikipedia.org/wiki/Polynomial_equation "Polynomial equation") is solvable in [radicals](https://en.wikipedia.org/wiki/Nth_root "Nth root") if and only if the corresponding [Galois group](https://en.wikipedia.org/wiki/Galois_group "Galois group") is solvable [^1] (note this theorem holds only in [characteristic](https://en.wikipedia.org/wiki/Characteristic_of_a_field "Characteristic of a field") 0). This means associated to a polynomial ${\displaystyle f\in F[x]}$ there is a tower of field extensions

> $$
> {\displaystyle F=F_{0}\subseteq F_{1}\subseteq F_{2}\subseteq \cdots \subseteq F_{m}=K}
> $$

such that

1. ${\displaystyle F_{i}=F_{i-1}[\alpha _{i}]}$ where ${\displaystyle \alpha _{i}^{m_{i}}\in F_{i-1}},$ so ${\displaystyle \alpha _{i}}$ is a solution to the equation ${\displaystyle x^{m_{i}}-a}$ where ${\displaystyle a\in F_{i-1}}$
2. ${\displaystyle F_{m}}$ contains a [splitting field](https://en.wikipedia.org/wiki/Splitting_field "Splitting field") for ${\displaystyle f(x)}$

### Example

The smallest Galois field extension of ${\displaystyle \mathbb {Q} }$ containing the element

> $$
> {\displaystyle a={\sqrt[{5}]{{\sqrt {2}}+{\sqrt {3}}}}}
> $$

gives a solvable group. The associated field extensions

> $$
> {\displaystyle \mathbb {Q} \subseteq \mathbb {Q} ({\sqrt {2}})\subseteq \mathbb {Q} ({\sqrt {2}},{\sqrt {3}})\subseteq \mathbb {Q} ({\sqrt {2}},{\sqrt {3}})\left(e^{2i\pi /5}\right)\subseteq \mathbb {Q} ({\sqrt {2}},{\sqrt {3}})\left(e^{2i\pi /5},a\right)}
> $$

give a solvable group of Galois extensions containing the following [composition factors](https://en.wikipedia.org/wiki/Composition_factor "Composition factor") (where ${\displaystyle 1}$ is the identity permutation).

- ${\displaystyle \mathrm {Aut} \left(\mathbb {Q({\sqrt {2}})} \right/\mathbb {Q} )\cong \mathbb {Z} /2}$ with group action ${\displaystyle f\left(\pm {\sqrt {2}}\right)=\mp {\sqrt {2}},\ f^{2}=1},$ and [minimal polynomial](https://en.wikipedia.org/wiki/Minimal_polynomial_(field_theory) "Minimal polynomial (field theory)") ${\displaystyle x^{2}-2}$
- ${\displaystyle \mathrm {Aut} \left(\mathbb {Q({\sqrt {2}},{\sqrt {3}})} \right/\mathbb {Q({\sqrt {2}})} )\cong \mathbb {Z} /2}$ with group action ${\displaystyle g\left(\pm {\sqrt {3}}\right)=\mp {\sqrt {3}},\ g^{2}=1},$ and minimal polynomial ${\displaystyle x^{2}-3}$
- ${\displaystyle \mathrm {Aut} \left(\mathbb {Q} ({\sqrt {2}},{\sqrt {3}})\left(e^{2i\pi /5}\right)/\mathbb {Q} ({\sqrt {2}},{\sqrt {3}})\right)\cong \mathbb {Z} /4}$ with group action ${\displaystyle h^{n}\left(e^{2im\pi /5}\right)=e^{2^{n}im\pi /5},\ 0\leq n\leq 3,\ h^{4}=1},$ and minimal polynomial ${\displaystyle x^{4}+x^{3}+x^{2}+x+1=(x^{5}-1)/(x-1)}$ containing the 5th roots of unity excluding ${\displaystyle 1}$
- ${\displaystyle \mathrm {Aut} \left(\mathbb {Q} ({\sqrt {2}},{\sqrt {3}})\left(e^{2i\pi /5},a\right)/\mathbb {Q} ({\sqrt {2}},{\sqrt {3}})\left(e^{2i\pi /5}\right)\right)\cong \mathbb {Z} /5}$ with group action ${\displaystyle j^{l}(a)=e^{2li\pi /5}a,\ j^{5}=1},$ and minimal polynomial ${\displaystyle x^{5}-\left({\sqrt {2}}+{\sqrt {3}}\right)}$

Each of the defining group actions (for example, ${\displaystyle fgh^{3}j^{4}}$) changes a single extension while keeping all of the other extensions fixed. The 80 group actions are the set ${\displaystyle \{f^{a}g^{b}h^{n}j^{l},\ 0\leq a,b\leq 1,\ 0\leq n\leq 3,\ 0\leq l\leq 4\}}.$

This group is not [abelian](https://en.wikipedia.org/wiki/Abelian_group "Abelian group"). For example, ${\displaystyle hj(a)=h(e^{2i\pi /5}a)=e^{4i\pi /5}a},$ whilst ${\displaystyle jh(a)=j(a)=e^{2i\pi /5}a},$ and in fact, ${\displaystyle jh=hj^{3}}.$

It is isomorphic to ${\displaystyle (\mathbb {Z} _{5}\rtimes _{\varphi }\mathbb {Z} _{4})\times (\mathbb {Z} _{2}\times \mathbb {Z} _{2})},$ where ${\displaystyle \varphi _{h}(j)=hjh^{-1}=j^{2}},$ defined using the [semidirect product](https://en.wikipedia.org/wiki/Semidirect_product "Semidirect product") and [direct product](https://en.wikipedia.org/wiki/Direct_product_of_groups "Direct product of groups") of the [cyclic groups](https://en.wikipedia.org/wiki/Cyclic_group "Cyclic group"). ${\displaystyle \mathbb {Z} _{4}}$ is not a normal subgroup.

[[solvable group]]

Or equivalently, if its [derived series](https://en.wikipedia.org/wiki/Derived_series "Derived series"), the descending normal series

${\displaystyle G\triangleright G^{(1)}\triangleright G^{(2)}\triangleright \cdots ,}$

where every subgroup is the [commutator subgroup](https://en.wikipedia.org/wiki/Commutator_subgroup "Commutator subgroup") of the previous one, eventually reaches the trivial subgroup of *G*. These two definitions are equivalent, since for every group *H* and every [normal subgroup](https://en.wikipedia.org/wiki/Normal_subgroup "Normal subgroup") *N* of *H*, the quotient *H* / *N* is abelian [if and only if](https://en.wikipedia.org/wiki/If_and_only_if "If and only if") *N* includes the commutator subgroup of *H*. The least *n* such that *G* <sup>(<i>n</i>)</sup> = 1 is called the **derived length** of the solvable group *G*.

For finite groups, an equivalent definition is that a solvable group is a group with a [composition series](https://en.wikipedia.org/wiki/Composition_series "Composition series") all of whose factors are [cyclic groups](https://en.wikipedia.org/wiki/Cyclic_group "Cyclic group") of [prime](https://en.wikipedia.org/wiki/Prime_number "Prime number") [order](https://en.wikipedia.org/wiki/Order_(group_theory) "Order (group theory)"). This is equivalent because a finite group has finite composition length, and every [simple](https://en.wikipedia.org/wiki/Simple_group "Simple group") abelian group is cyclic of prime order. The [Jordan–Hölder theorem](https://en.wikipedia.org/wiki/Jordan%E2%80%93H%C3%B6lder_theorem "Jordan–Hölder theorem") guarantees that if one composition series has this property, then all composition series will have this property as well. For the Galois group of a polynomial, these cyclic groups correspond to *n* th roots (radicals) over some [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)"). The equivalence does not necessarily hold for infinite groups: for example, since every nontrivial subgroup of the group **Z** of [integers](https://en.wikipedia.org/wiki/Integer "Integer") under addition is [isomorphic](https://en.wikipedia.org/wiki/Group_isomorphism "Group isomorphism") to **Z** itself, it has no composition series, but the normal series {0, **Z** }, with its only factor group isomorphic to **Z**, proves that it is in fact solvable.

## Examples

### Abelian groups

The basic example of solvable groups are abelian groups. They are trivially solvable since a subnormal series is formed by just the group itself and the trivial group. But non-abelian groups may or may not be solvable.

### Nilpotent groups

More generally, all [nilpotent groups](https://en.wikipedia.org/wiki/Nilpotent_group "Nilpotent group") are solvable. In particular, finite [*p* -groups](https://en.wikipedia.org/wiki/P-group "P-group") are solvable, as all finite [*p* -groups](https://en.wikipedia.org/wiki/P-group "P-group") are nilpotent.

#### Quaternion groups

In particular, the [quaternion group](https://en.wikipedia.org/wiki/Quaternion_group "Quaternion group") is a solvable group given by the group extension

> $$
> {\displaystyle 1\to \mathbb {Z} /2\to Q\to \mathbb {Z} /2\times \mathbb {Z} /2\to 1}
> $$

where the kernel ${\displaystyle \mathbb {Z} /2}$ is the subgroup generated by ${\displaystyle -1}.$

### Group extensions

[Group extensions](https://en.wikipedia.org/wiki/Group_extension "Group extension") form the prototypical examples of solvable groups. That is, if ${\displaystyle G}$ and ${\displaystyle G'}$ are solvable groups, then any extension

> $$
> {\displaystyle 1\to G\to G''\to G'\to 1}
> $$

defines a solvable group ${\displaystyle G''}.$ In fact, all solvable groups can be formed from such group extensions.

### Non-abelian group which is non-nilpotent

A small example of a solvable, non-nilpotent group is the [symmetric group](https://en.wikipedia.org/wiki/Symmetric_group "Symmetric group") *S* <sub>3</sub>. In fact, as the smallest simple non-abelian group is *A* <sub>5</sub>, (the [alternating group](https://en.wikipedia.org/wiki/Alternating_group "Alternating group") of degree 5) it follows that *every* group with order less than 60 is solvable.

### Finite groups of odd order

The [Feit–Thompson theorem](https://en.wikipedia.org/wiki/Feit%E2%80%93Thompson_theorem "Feit–Thompson theorem") states that every finite group of odd order is solvable. In particular this implies that if a finite group is simple, it is either a prime cyclic or of even order.

### Non-example

The group *S* <sub>5</sub> is not solvable—it has a composition series {E, *A* <sub>5</sub>, *S* <sub>5</sub> } (and the [Jordan–Hölder theorem](https://en.wikipedia.org/wiki/Jordan%E2%80%93H%C3%B6lder_theorem "Jordan–Hölder theorem") states that every other composition series is equivalent to that one), giving factor groups isomorphic to *A* <sub>5</sub> and *C* <sub>2</sub>; and *A* <sub>5</sub> is not abelian. Generalizing this argument, coupled with the fact that *A* <sub><i>n</i></sub> is a normal, maximal, non-abelian simple subgroup of *S* <sub><i>n</i></sub> for *n* > 4, we see that *S* <sub><i>n</i></sub> is not solvable for *n* > 4. This is a key step in the proof that for every *n* > 4 there are [polynomials](https://en.wikipedia.org/wiki/Polynomial "Polynomial") of degree *n* which are not solvable by radicals ([Abel–Ruffini theorem](https://en.wikipedia.org/wiki/Abel%E2%80%93Ruffini_theorem "Abel–Ruffini theorem")). This property is also used in complexity theory in the proof of [Barrington's theorem](https://en.wikipedia.org/wiki/NC_(complexity) "NC (complexity)").

### Subgroups of GL2

Consider the subgroups

> ${\displaystyle B=\left\{{\begin{bmatrix}*&*\\0&*\end{bmatrix}}\right\}{\text{, }}U=\left\{{\begin{bmatrix}1&*\\0&1\end{bmatrix}}\right\}}$ of ${\displaystyle GL_{2}(\mathbb {F} )}$

for some field ${\displaystyle \mathbb {F} }.$ Then, the group quotient ${\displaystyle B/U}$ can be found by taking arbitrary elements in ${\displaystyle B,U},$ multiplying them together, and figuring out what structure this gives. So

> $$
> {\displaystyle {\begin{bmatrix}a&b\\0&c\end{bmatrix}}\cdot {\begin{bmatrix}1&d\\0&1\end{bmatrix}}={\begin{bmatrix}a&ad+b\\0&c\end{bmatrix}}}
> $$

Note the determinant condition on ${\displaystyle GL_{2}}$ implies ${\displaystyle ac\neq 0},$ hence ${\displaystyle \mathbb {F} ^{\times }\times \mathbb {F} ^{\times }\subset B}$ is a subgroup (which are the matrices where ${\displaystyle b=0}$). For fixed ${\displaystyle a,b},$ the linear equation ${\displaystyle ad+b=0}$ implies ${\displaystyle d=-b/a},$ which is an arbitrary element in ${\displaystyle \mathbb {F} }$ since ${\displaystyle b\in \mathbb {F} }.$ Since we can take any matrix in ${\displaystyle B}$ and multiply it by the matrix

> $$
> {\displaystyle {\begin{bmatrix}1&d\\0&1\end{bmatrix}}}
> $$

with ${\displaystyle d=-b/a},$ we can get a diagonal matrix in ${\displaystyle B}.$ This shows the quotient group ${\displaystyle B/U\cong \mathbb {F} ^{\times }\times \mathbb {F} ^{\times }}.$

#### Remark

Notice that this description gives the decomposition of ${\displaystyle B}$ as ${\displaystyle \mathbb {F} \rtimes (\mathbb {F} ^{\times }\times \mathbb {F} ^{\times })}$ where ${\displaystyle (a,c)}$ acts on ${\displaystyle b}$ by ${\displaystyle (a,c)(b)=ab}.$ This implies ${\displaystyle (a,c)(b+b')=(a,c)(b)+(a,c)(b')=ab+ab'}.$ Also, a matrix of the form

> $$
> {\displaystyle {\begin{bmatrix}a&b\\0&c\end{bmatrix}}}
> $$

corresponds to the element ${\displaystyle (b)\times (a,c)}$ in the group.

### Borel subgroups

For a [linear algebraic group](https://en.wikipedia.org/wiki/Linear_algebraic_group "Linear algebraic group") ${\displaystyle G},$ a [Borel subgroup](https://en.wikipedia.org/wiki/Borel_subgroup "Borel subgroup") is defined as a subgroup which is closed, connected, and solvable in ${\displaystyle G},$ and is a maximal possible subgroup with these properties (note the first two are topological properties). For example, in ${\displaystyle GL_{n}}$ and ${\displaystyle SL_{n}}$ the groups of upper-triangular, or lower-triangular matrices are two of the Borel subgroups. The example given above, the subgroup ${\displaystyle B}$ in ${\displaystyle GL_{2}},$ is a Borel subgroup.

#### Borel subgroup in GL3

In ${\displaystyle GL_{3}}$ there are the subgroups

> $$
> {\displaystyle B=\left\{{\begin{bmatrix}*&*&*\\0&*&*\\0&0&*\end{bmatrix}}\right\},{\text{ }}U_{1}=\left\{{\begin{bmatrix}1&*&*\\0&1&*\\0&0&1\end{bmatrix}}\right\}}
> $$

Notice ${\displaystyle B/U_{1}\cong \mathbb {F} ^{\times }\times \mathbb {F} ^{\times }\times \mathbb {F} ^{\times }},$ hence the Borel group has the form

> $$
> {\displaystyle U\rtimes (\mathbb {F} ^{\times }\times \mathbb {F} ^{\times }\times \mathbb {F} ^{\times })}
> $$

#### Borel subgroup in product of simple linear algebraic groups

In the product group ${\displaystyle GL_{n}\times GL_{m}}$ the Borel subgroup can be represented by matrices of the form

> $$
> {\displaystyle {\begin{bmatrix}T&0\\0&S\end{bmatrix}}}
> $$

where ${\displaystyle T}$ is an ${\displaystyle n\times n}$ upper triangular matrix and ${\displaystyle S}$ is a ${\displaystyle m\times m}$ upper triangular matrix.

### Z-groups

Any finite group whose [*p* -Sylow subgroups](https://en.wikipedia.org/wiki/Sylow_group "Sylow group") are cyclic is a [semidirect product](https://en.wikipedia.org/wiki/Semidirect_product "Semidirect product") of two cyclic groups, in particular solvable. Such groups are called [Z-groups](https://en.wikipedia.org/wiki/Z-group "Z-group").

## OEIS values

Numbers of solvable groups with order *n* are (start with *n* = 0)

0, 1, 1, 1, 2, 1, 2, 1, 5, 2, 2, 1, 5, 1, 2, 1, 14, 1, 5, 1, 5, 2, 2, 1, 15, 2, 2, 5, 4, 1, 4, 1, 51, 1, 2, 1, 14, 1, 2, 2, 14, 1, 6, 1, 4, 2, 2, 1, 52, 2, 5, 1, 5, 1, 15, 2, 13, 2, 2, 1, 12, 1, 2, 4, 267, 1, 4, 1, 5, 1, 4, 1, 50,... (sequence [A201733](https://oeis.org/A201733 "oeis:A201733") in the [OEIS](https://en.wikipedia.org/wiki/On-Line_Encyclopedia_of_Integer_Sequences "On-Line Encyclopedia of Integer Sequences"))

Orders of non-solvable groups are

60, 120, 168, 180, 240, 300, 336, 360, 420, 480, 504, 540, 600, 660, 672, 720, 780, 840, 900, 960, 1008, 1020, 1080, 1092, 1140, 1176, 1200, 1260, 1320, 1344, 1380, 1440, 1500,... (sequence [A056866](https://oeis.org/A056866 "oeis:A056866") in the [OEIS](https://en.wikipedia.org/wiki/On-Line_Encyclopedia_of_Integer_Sequences "On-Line Encyclopedia of Integer Sequences"))

## Properties

Solvability is closed under a number of operations.

- If *G* is solvable, and *H* is a subgroup of *G*, then *H* is solvable.[^2]
- If *G* is solvable, and there is a [homomorphism](https://en.wikipedia.org/wiki/Group_homomorphism "Group homomorphism") from *G* [onto](https://en.wikipedia.org/wiki/Surjective "Surjective") *H*, then *H* is solvable; equivalently (by the [first isomorphism theorem](https://en.wikipedia.org/wiki/Isomorphism_theorem#First_isomorphism_theorem "Isomorphism theorem")), if *G* is solvable, and *N* is a normal subgroup of *G*, then *G* / *N* is solvable.[^3]
- The previous properties can be expanded into the following "three for the price of two" property: *G* is solvable if and only if both *N* and *G* / *N* are solvable.
- In particular, if *G* and *H* are solvable, the [direct product](https://en.wikipedia.org/wiki/Direct_product_of_groups "Direct product of groups") *G* × *H* is solvable.

Solvability is closed under [group extension](https://en.wikipedia.org/wiki/Group_extension "Group extension"):

- If *H* and *G* / *H* are solvable, then so is *G*; in particular, if *N* and *H* are solvable, their [semidirect product](https://en.wikipedia.org/wiki/Semidirect_product "Semidirect product") is also solvable.

It is also closed under wreath product:

- If *G* and *H* are solvable, and *X* is a *G* -set, then the [wreath product](https://en.wikipedia.org/wiki/Wreath_product "Wreath product") of *G* and *H* with respect to *X* is also solvable.

For any positive integer *N*, the solvable groups of [derived length](https://en.wikipedia.org/wiki/Derived_length "Derived length") at most *N* form a [subvariety](https://en.wikipedia.org/wiki/Algebraic_variety "Algebraic variety") of the variety of groups, as they are closed under the taking of [homomorphic](https://en.wikipedia.org/wiki/Homomorphism "Homomorphism") images, [subalgebras](https://en.wikipedia.org/wiki/Subalgebra "Subalgebra"), and [(direct) products](https://en.wikipedia.org/wiki/Direct_product_of_groups "Direct product of groups"). The direct product of a sequence of solvable groups with unbounded derived length is not solvable, so the class of all solvable groups is not a variety.

## Burnside's theorem

Burnside's theorem states that if *G* is a [finite group](https://en.wikipedia.org/wiki/Finite_group "Finite group") of [order](https://en.wikipedia.org/wiki/Order_(group_theory) "Order (group theory)") *p <sup>a</sup> q <sup>b</sup>* where *p* and *q* are [prime numbers](https://en.wikipedia.org/wiki/Prime_number "Prime number"), and *a* and *b* are [non-negative](https://en.wikipedia.org/wiki/Negative_and_positive_numbers "Negative and positive numbers") [integers](https://en.wikipedia.org/wiki/Integer "Integer"), then *G* is solvable.

## Related concepts

### Supersolvable groups

As a strengthening of solvability, a group *G* is called **supersolvable** (or **supersoluble**) if it has an *invariant* normal series whose factors are all cyclic. Since a normal series has finite length by definition, [uncountable](https://en.wikipedia.org/wiki/Uncountable "Uncountable") groups are not supersolvable. In fact, all supersolvable groups are [finitely generated](https://en.wikipedia.org/wiki/Finitely_generated_group "Finitely generated group"), and an abelian group is supersolvable if and only if it is finitely generated. The alternating group *A* <sub>4</sub> is an example of a finite solvable group that is not supersolvable.

If we restrict ourselves to finitely generated groups, we can consider the following arrangement of classes of groups:

[cyclic](https://en.wikipedia.org/wiki/Cyclic_group "Cyclic group") < [abelian](https://en.wikipedia.org/wiki/Abelian_group "Abelian group") < [nilpotent](https://en.wikipedia.org/wiki/Nilpotent_group "Nilpotent group") < [supersolvable](https://en.wikipedia.org/wiki/Supersolvable_group "Supersolvable group") < [polycyclic](https://en.wikipedia.org/wiki/Polycyclic_group "Polycyclic group") < **solvable** < [finitely generated group](https://en.wikipedia.org/wiki/Finitely_generated_group "Finitely generated group").

### Virtually solvable groups

A group *G* is called **virtually solvable** if it has a solvable subgroup of finite index. This is similar to [virtually abelian](https://en.wikipedia.org/wiki/Virtually_abelian "Virtually abelian"). Clearly all solvable groups are virtually solvable, since one can just choose the group itself, which has index 1. Virtually solvable groups are one of the two alternatives in the [Tits alternative](https://en.wikipedia.org/wiki/Tits_alternative "Tits alternative") on finitely generated [linear groups](https://en.wikipedia.org/wiki/Linear_group "Linear group").

### Hypoabelian

A solvable group is one whose derived series reaches the trivial subgroup at a *finite* stage. For an infinite group, the finite derived series may not stabilize, but the transfinite derived series always stabilizes. A group whose transfinite derived series reaches the trivial group is called a **[hypoabelian group](https://en.wikipedia.org/wiki/Perfect_core "Perfect core")**, and every solvable group is a hypoabelian group. The first ordinal *α* such that *G* <sup>(<i>α</i>)</sup> = *G* <sup>(<i>α</i> +1)</sup> is called the (transfinite) derived length of the group *G*, and it has been shown that every ordinal is the derived length of some group ([Malcev 1949](#CITEREFMalcev1949)).

### p-solvable

A finite group is p-solvable for some prime p if every factor in the composition series is a [p-group](https://en.wikipedia.org/wiki/P-group "P-group") or has order prime to p. A finite group is solvable iff it is p-solvable for every p. [^4]

[^1]: Milne (2022). [*Field Theory*](https://www.jmilne.org/math/CourseNotes/FT.pdf) (PDF). p. 45.

[^2]: Rotman (1995), *[Theorem 5.15](https://books.google.com/books?id=lYrsiaHSHKcC&pg=PA102&dq=%22Every+subgroup+H+of+a+solvable+group+G+is+itself+solvable%22)*, p. 102, at [Google Books](https://en.wikipedia.org/wiki/Google_Books "Google Books")

[^3]: Rotman (1995), *[Theorem 5.16](https://books.google.com/books?id=lYrsiaHSHKcC&pg=PA102&dq=%22Every+quotient+of+a+solvable+group+is+solvable%22)*, p. 102, at [Google Books](https://en.wikipedia.org/wiki/Google_Books "Google Books")

[^4]: ["p-solvable-groups"](https://groupprops.subwiki.org/wiki/P-solvable_group). *Group props wiki*.
{% endraw %}
