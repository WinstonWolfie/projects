---
title: "Dihedral group of order 6"
source: "https://en.wikipedia.org/wiki/Dihedral_group_of_order_6"
author:
  - "[[Wikipedia]]"
published: 2005-08-04
created: 2026-11-03
description:
tags:
  - "clippings"
---

In [mathematics](https://en.wikipedia.org/wiki/Mathematics "Mathematics"), **D <sub>3</sub>** (sometimes alternatively denoted by **D <sub>6</sub>**) is the [dihedral group](https://en.wikipedia.org/wiki/Dihedral_group "Dihedral group") of [degree](https://en.wikipedia.org/wiki/Degree_\(permutation_group\) "Degree (permutation group)") 3 and [order](https://en.wikipedia.org/wiki/Order_of_a_group "Order of a group") 6. [[dihedral group of order 6]][^1]

This page illustrates many group concepts using this group as example.

## Geometrical intuition

![caption](https://thumb.wikimedia.org/wikipedia/commons/thumb/6/6d/Animated_symmetries_of_equilateral_triangle.gif/250px-Animated_symmetries_of_equilateral_triangle.gif?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Six transformations of an equilateral triangle: three rotations and three reflections

One way to interpret the dihedral group D <sub>3</sub> geometrically is by observing the symmetry of an [equilateral triangle](https://en.wikipedia.org/wiki/Equilateral_triangle "Equilateral triangle"). The symmetry include the collection of all [rigid transformations](https://en.wikipedia.org/wiki/Rigid_transformation "Rigid transformation") made by [reflections](https://en.wikipedia.org/wiki/Reflection_\(mathematics\) "Reflection (mathematics)"), [rotations](https://en.wikipedia.org/wiki/Rotation_\(geometry\) "Rotation (geometry)"), and combinations of these both. Six transformations are the results. Three reflection lines, each of which by passing through the apex opposite to the edge's midpoint of an equilateral triangle. Three rotations around the centroid of an equilateral triangle, by do-nothing transformation and the multiple of one-third of a full turn (0°, 120°, 240°).[^2].

## Algebraic description

![](https://thumb.wikimedia.org/wikipedia/commons/thumb/a/a4/Cayley_graph_of_S3_with_triangles%3B_generators_a%2C_b.svg/330px-Cayley_graph_of_S3_with_triangles%3B_generators_a%2C_b.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Cayley graph with permutations of a triangle

![](https://thumb.wikimedia.org/wikipedia/commons/thumb/6/66/Symmetric_group_3%3B_cycle_graph.svg/330px-Symmetric_group_3%3B_cycle_graph.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Cycle graph with permutation matrices of 3 elements (The generators a and b are the same as in the Cayley graph shown above.)

![](https://thumb.wikimedia.org/wikipedia/commons/thumb/e/e0/Symmetric_group_3%3B_Cayley_table%3B_matrices.svg/330px-Symmetric_group_3%3B_Cayley_table%3B_matrices.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Cayley table as multiplication table of the permutation matrices

![](https://thumb.wikimedia.org/wikipedia/commons/thumb/c/cb/Symmetric_group_3%3B_Cayley_table%3B_positions.svg/330px-Symmetric_group_3%3B_Cayley_table%3B_positions.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Positions of the six elements in the Cayley table Only the neutral elements are symmetric to the main diagonal, so this group is not abelian.

![](https://thumb.wikimedia.org/wikipedia/commons/thumb/2/27/Symmetric_group_3%3B_Cayley_table%3B_GL%282%2C2%29.svg/250px-Symmetric_group_3%3B_Cayley_table%3B_GL%282%2C2%29.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Cayley table as general (and special ) linear group GL(2, 2)

Every possible [permutation](https://en.wikipedia.org/wiki/Permutation "Permutation") of the triangle's vertices under the dihedral group D <sub>3</sub> constitutes such a transformation, so that the group of these symmetries is [isomorphic](https://en.wikipedia.org/wiki/Isomorphic "Isomorphic") to the symmetric group S <sub>3</sub> of all permutations of three distinct elements. This is not the case for dihedral groups of higher orders. The dihedral group D <sub>3</sub> is isomorphic to two other symmetry groups in three dimensions:

- one with a 3-fold rotation axis and a perpendicular 2-fold rotation axis (hence three of these): D <sub>3</sub>
- one with a 3-fold rotation axis in a plane of reflection (and hence also in two other planes of reflection): C <sub>3v</sub>

### Permutations of a set of three objects

Consider three colored blocks (red, green, and blue), initially placed in the order RGB. The [symmetric group](https://en.wikipedia.org/wiki/Symmetric_group "Symmetric group") S <sub>3</sub> is then the group of all possible [rearrangements](https://en.wikipedia.org/wiki/Permutation "Permutation") of these blocks. If we denote by *a* the action "swap the first two blocks", and by *b* the action "swap the last two blocks", we can write all possible permutations in terms of these two actions.

In multiplicative form, we traditionally write *xy* for the combined action "first do *y*, then do *x* "; so that *ab* is the action RGB ↦ RBG ↦ BRG, i.e., "take the last block and move it to the front". If we write *e* for "leave the blocks as they are" (the identity action), then we can write the six [permutations](https://en.wikipedia.org/wiki/Permutation "Permutation") of the [set](https://en.wikipedia.org/wiki/Set_\(mathematics\) "Set (mathematics)") of three blocks as the following actions:

- *e*: RGB ↦ RGB or ()
- *a*: RGB ↦ GRB or (RG)
- *b*: RGB ↦ RBG or (GB)
- *ab*: RGB ↦ GBR or (RGB)
- *ba*: RGB ↦ BRG or (RBG)
- *aba*: RGB ↦ BGR or (RB)

The notation in parentheses is the [cycle notation](https://en.wikipedia.org/wiki/Cycle_notation "Cycle notation").

Note that the action *aa* has the effect RGB ↦ GRB ↦ RGB, leaving the blocks as they were; so we can write *aa* = *e*. Similarly,

- *bb* = *e*,
- (*aba*)(*aba*) = *e*, and
- (*ab*)(*ba*) = (*ba*)(*ab*) = *e*;

so each of the above actions has an inverse.

By inspection, we can also determine [associativity](https://en.wikipedia.org/wiki/Associativity "Associativity") and [closure](https://en.wikipedia.org/wiki/Closure_\(mathematics\) "Closure (mathematics)") (two of the necessary [group axioms](https://en.wikipedia.org/wiki/Group_axioms "Group axioms")); note for example that

- (*ab*) *a* = *a* (*ba*) = *aba*, and
- (*ba*) *b* = *b* (*ab*) = *bab*.

The group is non-abelian since, for example, *ab* ≠ *ba*. Since it is built up from the basic actions *a* and *b*, we say that the set { *a*, *b* } *[generates](https://en.wikipedia.org/wiki/Generating_set_of_a_group "Generating set of a group")* it.

The group has [presentation](https://en.wikipedia.org/wiki/Presentation_of_a_group "Presentation of a group")

${\displaystyle \langle r,a\mid r^{3}=1,a^{2}=1,ara=r^{-1}\rangle },$ also written ${\displaystyle \langle r,a\mid r^{3},a^{2},arar\rangle }$

or

${\displaystyle \langle a,b\mid a^{2}=b^{2}=(ab)^{3}=1\rangle },$ also written ${\displaystyle \langle a,b\mid a^{2},b^{2},(ab)^{3}\rangle }$

where *a* and *b* are swaps and *r* = *ab* is a cyclic permutation. Note that the second presentation means that the group is a [Coxeter group](https://en.wikipedia.org/wiki/Coxeter_group "Coxeter group"). (In fact, all dihedral and symmetry groups are Coxeter groups.)

### Summary of group operations

With the generators *a* and *b*, we define the additional shorthands *c*:= *aba*, *d*:= *ab* and *f*:= *ba*, so that *a, b, c, d, e*, and *f* are all the elements of this group. We can then summarize the group operations in the form of a [Cayley table](https://en.wikipedia.org/wiki/Cayley_table "Cayley table"):

| \* | *e* | a | b | c | d | f |
| --- | --- | --- | --- | --- | --- | --- |
| *e* | *e* | a | b | c | d | f |
| a | a | *e* | d | f | b | c |
| b | b | f | *e* | d | c | a |
| c | c | d | f | *e* | a | b |
| d | d | c | a | b | f | *e* |
| f | f | b | c | a | *e* | d |

Note that non-equal non-identity elements only [commute](https://en.wikipedia.org/wiki/Commutative_property "Commutative property") if they are each other's inverse. Therefore, the group is [centerless](https://en.wikipedia.org/wiki/Centerless_group "Centerless group"), i.e., the center of the group consists only of the [identity element](https://en.wikipedia.org/wiki/Identity_element "Identity element").

### Conjugacy classes

We can easily distinguish three kinds of permutations of the three blocks, the [conjugacy classes](https://en.wikipedia.org/wiki/Conjugacy_class "Conjugacy class") of the group:

- no change (), a group element of [order](https://en.wikipedia.org/wiki/Order_\(group_theory\) "Order (group theory)") 1
- interchanging two blocks: (RG), (RB), (GB), three group elements of order 2
- a cyclic permutation of all three blocks: (RGB), (RBG), two group elements of order 3

For example, (RG) and (RB) are both of the form (*x* *y*); a permutation of the letters R, G, and B (namely (GB)) changes the notation (RG) into (RB). Therefore, if we apply (GB), then (RB), and then the inverse of (GB), which is also (GB), the resulting permutation is (RG).

Note that conjugate group elements always have the same [order](https://en.wikipedia.org/wiki/Order_\(group_theory\)#Counting_by_order_of_elements "Order (group theory)"), but in general two group elements that have the same order need not be conjugate.

## Subgroups

From [Lagrange's theorem](https://en.wikipedia.org/wiki/Lagrange's_theorem_\(group_theory\) "Lagrange's theorem (group theory)") we know that any non-trivial [subgroup](https://en.wikipedia.org/wiki/Subgroup "Subgroup") of a group with 6 elements must have order 2 or 3. In fact the two [cyclic permutations](https://en.wikipedia.org/wiki/Cyclic_permutation#Definition "Cyclic permutation") of all three blocks, with the identity, form a subgroup of order 3, [index](https://en.wikipedia.org/wiki/Index_of_a_subgroup "Index of a subgroup") 2, and the swaps of two blocks, each with the identity, form three subgroups of order 2, index 3. The existence of subgroups of order 2 and 3 is also a consequence of [Cauchy's theorem](https://en.wikipedia.org/wiki/Cauchy's_theorem_\(group_theory\) "Cauchy's theorem (group theory)").

The first-mentioned is { (), (RGB), (RBG) }, the [alternating group](https://en.wikipedia.org/wiki/Alternating_group "Alternating group") A <sub>3</sub>.

The left [cosets](https://en.wikipedia.org/wiki/Coset "Coset") and the right cosets of A <sub>3</sub> coincide (as they do for any subgroup of index 2) and consist of A <sub>3</sub> and the set of three swaps { (RB), (RG), (BG)}.

The left cosets of { (), (RG) } are:

- { (), (RG) }
- { (RB), (RGB) }
- { (GB), (RBG) }

The right cosets of { (RG), () } are:

- { (RG), () }
- { (RBG), (RB) }
- { (RGB), (GB) }

Thus A <sub>3</sub> is [normal](https://en.wikipedia.org/wiki/Normal_subgroup "Normal subgroup"), and the other three non-trivial subgroups are not. The [quotient group](https://en.wikipedia.org/wiki/Quotient_group "Quotient group") *G* / *A* <sub>3</sub> is isomorphic with *C* <sub>2</sub>.

${\displaystyle G=\mathrm {A} _{3}\rtimes H},$ a [semidirect product](https://en.wikipedia.org/wiki/Semidirect_product "Semidirect product"), where *H* is a subgroup of two elements: () and one of the three swaps. This decomposition is also a consequence (particular case) of the [Schur–Zassenhaus theorem](https://en.wikipedia.org/wiki/Schur%E2%80%93Zassenhaus_theorem "Schur–Zassenhaus theorem").

In terms of permutations the two group elements of *G* / A <sub>3</sub> are the set of [even permutations](https://en.wikipedia.org/wiki/Even_and_odd_permutations "Even and odd permutations") and the set of odd permutations.

If the original group is that generated by a 120°-rotation of a plane about a point, and reflection with respect to a line through that point, then the quotient group has the two elements which can be described as the subsets "just rotate (or do nothing)" and "take a [mirror image](https://en.wikipedia.org/wiki/Mirror_image "Mirror image") ".

Note that for the symmetry group of a *square*, an uneven permutation of vertices does *not* correspond to taking a mirror image, but to operations not allowed for *rectangles*, i.e. 90° rotation and applying a diagonal axis of reflection.

## Semidirect products

${\displaystyle \mathrm {C} _{3}\rtimes _{\varphi }\mathrm {C} _{2}}$ is ${\displaystyle \mathrm {C} _{3}\times \mathrm {C} _{2}}$ if both *φ* (0) and *φ* (1) are the identity. The semidirect product is isomorphic to the dihedral group of order 6 if *φ* (0) is the identity and *φ* (1) is the non-trivial automorphism of C <sub>3</sub>, which inverses the elements.

Thus we get:

(*n* <sub>1</sub>, 0) \* (*n* <sub>2</sub>, *h* <sub>2</sub>) = (*n* <sub>1</sub> + *n* <sub>2</sub>, *h* <sub>2</sub>)

(*n* <sub>1</sub>, 1) \* (*n* <sub>2</sub>, *h* <sub>2</sub>) = (*n* <sub>1</sub> − *n* <sub>2</sub>, 1 + *h* <sub>2</sub>)

for all *n* <sub>1</sub>, *n* <sub>2</sub> in C <sub>3</sub> and *h* <sub>2</sub> in C <sub>2</sub>. More concisely,

${\displaystyle (n_{1},h_{1})*(n_{2},h_{2})=(n_{1}+(-1)^{h_{1}}n_{2},h_{1}+h_{2})}$

for all *n* <sub>1</sub>, *n* <sub>2</sub> in C <sub>3</sub> and *h* <sub>1</sub>, *h* <sub>2</sub> in C <sub>2</sub>.

In a Cayley table:

|  | 00 | 10 | 20 | 01 | 11 | 21 |
| --- | --- | --- | --- | --- | --- | --- |
| 00 | 00 | 10 | 20 | 01 | 11 | 21 |
| 10 | 10 | 20 | 00 | 11 | 21 | 01 |
| 20 | 20 | 00 | 10 | 21 | 01 | 11 |
| 01 | 01 | 21 | 11 | 00 | 20 | 10 |
| 11 | 11 | 01 | 21 | 10 | 00 | 20 |
| 21 | 21 | 11 | 01 | 20 | 10 | 00 |

Note that for the second digit we essentially have a 2×2 table, with 3×3 equal values for each of these 4 cells. For the first digit the left half of the table is the same as the right half, but the top half is different from the bottom half.

For the *direct* product the table is the same except that the first digits of the bottom half of the table are the same as in the top half.

## Group action

Consider *D* <sub>3</sub> in the geometrical way, as a [symmetry group](https://en.wikipedia.org/wiki/Symmetry_group "Symmetry group") of [isometries](https://en.wikipedia.org/wiki/Isometries "Isometries") of the plane, and consider the corresponding [group action](https://en.wikipedia.org/wiki/Group_action_\(mathematics\) "Group action (mathematics)") on a set of 30 evenly spaced points on a circle, numbered 0 to 29, with 0 at one of the reflexion axes.

This section illustrates group action concepts for this case.

The action of *G* on *X* is called

- *transitive* if for any two *x*, *y* in *X* there exists a *g* in *G* such that *g* · *x* = *y*; this is not the case
- *faithful* (or *effective*) if for any two different *g*, *h* in *G* there exists an *x* in *X* such that *g* · *x* ≠ *h* · *x*; this is the case, because, except for the identity, symmetry groups do not contain elements that "do nothing"
- *free* if for any two different *g*, *h* in *G* and all *x* in *X* we have *g* · *x* ≠ *h* · *x*; this is not the case because there are reflections

### Orbits and stabilizers

![](https://thumb.wikimedia.org/wikipedia/commons/thumb/c/cd/D3Orbits.svg/500px-D3Orbits.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

The orbits of 30 evenly spaced points on a circle under the group action of D 3

The [orbit](https://en.wikipedia.org/wiki/Group_action_\(mathematics\)#Orbits_and_stabilizers "Group action (mathematics)") of a point *x* in *X* is the set of elements of *X* to which *x* can be moved by the elements of *G*. The orbit of *x* is denoted by *Gx*:

${\displaystyle Gx=\left\{g\cdot x\mid g\in G\right\}}$

The orbits are {0, 10, 20}, {1, 9, 11, 19, 21, 29}, {2, 8, 12, 18, 22, 28}, {3, 7, 13, 17, 23, 27}, {4, 6, 14, 16, 24, 26}, and {5, 15, 25}. The points within an orbit are "equivalent". If a symmetry group applies for a pattern, then within each orbit the color is the same.

The set of all orbits of *X* under the action of *G* is written as *X* / *G*.

If *Y* is a [subset](https://en.wikipedia.org/wiki/Subset "Subset") of *X*, we write *GY* for the set { *g* · *y*: *y* ∈ *Y* and *g* ∈ *G* }. We call the subset *Y* *invariant under G* if *GY* = *Y* (which is equivalent to *GY* ⊆ *Y*). In that case, *G* also operates on *Y*. The subset *Y* is called *fixed under G* if *g* · *y* = *y* for all *g* in *G* and all *y* in *Y*. The union of e.g. two orbits is invariant under *G*, but not fixed.

For every *x* in *X*, we define the **stabilizer subgroup** of *x* (also called the **isotropy group** or **little group**) as the set of all elements in *G* that fix *x*:

${\displaystyle G_{x}=\{g\in G\mid g\cdot x=x\}}$

If *x* is a reflection point (0, 5, 10, 15, 20, or 25), its stabilizer is the group of order two containing the identity and the reflection in *x*. In other cases the stabilizer is the [trivial group](https://en.wikipedia.org/wiki/Trivial_group "Trivial group").

For a fixed *x* in *X*, consider the map from *G* to *X* given by *g* ↦ *g* · *x*. The [image](https://en.wikipedia.org/wiki/Image_\(mathematics\) "Image (mathematics)") of this map is the orbit of *x* and the [coimage](https://en.wikipedia.org/wiki/Coimage "Coimage") is the set of all left [cosets](https://en.wikipedia.org/wiki/Coset "Coset") of *G <sub>x</sub>*. The standard quotient theorem of set theory then gives a natural [bijection](https://en.wikipedia.org/wiki/Bijection "Bijection") between *G* / *G* <sub><i>x</i></sub> and *Gx*. Specifically, the bijection is given by *hG <sub>x</sub>* ↦ *h* · *x*. This result is known as the **orbit-stabilizer theorem**. In the two cases of a small orbit, the stabilizer is non-trivial.

If two elements *x* and *y* belong to the same orbit, then their stabilizer subgroups, *G* <sub><i>x</i></sub> and *G* <sub><i>y</i></sub>, are [isomorphic](https://en.wikipedia.org/wiki/Group_isomorphism "Group isomorphism"). More precisely: if *y* = *g* · *x*, then *G* <sub><i>y</i></sub> = *gG* <sub><i>x</i></sub> *g* <sup>−1</sup>. In the example this applies e.g. for 5 and 25, both reflection points. Reflection about 25 corresponds to a rotation of 10, reflection about 5, and rotation of −10.

A result closely related to the orbit-stabilizer theorem is [Burnside's lemma](https://en.wikipedia.org/wiki/Burnside's_lemma "Burnside's lemma"):

${\displaystyle \left|X/G\right|={\frac {1}{\left|G\right|}}\sum _{g\in G}\left|X^{g}\right|}$

where *X* <sup><i>g</i></sup> is the set of points fixed by *g*. I.e., the number of orbits is equal to the average number of points fixed per group element.

For the identity all 30 points are fixed, for the two rotations none, and for the three reflections two each: {0, 15}, {5, 20}, and {10, 25}. Thus, the average is six, the number of orbits.

## Representation theory

Up to isomorphism, this group has three irreducible complex unitary representations, which we will call ${\displaystyle I}$ (the [trivial representation](https://en.wikipedia.org/wiki/Trivial_representation "Trivial representation")), ${\displaystyle \rho _{1}}$ and ${\displaystyle \rho _{2}},$ where the subscript indicates the dimension. By its definition as a permutation group over the set with three elements, the group has a representation on ${\displaystyle \mathbb {C} ^{3}}$ by permuting the entries of the vector, the [fundamental representation](https://en.wikipedia.org/wiki/Fundamental_representation "Fundamental representation"). This representation is not irreducible, as it decomposes as a direct sum of ${\displaystyle I}$ and ${\displaystyle \rho _{2}}.$ ${\displaystyle I}$ appears as the subspace of vectors of the form ${\displaystyle (\lambda ,\lambda ,\lambda ),\lambda \in \mathbb {C} }$ and ${\displaystyle \rho _{2}}$ is the representation on its [orthogonal complement](https://en.wikipedia.org/wiki/Orthogonal_complement "Orthogonal complement"), which are vectors of the form ${\displaystyle (\lambda _{1},\lambda _{2},-\lambda _{1}-\lambda _{2})}.$ The nontrivial one-dimensional representation ${\displaystyle \rho _{1}}$ arises through the groups ${\displaystyle \mathbb {Z} _{2}}$ grading: The action is multiplication by the sign of the permutation of the group element. Every finite group has such a representation since it is a subgroup of a [cyclic group](https://en.wikipedia.org/wiki/Cyclic_group "Cyclic group") by its regular action. Counting the square dimensions of the representations (${\displaystyle 1^{2}+1^{2}+2^{2}=6},$ the order of the group), we see these must be all of the irreducible representations.[^3]

A 2-dimensional irreducible linear representation yields a 1-dimensional projective representation (i.e., an [action on the projective line](https://en.wikipedia.org/wiki/Projective_linear_group#Action_on_projective_line "Projective linear group"), an embedding in the [Möbius group](https://en.wikipedia.org/wiki/M%C3%B6bius_group "Möbius group") PGL(2, **C**)), as [elliptic transforms](https://en.wikipedia.org/wiki/Elliptic_transform "Elliptic transform"). This can be represented by matrices with entries 0 and ±1 (here written as [fractional linear transformations](https://en.wikipedia.org/wiki/Fractional_linear_transformation "Fractional linear transformation")), known as the [anharmonic group](https://en.wikipedia.org/wiki/Anharmonic_group "Anharmonic group"):

- order 1: ${\displaystyle z}$
- order 2: ${\displaystyle 1-z,1/z,z/(z-1)}$
- order 3: ${\displaystyle (z-1)/z,1/(1-z)}$

and thus descends to a representation over any field, which is always faithful/injective (since no two terms differ only by only a sign). Over the field with two elements, the projective line has only 3 points, and this is thus the [exceptional isomorphism](https://en.wikipedia.org/wiki/Projective_linear_group#Exceptional_isomorphisms "Projective linear group") ${\displaystyle S_{3}\approx \mathrm {PGL} (2,2).}$ In characteristic 3, this embedding stabilizes the point ${\displaystyle -1=[-1:1],}$ since ${\displaystyle 2=1/2=-1}$ (in characteristic greater than 3 these points are distinct and permuted, and are the orbit of the [harmonic cross-ratio](https://en.wikipedia.org/wiki/Harmonic_cross-ratio "Harmonic cross-ratio")). Over the field with three elements, the projective line has 4 elements, and since PGL(2, 3) is isomorphic to the symmetric group on 4 elements, S <sub>4</sub>, the resulting embedding ${\displaystyle \mathrm {S} _{3}\hookrightarrow \mathrm {S} _{4}}$ equals the stabilizer of the point ${\displaystyle -1}.$

[^1]: Kubo, Jisuke (2008), "The dihedral group as a family group", *Quantum field theory and beyond*, World Sci. Publ., Hackensack, NJ, pp. 46–63, [doi](https://en.wikipedia.org/wiki/Doi_\(identifier\) "Doi (identifier)"):[10.1142/9789812833556\_0004](https://doi.org/10.1142%2F9789812833556_0004), [MR](https://en.wikipedia.org/wiki/MR_\(identifier\) "MR (identifier)") [2588575](https://mathscinet.ams.org/mathscinet-getitem?mr=2588575). For the identification of D <sub>3</sub> with S <sub>3</sub>, and the observation that this group is the smallest possible non-abelian group, see [p. 49](https://books.google.com/books?id=OCJonIvH1iYC&pg=PA49).

[^2]: Carstensen, Celine; Fine, Celine; Rosenberger, Gerhard (2011). [*Abstract Algebra: Applications to Galois Theory, Algebraic Geometry and Cryptography*](https://books.google.com/books?id=X1SJ_ywbgy8C&pg=PA156). [De Gruyter](https://en.wikipedia.org/wiki/De_Gruyter "De Gruyter"). p. 156. [ISBN](https://en.wikipedia.org/wiki/ISBN_\(identifier\) "ISBN (identifier)") [978-3-11-025009-1](https://en.wikipedia.org/wiki/Special:BookSources/978-3-11-025009-1 "Special:BookSources/978-3-11-025009-1").

[^3]: [Weisstein, Eric W.](https://en.wikipedia.org/wiki/Eric_W._Weisstein "Eric W. Weisstein") ["Dihedral Group D3"](https://mathworld.wolfram.com/DihedralGroupD3.html). *[MathWorld](https://en.wikipedia.org/wiki/MathWorld "MathWorld")*.
