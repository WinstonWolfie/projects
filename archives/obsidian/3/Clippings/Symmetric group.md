---
title: "Symmetric group"
source: "https://en.wikipedia.org/wiki/Symmetric_group"
author:
  - "[[Wikipedia]]"
published: 2001-11-18
created: 2026-08-15
description:
tags:
  - "clippings"
---

[[symmetric group]]

![](https://upload.wikimedia.org/wikipedia/commons/thumb/e/e0/Symmetric_group_3%3B_Cayley_table%3B_matrices.svg/330px-Symmetric_group_3%3B_Cayley_table%3B_matrices.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Cayley table, with header omitted, of the symmetric group S 3. The elements are represented as matrices. To the left of the matrices, are their two-line form. The black arrows indicate disjoint cycles and correspond to cycle notation. Green circle is an odd permutation, white is an even permutation and black is the identity. These are the positions of the six matrices Some matrices are not arranged symmetrically to the main diagonal – thus the symmetric group is not abelian.

[[symmetric group]]

Although symmetric groups can be defined on [infinite sets](https://en.wikipedia.org/wiki/Infinite_set "Infinite set"), this article focuses on the finite symmetric groups: their applications, their elements, their [conjugacy classes](https://en.wikipedia.org/wiki/Conjugacy_class "Conjugacy class"), a [finite presentation](https://en.wikipedia.org/wiki/Finitely_presented_group "Finitely presented group"), their [subgroups](https://en.wikipedia.org/wiki/Subgroup "Subgroup"), their [automorphism groups](https://en.wikipedia.org/wiki/Automorphism_group "Automorphism group"), and their [representation](https://en.wikipedia.org/wiki/Group_representation "Group representation") theory. For the remainder of this article, "symmetric group" will mean a symmetric group on a finite set.

The symmetric group is important to diverse areas of mathematics such as [Galois theory](https://en.wikipedia.org/wiki/Galois_theory "Galois theory"), [invariant theory](https://en.wikipedia.org/wiki/Invariant_theory "Invariant theory"), the [representation theory of Lie groups](https://en.wikipedia.org/wiki/Representation_theory_of_Lie_groups "Representation theory of Lie groups"), and [combinatorics](https://en.wikipedia.org/wiki/Combinatorics "Combinatorics"). [Cayley's theorem](https://en.wikipedia.org/wiki/Cayley's_theorem "Cayley's theorem") states that every group ${\displaystyle G}$ is [isomorphic](https://en.wikipedia.org/wiki/Group_isomorphism "Group isomorphism") to a [subgroup](https://en.wikipedia.org/wiki/Subgroup "Subgroup") of the symmetric group on (the [underlying set](https://en.wikipedia.org/wiki/Underlying_set "Underlying set") of) ${\displaystyle G}.$

## Definition and first properties

The symmetric group on a finite set ${\displaystyle X}$ is the group whose elements are all bijective functions from ${\displaystyle X}$ to ${\displaystyle X}$ and whose group operation is that of [function composition](https://en.wikipedia.org/wiki/Function_composition "Function composition").[^1] For finite sets, "permutations" and "bijective functions" refer to the same operation, namely rearrangement. The symmetric group of **degree** ${\displaystyle n}$ is the symmetric group on the set ${\displaystyle X=\{1,2,\ldots ,n\}}.$

The symmetric group on a set ${\displaystyle X}$ is denoted in various ways, including ${\displaystyle \mathrm {S} _{X}},$ ${\displaystyle {\mathfrak {S}}_{X}},$ ${\displaystyle \Sigma _{X}},$ ${\displaystyle X!},$ and ${\displaystyle \operatorname {Sym} (X)}.$[^1] If ${\displaystyle X}$ is the set ${\displaystyle \{1,2,\ldots ,n\}}$ then the name may be abbreviated to ${\displaystyle \mathrm {S} _{n}},$ ${\displaystyle {\mathfrak {S}}_{n}},$ ${\displaystyle \Sigma _{n}},$ or ${\displaystyle \operatorname {Sym} (n)}.$[^1]

Symmetric groups on infinite sets behave quite differently from symmetric groups on finite sets, and are discussed in ([Scott 1987](#CITEREFScott1987), Ch. 11), ([Dixon & Mortimer 1996](#CITEREFDixonMortimer1996), Ch. 8), and ([Cameron 1999](#CITEREFCameron1999)).

The symmetric group on a set of ${\displaystyle n}$ elements has [order](https://en.wikipedia.org/wiki/Order_(group_theory) "Order (group theory)") ${\displaystyle n!}$ (the [factorial](https://en.wikipedia.org/wiki/Factorial "Factorial") of ${\displaystyle n}$).[^2] It is [abelian](https://en.wikipedia.org/wiki/Abelian_group "Abelian group") if and only if ${\displaystyle n}$ is less than or equal to 2.[^3] For ${\displaystyle n=0}$ and ${\displaystyle n=1}$ (the [empty set](https://en.wikipedia.org/wiki/Empty_set "Empty set") and the [singleton set](https://en.wikipedia.org/wiki/Singleton_set "Singleton set")), the symmetric groups are [trivial](https://en.wikipedia.org/wiki/Trivial_group "Trivial group") (they have order ${\displaystyle 0!=1!=1}$). The group S <sub><i>n</i></sub> is [solvable](https://en.wikipedia.org/wiki/Solvable_group "Solvable group") if and only if ${\displaystyle n\leq 4}.$ This is an essential part of the proof of the [Abel–Ruffini theorem](https://en.wikipedia.org/wiki/Abel%E2%80%93Ruffini_theorem "Abel–Ruffini theorem") that shows that for every ${\displaystyle n>4}$ there are [polynomials](https://en.wikipedia.org/wiki/Polynomial "Polynomial") of degree ${\displaystyle n}$ which are not solvable by radicals, that is, the solutions cannot be expressed by performing a finite number of operations of addition, [subtraction](https://en.wikipedia.org/wiki/Subtraction "Subtraction"), multiplication, division and root extraction on the polynomial's coefficients.

## Applications

The symmetric group on a set of size *n* is the [Galois group](https://en.wikipedia.org/wiki/Galois_group "Galois group") of the general [polynomial](https://en.wikipedia.org/wiki/Polynomial "Polynomial") of degree *n* and plays an important role in [Galois theory](https://en.wikipedia.org/wiki/Galois_theory "Galois theory"). In [invariant theory](https://en.wikipedia.org/wiki/Invariant_theory "Invariant theory"), the symmetric group acts on the variables of a multi-variate function, and the functions left invariant are the so-called [symmetric functions](https://en.wikipedia.org/wiki/Symmetric_function "Symmetric function"). In the [representation theory of Lie groups](https://en.wikipedia.org/wiki/Representation_theory_of_Lie_groups "Representation theory of Lie groups"), the [representation theory of the symmetric group](https://en.wikipedia.org/wiki/Representation_theory_of_the_symmetric_group "Representation theory of the symmetric group") plays a fundamental role through the ideas of [Schur functors](https://en.wikipedia.org/wiki/Schur_functor "Schur functor").

In the theory of [Coxeter groups](https://en.wikipedia.org/wiki/Coxeter_group "Coxeter group"), the symmetric group is the Coxeter group of type A <sub><i>n</i></sub> and occurs as the [Weyl group](https://en.wikipedia.org/wiki/Weyl_group "Weyl group") of the [general linear group](https://en.wikipedia.org/wiki/General_linear_group "General linear group"). In [combinatorics](https://en.wikipedia.org/wiki/Combinatorics "Combinatorics"), the symmetric groups, their elements ([permutations](https://en.wikipedia.org/wiki/Permutation "Permutation")), and their [representations](https://en.wikipedia.org/wiki/Group_representation "Group representation") provide a rich source of problems involving [Young tableaux](https://en.wikipedia.org/wiki/Young_tableaux "Young tableaux"), [plactic monoids](https://en.wikipedia.org/wiki/Plactic_monoid "Plactic monoid"), and the [Bruhat order](https://en.wikipedia.org/wiki/Bruhat_order "Bruhat order"). [Subgroups](https://en.wikipedia.org/wiki/Subgroup "Subgroup") of symmetric groups are called [permutation groups](https://en.wikipedia.org/wiki/Permutation_group "Permutation group") and are widely studied because of their importance in understanding [group actions](https://en.wikipedia.org/wiki/Group_action_(mathematics) "Group action (mathematics)"), [homogeneous spaces](https://en.wikipedia.org/wiki/Homogeneous_space "Homogeneous space"), and [automorphism groups](https://en.wikipedia.org/wiki/Automorphism_group "Automorphism group") of [graphs](https://en.wikipedia.org/wiki/Graph_(discrete_mathematics) "Graph (discrete mathematics)"), such as the [Higman–Sims group](https://en.wikipedia.org/wiki/Higman%E2%80%93Sims_group "Higman–Sims group") and the [Higman–Sims graph](https://en.wikipedia.org/wiki/Higman%E2%80%93Sims_graph "Higman–Sims graph").

## Group properties and special elements

The elements of the symmetric group on a set *X* are the [permutations](https://en.wikipedia.org/wiki/Permutation "Permutation") of *X*.

### Multiplication

The group operation in a symmetric group is function composition, denoted by the symbol ∘ or by simple juxtaposition. The composition *f* ∘ *g* of permutations f and g, pronounced "f of g", maps any element x of X to *f* (*g* (*x*)). Concretely, let (see [permutation](https://en.wikipedia.org/wiki/Permutation "Permutation") for an explanation of notation):

$$
{\displaystyle f=(1~3)(2)(4~5)={\begin{pmatrix}1&2&3&4&5\\3&2&1&5&4\end{pmatrix}},}
$$

$$
{\displaystyle g=(1~2~5)(3~4)={\begin{pmatrix}1&2&3&4&5\\2&5&4&3&1\end{pmatrix}}.}
$$

 Applying f after g maps 1 first to 2 and then 2 to itself; 2 to 5 and then to 4; 3 to 4 and then to 5, and so on. So, composing f and g gives

$$
{\displaystyle fg=f\circ g=(1\ 2\ 4)(3\ 5)={\begin{pmatrix}1&2&3&4&5\\2&4&5&1&3\end{pmatrix}}.}
$$

A [cycle](https://en.wikipedia.org/wiki/Cyclic_permutation "Cyclic permutation") of length *L* = *k* · *m*, taken to the kth power, will decompose into k cycles of length m: For example, (*k* = 2, *m* = 3),

$$
{\displaystyle (1~2~3~4~5~6)^{2}=(1~3~5)(2~4~6).}
$$

### Verification of group axioms

To check that the symmetric group on a set *X* is indeed a [group](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)"), it is necessary to verify the group axioms of closure, associativity, identity, and inverses.[^4]

1. The operation of function composition is closed in the set of permutations of the given set *X*.
2. Function composition is always associative.
3. The trivial bijection that assigns each element of *X* to itself serves as an identity for the group.
4. Every bijection has an [inverse function](https://en.wikipedia.org/wiki/Inverse_function "Inverse function") that undoes its action, and thus each element of a symmetric group does have an inverse which is a permutation too.

### Transpositions, sign, and the alternating group

A **transposition** is a permutation which exchanges two elements and keeps all others fixed; for example (1 3) is a transposition. Every permutation can be written as a product of transpositions; for instance, the permutation *g* from above can be written as *g* = (1 2)(2 5)(3 4). Since *g* can be written as a product of an odd number of transpositions, it is then called an [odd permutation](https://en.wikipedia.org/wiki/Even_and_odd_permutations "Even and odd permutations"), whereas *f* is an even permutation.

The representation of a permutation as a product of transpositions is not unique; however, the number of transpositions needed to represent a given permutation is either always even or always odd. There are several short proofs of the invariance of this parity of a permutation.

The product of two even permutations is even, the product of two odd permutations is even, and the product of one of each is odd. Thus we can define the **sign** of a permutation:

${\displaystyle \operatorname {sgn} f={\begin{cases}+1,&{\text{if }}f{\mbox{ is even}}\\-1,&{\text{if }}f{\text{ is odd}}.\end{cases}}}$

With this definition,

${\displaystyle \operatorname {sgn} \colon \mathrm {S} _{n}\rightarrow \{+1,-1\}\ }$

is a [group homomorphism](https://en.wikipedia.org/wiki/Group_homomorphism "Group homomorphism") ({+1, −1} is a group under multiplication, where +1 is e, the [neutral element](https://en.wikipedia.org/wiki/Neutral_element "Neutral element")). The [kernel](https://en.wikipedia.org/wiki/Kernel_(algebra) "Kernel (algebra)") of this homomorphism, that is, the set of all even permutations, is called the **[alternating group](https://en.wikipedia.org/wiki/Alternating_group "Alternating group")** A <sub><i>n</i></sub>. It is a [normal subgroup](https://en.wikipedia.org/wiki/Normal_subgroup "Normal subgroup") of S <sub><i>n</i></sub>, and for *n* ≥ 2 it has *n*!/2 elements. The group S <sub><i>n</i></sub> is the [semidirect product](https://en.wikipedia.org/wiki/Semidirect_product "Semidirect product") of A <sub><i>n</i></sub> and any subgroup generated by a single transposition.

Furthermore, every permutation can be written as a product of *[adjacent transpositions](https://en.wikipedia.org/wiki/Adjacent_transposition "Adjacent transposition")*, that is, transpositions of the form (*a* *a* +1). For instance, the permutation *g* from above can also be written as *g* = (4 5)(3 4)(4 5)(1 2)(2 3)(3 4)(4 5). The sorting algorithm [bubble sort](https://en.wikipedia.org/wiki/Bubble_sort "Bubble sort") is an application of this fact. The representation of a permutation as a product of adjacent transpositions is also not unique.

### Cycles

A [cycle](https://en.wikipedia.org/wiki/Cyclic_permutation "Cyclic permutation") of *length* *k* is a permutation *f* for which there exists an element *x* in {1,..., *n* } such that *x*, *f* (*x*), *f* <sup>2</sup> (*x*),..., *f* <sup><i>k</i></sup> (*x*) = *x* are the only elements moved by *f*; it conventionally is required that *k* ≥ 2 since with *k* = 1 the element *x* itself would not be moved either. The permutation *h* defined by

${\displaystyle h={\begin{pmatrix}1&2&3&4&5\\4&2&1&3&5\end{pmatrix}}}$

is a cycle of length three, since *h* (1) = 4, *h* (4) = 3 and *h* (3) = 1, leaving 2 and 5 untouched. We denote such a cycle by (1 4 3), but it could equally well be written (4 3 1) or (3 1 4) by starting at a different point. The order of a cycle is equal to its length. Cycles of length two are transpositions. Two cycles are *disjoint* if they have disjoint subsets of elements. Disjoint cycles [commute](https://en.wikipedia.org/wiki/Commutative_property "Commutative property"): for example, in S <sub>6</sub> there is the equality (4 1 3)(2 5 6) = (2 5 6)(4 1 3). Every element of S <sub><i>n</i></sub> can be written as a product of disjoint cycles; this representation is unique [up to](https://en.wikipedia.org/wiki/Up_to "Up to") the order of the factors, and the freedom present in representing each individual cycle by choosing its starting point.

Cycles admit the following conjugation property with any permutation ${\displaystyle \sigma },$ this property is often used to obtain its [generators and relations](#Generators_and_relations).

${\displaystyle \sigma {\begin{pmatrix}a&b&c&\ldots \end{pmatrix}}\sigma ^{-1}={\begin{pmatrix}\sigma (a)&\sigma (b)&\sigma (c)&\ldots \end{pmatrix}}}$

### Special elements

Certain elements of the symmetric group of {1, 2,..., *n* } are of particular interest (these can be generalized to the symmetric group of any finite totally ordered set, but not to that of an unordered set).

The **order reversing permutation** is the one given by:

${\displaystyle {\begin{pmatrix}1&2&\cdots &n\\n&n-1&\cdots &1\end{pmatrix}}.}$

This is the unique [maximal element](https://en.wikipedia.org/wiki/Maximal_and_minimal_elements "Maximal and minimal elements") with respect to the [Bruhat order](https://en.wikipedia.org/wiki/Bruhat_order "Bruhat order") and the [longest element](https://en.wikipedia.org/wiki/Longest_element_of_a_Coxeter_group "Longest element of a Coxeter group") in the symmetric group with respect to generating set consisting of the adjacent transpositions (*i* *i* +1), 1 ≤ *i* ≤ *n* − 1.

This is an involution, and consists of ${\displaystyle \lfloor n/2\rfloor }$ (non-adjacent) transpositions

${\displaystyle (1\,n)(2\,n-1)\cdots ,{\text{ or }}\sum _{k=1}^{n-1}k={\frac {n(n-1)}{2}}{\text{ adjacent transpositions: }}}$

${\displaystyle (n\,n-1)(n-1\,n-2)\cdots (2\,1)(n-1\,n-2)(n-2\,n-3)\cdots ,}$

so it thus has sign:

${\displaystyle \mathrm {sgn} (\rho _{n})=(-1)^{\lfloor n/2\rfloor }=(-1)^{n(n-1)/2}={\begin{cases}+1&n\equiv 0,1{\pmod {4}}\\-1&n\equiv 2,3{\pmod {4}}\end{cases}}}$

which is 4-periodic in *n*.

In S <sub>2 <i>n</i></sub>, the *[perfect shuffle](https://en.wikipedia.org/wiki/Faro_shuffle "Faro shuffle")* is the permutation that splits the set into 2 piles and interleaves them. Its sign is also ${\displaystyle (-1)^{\lfloor n/2\rfloor }.}$

Note that the reverse on *n* elements and perfect shuffle on 2 *n* elements have the same sign; these are important to the classification of [Clifford algebras](https://en.wikipedia.org/wiki/Clifford_algebra "Clifford algebra"), which are 8-periodic.

## Conjugacy classes

The [conjugacy classes](https://en.wikipedia.org/wiki/Conjugacy_class "Conjugacy class") of S <sub><i>n</i></sub> correspond to the [cycle types](https://en.wikipedia.org/wiki/Permutation#Cycle_type "Permutation") of permutations; that is, two elements of S <sub><i>n</i></sub> are conjugate in S <sub><i>n</i></sub> [if and only if](https://en.wikipedia.org/wiki/If_and_only_if "If and only if") they consist of the same number of disjoint cycles of the same lengths. For instance, in S <sub>5</sub>, (1 2 3)(4 5) and (1 4 3)(2 5) are conjugate; (1 2 3)(4 5) and (1 2)(4 5) are not. A conjugating element of S <sub><i>n</i></sub> can be constructed in "two line notation" by placing the "cycle notations" of the two conjugate permutations on top of one another. Continuing the previous example,

$$
{\displaystyle k={\begin{pmatrix}1&2&3&4&5\\1&4&3&2&5\end{pmatrix}},}
$$

 which can be written as the product of cycles as (2 4). This permutation then relates (1 2 3)(4 5) and (1 4 3)(2 5) via conjugation, that is,

$$
{\displaystyle (2~4)\circ (1~2~3)(4~5)\circ (2~4)=(1~4~3)(2~5).}
$$

 It is clear that such a permutation is not unique.

Conjugacy classes of S <sub><i>n</i></sub> correspond to [integer partitions](https://en.wikipedia.org/wiki/Integer_partition "Integer partition") of *n*: to the partition *μ* = (*μ* <sub>1</sub>, *μ* <sub>2</sub>,..., *μ* <sub><i>k</i></sub>) with ${\textstyle n=\sum _{i=1}^{k}\mu _{i}}$ and *μ* <sub>1</sub> ≥ *μ* <sub>2</sub> ≥... ≥ *μ* <sub><i>k</i></sub>, is associated the set *C* <sub><i>μ</i></sub> of permutations with cycles of lengths *μ* <sub>1</sub>, *μ* <sub>2</sub>,..., *μ* <sub><i>k</i></sub>. Then *C* <sub><i>μ</i></sub> is a conjugacy class of S <sub><i>n</i></sub>, whose elements are said to be of cycle-type ${\displaystyle \mu }.$

## Low degree groups

The low-degree symmetric groups have simpler and exceptional structure, and often must be treated separately.

S <sub>0</sub> and S <sub>1</sub>

The symmetric groups on the [empty set](https://en.wikipedia.org/wiki/Empty_set "Empty set") and the [singleton set](https://en.wikipedia.org/wiki/Singleton_set "Singleton set") are trivial, which corresponds to 0! = 1! = 1. In this case the alternating group agrees with the symmetric group, rather than being an index 2 subgroup, and the sign map is trivial. In the case of S <sub>0</sub>, its only member is the [empty function](https://en.wikipedia.org/wiki/Empty_function "Empty function").

[[symmetric group S2]] In [invariant theory](https://en.wikipedia.org/wiki/Invariant_theory "Invariant theory"), the representation theory of the symmetric group on two points is quite simple and is seen as writing a function of two variables as a sum of its symmetric and anti-symmetric parts: Setting *f* <sub>s</sub> (*x*, *y*) = *f* (*x*, *y*) + *f* (*y*, *x*), and *f* <sub>a</sub> (*x*, *y*) = *f* (*x*, *y*) − *f* (*y*, *x*), one gets that 2⋅ *f* = *f* <sub>s</sub> + *f* <sub>a</sub>. This process is known as [symmetrization](https://en.wikipedia.org/wiki/Symmetrization "Symmetrization").

S <sub>3</sub>

[[symmetric group S3]] Cycles of length two correspond to reflections, and cycles of length three are rotations. In Galois theory, the sign map from S <sub>3</sub> to S <sub>2</sub> corresponds to the resolving quadratic for a [cubic polynomial](https://en.wikipedia.org/wiki/Cubic_polynomial "Cubic polynomial"), as discovered by [Gerolamo Cardano](https://en.wikipedia.org/wiki/Gerolamo_Cardano "Gerolamo Cardano"), while the A <sub>3</sub> kernel corresponds to the use of the [discrete Fourier transform](https://en.wikipedia.org/wiki/Discrete_Fourier_transform "Discrete Fourier transform") of order 3 in the solution, in the form of [Lagrange resolvents](https://en.wikipedia.org/wiki/Lagrange_resolvent "Lagrange resolvent").

S <sub>4</sub>

The group S <sub>4</sub> is isomorphic to the group of proper rotations about opposite faces, opposite diagonals and opposite edges, [9, 8 and 6](https://en.wikipedia.org/wiki/Rencontres_numbers "Rencontres numbers") permutations, of the [cube](https://en.wikipedia.org/wiki/Cube "Cube").[^5] Beyond the group [A <sub>4</sub>](https://en.wikipedia.org/wiki/Alternating_group "Alternating group"), S <sub>4</sub> has a [Klein four-group](https://en.wikipedia.org/wiki/Klein_four-group "Klein four-group") V as a proper [normal subgroup](https://en.wikipedia.org/wiki/Normal_subgroup "Normal subgroup"), namely the even transpositions {(1), (1 2)(3 4), (1 3)(2 4), (1 4)(2 3)}, with quotient S <sub>3</sub>. In [Galois theory](https://en.wikipedia.org/wiki/Galois_theory "Galois theory"), this map corresponds to the resolving cubic to a [quartic polynomial](https://en.wikipedia.org/wiki/Quartic_polynomial "Quartic polynomial"), which allows the quartic to be solved by radicals, as established by [Lodovico Ferrari](https://en.wikipedia.org/wiki/Lodovico_Ferrari "Lodovico Ferrari"). The Klein group can be understood in terms of the [Lagrange resolvents](https://en.wikipedia.org/wiki/Lagrange_resolvent "Lagrange resolvent") of the quartic. The map from S <sub>4</sub> to S <sub>3</sub> also yields a 2-dimensional irreducible representation, which is an irreducible representation of a symmetric group of degree *n* of dimension below *n* − 1, which only occurs for *n* = 4.

S <sub>5</sub>

S <sub>5</sub> is the first non-solvable symmetric group. Along with the [special linear group](https://en.wikipedia.org/wiki/Special_linear_group "Special linear group") SL(2, 5) and the [icosahedral group](https://en.wikipedia.org/wiki/Icosahedral_group "Icosahedral group") A <sub>5</sub> × S <sub>2</sub>, S <sub>5</sub> is one of the three non-solvable groups of order 120, up to isomorphism. S <sub>5</sub> is the [Galois group](https://en.wikipedia.org/wiki/Galois_group "Galois group") of the general [quintic equation](https://en.wikipedia.org/wiki/Quintic_equation "Quintic equation"), and the fact that S <sub>5</sub> is not a [solvable group](https://en.wikipedia.org/wiki/Solvable_group "Solvable group") translates into the non-existence of a general formula to solve [quintic polynomials](https://en.wikipedia.org/wiki/Quintic_polynomial "Quintic polynomial") by radicals. There is an exotic inclusion map S <sub>5</sub> → S <sub>6</sub> as a [transitive subgroup](#Transitive_subgroup_anchor); the obvious inclusion map S <sub><i>n</i></sub> → S <sub><i>n</i> +1</sub> fixes a point and thus is not transitive. This yields the outer automorphism of S <sub>6</sub>, discussed below, and corresponds to the resolvent sextic of a quintic.

S <sub>6</sub>

Unlike all other symmetric groups, S <sub>6</sub>, has an [outer automorphism](https://en.wikipedia.org/wiki/Outer_automorphism "Outer automorphism"). Using the language of [Galois theory](https://en.wikipedia.org/wiki/Galois_theory "Galois theory"), this can also be understood in terms of [Lagrange resolvents](https://en.wikipedia.org/wiki/Lagrange_resolvents "Lagrange resolvents"). The resolvent of a quintic is of degree 6—this corresponds to an exotic inclusion map S <sub>5</sub> → S <sub>6</sub> as a transitive subgroup (the obvious inclusion map S <sub><i>n</i></sub> → S <sub><i>n</i> +1</sub> fixes a point and thus is not transitive) and, while this map does not make the general quintic solvable, it yields the exotic outer automorphism of S <sub>6</sub> —see *[Automorphisms of the symmetric and alternating groups](https://en.wikipedia.org/wiki/Automorphisms_of_the_symmetric_and_alternating_groups "Automorphisms of the symmetric and alternating groups")* for details.

Note that while A <sub>6</sub> and A <sub>7</sub> have an exceptional [Schur multiplier](https://en.wikipedia.org/wiki/Schur_multiplier "Schur multiplier") (a [triple cover](https://en.wikipedia.org/wiki/Covering_groups_of_the_alternating_and_symmetric_groups "Covering groups of the alternating and symmetric groups")) and that these extend to triple covers of S <sub>6</sub> and S <sub>7</sub>, these do not correspond to exceptional Schur multipliers of the symmetric group.

### Maps between symmetric groups

Other than the trivial map S <sub><i>n</i></sub> → C <sub>1</sub> ≅ S <sub>0</sub> ≅ S <sub>1</sub> and the sign map S <sub><i>n</i></sub> → S <sub>2</sub>, the most notable homomorphisms between symmetric groups, in order of [relative dimension](https://en.wikipedia.org/wiki/Relative_dimension "Relative dimension"), are:

- S <sub>4</sub> → S <sub>3</sub> corresponding to the exceptional normal subgroup V < A <sub>4</sub> < S <sub>4</sub>;
- S <sub>6</sub> → S <sub>6</sub> (or rather, a class of such maps up to inner automorphism) corresponding to the outer automorphism of S <sub>6</sub>.
- S <sub>5</sub> → S <sub>6</sub> as a transitive subgroup, yielding the outer automorphism of S <sub>6</sub> as discussed above.

There are also a host of other homomorphisms S <sub><i>m</i></sub> → S <sub><i>n</i></sub> where *m* < *n*.

## Relation with alternating group

For *n* ≥ 5, the [alternating group](https://en.wikipedia.org/wiki/Alternating_group "Alternating group") A <sub><i>n</i></sub> is [simple](https://en.wikipedia.org/wiki/Simple_group "Simple group"), and the induced quotient is the sign map: A <sub><i>n</i></sub> → S <sub><i>n</i></sub> → S <sub>2</sub> which is split by taking a transposition of two elements. Thus S <sub><i>n</i></sub> is the semidirect product A <sub><i>n</i></sub> ⋊ S <sub>2</sub>, and has no other proper normal subgroups, as they would intersect A <sub><i>n</i></sub> in either the identity (and thus themselves be the identity or a 2-element group, which is not normal), or in A <sub><i>n</i></sub> (and thus themselves be A <sub><i>n</i></sub> or S <sub><i>n</i></sub>).

S <sub><i>n</i></sub> acts on its subgroup A <sub><i>n</i></sub> by conjugation, and for *n* ≠ 6, S <sub><i>n</i></sub> is the full automorphism group of A <sub><i>n</i></sub>: Aut(A <sub><i>n</i></sub>) ≅ S <sub><i>n</i></sub>. Conjugation by even elements are [inner automorphisms](https://en.wikipedia.org/wiki/Inner_automorphism "Inner automorphism") of A <sub><i>n</i></sub> while the [outer automorphism](https://en.wikipedia.org/wiki/Outer_automorphism "Outer automorphism") of A <sub><i>n</i></sub> of order 2 corresponds to conjugation by an odd element. For *n* = 6, there is an [exceptional outer automorphism](https://en.wikipedia.org/wiki/Automorphisms_of_the_symmetric_and_alternating_groups#exceptional_outer_automorphism "Automorphisms of the symmetric and alternating groups") of A <sub><i>n</i></sub> so S <sub><i>n</i></sub> is not the full automorphism group of A <sub><i>n</i></sub>.

Conversely, for *n* ≠ 6, S <sub><i>n</i></sub> has no outer automorphisms, and for *n* ≠ 2 it has no center, so for *n* ≠ 2, 6 it is a [complete group](https://en.wikipedia.org/wiki/Complete_group "Complete group"), as discussed in [automorphism group](#Automorphism_group), below.

For *n* ≥ 5, S <sub><i>n</i></sub> is an [almost simple group](https://en.wikipedia.org/wiki/Almost_simple_group "Almost simple group"), as it lies between the simple group A <sub><i>n</i></sub> and its group of automorphisms.

S <sub><i>n</i></sub> can be embedded into A <sub><i>n</i> +2</sub> by appending the transposition (*n* + 1, *n* + 2) to all odd permutations, while embedding into A <sub><i>n</i> +1</sub> is impossible for *n* > 1.

## Generators and relations

The symmetric group on n letters is generated by the [adjacent transpositions](https://en.wikipedia.org/wiki/Adjacent_transposition "Adjacent transposition") ${\displaystyle \sigma _{i}=(i,i+1)}$ that swap i and *i* + 1.[^6] The collection ${\displaystyle \sigma _{1},\ldots ,\sigma _{n-1}}$ generates S <sub><i>n</i></sub> subject to the following relations:[^7]

- ${\displaystyle \sigma _{i}^{2}=1,}$
- ${\displaystyle \sigma _{i}\sigma _{j}=\sigma _{j}\sigma _{i}}$ for ${\displaystyle |i-j|>1},$ and
- ${\displaystyle (\sigma _{i}\sigma _{i+1})^{3}=1,}$

where 1 represents the identity permutation. This representation endows the symmetric group with the structure of a [Coxeter group](https://en.wikipedia.org/wiki/Coxeter_group "Coxeter group") (and so also a [reflection group](https://en.wikipedia.org/wiki/Reflection_group "Reflection group")).

Other possible generating sets include the set of transpositions that swap 1 and i for 2 ≤ *i* ≤ *n*,[^8] or more generally any set of transpositions that forms a connected graph,[^9] and a set containing any n-cycle and a 2-cycle of adjacent elements in the n-cycle.[^10] [^11]

## Subgroup structure

A [subgroup](https://en.wikipedia.org/wiki/Subgroup "Subgroup") of a symmetric group is called a [permutation group](https://en.wikipedia.org/wiki/Permutation_group "Permutation group").

### Normal subgroups

The [normal subgroups](https://en.wikipedia.org/wiki/Normal_subgroup "Normal subgroup") of the finite symmetric groups are well understood. If *n* ≤ 2, S <sub><i>n</i></sub> has at most 2 elements, and so has no nontrivial proper subgroups. The [alternating group](https://en.wikipedia.org/wiki/Alternating_group "Alternating group") of degree *n* is always a normal subgroup, a proper one for *n* ≥ 2 and nontrivial for *n* ≥ 3; for *n* ≥ 3 it is in fact the only nontrivial proper normal subgroup of S <sub><i>n</i></sub>, except when *n* = 4 where there is one additional such normal subgroup, which is isomorphic to the [Klein four group](https://en.wikipedia.org/wiki/Klein_four_group "Klein four group").

The symmetric group on an infinite set does not have a subgroup of index 2, as [Vitali](https://en.wikipedia.org/wiki/Giuseppe_Vitali "Giuseppe Vitali") (1915 [^12]) proved that each permutation can be written as a product of three squares. (Any squared element must belong to the hypothesized subgroup of index 2, hence so must the product of any number of squares.) However it contains the normal subgroup *S* of permutations that fix all but finitely many elements, which is generated by transpositions. Those elements of *S* that are products of an even number of transpositions form a subgroup of index 2 in *S*, called the alternating subgroup *A*. Since *A* is even a [characteristic subgroup](https://en.wikipedia.org/wiki/Characteristic_subgroup "Characteristic subgroup") of *S*, it is also a normal subgroup of the full symmetric group of the infinite set. The groups *A* and *S* are the only nontrivial proper normal subgroups of the symmetric group on a countably infinite set. This was first proved by [Onofri](https://en.wikipedia.org/wiki/Luigi_Onofri?action=edit&redlink=1 "Luigi Onofri (page does not exist)") (1929 [^13]) and independently [Schreier](https://en.wikipedia.org/wiki/J%C3%B3zef_Schreier "Józef Schreier") – [Ulam](https://en.wikipedia.org/wiki/Stanislaw_Ulam "Stanislaw Ulam") (1934 [^14]). For more details see ([Scott 1987](#CITEREFScott1987), Ch. 11.3). That result, often called the Schreier-Ulam theorem, is superseded by a stronger one which says that the nontrivial normal subgroups of the symmetric group on a set ${\displaystyle X}$ are 1) the even permutations with finite support and 2) for every cardinality ${\displaystyle \aleph _{0}\leq \kappa \leq |X|}$ the group of permutations with support less than ${\displaystyle \kappa }$ ([Dixon & Mortimer 1996](#CITEREFDixonMortimer1996), Ch. 8.1).

### Maximal subgroups

The [maximal subgroups](https://en.wikipedia.org/wiki/Maximal_subgroup "Maximal subgroup") of S <sub><i>n</i></sub> fall into three classes: the intransitive, the imprimitive, and the primitive. The intransitive maximal subgroups are exactly those of the form S <sub><i>k</i></sub> × S <sub><i>n</i> – <i>k</i></sub> for 1 ≤ *k* < *n* /2. The imprimitive maximal subgroups are exactly those of the form S <sub><i>k</i></sub> wr S <sub><i>n</i> / <i>k</i></sub>, where 2 ≤ *k* ≤ *n* /2 is a proper divisor of *n* and "wr" denotes the [wreath product](https://en.wikipedia.org/wiki/Wreath_product "Wreath product"). The primitive maximal subgroups are more difficult to identify, but with the assistance of the [O'Nan–Scott theorem](https://en.wikipedia.org/wiki/O'Nan%E2%80%93Scott_theorem "O'Nan–Scott theorem") and the [classification of finite simple groups](https://en.wikipedia.org/wiki/Classification_of_finite_simple_groups "Classification of finite simple groups"), ([Liebeck, Praeger & Saxl 1988](#CITEREFLiebeckPraegerSaxl1988)) gave a fairly satisfactory description of the maximal subgroups of this type, according to ([Dixon & Mortimer 1996](#CITEREFDixonMortimer1996), p. 268).

### Sylow subgroups

The [Sylow subgroups](https://en.wikipedia.org/wiki/Sylow_subgroup "Sylow subgroup") of the symmetric groups are important examples of [*p* -groups](https://en.wikipedia.org/wiki/P-group "P-group"). They are more easily described in special cases first:

The Sylow *p* -subgroups of the symmetric group of degree *p* are just the cyclic subgroups generated by *p* -cycles. There are (*p* − 1)!/(*p* − 1) = (*p* − 2)! such subgroups simply by counting [generators](https://en.wikipedia.org/wiki/Presentation_of_a_group "Presentation of a group"). The [normalizer](https://en.wikipedia.org/wiki/Normalizer "Normalizer") therefore has order *p* ⋅(*p* − 1) and is known as a [Frobenius group](https://en.wikipedia.org/wiki/Frobenius_group "Frobenius group") *F* <sub><i>p</i> (<i>p</i> −1)</sub> (especially for *p* = 5), and is the [affine general linear group](https://en.wikipedia.org/wiki/Affine_general_linear_group "Affine general linear group"), AGL(1, *p*).

The Sylow *p* -subgroups of the symmetric group of degree *p* <sup>2</sup> are the [wreath product](https://en.wikipedia.org/wiki/Wreath_product "Wreath product") of two cyclic groups of order *p*. For instance, when *p* = 3, a Sylow 3-subgroup of Sym(9) is generated by *a* = (1 4 7)(2 5 8)(3 6 9) and the elements *x* = (1 2 3), *y* = (4 5 6), *z* = (7 8 9), and every element of the Sylow 3-subgroup has the form *a* <sup><i>i</i></sup> *x* <sup><i>j</i></sup> *y* <sup><i>k</i></sup> *z* <sup><i>l</i></sup> for ⁠ ${\displaystyle 0\leq i,j,k,l\leq 2}$ ⁠.

The Sylow *p* -subgroups of the symmetric group of degree *p* <sup><i>n</i></sup> are sometimes denoted W <sub><i>p</i></sub> (*n*), and using this notation one has that W <sub><i>p</i></sub> (*n* + 1) is the wreath product of W <sub><i>p</i></sub> (*n*) and W <sub><i>p</i></sub> (1).

In general, the Sylow *p* -subgroups of the symmetric group of degree *n* are a direct product of *a* <sub><i>i</i></sub> copies of W <sub><i>p</i></sub> (*i*), where 0 ≤ *a <sub>i</sub>* ≤ *p* − 1 and *n* = *a* <sub>0</sub> + *p* ⋅ *a* <sub>1</sub> +... + *p* <sup><i>k</i></sup> ⋅ *a* <sub><i>k</i></sub> (the base *p* expansion of *n*).

For instance, W <sub>2</sub> (1) = C <sub>2</sub> and W <sub>2</sub> (2) = D <sub>8</sub>, the [dihedral group of order 8](https://en.wikipedia.org/wiki/Dihedral_group_of_order_8 "Dihedral group of order 8"), and so a Sylow 2-subgroup of the symmetric group of degree 7 is generated by { (1,3)(2,4), (1,2), (3,4), (5,6) } and is isomorphic to D <sub>8</sub> × C <sub>2</sub>.

These calculations are attributed to ([Kaloujnine 1948](#CITEREFKaloujnine1948)) and described in more detail in ([Rotman 1995](#CITEREFRotman1995), p. 176). Note however that ([Kerber 1971](#CITEREFKerber1971), p. 26) attributes the result to an 1844 work of [Cauchy](https://en.wikipedia.org/wiki/Augustin-Louis_Cauchy "Augustin-Louis Cauchy"), and mentions that it is even covered in textbook form in ([Netto 1882](#CITEREFNetto1882), §39–40).

### Transitive subgroups

A **transitive subgroup** of S <sub><i>n</i></sub> is a subgroup whose action on {1, 2,,..., *n* } is [transitive](https://en.wikipedia.org/wiki/Transitive_action "Transitive action"). For example, the Galois group of a ([finite](https://en.wikipedia.org/wiki/Finite_extension "Finite extension")) [Galois extension](https://en.wikipedia.org/wiki/Galois_extension "Galois extension") is a transitive subgroup of S <sub><i>n</i></sub>, for some *n*.

### Young subgroups

A subgroup of S <sub><i>n</i></sub> that is generated by transpositions is called a *Young subgroup*. They are all of the form ${\displaystyle S_{a_{1}}\times \cdots \times S_{a_{\ell }}}$ where ${\displaystyle (a_{1},\ldots ,a_{\ell })}$ is an [integer partition](https://en.wikipedia.org/wiki/Integer_partition "Integer partition") of n. These groups may also be characterized as the [parabolic subgroups](https://en.wikipedia.org/wiki/Parabolic_subgroup_of_a_reflection_group "Parabolic subgroup of a reflection group") of S <sub><i>n</i></sub> when it is viewed as a [reflection group](https://en.wikipedia.org/wiki/Reflection_group "Reflection group").

### Cayley's theorem

[Cayley's theorem](https://en.wikipedia.org/wiki/Cayley's_theorem "Cayley's theorem") states that every group *G* is isomorphic to a subgroup of some symmetric group. In particular, one may take a subgroup of the symmetric group on the elements of *G*, since every group acts on itself faithfully by (left or right) multiplication.

## Cyclic subgroups

[Cyclic groups](https://en.wikipedia.org/wiki/Cyclic_group "Cyclic group") are those that are generated by a single permutation. When a permutation is represented in cycle notation, the order of the cyclic subgroup that it generates is the [least common multiple](https://en.wikipedia.org/wiki/Least_common_multiple "Least common multiple") of the lengths of its cycles. For example, in S <sub>5</sub>, one cyclic subgroup of order 5 is generated by (13254), whereas the largest cyclic subgroups of S <sub>5</sub> are generated by elements like (123)(45) that have one cycle of length 3 and another cycle of length 2. This rules out many groups as possible subgroups of symmetric groups of a given size. For example, S <sub>5</sub> has no subgroup of order 15 (a divisor of the order of S <sub>5</sub>), because the only group of order 15 is the cyclic group. The largest possible order of a cyclic subgroup (equivalently, the largest possible order of an element in S <sub><i>n</i></sub>) is given by [Landau's function](https://en.wikipedia.org/wiki/Landau's_function "Landau's function").

## Automorphism group

| *n* | Aut(S <sub><i>n</i></sub>) | Out(S <sub><i>n</i></sub>) | Z(S <sub><i>n</i></sub>) |
| --- | --- | --- | --- |
| *n* ≠ 2, 6 | S <sub><i>n</i></sub> | C <sub>1</sub> | C <sub>1</sub> |
| *n* = 2 | C <sub>1</sub> | C <sub>1</sub> | S <sub>2</sub> |
| *n* = 6 | S <sub>6</sub> ⋊ C <sub>2</sub> | C <sub>2</sub> | C <sub>1</sub> |

For *n* ≠ 2, 6, S <sub><i>n</i></sub> is a [complete group](https://en.wikipedia.org/wiki/Complete_group "Complete group"): its [center](https://en.wikipedia.org/wiki/Center_(group_theory) "Center (group theory)") and [outer automorphism group](https://en.wikipedia.org/wiki/Outer_automorphism_group "Outer automorphism group") are both trivial.

For *n* = 2, the automorphism group is trivial, but S <sub>2</sub> is not trivial: it is isomorphic to C <sub>2</sub>, which is abelian, and hence the center is the whole group.

For *n* = 6, it has an outer automorphism of order 2: Out(S <sub>6</sub>) = C <sub>2</sub>, and the automorphism group is a semidirect product Aut(S <sub>6</sub>) = S <sub>6</sub> ⋊ C <sub>2</sub>.

In fact, for any set *X* of cardinality other than 6, every automorphism of the symmetric group on *X* is inner, a result first due to ([Schreier & Ulam 1936](#CITEREFSchreierUlam1936)) according to ([Dixon & Mortimer 1996](#CITEREFDixonMortimer1996), p. 259).

## Homology

The [group homology](https://en.wikipedia.org/wiki/Group_homology "Group homology") of S <sub><i>n</i></sub> is quite regular and stabilizes: the first homology (concretely, the [abelianization](https://en.wikipedia.org/wiki/Abelianization "Abelianization")) is:

${\displaystyle H_{1}(\mathrm {S} _{n},\mathbf {Z} )={\begin{cases}0&n<2\\\mathbf {Z} /2&n\geq 2.\end{cases}}}$

The first homology group is the abelianization, and corresponds to the sign map S <sub><i>n</i></sub> → S <sub>2</sub> which is the abelianization for *n* ≥ 2; for *n* < 2 the symmetric group is trivial. This homology is easily computed as follows: S <sub><i>n</i></sub> is generated by involutions (2-cycles, which have order 2), so the only non-trivial maps S <sub><i>n</i></sub> → C <sub><i>p</i></sub> are to S <sub>2</sub> and all involutions are conjugate, hence map to the same element in the abelianization (since conjugation is trivial in abelian groups). Thus the only possible maps S <sub><i>n</i></sub> → S <sub>2</sub> ≅ {±1} send an involution to 1 (the trivial map) or to −1 (the sign map). One must also show that the sign map is well-defined, but assuming that, this gives the first homology of S <sub><i>n</i></sub>.

The second homology (concretely, the [Schur multiplier](https://en.wikipedia.org/wiki/Schur_multiplier "Schur multiplier")) is:

${\displaystyle H_{2}(\mathrm {S} _{n},\mathbf {Z} )={\begin{cases}0&n<4\\\mathbf {Z} /2&n\geq 4.\end{cases}}}$

This was computed in ([Schur 1911](#CITEREFSchur1911)), and corresponds to the [double cover of the symmetric group](https://en.wikipedia.org/wiki/Covering_groups_of_the_alternating_and_symmetric_groups "Covering groups of the alternating and symmetric groups"), 2 · S <sub><i>n</i></sub>.

Note that the [exceptional](https://en.wikipedia.org/wiki/Exceptional_object "Exceptional object") low-dimensional homology of the alternating group (${\displaystyle H_{1}(\mathrm {A} _{3})\cong H_{1}(\mathrm {A} _{4})\cong \mathrm {C} _{3},}$ corresponding to non-trivial abelianization, and ${\displaystyle H_{2}(\mathrm {A} _{6})\cong H_{2}(\mathrm {A} _{7})\cong \mathrm {C} _{6},}$ due to the exceptional 3-fold cover) does not change the homology of the symmetric group; the alternating group phenomena do yield symmetric group phenomena – the map ${\displaystyle \mathrm {A} _{4}\twoheadrightarrow \mathrm {C} _{3}}$ extends to ${\displaystyle \mathrm {S} _{4}\twoheadrightarrow \mathrm {S} _{3},}$ and the triple covers of A <sub>6</sub> and A <sub>7</sub> extend to triple covers of S <sub>6</sub> and S <sub>7</sub> – but these are not *homological* – the map ${\displaystyle \mathrm {S} _{4}\twoheadrightarrow \mathrm {S} _{3}}$ does not change the abelianization of S <sub>4</sub>, and the triple covers do not correspond to homology either.

The homology "stabilizes" in the sense of [stable homotopy](https://en.wikipedia.org/wiki/Stable_homotopy "Stable homotopy") theory: there is an inclusion map S <sub><i>n</i></sub> → S <sub><i>n</i> +1</sub>, and for fixed *k*, the induced map on homology *H* <sub><i>k</i></sub> (S <sub><i>n</i></sub>) → *H* <sub><i>k</i></sub> (S <sub><i>n</i> +1</sub>) is an isomorphism for sufficiently high *n*. This is analogous to the homology of families [Lie groups](https://en.wikipedia.org/wiki/Lie_groups "Lie groups") stabilizing.

The homology of the infinite symmetric group is computed in ([Nakaoka 1961](#CITEREFNakaoka1961)), with the cohomology algebra forming a [Hopf algebra](https://en.wikipedia.org/wiki/Hopf_algebra "Hopf algebra").

## Representation theory

The [representation theory of the symmetric group](https://en.wikipedia.org/wiki/Representation_theory_of_the_symmetric_group "Representation theory of the symmetric group") is a particular case of the [representation theory of finite groups](https://en.wikipedia.org/wiki/Representation_theory_of_finite_groups "Representation theory of finite groups"), for which a concrete and detailed theory can be obtained. This has a large area of potential applications, from [symmetric function](https://en.wikipedia.org/wiki/Symmetric_function "Symmetric function") theory to problems of [quantum mechanics](https://en.wikipedia.org/wiki/Quantum_mechanics "Quantum mechanics") for a number of [identical particles](https://en.wikipedia.org/wiki/Identical_particles "Identical particles").

The symmetric group S <sub><i>n</i></sub> has order *n*!. Its [conjugacy classes](https://en.wikipedia.org/wiki/Conjugacy_class "Conjugacy class") are labeled by [partitions](https://en.wikipedia.org/wiki/Integer_partition "Integer partition") of *n*. Therefore, according to the representation theory of a finite group, the number of inequivalent [irreducible representations](https://en.wikipedia.org/wiki/Irreducible_representation "Irreducible representation"), over the [complex numbers](https://en.wikipedia.org/wiki/Complex_number "Complex number"), is equal to the number of partitions of *n*. Unlike the general situation for finite groups, there is in fact a natural way to parametrize irreducible representation by the same set that parametrizes conjugacy classes, namely by partitions of *n* or equivalently [Young diagrams](https://en.wikipedia.org/wiki/Young_diagram "Young diagram") of size *n*.

Each such irreducible representation can be realized over the integers (every permutation acting by a matrix with integer coefficients); it can be explicitly constructed by computing the [Young symmetrizers](https://en.wikipedia.org/wiki/Young_symmetrizer "Young symmetrizer") acting on a space generated by the [Young tableaux](https://en.wikipedia.org/wiki/Young_tableau "Young tableau") of shape given by the Young diagram.

Over other [fields](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)") the situation can become much more complicated. If the field *K* has [characteristic](https://en.wikipedia.org/wiki/Characteristic_(algebra) "Characteristic (algebra)") equal to zero or greater than *n* then by [Maschke's theorem](https://en.wikipedia.org/wiki/Maschke's_theorem "Maschke's theorem") the [group algebra](https://en.wikipedia.org/wiki/Group_ring "Group ring") *K* S <sub><i>n</i></sub> is semisimple. In these cases the irreducible representations defined over the integers give the complete set of irreducible representations (after reduction modulo the characteristic if necessary).

However, the irreducible representations of the symmetric group are not known in arbitrary characteristic. In this context it is more usual to use the language of [modules](https://en.wikipedia.org/wiki/Module_(mathematics) "Module (mathematics)") rather than representations. The representation obtained from an irreducible representation defined over the integers by reducing modulo the characteristic will not in general be irreducible. The modules so constructed are called *[Specht modules](https://en.wikipedia.org/wiki/Specht_modules "Specht modules")*, and every irreducible does arise inside some such module. There are now fewer irreducibles, and although they can be classified they are very poorly understood. For example, even their [dimensions](https://en.wikipedia.org/wiki/Dimension_(vector_space) "Dimension (vector space)") are not known in general.

The determination of the irreducible modules for the symmetric group over an arbitrary field is widely regarded as one of the most important open problems in representation theory.

[^1]: [Jacobson 2009](#CITEREFJacobson2009), p. 31

[^2]: [Jacobson 2009](#CITEREFJacobson2009), p. 32 Theorem 1.1

[^3]: ["Symmetric Group is not Abelian/Proof 1"](https://proofwiki.org/wiki/Symmetric_Group_is_not_Abelian/Proof_1).

[^4]: Vasishtha, A.R.; Vasishtha, A.K. (2008). ["2. Groups S3 Group Definition"](https://books.google.com/books?id=45eCTUS6YnQC&pg=PA49). *Modern Algebra*. Krishna Prakashan Media. p. 49. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [9788182830561](https://en.wikipedia.org/wiki/Special:BookSources/9788182830561 "Special:BookSources/9788182830561").

[^5]: Neubüser, J. (1967). *Die Untergruppenverbände der Gruppen der Ordnungen ̤100 mit Ausnahme der Ordnungen 64 und 96* (PhD). Universität Kiel.

[^6]: [Sagan, Bruce E.](https://en.wikipedia.org/wiki/Bruce_Sagan "Bruce Sagan") (2001), *The Symmetric Group* (2 ed.), Springer, p. [4](https://books.google.com/books?id=Jm-HBaMdt8sC&pg=PA4), [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-387-95067-9](https://en.wikipedia.org/wiki/Special:BookSources/978-0-387-95067-9 "Special:BookSources/978-0-387-95067-9")

[^7]: [Björner, Anders](https://en.wikipedia.org/wiki/Anders_Bj%C3%B6rner "Anders Björner"); Brenti, Francesco (2005), [*Combinatorics of Coxeter groups*](https://books.google.com/books?id=1TBPz5sd8m0C), Springer, p. [4\. Example 1.2.3](https://books.google.com/books?id=1TBPz5sd8m0C&pg=PA4), [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-3-540-27596-1](https://en.wikipedia.org/wiki/Special:BookSources/978-3-540-27596-1 "Special:BookSources/978-3-540-27596-1")

[^8]: J. Irving; A. Rattan (2009), "Minimal factorizations of permutations into star transpositions", *Discrete Math.*, **309** (6): 1435–1442, [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1016/j.disc.2008.02.018](https://doi.org/10.1016%2Fj.disc.2008.02.018), [hdl](https://en.wikipedia.org/wiki/Hdl_(identifier) "Hdl (identifier)"):[1721.1/96203](https://hdl.handle.net/1721.1%2F96203)

[^9]: Theo Douvropoulos; Joel Brewster Lewis; Alejandro H. Morales (2022), "Hurwitz Numbers for Reflection Groups I: Generatingfunctionology", *Enumerative Combinatorics and Applications*, **2** (3), Proposition 2.1, [arXiv](https://en.wikipedia.org/wiki/ArXiv_(identifier) "ArXiv (identifier)"):[2112.03427](https://arxiv.org/abs/2112.03427), [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.54550/ECA2022V2S3R20](https://doi.org/10.54550%2FECA2022V2S3R20)

[^10]: [Artin, Michael](https://en.wikipedia.org/wiki/Michael_Artin "Michael Artin") (1991), *Algebra*, Pearson, Exercise 6.6.16, [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-13-004763-2](https://en.wikipedia.org/wiki/Special:BookSources/978-0-13-004763-2 "Special:BookSources/978-0-13-004763-2")

[^11]: Bray, J.N.; Conder, M.D.E.; Leedham-Green, C.R.; O'Brien, E.A. (2007), *Short presentations for alternating and symmetric groups*, Transactions of the AMS

[^12]: Vitali, G. (1915). "Sostituzioni sopra una infinità numerabile di elementi". *Bollettino Mathesis*. **7**: 29–31.

[^13]: §141, p.124 in Onofri, L. (1929). ["Teoria delle sostituzioni che operano su una infinità numerabile di elementi"](https://doi.org/10.1007%2FBF02409971). *Annali di Matematica*. **7** (1): 103–130. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1007/BF02409971](https://doi.org/10.1007%2FBF02409971). [S2CID](https://en.wikipedia.org/wiki/S2CID_(identifier) "S2CID (identifier)") [186219904](https://api.semanticscholar.org/CorpusID:186219904).

[^14]: Schreier, J.; Ulam, S. (1933). ["Über die Permutationsgruppe der natürlichen Zahlenfolge"](http://matwbn.icm.edu.pl/ksiazki/sm/sm4/sm4120.pdf) (PDF). *Studia Math*. **4** (1): 134–141. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.4064/sm-4-1-134-141](https://doi.org/10.4064%2Fsm-4-1-134-141).
