---
title: "Coset"
source: "https://en.wikipedia.org/wiki/Coset"
author:
  - "[[Wikipedia]]"
published: 2002-07-13
created: 2026-11-03
description:
tags:
  - "clippings"
---
{% raw %}

![](https://thumb.wikimedia.org/wikipedia/commons/thumb/d/d4/Left_cosets_of_Z_2_in_Z_8.svg/250px-Left_cosets_of_Z_2_in_Z_8.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

G is the group {\\displaystyle \\mathbb {Z} /8\\mathbb {Z} }, the integers mod 8 under addition. The subgroup H contains only 0 and 4. There are four left cosets of: itself, 1 +, 2 +, and 3 + (written using additive notation since this is the additive group ). Together they partition the entire group into equal-size, non-overlapping sets. The index \[ \] is 4.

In [mathematics](https://en.wikipedia.org/wiki/Mathematics "Mathematics"), specifically [group theory](https://en.wikipedia.org/wiki/Group_theory "Group theory"), [[coset]] This common value is called the [index](https://en.wikipedia.org/wiki/Index_of_a_subgroup "Index of a subgroup") of H in G and is usually denoted by \[*G*: *H*\].

Cosets are a basic tool in the study of groups; for example, they play a central role in [Lagrange's theorem](https://en.wikipedia.org/wiki/Lagrange's_theorem_\(group_theory\) "Lagrange's theorem (group theory)") that states that for any [finite group](https://en.wikipedia.org/wiki/Finite_group "Finite group") G, the number of elements of every subgroup H of G divides the number of elements of G. Cosets of a particular type of subgroup (a [normal subgroup](https://en.wikipedia.org/wiki/Normal_subgroup "Normal subgroup")) can be used as the elements of another group called a [quotient group or factor group](https://en.wikipedia.org/wiki/Quotient_group "Quotient group"). Cosets also appear in other areas of mathematics such as [vector spaces](https://en.wikipedia.org/wiki/Vector_space "Vector space") and [error-correcting codes](https://en.wikipedia.org/wiki/Error-correcting_code "Error-correcting code").

## Definition

Let H be a subgroup of the group G whose operation is written multiplicatively (juxtaposition denotes the group operation). Given an element g of G, the **left cosets** of H in G are the sets obtained by multiplying each element of H by a fixed element g of G (where g is the left factor). In symbols these are,

 ${\displaystyle gH=\{gh:h\in H\}}.$

The **right cosets** are defined similarly, except that the element g is now a right factor, that is,

 ${\displaystyle Hg=\{hg:h\in H\}}.$

As g varies through the group, it would appear that many cosets (right or left) would be generated. Nevertheless, it turns out that any two left cosets (respectively right cosets) are either disjoint or are identical as sets.[^1]

If the group operation is written additively, as is often the case when the group is [abelian](https://en.wikipedia.org/wiki/Abelian_group "Abelian group"), the notation used changes to *g* + *H* or *H* + *g*, respectively.

The symbol *G* / *H* is sometimes used for the set of (left) cosets { *gH*: *g* an element of *G* } (see below for a extension to right cosets and double cosets). However, some authors (including Dummit & Foote and Rotman) reserve this notation specifically for representing the [quotient group](https://en.wikipedia.org/wiki/Quotient_group "Quotient group") formed from the cosets in the case where *H* is a *normal* subgroup of *G.*

### First example

Let G be the [dihedral group of order six](https://en.wikipedia.org/wiki/Dihedral_group_of_order_6 "Dihedral group of order 6"). Its elements may be represented by { *I*, *a*, *a* <sup>2</sup>, *b*, *ab*, *a* <sup>2</sup> *b* }. In this group, *a* <sup>3</sup> = *b* <sup>2</sup> = *I* and *ba* = *a* <sup>2</sup> *b*. This is enough information to fill in the entire [Cayley table](https://en.wikipedia.org/wiki/Cayley_table "Cayley table"):

| ∗ | I | a | *a* <sup>2</sup> | b | ab | *a* <sup>2</sup> *b* |
| --- | --- | --- | --- | --- | --- | --- |
| I | I | a | *a* <sup>2</sup> | b | ab | *a* <sup>2</sup> *b* |
| a | a | *a* <sup>2</sup> | I | ab | *a* <sup>2</sup> *b* | b |
| *a* <sup>2</sup> | *a* <sup>2</sup> | I | a | *a* <sup>2</sup> *b* | b | ab |
| b | b | *a* <sup>2</sup> *b* | ab | I | *a* <sup>2</sup> | a |
| ab | ab | b | *a* <sup>2</sup> *b* | a | I | *a* <sup>2</sup> |
| *a* <sup>2</sup> *b* | *a* <sup>2</sup> *b* | ab | b | *a* <sup>2</sup> | a | I |

Let T be the subgroup { *I*, *b* }. The (distinct) left cosets of T are:

- *IT* = *T* = { *I*, *b* },
- *aT* = { *a*, *ab* }, and
- *a* <sup>2</sup> *T* = { *a* <sup>2</sup>, *a* <sup>2</sup> *b* }.

Since all the elements of G have now appeared in one of these cosets, generating any more can not give new cosets; any new coset would have to have an element in common with one of these and therefore would be identical to one of these cosets. For instance, *abT* = { *ab*, *a* } = *aT*.

The right cosets of T are:

- *TI* = *T* = { *I*, *b* },
- *Ta* = { *a*, *ba* } = { *a*, *a* <sup>2</sup> *b* }, and
- *Ta* <sup>2</sup> = { *a* <sup>2</sup>, *ba* <sup>2</sup> } = { *a* <sup>2</sup>, *ab* }.

In this example, except for T, no left coset is also a right coset.

Let H be the subgroup { *I*, *a*, *a* <sup>2</sup> }. The left cosets of H are *IH* = *H* and *bH* = { *b*, *ba*, *ba* <sup>2</sup> }. The right cosets of H are *HI* = *H* and *Hb* = { *b*, *ab*, *a* <sup>2</sup> *b* } = { *b*, *ba* <sup>2</sup>, *ba* }. In this case, every left coset of H is also a right coset of H.[^2]

Let H be a subgroup of a group G and suppose that *g* <sub>1</sub>, *g* <sub>2</sub> ∈ *G*. The following statements are equivalent:[^3]

- *g* <sub>1</sub> *H* = *g* <sub>2</sub> *H*
- *Hg* <sub>1</sub> <sup>−1</sup> = *Hg* <sub>2</sub> <sup>−1</sup>
- *g* <sub>1</sub> *H* ⊂ *g* <sub>2</sub> *H*
- *g* <sub>2</sub> ∈ *g* <sub>1</sub> *H*
- *g* <sub>1</sub> <sup>−1</sup> *g* <sub>2</sub> ∈ *H*

## Properties

The disjointness of non-identical cosets is a result of the fact that if x belongs to *gH* then *gH* = *xH*. For if *x* ∈ *gH* then there must exist an *a* ∈ *H* such that *ga* = *x*. Thus *xH* = (*ga*) *H* = *g* (*aH*). Moreover, since *H* is a group, left multiplication by a is a [bijection](https://en.wikipedia.org/wiki/Bijection "Bijection"), and *aH* = *H*.

Thus every element of *G* belongs to exactly one left coset of the subgroup *H*,[^1] and *H* is itself a left coset (and the one that contains the identity).[^2]

Two elements being in the same left coset also provide a natural [equivalence relation](https://en.wikipedia.org/wiki/Equivalence_relation "Equivalence relation"). Define two elements of G, x and y, to be equivalent with respect to the subgroup H if *xH* = *yH* (or equivalently if *x* <sup>−1</sup> *y* belongs to H). The [equivalence classes](https://en.wikipedia.org/wiki/Equivalence_classes "Equivalence classes") of this relation are the left cosets of H.[^4] As with any set of equivalence classes, they form a [partition](https://en.wikipedia.org/wiki/Partition_\(set_theory\) "Partition (set theory)") of the underlying set. A **coset representative** is a [representative](https://en.wikipedia.org/wiki/Representative_\(mathematics\) "Representative (mathematics)") in the equivalence class sense. A set of representatives of all the cosets is called a [transversal](https://en.wikipedia.org/wiki/Transversal_\(combinatorics\) "Transversal (combinatorics)"). There are other types of equivalence relations in a group, such as conjugacy, that form different classes which do not have the properties discussed here.

Similar statements apply to right cosets.

If *G* is an [abelian group](https://en.wikipedia.org/wiki/Abelian_group "Abelian group"), then *g* + *H* = *H* + *g* for every subgroup *H* of *G* and every element g of *G*. For general groups, given an element g and a subgroup *H* of a group *G*, the right coset of *H* with respect to g is also the left coset of the [conjugate subgroup](https://en.wikipedia.org/wiki/Conjugate_subgroup "Conjugate subgroup") *g* <sup>−1</sup> *Hg* with respect to g, that is, *Hg* = *g* (*g* <sup>−1</sup> *Hg*).

### Normal subgroups

A subgroup *N* of a group *G* is a [normal subgroup](https://en.wikipedia.org/wiki/Normal_subgroup "Normal subgroup") of *G* if and only if for all elements g of *G* the corresponding left and right cosets are equal, that is, *gN* = *Ng*. This is the case for the subgroup H in the first example above. Furthermore, the cosets of *N* in *G* form a group called the [quotient group or factor group](https://en.wikipedia.org/wiki/Quotient_group "Quotient group") *G*  /  *N*.

If *H* is not [normal](https://en.wikipedia.org/wiki/Normal_subgroup "Normal subgroup") in *G*, then its left cosets are different from its right cosets. That is, there is an a in *G* such that no element b satisfies *aH* = *Hb*. This means that the partition of *G* into the left cosets of *H* is a different partition than the partition of *G* into right cosets of *H*. This is illustrated by the subgroup T in the first example above. (*Some* cosets may coincide. For example, if a is in the [center](https://en.wikipedia.org/wiki/Center_\(group_theory\) "Center (group theory)") of *G*, then *aH* = *Ha*.)

On the other hand, if the subgroup *N* is normal the set of all cosets forms a group called the quotient group *G*  /  *N* with the operation ∗ defined by (*aN*) ∗ (*bN*) = *abN*. Since every right coset is a left coset, there is no need to distinguish "left cosets" from "right cosets".

### Index of a subgroup

Every left or right coset of *H* has the same number of elements (or [cardinality](https://en.wikipedia.org/wiki/Cardinality "Cardinality") in the case of an [infinite](https://en.wikipedia.org/wiki/Infinity "Infinity") *H*) as *H* itself. Furthermore, the number of left cosets is equal to the number of right cosets and is known as the **index** of *H* in *G*, written as \[*G*: *H*\]. [Lagrange's theorem](https://en.wikipedia.org/wiki/Lagrange's_theorem_\(group_theory\) "Lagrange's theorem (group theory)") allows us to compute the index in the case where *G* and *H* are finite:

$$
{\displaystyle |G|=[G:H]|H|.}
$$

 This equation can be generalized to the case where the groups are infinite.

## More examples

### Integers

Let *G* be the [additive group](https://en.wikipedia.org/wiki/Additive_group "Additive group") of the integers, **Z** = ({..., −2, −1, 0, 1, 2,...}, +) and *H* the subgroup (3 **Z**, +) = ({..., −6, −3, 0, 3, 6,...}, +). Then the cosets of *H* in *G* are the three sets 3 **Z**, 3 **Z** + 1, and 3 **Z** + 2, where 3 **Z** + *a* = {..., −6 + *a*, −3 + *a*, *a*, 3 + *a*, 6 + *a*,...}. These three sets partition the set **Z**, so there are no other right cosets of H. Due to the [commutativity](https://en.wikipedia.org/wiki/Commutativity "Commutativity") of addition *H* + 1 = 1 + *H* and *H* + 2 = 2 + *H*. That is, every left coset of H is also a right coset, so H is a normal subgroup.[^5] (The same argument shows that every subgroup of an Abelian group is normal.[^6])

This example may be generalized. Again let *G* be the additive group of the integers, **Z** = ({..., −2, −1, 0, 1, 2,...}, +), and now let *H* be the subgroup (*m* **Z**, +) = ({..., −2 *m*, − *m*, 0, *m*, 2 *m*,...}, +), where m is a positive integer. Then the cosets of *H* in *G* are the m sets *m* **Z**, *m* **Z** + 1,..., *m* **Z** + (*m* − 1), where *m* **Z** + *a* = {..., −2 *m* + *a*, − *m* + *a*, *a*, *m* + *a*, 2 *m* + *a*,...}. There are no more than m cosets, because *m* **Z** + *m* = *m* (**Z** + 1) = *m* **Z**. The coset (*m* **Z** + *a*, +) is the [congruence class](https://en.wikipedia.org/wiki/Modular_arithmetic#Congruence_classes "Modular arithmetic") of a modulo m.[^7] The subgroup *m* **Z** is normal in **Z**, and so, can be used to form the quotient group **Z**  /  *m* **Z** the group of [integers mod *m*](https://en.wikipedia.org/wiki/Integers_mod_n "Integers mod n").

### Vectors

Another example of a coset comes from the theory of [vector spaces](https://en.wikipedia.org/wiki/Vector_space "Vector space"). The elements (vectors) of a vector space form an [abelian group](https://en.wikipedia.org/wiki/Abelian_group "Abelian group") under [vector addition](https://en.wikipedia.org/wiki/Vector_addition "Vector addition"). The [subspaces](https://en.wikipedia.org/wiki/Linear_subspace "Linear subspace") of the vector space are [subgroups](https://en.wikipedia.org/wiki/Subgroups "Subgroups") of this group. For a vector space *V*, a subspace *W*, and a fixed vector **a** in *V*, the sets

$$
{\displaystyle \{\mathbf {x} \in V\mid \mathbf {x} =\mathbf {a} +\mathbf {w} ,\mathbf {w} \in W\}}
$$

 are called [affine subspaces](https://en.wikipedia.org/wiki/Affine_subspace "Affine subspace"), and are cosets (both left and right, since the group is abelian). In terms of 3-dimensional [geometric](https://en.wikipedia.org/wiki/Euclidean_space "Euclidean space") vectors, these affine subspaces are all the "lines" or "planes" [parallel](https://en.wikipedia.org/wiki/Parallel_\(geometry\) "Parallel (geometry)") to the subspace, which is a line or plane going through the origin. For example, consider the [plane](https://en.wikipedia.org/wiki/Plane_\(geometry\) "Plane (geometry)") **R** <sup>2</sup>. If m is a line through the origin O, then m is a subgroup of the abelian group **R** <sup>2</sup>. If P is in **R** <sup>2</sup>, then the coset *P* + *m* is a line *m* ′ parallel to m and passing through P.[^8]

### Matrices

Let G be the multiplicative group of matrices,[^9]

$$
{\displaystyle G=\left\{{\begin{bmatrix}a&0\\b&1\end{bmatrix}}\colon a,b\in \mathbb {R} ,a\neq 0\right\},}
$$

 and the subgroup H of G,

$$
{\displaystyle H=\left\{{\begin{bmatrix}1&0\\c&1\end{bmatrix}}\colon c\in \mathbb {R} \right\}.}
$$

 For a fixed element of G consider the left coset

$$
{\displaystyle {\begin{aligned}{\begin{bmatrix}a&0\\b&1\end{bmatrix}}H=&~\left\{{\begin{bmatrix}a&0\\b&1\end{bmatrix}}{\begin{bmatrix}1&0\\c&1\end{bmatrix}}\colon c\in \mathbb {R} \right\}\\=&~\left\{{\begin{bmatrix}a&0\\b+c&1\end{bmatrix}}\colon c\in \mathbb {R} \right\}\\=&~\left\{{\begin{bmatrix}a&0\\d&1\end{bmatrix}}\colon d\in \mathbb {R} \right\}.\end{aligned}}}
$$

 That is, the left cosets consist of all the matrices in G having the same upper-left entry. This subgroup H is normal in G, but the subgroup

$$
{\displaystyle T=\left\{{\begin{bmatrix}a&0\\0&1\end{bmatrix}}\colon a\in \mathbb {R} -\{0\}\right\}}
$$

 is not normal in G.

## As orbits of a group action

A subgroup H of a group G can be used to define an [action](https://en.wikipedia.org/wiki/Group_action "Group action") of H on G in two natural ways. A *right action*, *G* × *H* → *G* given by (*g*, *h*) → *gh* or a *left action*, *H* × *G* → *G* given by (*h*, *g*) → *hg*. The [orbit](https://en.wikipedia.org/wiki/Orbit_\(group_theory\) "Orbit (group theory)") of g under the right action is the left coset gH, while the orbit under the left action is the right coset Hg.[^10]

## History

The concept of a coset dates back to [Galois](https://en.wikipedia.org/wiki/Galois "Galois") 's work of 1830–31. He introduced a notation but did not provide a name for the concept. The term "co-set" apparently appears for the first time in 1910 in a paper by G. A. Miller in the *[Quarterly Journal of Pure and Applied Mathematics](https://en.wikipedia.org/wiki/Quarterly_Journal_of_Pure_and_Applied_Mathematics "Quarterly Journal of Pure and Applied Mathematics")* (vol. 41, p. 382). Various other terms have been used including the German *Nebengruppen* ([Weber](https://en.wikipedia.org/wiki/Eduard_Ritter_von_Weber "Eduard Ritter von Weber")) and *conjugate group* ([Burnside](https://en.wikipedia.org/wiki/William_Burnside "William Burnside")).[^11] (Note that Miller abbreviated his self-citation to the *Quarterly Journal of Mathematics*; this does not refer to the [journal of the same name](https://en.wikipedia.org/wiki/Quarterly_Journal_of_Mathematics "Quarterly Journal of Mathematics"), which did not start publication until 1930.)

Galois was concerned with deciding when a given [polynomial equation](https://en.wikipedia.org/wiki/Polynomial_equation "Polynomial equation") was [solvable by radicals](https://en.wikipedia.org/wiki/Solvable_by_radicals "Solvable by radicals"). A tool that he developed was in noting that a subgroup H of a group of [permutations](https://en.wikipedia.org/wiki/Permutation "Permutation") G induced two decompositions of G (what we now call left and right cosets). If these decompositions coincided, that is, if the left cosets are the same as the right cosets, then there was a way to reduce the problem to one of working over H instead of G. [Camille Jordan](https://en.wikipedia.org/wiki/Camille_Jordan "Camille Jordan") in his commentaries on Galois's work in 1865 and 1869 elaborated on these ideas and defined normal subgroups as we have above, although he did not use this term.[^6]

Calling the coset gH the *left coset* of g with respect to H, while most common today,[^10] has not been universally true in the past. For instance, [Hall (1959)](#CITEREFHall1959) would call gH a *right coset*, emphasizing the subgroup being on the right.

## An application from coding theory

A binary [linear code](https://en.wikipedia.org/wiki/Linear_code "Linear code") is an n-dimensional subspace C of an m-dimensional vector space V over the binary field GF(2). As V is an additive abelian group, C is a subgroup of this group. Codes can be used to correct errors that can occur in transmission. When a *codeword* (element of C) is transmitted some of its bits may be altered in the process and the task of the receiver is to determine the most likely codeword that the corrupted *received word* could have started out as. This procedure is called *decoding* and if only a few errors are made in transmission it can be done effectively with only a very few mistakes. One method used for decoding uses an arrangement of the elements of V (a received word could be any element of V) into a [standard array](https://en.wikipedia.org/wiki/Standard_array "Standard array"). A standard array is a coset decomposition of V put into tabular form in a certain way. Namely, the top row of the array consists of the elements of C, written in any order, except that the zero vector should be written first. Then, an element of V with a minimal number of ones that does not already appear in the top row is selected and the coset of C containing this element is written as the second row (namely, the row is formed by taking the sum of this element with each element of C directly above it). This element is called a [coset leader](https://en.wikipedia.org/wiki/Coset_leader "Coset leader") and there may be some choice in selecting it. Now the process is repeated, a new vector with a minimal number of ones that does not already appear is selected as a new coset leader and the coset of C containing it is the next row. The process ends when all the vectors of V have been sorted into the cosets.

An example of a standard array for the 2-dimensional code *C* = {00000, 01101, 10110, 11011} in the 5-dimensional space V (with 32 vectors) is as follows:

| 00000 | 01101 | 10110 | 11011 |
| --- | --- | --- | --- |
| 10000 | 11101 | 00110 | 01011 |
| 01000 | 00101 | 11110 | 10011 |
| 00100 | 01001 | 10010 | 11111 |
| 00010 | 01111 | 10100 | 11001 |
| 00001 | 01100 | 10111 | 11010 |
| 11000 | 10101 | 01110 | 00011 |
| 10001 | 11100 | 00111 | 01010 |

The decoding procedure is to find the received word in the table and then add to it the coset leader of the row it is in. Since in binary arithmetic adding is the same operation as subtracting, this always results in an element of C. In the event that the transmission errors occurred in precisely the non-zero positions of the coset leader the result will be the right codeword. In this example, if a single error occurs, the method will always correct it, since all possible coset leaders with a single one appear in the array.

[Syndrome decoding](https://en.wikipedia.org/wiki/Syndrome_decoding "Syndrome decoding") can be used to improve the efficiency of this method. It is a method of computing the correct coset (row) that a received word will be in. For an n-dimensional code C in an m-dimensional binary vector space, a [parity check matrix](https://en.wikipedia.org/wiki/Parity_check_matrix "Parity check matrix") is an (*m* − *n*) × *m* matrix H having the property that **x** *H* <sup>T</sup> = **0** [if and only if](https://en.wikipedia.org/wiki/If_and_only_if "If and only if") **x** is in C.[^12] The vector **x** *H* <sup>T</sup> is called the *syndrome* of **x**, and by [linearity](https://en.wikipedia.org/wiki/Linearity "Linearity"), every vector in the same coset will have the same syndrome. To decode, the search is now reduced to finding the coset leader that has the same syndrome as the received word.[^13]

## Double cosets

Given two subgroups, *H* and *K* (which need not be distinct) of a group *G*, the **[double cosets](https://en.wikipedia.org/wiki/Double_coset "Double coset")** of *H* and *K* in *G* are the sets of the form ${\displaystyle HgK=\{hgk:h\in H,k\in K\}}.$ These are the left cosets of *K* and right cosets of *H* when *H* = 1 and *K* = 1 respectively.[^14]

Two double cosets *HxK* and *HyK* are either disjoint or identical.[^15] The set of all double cosets for fixed H and K form a partition of G.

A double coset *HxK* contains the complete right cosets of H (in G) of the form *Hxk*, with k an element of K and the complete left cosets of K (in G) of the form *hxK*, with h in H.[^15]

### Notation

Let *G* be a group with subgroups *H* and *K*. Several authors working with these sets have developed a specialized notation for their work, where [^16] [^17]

- ${\displaystyle G/H}$ denotes the set of left cosets ${\displaystyle \{gH:g\in G\}}$ of ${\displaystyle H}$ in ${\displaystyle G}.$
- ${\displaystyle H\setminus G}$ denotes the set of right cosets ${\displaystyle \{Hg:g\in G\}}$ of ${\displaystyle H}$ in ${\displaystyle G}$
- ${\displaystyle K\setminus G/H}$ denotes the set of double cosets ${\displaystyle \{KgH:g\in G\}}$ of ${\displaystyle H}$ and ${\displaystyle K}$ in ${\displaystyle G},$ sometimes referred to as *double coset space*.
- ${\displaystyle G//H}$ denotes the double coset space ${\displaystyle H\setminus G/H}$ of ${\displaystyle H}$ in ${\displaystyle G}.$

## More applications

- Cosets of **Q** in **R** are used in the construction of [Vitali sets](https://en.wikipedia.org/wiki/Vitali_set "Vitali set"), a type of [non-measurable set](https://en.wikipedia.org/wiki/Non-measurable_set "Non-measurable set").
- Cosets are central in the definition of the [transfer](https://en.wikipedia.org/wiki/Transfer_\(group_theory\) "Transfer (group theory)").
- Cosets are important in computational group theory. For example, [Thistlethwaite's algorithm](https://en.wikipedia.org/wiki/Optimal_solutions_for_the_Rubik's_Cube#Thistlethwaite's_algorithm "Optimal solutions for the Rubik's Cube") for solving [Rubik's Cube](https://en.wikipedia.org/wiki/Rubik's_Cube "Rubik's Cube") relies heavily on cosets.
- In geometry, a [Clifford–Klein form](https://en.wikipedia.org/wiki/Clifford%E2%80%93Klein_form "Clifford–Klein form") is a double coset space Γ \\  *G*  /  *H*, where *G* is a [reductive Lie group](https://en.wikipedia.org/wiki/Reductive_Lie_group "Reductive Lie group"), *H* is a closed subgroup, and Γ is a discrete subgroup (of *G*) that acts [properly discontinuously](https://en.wikipedia.org/wiki/Properly_discontinuously "Properly discontinuously") on the [homogeneous space](https://en.wikipedia.org/wiki/Homogeneous_space "Homogeneous space") *G*  /  *H*.

[^1]: [Rotman 2006](#CITEREFRotman2006), p. 156

[^2]: [Dean 1990](#CITEREFDean1990), p. 100

[^3]: ["AATA Cosets"](https://web.archive.org/web/20220122151749/http://abstract.ups.edu/aata/section-cosets.html). Archived from [the original](http://abstract.ups.edu/aata/section-cosets.html) on 2022-01-22. Retrieved 2020-12-09.

[^4]: [Rotman 2006](#CITEREFRotman2006), p.155

[^5]: [Fraleigh 1994](#CITEREFFraleigh1994), p. 117

[^6]: [Fraleigh 1994](#CITEREFFraleigh1994), p. 169

[^7]: [Joshi 1989](#CITEREFJoshi1989), p. 323

[^8]: [Rotman 2006](#CITEREFRotman2006), p. 155

[^9]: [Burton 1988](#CITEREFBurton1988), pp. 128, 135

[^10]: [Jacobson 2009](#CITEREFJacobson2009), p. 52

[^11]: [Miller 2012](#CITEREFMiller2012), p. 24 footnote

[^12]: The transpose matrix is used so that the vectors can be written as row vectors.

[^13]: [Rotman 2006](#CITEREFRotman2006), p. 423

[^14]: [Scott 1987](#CITEREFScott1987), p. 19

[^15]: [Hall 1959](#CITEREFHall1959), pp. 14–15

[^16]: Seitz, Gary M. (1998), "Double Cosets in Algebraic Groups", in Carter, R.W.; Saxl, J. (eds.), *Algebraic Groups and their Representation*, Springer, pp. 241–257, [doi](https://en.wikipedia.org/wiki/Doi_\(identifier\) "Doi (identifier)"):[10.1007/978-94-011-5308-9\_13](https://doi.org/10.1007%2F978-94-011-5308-9_13), [ISBN](https://en.wikipedia.org/wiki/ISBN_\(identifier\) "ISBN (identifier)") [978-0-7923-5292-1](https://en.wikipedia.org/wiki/Special:BookSources/978-0-7923-5292-1 "Special:BookSources/978-0-7923-5292-1")

[^17]: Duckworth, W. Ethan (2004), "Infiniteness of double coset collections in algebraic groups", *Journal of Algebra*, **273** (2), Elsevier: 718–733, [arXiv](https://en.wikipedia.org/wiki/ArXiv_\(identifier\) "ArXiv (identifier)"):[math/0305256](https://arxiv.org/abs/math/0305256), [doi](https://en.wikipedia.org/wiki/Doi_\(identifier\) "Doi (identifier)"):[10.1016/j.jalgebra.2003.08.011](https://doi.org/10.1016%2Fj.jalgebra.2003.08.011), [S2CID](https://en.wikipedia.org/wiki/S2CID_\(identifier\) "S2CID (identifier)") [17839580](https://api.semanticscholar.org/CorpusID:17839580)
{% endraw %}
