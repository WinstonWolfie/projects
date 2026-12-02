---
title: "Permutation"
source: "https://en.wikipedia.org/wiki/Permutation"
author:
  - "[[Wikipedia]]"
published: 2001-03-23
created: 2026-07-29
description:
tags:
  - "clippings"
---

In [mathematics](https://en.wikipedia.org/wiki/Mathematics "Mathematics"), [[permutation]]

## History

Permutation-like objects called [hexagrams](https://en.wikipedia.org/wiki/Hexagram_(I_Ching) "Hexagram (I Ching)") were used in China in the [I Ching](https://en.wikipedia.org/wiki/I_Ching "I Ching") ([Pinyin](https://en.wikipedia.org/wiki/Pinyin "Pinyin"): Yi Jing) as early as 1000 BC.

In Greece, [Plutarch](https://en.wikipedia.org/wiki/Plutarch "Plutarch") wrote that [Xenocrates](https://en.wikipedia.org/wiki/Xenocrates "Xenocrates") of Chalcedon (396–314 BC) discovered the number of different syllables possible in the Greek language. This would have been the first attempt on record to solve a difficult problem in permutations and combinations.[^9]

[Al-Khalil](https://en.wikipedia.org/wiki/Al-Khalil_ibn_Ahmad_al-Farahidi "Al-Khalil ibn Ahmad al-Farahidi") (717–786), an [Arab mathematician](https://en.wikipedia.org/wiki/Mathematics_in_medieval_Islam "Mathematics in medieval Islam") and [cryptographer](https://en.wikipedia.org/wiki/Cryptographer "Cryptographer"), wrote the *Book of Cryptographic Messages*. It contains the first use of permutations and combinations, to list all possible [Arabic](https://en.wikipedia.org/wiki/Arabic_language "Arabic language") words with and without vowels.[^10]

The rule to determine the number of permutations of *n* objects was known in Indian culture around 1150 AD. The *[Lilavati](https://en.wikipedia.org/wiki/Lilavati "Lilavati")* by the Indian mathematician [Bhāskara II](https://en.wikipedia.org/wiki/Bh%C4%81skara_II "Bhāskara II") contains a passage that translates as follows:

> The product of multiplication of the arithmetical series beginning and increasing by unity and continued to the number of places, will be the variations of number with specific figures.[^11]

In 1677, [Fabian Stedman](https://en.wikipedia.org/wiki/Fabian_Stedman "Fabian Stedman") described factorials when explaining the number of permutations of bells in [change ringing](https://en.wikipedia.org/wiki/Change_ringing "Change ringing"). Starting from two bells: "first, *two* must be admitted to be varied in two ways", which he illustrates by showing 1 2 and 2 1.[^12] He then explains that with three bells there are "three times two figures to be produced out of three" which again is illustrated. His explanation involves "cast away 3, and 1.2 will remain; cast away 2, and 1.3 will remain; cast away 1, and 2.3 will remain".[^13] He then moves on to four bells and repeats the casting away argument showing that there will be four different sets of three. Effectively, this is a recursive process. He continues with five bells using the "casting away" method and tabulates the resulting 120 combinations.[^14] At this point he gives up and remarks:

> Now the nature of these methods is such, that the changes on one number comprehends the changes on all lesser numbers,... insomuch that a compleat Peal of changes on one number seemeth to be formed by uniting of the compleat Peals on all lesser numbers into one entire body;[^15]

Stedman widens the consideration of permutations; he goes on to consider the number of permutations of the letters of the alphabet and of horses from a stable of 20.[^16]

A first case in which seemingly unrelated mathematical questions were studied with the help of permutations occurred around 1770, when [Joseph Louis Lagrange](https://en.wikipedia.org/wiki/Joseph_Louis_Lagrange "Joseph Louis Lagrange"), in the study of polynomial equations, observed that properties of the permutations of the [roots](https://en.wikipedia.org/wiki/Polynomial#Solving_polynomial_equations "Polynomial") of an equation are related to the possibilities to solve it. This line of work ultimately resulted, through the work of [Évariste Galois](https://en.wikipedia.org/wiki/%C3%89variste_Galois "Évariste Galois"), in [Galois theory](https://en.wikipedia.org/wiki/Galois_theory "Galois theory"), which gives a complete description of what is possible and impossible with respect to solving polynomial equations (in one unknown) by radicals. In modern mathematics, there are many similar situations in which understanding a problem requires studying certain permutations related to it.

The study of permutations as substitutions on n elements led to the notion of group as [algebraic structure](https://en.wikipedia.org/wiki/Algebraic_structure "Algebraic structure"), through the works of [Cauchy](https://en.wikipedia.org/wiki/Cauchy "Cauchy") (1815 memoir).

Permutations played an important role in the [cryptanalysis of the Enigma machine](https://en.wikipedia.org/wiki/Cryptanalysis_of_the_Enigma "Cryptanalysis of the Enigma"), a cipher device used by [Nazi Germany](https://en.wikipedia.org/wiki/Nazi_Germany "Nazi Germany") during [World War II](https://en.wikipedia.org/wiki/World_War_II "World War II"). In particular, one important property of permutations, namely, that two permutations are conjugate exactly when they have the same cycle type, was used by cryptologist [Marian Rejewski](https://en.wikipedia.org/wiki/Marian_Rejewski "Marian Rejewski") to break the German Enigma cipher in turn of years 1932–1933.[^17] [^18]

## Definition

In mathematics texts it is customary to denote permutations using lowercase Greek letters.[^19]

A permutation can be defined as a [bijection](https://en.wikipedia.org/wiki/Bijection "Bijection") (an invertible mapping, a one-to-one and onto function) from a set *S* to itself:

$$
{\displaystyle \sigma :S\ {\stackrel {\sim }{\longrightarrow }}\ S.}
$$

 The [identity permutation](https://en.wikipedia.org/wiki/Identity_permutation "Identity permutation") is defined by ${\displaystyle \sigma (x)=x}$ for all elements ${\displaystyle x\in S},$ and can be denoted by the number ${\displaystyle 1},$[^1] by ${\displaystyle {\text{id}}={\text{id}}_{S}},$ or by a single 1-cycle (x).[^20] [^21]

The set of all permutations of a set with *n* elements forms the [symmetric group](https://en.wikipedia.org/wiki/Symmetric_group "Symmetric group") ${\displaystyle S_{n}},$ where the [group operation](https://en.wikipedia.org/wiki/Group_operation "Group operation") is [composition of functions](https://en.wikipedia.org/wiki/Composition_of_functions "Composition of functions"). Thus for two permutations ${\displaystyle \sigma }$ and ${\displaystyle \tau }$ in the group ${\displaystyle S_{n}},$ their product ${\displaystyle \pi =\sigma \tau }$ is defined by

$$
{\displaystyle \pi (i)=\sigma (\tau (i)).}
$$

 Composition is usually written without a dot or other sign. In general, composition of two permutations is not [commutative](https://en.wikipedia.org/wiki/Commutative "Commutative"); that is, typically the permutations ${\displaystyle \tau \sigma }$ and ${\displaystyle \sigma \tau }$ are not equal.

As a bijection from a set to itself, a permutation is a function that *performs* a rearrangement of a set, termed an *active permutation* or *substitution*. An older viewpoint sees a permutation as an ordered arrangement or list of all the elements of *S*, called a *passive permutation*.[^22] According to this definition, all permutations in [§ One-line notation](#One-line_notation) are passive. This meaning is subtly distinct from how passive (i.e. *alias*) is used in [Active and passive transformation](https://en.wikipedia.org/wiki/Active_and_passive_transformation "Active and passive transformation") and elsewhere,[^23] [^24] which would consider all permutations open to passive interpretation (regardless of whether they are in one-line notation, two-line notation, etc.).

A permutation ${\displaystyle \sigma }$ can be decomposed into one or more disjoint *cycles* which are the [orbits](https://en.wikipedia.org/wiki/Orbit_(group_theory) "Orbit (group theory)") of the [cyclic group](https://en.wikipedia.org/wiki/Cyclic_group "Cyclic group") ${\displaystyle \langle \sigma \rangle =\{1,\sigma ,\sigma ^{2},\ldots \}}$ [acting](https://en.wikipedia.org/wiki/Group_action "Group action") on the set *S*. A cycle is found by repeatedly applying the permutation to an element: ${\displaystyle x,\sigma (x),\sigma (\sigma (x)),\ldots ,\sigma ^{k-1}(x)},$ where we assume ${\displaystyle \sigma ^{k}(x)=x}.$ A cycle consisting of *k* elements is called a *k* -cycle. (See [§ Cycle notation](#Cycle_notation) below.)

A [fixed point](https://en.wikipedia.org/wiki/Fixed_point_(mathematics) "Fixed point (mathematics)") of a permutation ${\displaystyle \sigma }$ is an element *x* which is taken to itself, that is ${\displaystyle \sigma (x)=x},$ forming a 1-cycle ${\displaystyle (\,x\,)}.$ A permutation with no fixed points is called a [derangement](https://en.wikipedia.org/wiki/Derangement "Derangement"). A permutation exchanging two elements (a single 2-cycle) and leaving the others fixed is called a [transposition](https://en.wikipedia.org/wiki/Transposition_(mathematics) "Transposition (mathematics)").

## Notations

Several notations are widely used to represent permutations conveniently. The properties of permutations do not depend on the nature of the elements being permuted, only on their number, so one often considers the standard set ${\displaystyle \{1,2,\ldots ,n\}}.$ *Cycle notation* is a popular choice, as it is compact and shows the permutation's structure clearly. This article will use cycle notation unless otherwise specified.

### Two-line notation

[Cauchy](https://en.wikipedia.org/wiki/Augustin-Louis_Cauchy "Augustin-Louis Cauchy") 's *two-line notation* [^25] [^27] lists the elements of *S* in the first row, and the image of each element below it in the second row. For example, the permutation of *S* = {1, 2, 3, 4, 5, 6} given by the function

> $$
> {\displaystyle \sigma (1)=2,\ \ \sigma (2)=6,\ \ \sigma (3)=5,\ \ \sigma (4)=4,\ \ \sigma (5)=3,\ \ \sigma (6)=1}
> $$

can be written as

${\displaystyle \sigma ={\begin{pmatrix}1&2&3&4&5&6\\2&6&5&4&3&1\end{pmatrix}}.}$

The elements of *S* may appear in any order in the first row, so this permutation could also be written:

${\displaystyle \sigma ={\begin{pmatrix}2&3&4&5&6&1\\6&5&4&3&1&2\end{pmatrix}}={\begin{pmatrix}6&5&4&3&2&1\\1&3&4&5&6&2\end{pmatrix}}.}$

### One-line notation

If there is a "natural" order for the elements of *S*,[^2] say ${\displaystyle x_{1},x_{2},\ldots ,x_{n}},$ then one uses this for the first row of the two-line notation:

${\displaystyle \sigma ={\begin{pmatrix}x_{1}&x_{2}&x_{3}&\cdots &x_{n}\\\sigma (x_{1})&\sigma (x_{2})&\sigma (x_{3})&\cdots &\sigma (x_{n})\end{pmatrix}}.}$

Under this assumption, one may omit the first row and write the permutation in *one-line notation* as

${\displaystyle \sigma =\sigma (x_{1})\;\sigma (x_{2})\;\sigma (x_{3})\;\cdots \;\sigma (x_{n})},$

that is, as an ordered arrangement of the elements of *S*.[^28] [^29] Care must be taken to distinguish one-line notation from the cycle notation described below: a common usage is to omit parentheses or other enclosing marks for one-line notation, while using parentheses for cycle notation. The one-line notation is also called the *[word](https://en.wikipedia.org/wiki/Word_(mathematics) "Word (mathematics)") representation*.[^30]

The example above would then be:

> $$
> {\displaystyle \sigma ={\begin{pmatrix}1&2&3&4&5&6\\2&6&5&4&3&1\end{pmatrix}}=265431.}
> $$

(It is typical to use commas to separate these entries only if some have two or more digits.)

This compact form is common in elementary [combinatorics](https://en.wikipedia.org/wiki/Combinatorics "Combinatorics") and [computer science](https://en.wikipedia.org/wiki/Computer_science "Computer science"). It is especially useful in applications where the permutations are to be compared as [larger or smaller](https://en.wikipedia.org/wiki/Partially_ordered_set "Partially ordered set") using [lexicographic order](https://en.wikipedia.org/wiki/Lexicographic_order "Lexicographic order").

### Cycle notation

Cycle notation describes the effect of repeatedly applying the permutation on the elements of the set *S*, with an orbit being called a *cycle*. The permutation is written as a list of cycles; since distinct cycles involve [disjoint](https://en.wikipedia.org/wiki/Disjoint_sets "Disjoint sets") sets of elements, this is referred to as "decomposition into disjoint cycles".

To write down the permutation ${\displaystyle \sigma }$ in cycle notation, one proceeds as follows:

1. Write an opening bracket followed by an arbitrary element *x* of ${\displaystyle S}:$ ${\displaystyle (\,x}$
2. Trace the orbit of *x*, writing down the values under successive applications of ${\displaystyle \sigma }:$ ${\displaystyle (\,x,\sigma (x),\sigma (\sigma (x)),\ldots }$
3. Repeat until the value returns to *x,* and close the parenthesis without repeating *x*: ${\displaystyle (\,x\,\sigma (x)\,\sigma (\sigma (x))\,\ldots \,)}$
4. Continue with an element *y* of *S* which was not yet written, and repeat the above process: ${\displaystyle (\,x\,\sigma (x)\,\sigma (\sigma (x))\,\ldots \,)(\,y\,\ldots \,)}$
5. Repeat until all elements of *S* are written in cycles.

Also, it is common to omit 1-cycles, since these can be inferred: for any element *x* in *S* not appearing in any cycle, one implicitly assumes ${\displaystyle \sigma (x)=x}.$[^31]

Following the convention of omitting 1-cycles, one may interpret an individual cycle as a permutation which fixes all the elements not in the cycle (a [cyclic permutation](https://en.wikipedia.org/wiki/Cyclic_permutation "Cyclic permutation") having only one cycle of length greater than 1). Then the list of disjoint cycles can be seen as the composition of these cyclic permutations. For example, the one-line permutation ${\displaystyle \sigma =265431}$ can be written in cycle notation as:

$$
{\displaystyle \sigma =(126)(35)(4)=(126)(35).}
$$

 This may be seen as the composition ${\displaystyle \sigma =\kappa _{1}\kappa _{2}}$ of cyclic permutations

$$
{\displaystyle \kappa _{1}=(126)=(126)(3)(4)(5),\quad \kappa _{2}=(35)=(35)(1)(2)(4)(6).}
$$

 While permutations in general do not commute, disjoint cycles do; for example:

$$
{\displaystyle \sigma =(126)(35)=(35)(126).}
$$

 Also, each cycle can be rewritten from a different starting point; for example,

$$
{\displaystyle \sigma =(126)(35)=(261)(53).}
$$

 Thus one may write the disjoint cycles of a given permutation in many different ways.

A convenient feature of cycle notation is that inverting the permutation is given by reversing the order of the elements in each cycle. For example,

$$
{\displaystyle \sigma ^{-1}=\left({\vphantom {A^{2}}}(126)(35)\right)^{-1}=(621)(53).}
$$

### Canonical cycle notation

Any permutation has a particular choice of cycle notation which is useful in many combinatorial contexts, especially Foata's bijection described below. The *canonical cycle notation* is defined by:

- each cycle has its *largest* element listed first;
- the cycles are sorted in *increasing* order of their first element, not omitting 1-cycles.

For example,

$$
{\displaystyle (513)(6)(827)(94)}
$$

 is a permutation of ${\displaystyle S=\{1,2,\ldots ,9\}}$ in canonical cycle notation ([Miklós Bóna](https://en.wikipedia.org/wiki/Mikl%C3%B3s_B%C3%B3na "Miklós Bóna") 's terminology).[^26] [Richard Stanley](https://en.wikipedia.org/wiki/Richard_P._Stanley "Richard P. Stanley") calls this the *standard representation*,[^33] and Martin Aigner uses *standard form*.[^30] [Sergey Kitaev](https://en.wikipedia.org/wiki/Sergey_Kitaev "Sergey Kitaev") also uses the "standard form" terminology, but reverses both choices; that is, each cycle lists its minimal element first, and the cycles are sorted in decreasing order of their minimal elements.[^34]

### Composition of permutations

There are two ways to denote the composition of two permutations. In the most common notation, ${\displaystyle \sigma \cdot \tau }$ is the function that maps any element *x* to ${\displaystyle \sigma (\tau (x))}.$ The rightmost permutation is applied to the argument first,[^35] because the argument is written to the right of the function.

A *different* rule for multiplying permutations comes from writing the argument to the left of the function, so that the leftmost permutation acts first.[^36] [^37] [^38] In this notation, the permutation is often written as an exponent, so *σ* acting on *x* is written *x* <sup><i>σ</i></sup>; then the product is defined by ${\displaystyle x^{\sigma \cdot \tau }=(x^{\sigma })^{\tau }}.$ This article uses the first definition, where the rightmost permutation is applied first.

The [function composition](https://en.wikipedia.org/wiki/Function_composition "Function composition") operation satisfies the axioms of a [group](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)"). It is [associative](https://en.wikipedia.org/wiki/Associative_property "Associative property"), meaning ${\displaystyle (\rho \sigma )\tau =\rho (\sigma \tau )},$ and products of more than two permutations are usually written without parentheses. The composition operation also has an [identity element](https://en.wikipedia.org/wiki/Identity_element "Identity element") (the identity permutation ${\displaystyle {\text{id}}}$), and each permutation ${\displaystyle \sigma }$ has an inverse ${\displaystyle \sigma ^{-1}}$ (its [inverse function](https://en.wikipedia.org/wiki/Inverse_function "Inverse function")) with ${\displaystyle \sigma ^{-1}\sigma =\sigma \sigma ^{-1}={\text{id}}}.$

## Other uses of the term permutation

The concept of a permutation as an ordered arrangement admits several generalizations that have been called *permutations*, especially in older literature.

[[k-permutations of n]]

[[permutations with repetition]]

[[permutations of multisets]]

### Circular permutations

Permutations, when considered as arrangements, are sometimes referred to as *linearly ordered* arrangements. If, however, the objects are arranged in a circular manner this distinguished ordering is weakened: there is no "first element" in the arrangement, as any element can be considered as the start. An arrangement of distinct objects in a circular manner is called a **circular permutation**.[^46] [^5] These can be formally defined as [equivalence classes](https://en.wikipedia.org/wiki/Equivalence_classes "Equivalence classes") of ordinary permutations of these objects, for the [equivalence relation](https://en.wikipedia.org/wiki/Equivalence_relation "Equivalence relation") generated by moving the final element of the linear arrangement to its front.

Two circular permutations are equivalent if one can be rotated into the other. The following four circular permutations on four letters are considered to be the same.

$$
{\displaystyle {\begin{matrix}&1&\\4&&3\\&2&\end{matrix}}\qquad {\begin{matrix}&4&\\2&&1\\&3&\end{matrix}}\qquad {\begin{matrix}&2&\\3&&4\\&1&\end{matrix}}\qquad {\begin{matrix}&3&\\1&&2\\&4&\end{matrix}}}
$$

The circular arrangements are to be read counter-clockwise, so the following two are not equivalent since no rotation can bring one to the other.

$$
{\displaystyle {\begin{matrix}&1&\\4&&3\\&2&\end{matrix}}\qquad {\begin{matrix}&1&\\3&&4\\&2&\end{matrix}}}
$$

There are (*n* – 1)! circular permutations of a set with *n* elements.

## Properties

The number of permutations of *n* distinct objects is *n*!.

The number of *n* -permutations with *k* disjoint cycles is the signless [Stirling number of the first kind](https://en.wikipedia.org/wiki/Stirling_number_of_the_first_kind "Stirling number of the first kind"), denoted ${\displaystyle c(n,k)}$ or ${\displaystyle [{\begin{smallmatrix}n\\k\end{smallmatrix}}]}.$[^47]

### Cycle type

The cycles (including the fixed points) of a permutation ${\displaystyle \sigma }$ of a set with n elements partition that set; so the lengths of these cycles form an [integer partition](https://en.wikipedia.org/wiki/Integer_partition "Integer partition") of n, which is called the **cycle type** (or sometimes **cycle structure** or **cycle shape**) of ${\displaystyle \sigma }.$ There is a "1" in the cycle type for every fixed point of ${\displaystyle \sigma },$ a "2" for every transposition, and so on. The cycle type of ${\displaystyle \beta =(1\,2\,5\,)(\,3\,4\,)(6\,8\,)(\,7\,)}$ is ${\displaystyle (3,2,2,1).}$

This may also be written in a more compact form as \[1 <sup>1</sup> 2 <sup>2</sup> 3 <sup>1</sup>\]. More precisely, the general form is ${\displaystyle [1^{\alpha _{1}}2^{\alpha _{2}}\dotsm n^{\alpha _{n}}]},$ where ${\displaystyle \alpha _{1},\ldots ,\alpha _{n}}$ are the numbers of cycles of respective length. The number of permutations of a given cycle type is [^48]

${\displaystyle {\frac {n!}{1^{\alpha _{1}}2^{\alpha _{2}}\dotsm n^{\alpha _{n}}\alpha _{1}!\alpha _{2}!\dotsm \alpha _{n}!}}}.$

The number of cycle types of a set with n elements equals the value of the [partition function](https://en.wikipedia.org/wiki/Partition_function_(number_theory) "Partition function (number theory)") ${\displaystyle p(n)}.$

[Polya](https://en.wikipedia.org/wiki/P%C3%B3lya_enumeration_theorem "Pólya enumeration theorem") 's [cycle index](https://en.wikipedia.org/wiki/Cycle_index "Cycle index") polynomial is a [generating function](https://en.wikipedia.org/wiki/Generating_function "Generating function") which counts permutations by their cycle type.

### Conjugating permutations

In general, composing permutations written in cycle notation follows no easily described pattern – the cycles of the composition can be different from those being composed. However the cycle type is preserved in the special case of [conjugating](https://en.wikipedia.org/wiki/Conjugacy_class "Conjugacy class") a permutation ${\displaystyle \sigma }$ by another permutation ${\displaystyle \pi },$ which means forming the product ${\displaystyle \pi \sigma \pi ^{-1}}.$ Here, ${\displaystyle \pi \sigma \pi ^{-1}}$ is the *conjugate* of ${\displaystyle \sigma }$ by ${\displaystyle \pi }$ and its cycle notation can be obtained by taking the cycle notation for ${\displaystyle \sigma }$ and applying ${\displaystyle \pi }$ to all the entries in it.[^49] It follows that two permutations are conjugate exactly when they have the same cycle type.

### Order of a permutation

The order of a permutation ${\displaystyle \sigma }$ is the smallest positive integer *m* so that ${\displaystyle \sigma ^{m}=\mathrm {id} }.$ It is the [least common multiple](https://en.wikipedia.org/wiki/Least_common_multiple "Least common multiple") of the lengths of its cycles. For example, the order of ${\displaystyle \sigma =(152)(34)}$ is ${\displaystyle {\text{lcm}}(3,2)=6}.$

### Parity of a permutation

Every permutation of a finite set can be expressed as the product of transpositions.[^50] Although many such expressions for a given permutation may exist, either they all contain an even number of transpositions or they all contain an odd number of transpositions. Thus all permutations can be classified as [even or odd](https://en.wikipedia.org/wiki/Even_and_odd_permutations "Even and odd permutations") depending on this number.

This result can be extended so as to assign a *sign*, written ${\displaystyle \operatorname {sgn} \sigma },$ to each permutation. ${\displaystyle \operatorname {sgn} \sigma =+1}$ if ${\displaystyle \sigma }$ is even and ${\displaystyle \operatorname {sgn} \sigma =-1}$ if ${\displaystyle \sigma }$ is odd. Then for two permutations ${\displaystyle \sigma }$ and ${\displaystyle \pi }$

${\displaystyle \operatorname {sgn} (\sigma \pi )=\operatorname {sgn} \sigma \cdot \operatorname {sgn} \pi .}$

It follows that ${\displaystyle \operatorname {sgn} \left(\sigma \sigma ^{-1}\right)=+1.}$

The sign of a permutation is equal to the determinant of its [permutation matrix](https://en.wikipedia.org/wiki/Permutation_matrix "Permutation matrix") (below).

### Matrix representation

A *permutation matrix* is an [*n* × *n* matrix](https://en.wikipedia.org/wiki/Square_matrix "Square matrix") that has exactly one entry 1 in each column and in each row, and all other entries are 0. There are several ways to assign a permutation matrix to a permutation of {1, 2,..., *n* }. One natural approach is to define ${\displaystyle L_{\sigma }}$ to be the [linear transformation](https://en.wikipedia.org/wiki/Linear_map "Linear map") of ${\displaystyle \mathbb {R} ^{n}}$ which permutes the [standard basis](https://en.wikipedia.org/wiki/Standard_basis "Standard basis") ${\displaystyle \{\mathbf {e} _{1},\ldots ,\mathbf {e} _{n}\}}$ by ${\displaystyle L_{\sigma }(\mathbf {e} _{j})=\mathbf {e} _{\sigma (j)}},$ and define ${\displaystyle M_{\sigma }}$ to be its matrix. That is, ${\displaystyle M_{\sigma }}$ has its *j* <sup>th</sup> column equal to the n × 1 column vector ${\displaystyle \mathbf {e} _{\sigma (j)}}:$ its (*i*, *j*) entry is 1 if *i* = *σ* (*j*), and 0 otherwise. Since composition of linear mappings is described by [matrix multiplication](https://en.wikipedia.org/wiki/Matrix_multiplication "Matrix multiplication"), it follows that this construction is compatible with composition of permutations:

$$
{\displaystyle M_{\sigma }M_{\tau }=M_{\sigma \tau }.}
$$

 For example, the one-line permutations ${\displaystyle \sigma =213,\ \tau =231}$ have product ${\displaystyle \sigma \tau =132},$ and the corresponding matrices are:

$$
{\displaystyle M_{\sigma }M_{\tau }={\begin{pmatrix}0&1&0\\1&0&0\\0&0&1\end{pmatrix}}{\begin{pmatrix}0&0&1\\1&0&0\\0&1&0\end{pmatrix}}={\begin{pmatrix}1&0&0\\0&0&1\\0&1&0\end{pmatrix}}=M_{\sigma \tau }.}
$$

![](https://upload.wikimedia.org/wikipedia/commons/thumb/e/e0/Symmetric_group_3%3B_Cayley_table%3B_matrices.svg/250px-Symmetric_group_3%3B_Cayley_table%3B_matrices.svg.png)

Composition of permutations corresponding to a multiplication of permutation matrices.

It is also common in the literature to find the inverse convention, where a permutation *σ* is associated to the matrix ${\displaystyle P_{\sigma }=(M_{\sigma })^{-1}=(M_{\sigma })^{T}}$ whose (*i*, *j*) entry is 1 if *j* = *σ* (*i*) and is 0 otherwise. In this convention, permutation matrices multiply in the opposite order from permutations, that is, ${\displaystyle P_{\sigma }P_{\tau }=P_{\tau \sigma }}.$ In this correspondence, permutation matrices act on the right side of the standard ${\displaystyle 1\times n}$ row vectors ${\displaystyle ({\bf {e}}_{i})^{T}}:$ ${\displaystyle ({\bf {e}}_{i})^{T}P_{\sigma }=({\bf {e}}_{\sigma (i)})^{T}}.$

The [Cayley table](https://en.wikipedia.org/wiki/Cayley_table "Cayley table") on the right shows these matrices for permutations of 3 elements.

## Permutations of totally ordered sets

In some applications, the elements of the set being permuted will be compared with each other. This requires that the set *S* has a [total order](https://en.wikipedia.org/wiki/Total_order "Total order") so that any two elements can be compared. The set {1, 2,..., *n* } with the usual ≤ relation is the most frequently used set in these applications.

A number of properties of a permutation are directly related to the total ordering of *S,* considering the permutation written in one-line notation as a sequence ${\displaystyle \sigma =\sigma (1)\sigma (2)\cdots \sigma (n)}.$

### Ascents, descents, runs, exceedances, records

An *ascent* of a permutation *σ* of *n* is any position *i* < *n* where the following value is bigger than the current one. That is, *i* is an ascent if ${\displaystyle \sigma (i)<\sigma (i{+}1)}.$ For example, the permutation 3452167 has ascents (at positions) 1, 2, 5, and 6.

Similarly, a *descent* is a position *i* < *n* with ${\displaystyle \sigma (i)>\sigma (i{+}1)},$ so every *i* with ${\displaystyle 1\leq i<n}$ is either an ascent or a descent.

An *ascending run* of a permutation is a nonempty increasing contiguous subsequence that cannot be extended at either end; it corresponds to a maximal sequence of successive ascents (the latter may be empty: between two successive descents there is still an ascending run of length 1). By contrast an *increasing subsequence* of a permutation is not necessarily contiguous: it is an increasing sequence obtained by omitting some of the values of the one-line notation. For example, the permutation 2453167 has the ascending runs 245, 3, and 167, while it has an increasing subsequence 2367.

If a permutation has *k* − 1 descents, then it must be the union of *k* ascending runs.[^51]

The number of permutations of *n* with *k* ascents is (by definition) the [Eulerian number](https://en.wikipedia.org/wiki/Eulerian_number "Eulerian number") ${\displaystyle \textstyle \left\langle {n \atop k}\right\rangle };$ this is also the number of permutations of *n* with *k* descents. Some authors however define the Eulerian number ${\displaystyle \textstyle \left\langle {n \atop k}\right\rangle }$ as the number of permutations with *k* ascending runs, which corresponds to *k* − 1 descents.[^52]

An exceedance of a permutation *σ* <sub>1</sub> *σ* <sub>2</sub>...*σ* <sub><i>n</i></sub> is an index *j* such that *σ* <sub><i>j</i></sub> > *j*. If the inequality is not strict (that is, *σ* <sub><i>j</i></sub> ≥ *j*), then *j* is called a *weak exceedance*. The number of *n* -permutations with *k* exceedances coincides with the number of *n* -permutations with *k* descents.[^53]

A *record* or *left-to-right maximum* of a permutation *σ* is an element *i* such that *σ* (*j*) < *σ* (*i*) for all *j < i*.

### Foata's transition lemma

[Foata](https://en.wikipedia.org/wiki/Dominique_Foata "Dominique Foata") 's *fundamental bijection* transforms a permutation σ with a given canonical cycle form into the permutation ${\displaystyle f(\sigma )={\hat {\sigma }}}$ whose one-line notation has the same sequence of elements with parentheses removed.[^33] [^54] For example:

$$
{\displaystyle \sigma =(513)(6)(827)(94)={\begin{pmatrix}1&2&3&4&5&6&7&8&9\\3&7&5&9&1&6&8&2&4\end{pmatrix}},}
$$

$$
{\displaystyle {\hat {\sigma }}=513682794={\begin{pmatrix}1&2&3&4&5&6&7&8&9\\5&1&3&6&8&2&7&9&4\end{pmatrix}}.}
$$

Here the first element in each canonical cycle of σ becomes a record (left-to-right maximum) of ${\displaystyle {\hat {\sigma }}}.$ Given ${\displaystyle {\hat {\sigma }}},$ one may find its records and insert parentheses to construct the inverse transformation ${\displaystyle \sigma =f^{-1}({\hat {\sigma }})}.$ Underlining the records in the above example: ${\displaystyle {\hat {\sigma }}={\underline {5}}\,1\,3\,{\underline {6}}\,{\underline {8}}\,2\,7\,{\underline {9}}\,4},$ which allows the reconstruction of the cycles of σ.

The following table shows ${\displaystyle {\hat {\sigma }}}$ and σ for the six permutations of *S* = {1, 2, 3}, with the bold text on each side showing the notation used in the bijection: one-line notation for ${\displaystyle {\hat {\sigma }}}$ and canonical cycle notation for σ.

$$
{\displaystyle {\begin{array}{l|l}{\hat {\sigma }}=f(\sigma )&\sigma =f^{-1}({\hat {\sigma }})\\\hline \mathbf {123} =(\,1\,)(\,2\,)(\,3\,)&123=\mathbf {(\,1\,)(\,2\,)(\,3\,)} \\\mathbf {132} =(\,1\,)(\,3\,2\,)&132=\mathbf {(\,1\,)(\,3\,2\,)} \\\mathbf {213} =(\,2\,1\,)(\,3\,)&213=\mathbf {(\,2\,1\,)(\,3\,)} \\\mathbf {231} =(\,3\,1\,2\,)&321=\mathbf {(\,2\,)(\,3\,1\,)} \\\mathbf {312} =(\,3\,2\,1\,)&231=\mathbf {(\,3\,1\,2\,)} \\\mathbf {321} =(\,2\,)(\,3\,1\,)&312=\mathbf {(\,3\,2\,1\,)} \end{array}}}
$$

 As a first corollary, the number of *n* -permutations with exactly *k* records is equal to the number of *n* -permutations with exactly *k* cycles: this last number is the signless [Stirling number of the first kind](https://en.wikipedia.org/wiki/Stirling_number_of_the_first_kind "Stirling number of the first kind"), ${\displaystyle c(n,k)}.$ Furthermore, Foata's mapping takes an *n* -permutation with *k* weak exceedances to an *n* -permutation with *k* − 1 ascents.[^54] For example, (2)(31) = 321 has *k =* 2 weak exceedances (at index 1 and 2), whereas *f* (321) = 231 has *k* − 1 = 1 ascent (at index 1; that is, from 2 to 3).

### Inversions

![A 15 puzzle in an unsolvable configuration; all of its number tiles are in numerical order, except for the 14 and 15 tiles being swapped.](https://upload.wikimedia.org/wikipedia/commons/thumb/4/48/15-Puzzle.jpg/250px-15-Puzzle.jpg)

In the 15 puzzle the goal is to get the squares in ascending order. Initial positions which have an odd number of inversions are impossible to solve. 55

An *[inversion](https://en.wikipedia.org/wiki/Inversion_(discrete_mathematics) "Inversion (discrete mathematics)")* of a permutation *σ* is a pair (*i*, *j*) of positions where the entries of a permutation are in the opposite order: ${\displaystyle i<j}$ and ${\displaystyle \sigma (i)>\sigma (j)}.$[^56] Thus a descent is an inversion at two adjacent positions. For example, *σ* = 23154 has (*i*, *j*) = (1, 3), (2, 3), and (4, 5), where (*σ* (*i*), *σ* (*j*)) = (2, 1), (3, 1), and (5, 4).

Sometimes an inversion is defined as the pair of values (*σ* (*i*), *σ* (*j*)); this makes no difference for the *number* of inversions, and the reverse pair (*σ* (*j*), *σ* (*i*)) is an inversion in the above sense for the inverse permutation *σ* <sup>−1</sup>.

The number of inversions is an important measure for the degree to which the entries of a permutation are out of order; it is the same for *σ* and for *σ* <sup>−1</sup>. To bring a permutation with *k* inversions into order (that is, transform it into the identity permutation), by successively applying (right-multiplication by) [adjacent transpositions](https://en.wikipedia.org/wiki/Adjacent_transposition "Adjacent transposition"), is always possible and requires a sequence of *k* such operations. Moreover, any reasonable choice for the adjacent transpositions will work: it suffices to choose at each step a transposition of *i* and *i* + 1 where *i* is a descent of the permutation as modified so far (so that the transposition will remove this particular descent, although it might create other descents). This is so because applying such a transposition reduces the number of inversions by 1; as long as this number is not zero, the permutation is not the identity, so it has at least one descent. [Bubble sort](https://en.wikipedia.org/wiki/Bubble_sort "Bubble sort") and [insertion sort](https://en.wikipedia.org/wiki/Insertion_sort "Insertion sort") can be interpreted as particular instances of this procedure to put a sequence into order. Incidentally this procedure proves that any permutation *σ* can be written as a product of adjacent transpositions; for this one may simply reverse any sequence of such transpositions that transforms *σ* into the identity. In fact, by enumerating all sequences of adjacent transpositions that would transform *σ* into the identity, one obtains (after reversal) a *complete* list of all expressions of minimal length writing *σ* as a product of adjacent transpositions.

The number of permutations of *n* with *k* inversions is expressed by a [Mahonian number](https://en.wikipedia.org/wiki/Mahonian_number "Mahonian number").[^57] This is the coefficient of ${\displaystyle q^{k}}$ in the expansion of the product

$$
{\displaystyle [n]_{q}!=\prod _{m=1}^{n}\sum _{i=0}^{m-1}q^{i}=1\left(1+q\right)\left(1+q+q^{2}\right)\cdots \left(1+q+q^{2}+\cdots +q^{n-1}\right),}
$$

The notation ${\displaystyle [n]_{q}!}$ denotes the [q-factorial](https://en.wikipedia.org/wiki/Q-factorial "Q-factorial"). This expansion commonly appears in the study of [necklaces](https://en.wikipedia.org/wiki/Necklace_(combinatorics) "Necklace (combinatorics)").

Let ${\displaystyle \sigma \in S_{n},i,j\in \{1,2,\dots ,n\}}$ such that ${\displaystyle i<j}$ and ${\displaystyle \sigma (i)>\sigma (j)}.$ In this case, say the weight of the inversion ${\displaystyle (i,j)}$ is ${\displaystyle \sigma (i)-\sigma (j)}.$ Kobayashi (2011) proved the enumeration formula

$$
{\displaystyle \sum _{i<j,\sigma (i)>\sigma (j)}(\sigma (i)-\sigma (j))=|\{\tau \in S_{n}\mid \tau \leq \sigma ,\tau {\text{ is bigrassmannian}}\}}
$$

where ${\displaystyle \leq }$ denotes [Bruhat order](https://en.wikipedia.org/wiki/Bruhat_order "Bruhat order") in the [symmetric groups](https://en.wikipedia.org/wiki/Symmetric_group "Symmetric group"). This graded partial order often appears in the context of [Coxeter groups](https://en.wikipedia.org/wiki/Coxeter_group "Coxeter group").

## Permutations in computing

### Numbering permutations

One way to represent permutations of *n* things is by an integer *N* with 0 ≤ *N* < *n*!, provided convenient methods are given to convert between the number and the representation of a permutation as an ordered arrangement (sequence). This gives the most compact representation of arbitrary permutations, and in computing is particularly attractive when *n* is small enough that *N* can be held in a machine word; for 32-bit words this means *n* ≤ 12, and for 64-bit words this means *n* ≤ 20. The conversion can be done via the intermediate form of a sequence of numbers *d* <sub><i>n</i></sub>, *d* <sub><i>n</i> −1</sub>,..., *d* <sub>2</sub>, *d* <sub>1</sub>, where *d* <sub><i>i</i></sub> is a non-negative integer less than *i* (one may omit *d* <sub>1</sub>, as it is always 0, but its presence makes the subsequent conversion to a permutation easier to describe). The first step then is to simply express *N* in the *[factorial number system](https://en.wikipedia.org/wiki/Factorial_number_system "Factorial number system")*, which is just a particular [mixed radix](https://en.wikipedia.org/wiki/Mixed_radix "Mixed radix") representation, where, for numbers less than *n*!, the bases (place values or multiplication factors) for successive digits are (*n* − 1)!, (*n* − 2)!,..., 2!, 1!. The second step interprets this sequence as a [Lehmer code](https://en.wikipedia.org/wiki/Lehmer_code "Lehmer code") or (almost equivalently) as an inversion table.

| <sup><i>σ</i> <sub><i>i</i></sub></sup>  <sub><i>i</i></sub> | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | Lehmer code |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | × | × | × | × | × | • |  |  |  | *d* <sub>9</sub> = 5 |
| 2 | × | × | • |  |  |  |  |  |  | *d* <sub>8</sub> = 2 |
| 3 | × | × |  | × | × |  | × | • |  | *d* <sub>7</sub> = 5 |
| 4 | • |  |  |  |  |  |  |  |  | *d* <sub>6</sub> = 0 |
| 5 |  | × |  | • |  |  |  |  |  | *d* <sub>5</sub> = 1 |
| 6 |  | × |  |  | × |  | × |  | • | *d* <sub>4</sub> = 3 |
| 7 |  | × |  |  | × |  | • |  |  | *d* <sub>3</sub> = 2 |
| 8 |  | • |  |  |  |  |  |  |  | *d* <sub>2</sub> = 0 |
| 9 |  |  |  |  | • |  |  |  |  | *d* <sub>1</sub> = 0 |
| Inversion table | 3 | 6 | 1 | 2 | 4 | 0 | 2 | 0 | 0 |  |

In the **Lehmer code** for a permutation *σ*, the number *d* <sub><i>n</i></sub> represents the choice made for the first term *σ* <sub>1</sub>, the number *d* <sub><i>n</i> −1</sub> represents the choice made for the second term *σ* <sub>2</sub> among the remaining *n* − 1 elements of the set, and so forth. More precisely, each *d* <sub><i>n</i> +1− <i>i</i></sub> gives the number of *remaining* elements strictly less than the term *σ* <sub><i>i</i></sub>. Since those remaining elements are bound to turn up as some later term *σ* <sub><i>j</i></sub>, the digit *d* <sub><i>n</i> +1− <i>i</i></sub> counts the *inversions* (*i*,*j*) involving *i* as smaller index (the number of values *j* for which *i* < *j* and *σ* <sub><i>i</i></sub> > *σ* <sub><i>j</i></sub>). The **inversion table** for *σ* is quite similar, but here *d* <sub><i>n</i> +1− <i>k</i></sub> counts the number of inversions (*i*,*j*) where *k* = *σ* <sub><i>j</i></sub> occurs as the smaller of the two values appearing in inverted order.[^58]

Both encodings can be visualized by an *n* by *n* **Rothe diagram** [^59] (named after [Heinrich August Rothe](https://en.wikipedia.org/wiki/Heinrich_August_Rothe "Heinrich August Rothe")) in which dots at (*i*,*σ* <sub><i>i</i></sub>) mark the entries of the permutation, and a cross at (*i*,*σ* <sub><i>j</i></sub>) marks the inversion (*i*,*j*); by the definition of inversions a cross appears in any square that comes both before the dot (*j*,*σ* <sub><i>j</i></sub>) in its column, and before the dot (*i*,*σ* <sub><i>i</i></sub>) in its row. The Lehmer code lists the numbers of crosses in successive rows, while the inversion table lists the numbers of crosses in successive columns; it is just the Lehmer code for the inverse permutation, and vice versa.

To effectively convert a Lehmer code *d* <sub><i>n</i></sub>, *d* <sub><i>n</i> −1</sub>,..., *d* <sub>2</sub>, *d* <sub>1</sub> into a permutation of an ordered set *S*, one can start with a list of the elements of *S* in increasing order, and for *i* increasing from 1 to *n* set *σ* <sub><i>i</i></sub> to the element in the list that is preceded by *d* <sub><i>n</i> +1− <i>i</i></sub> other ones, and remove that element from the list. To convert an inversion table *d* <sub><i>n</i></sub>, *d* <sub><i>n</i> −1</sub>,..., *d* <sub>2</sub>, *d* <sub>1</sub> into the corresponding permutation, one can traverse the numbers from *d* <sub>1</sub> to *d* <sub><i>n</i></sub> while inserting the elements of *S* from largest to smallest into an initially empty sequence; at the step using the number *d* from the inversion table, the element from *S* inserted into the sequence at the point where it is preceded by *d* elements already present. Alternatively one could process the numbers from the inversion table and the elements of *S* both in the opposite order, starting with a row of *n* empty slots, and at each step place the element from *S* into the empty slot that is preceded by *d* other empty slots.

Converting successive [natural numbers](https://en.wikipedia.org/wiki/Natural_number "Natural number") to the factorial number system produces those sequences in [lexicographic order](https://en.wikipedia.org/wiki/Lexicographic_order "Lexicographic order") (as is the case with any mixed radix number system), and further converting them to permutations preserves the lexicographic ordering, provided the Lehmer code interpretation is used (using inversion tables, one gets a different ordering, where one starts by comparing permutations by the *place* of their entries 1 rather than by the value of their first entries). The sum of the numbers in the factorial number system representation gives the number of inversions of the permutation, and the parity of that sum gives the [signature](https://en.wikipedia.org/wiki/Signature_(permutation) "Signature (permutation)") of the permutation. Moreover, the positions of the zeroes in the inversion table give the values of left-to-right maxima of the permutation (in the example 6, 8, 9) while the positions of the zeroes in the Lehmer code are the positions of the right-to-left minima (in the example positions the 4, 8, 9 of the values 1, 2, 5); this allows computing the distribution of such extrema among all permutations. A permutation with Lehmer code *d* <sub><i>n</i></sub>, *d* <sub><i>n</i> −1</sub>,..., *d* <sub>2</sub>, *d* <sub>1</sub> has an ascent *n* − *i* if and only if *d* <sub><i>i</i></sub> ≥ *d* <sub><i>i</i> +1</sub>.

### Algorithms to generate permutations

In computing it may be required to generate permutations of a given sequence of values. The methods best adapted to do this depend on whether one wants some randomly chosen permutations, or all permutations, and in the latter case if a specific ordering is required. Another question is whether possible equality among entries in the given sequence is to be taken into account; if so, one should only generate distinct multiset permutations of the sequence.

An obvious way to generate permutations of *n* is to generate values for the [Lehmer code](https://en.wikipedia.org/wiki/Lehmer_code "Lehmer code") (possibly using the [factorial number system](https://en.wikipedia.org/wiki/Factorial_number_system "Factorial number system") representation of integers up to *n*!), and convert those into the corresponding permutations. However, the latter step, while straightforward, is hard to implement efficiently, because it requires *n* operations each of selection from a sequence and deletion from it, at an arbitrary position; of the obvious representations of the sequence as an [array](https://en.wikipedia.org/wiki/Array_data_structure "Array data structure") or a [linked list](https://en.wikipedia.org/wiki/Linked_list "Linked list"), both require (for different reasons) about *n* <sup>2</sup> /4 operations to perform the conversion. With *n* likely to be rather small (especially if generation of all permutations is needed) that is not too much of a problem, but it turns out that both for random and for systematic generation there are simple alternatives that do considerably better. For this reason it does not seem useful, although certainly possible, to employ a special [data structure](https://en.wikipedia.org/wiki/Data_structure "Data structure") that would allow performing the conversion from Lehmer code to permutation in [*O* (*n* log *n*)](https://en.wikipedia.org/wiki/Big_O_notation "Big O notation") time.

#### Random generation of permutations

For generating [random permutations](https://en.wikipedia.org/wiki/Random_permutation "Random permutation") of a given sequence of *n* values, it makes no difference whether one applies a randomly selected permutation of *n* to the sequence, or chooses a random element from the set of distinct (multiset) permutations of the sequence. This is because, even though in case of repeated values there can be many distinct permutations of *n* that result in the same permuted sequence, the number of such permutations is the same for each possible result. Unlike for systematic generation, which becomes unfeasible for large *n* due to the growth of the number *n*!, there is no reason to assume that *n* will be small for random generation.

The basic idea to generate a random permutation is to generate at random one of the *n*! sequences of integers *d* <sub>1</sub>,*d* <sub>2</sub>,...,*d* <sub><i>n</i></sub> satisfying 0 ≤ *d* <sub><i>i</i></sub> < *i* (since *d* <sub>1</sub> is always zero it may be omitted) and to convert it to a permutation through a [bijective](https://en.wikipedia.org/wiki/Bijective "Bijective") correspondence. For the latter correspondence one could interpret the (reverse) sequence as a Lehmer code, and this gives a generation method first published in 1938 by [Ronald Fisher](https://en.wikipedia.org/wiki/Ronald_Fisher "Ronald Fisher") and [Frank Yates](https://en.wikipedia.org/wiki/Frank_Yates "Frank Yates").[^60] While at the time computer implementation was not an issue, this method suffers from the difficulty sketched above to convert from Lehmer code to permutation efficiently. This can be remedied by using a different bijective correspondence: after using *d* <sub><i>i</i></sub> to select an element among *i* remaining elements of the sequence (for decreasing values of *i*), rather than removing the element and compacting the sequence by shifting down further elements one place, one [swaps](https://en.wikipedia.org/wiki/Swap_(computer_science) "Swap (computer science)") the element with the final remaining element. Thus the elements remaining for selection form a consecutive range at each point in time, even though they may not occur in the same order as they did in the original sequence. The mapping from sequence of integers to permutations is somewhat complicated, but it can be seen to produce each permutation in exactly one way, by an immediate [induction](https://en.wikipedia.org/wiki/Induction_(mathematics) "Induction (mathematics)"). When the selected element happens to be the final remaining element, the swap operation can be omitted. This does not occur sufficiently often to warrant testing for the condition, but the final element must be included among the candidates of the selection, to guarantee that all permutations can be generated.

The resulting algorithm for generating a random permutation of `*a*[0], *a*[1], ..., *a*[*n* − 1]` can be described as follows in [pseudocode](https://en.wikipedia.org/wiki/Pseudocode "Pseudocode"):

```
for i from n downto 2 do
    di ← random element of { 0, ..., i − 1 }
    swap a[di] and a[i − 1]
```

This can be combined with the initialization of the array `*a*[*i*] = *i*` as follows

```
for i from 0 to n−1 do
    di+1 ← random element of { 0, ..., i }
    a[i] ← a[di+1]
    a[di+1] ← i
```

If *d* <sub><i>i</i> +1</sub> = *i*, the first assignment will copy an uninitialized value, but the second will overwrite it with the correct value *i*.

However, Fisher-Yates is not the fastest algorithm for generating a permutation, because Fisher-Yates is essentially a sequential algorithm and "divide and conquer" procedures can achieve the same result in parallel.[^61]

#### Generation in lexicographic order

There are many ways to systematically generate all permutations of a given sequence.[^62] One classic, simple, and flexible algorithm is based upon finding the next permutation in [lexicographic ordering](https://en.wikipedia.org/wiki/Lexicographic_ordering "Lexicographic ordering"), if it exists. It can handle repeated values, for which case it generates each distinct multiset permutation once. Even for ordinary permutations it is significantly more efficient than generating values for the Lehmer code in lexicographic order (possibly using the [factorial number system](https://en.wikipedia.org/wiki/Factorial_number_system "Factorial number system")) and converting those to permutations. It begins by sorting the sequence in (weakly) [increasing](https://en.wikipedia.org/wiki/Increasing "Increasing") order (which gives its lexicographically minimal permutation), and then repeats advancing to the next permutation as long as one is found. The method goes back to [Narayana Pandita](https://en.wikipedia.org/wiki/Narayana_Pandit "Narayana Pandit") in 14th century India, and has been rediscovered frequently.[^63]

The following algorithm generates the next permutation lexicographically after a given permutation. It changes the given permutation in-place.

1. Find the largest index *k* such that *a* \[*k*\] < *a* \[*k* + 1\]. If no such index exists, the permutation is the last permutation.
2. Find the largest index *l* greater than *k* such that *a* \[*k*\] < *a* \[*l*\].
3. Swap the value of *a* \[*k*\] with that of *a* \[*l*\].
4. Reverse the sequence from *a* \[*k* + 1\] up to and including the final element *a* \[*n*\].

For example, given the sequence \[1, 2, 3, 4\] (which is in increasing order), and given that the index is [zero-based](https://en.wikipedia.org/wiki/Zero-based_numbering "Zero-based numbering"), the steps are as follows:

1. Index *k* = 2, because 3 is placed at an index that satisfies condition of being the largest index that is still less than *a* \[*k* + 1\] which is 4.
2. Index *l* = 3, because 4 is the only value in the sequence that is greater than 3 in order to satisfy the condition *a* \[*k*\] < *a* \[*l*\].
3. The values of *a* \[2\] and *a* \[3\] are swapped to form the new sequence \[1, 2, 4, 3\].
4. The sequence after *k* -index *a* \[2\] to the final element is reversed. Because only one value lies after this index (the 3), the sequence remains unchanged in this instance. Thus the lexicographic successor of the initial state is permuted: \[1, 2, 4, 3\].

Following this algorithm, the next lexicographic permutation will be \[1, 3, 2, 4\], and the 24th permutation will be \[4, 3, 2, 1\] at which point *a* \[*k*\] < *a* \[*k* + 1\] does not exist, indicating that this is the last permutation.

This method uses about 3 comparisons and 1.5 swaps per permutation, amortized over the whole sequence, not counting the initial sort.[^64]

#### Generation with minimal changes

An alternative to the above algorithm, the [Steinhaus–Johnson–Trotter algorithm](https://en.wikipedia.org/wiki/Steinhaus%E2%80%93Johnson%E2%80%93Trotter_algorithm "Steinhaus–Johnson–Trotter algorithm"), generates an ordering on all the permutations of a given sequence with the property that any two consecutive permutations in its output differ by swapping two adjacent values. This ordering on the permutations was known to 17th-century English bell ringers, among whom it was known as "plain changes". One advantage of this method is that the small amount of change from one permutation to the next allows the method to be implemented in constant time per permutation. The same can also easily generate the subset of even permutations, again in constant time per permutation, by skipping every other output permutation.[^63]

An alternative to Steinhaus–Johnson–Trotter is [Heap's algorithm](https://en.wikipedia.org/wiki/Heap's_algorithm "Heap's algorithm"),[^65] said by [Robert Sedgewick](https://en.wikipedia.org/wiki/Robert_Sedgewick_(computer_scientist) "Robert Sedgewick (computer scientist)") in 1977 to be the fastest algorithm of generating permutations in applications.[^62]

The following figure shows the output of all three aforementioned algorithms for generating all permutations of length ${\displaystyle n=4},$ and of six additional algorithms described in the literature.

![](https://upload.wikimedia.org/wikipedia/commons/thumb/0/00/Permutation_generation_algorithms10.svg/960px-Permutation_generation_algorithms10.svg.png)

Ordering of all permutations of length {\\displaystyle n=4} generated by different algorithms. The permutations are color-coded, where 1, 2 3 4. 66

1. Lexicographic ordering;
2. [Steinhaus–Johnson–Trotter algorithm](https://en.wikipedia.org/wiki/Steinhaus%E2%80%93Johnson%E2%80%93Trotter_algorithm "Steinhaus–Johnson–Trotter algorithm");
3. [Heap's algorithm](https://en.wikipedia.org/wiki/Heap's_algorithm "Heap's algorithm");
4. Ehrlich's star-transposition algorithm:[^63] in each step, the first entry of the permutation is exchanged with a later entry;
5. Zaks' prefix reversal algorithm:[^67] in each step, a prefix of the current permutation is reversed to obtain the next permutation;
6. Sawada-Williams' algorithm:[^68] each permutation differs from the previous one either by a cyclic left-shift by one position, or an exchange of the first two entries;
7. Corbett's algorithm:[^69] each permutation differs from the previous one by a cyclic left-shift of some prefix by one position;
8. Single-track ordering:[^70] each column is a cyclic shift of the other columns;
9. Single-track [Gray code](https://en.wikipedia.org/wiki/Gray_code "Gray code"):[^70] each column is a cyclic shift of the other columns, plus any two consecutive permutations differ only in one or two transpositions.
10. Nested swaps generating algorithm in steps connected to the nested subgroups ${\displaystyle S_{k}\subset S_{k+1}}.$ Each permutation is obtained from the previous by a transposition multiplication to the left. Algorithm is connected to the [Factorial number system](https://en.wikipedia.org/wiki/Factorial_number_system "Factorial number system") of the index.

#### Generation of permutations in nested swap steps

Explicit sequence of swaps (transpositions, 2-cycles ${\displaystyle (pq)}$), is described here, each swap applied (on the left) to the previous chain providing a new permutation, such that all the permutations can be retrieved, each only once.[^71] This counting/generating procedure has an additional structure (call it nested), as it is given in steps: after completely retrieving ${\displaystyle S_{k-1}},$ continue retrieving ${\displaystyle S_{k}\backslash S_{k-1}}$ by cosets ${\displaystyle S_{k-1}\tau _{i}}$ of ${\displaystyle S_{k-1}}$ in ${\displaystyle S_{k}},$ by appropriately choosing the [coset](https://en.wikipedia.org/wiki/Coset "Coset") representatives ${\displaystyle \tau _{i}}$ to be described below. Since each ${\displaystyle S_{m}}$ is sequentially generated, there is a *last element* ${\displaystyle \lambda _{m}\in S_{m}}.$ So, after generating ${\displaystyle S_{k-1}}$ by swaps, the next permutation in ${\displaystyle S_{k}\backslash S_{k-1}}$ has to be ${\displaystyle \tau _{1}=(p_{1}k)\lambda _{k-1}}$ for some ${\displaystyle 1\leq p_{1}<k}.$ Then all swaps that generated ${\displaystyle S_{k-1}}$ are repeated, generating the whole coset ${\displaystyle S_{k-1}\tau _{1}},$ reaching the last permutation in that coset ${\displaystyle \lambda _{k-1}\tau _{1}};$ the next swap has to move the permutation to representative of another coset ${\displaystyle \tau _{2}=(p_{2}k)\lambda _{k-1}\tau _{1}}.$

Continuing the same way, one gets coset representatives ${\displaystyle \tau _{j}=(p_{j}k)\lambda _{k-1}\cdots }$ ${\displaystyle \lambda _{k-1}(p_{i}k)\lambda _{k-1}}$ ${\displaystyle \cdots \lambda _{k-1}(p_{1}k)\lambda _{k-1}}$ for the cosets of ${\displaystyle S_{k-1}}$ in ${\displaystyle S_{k}};$ the ordered set ${\displaystyle (p_{1},\ldots ,p_{k-1})}$ (${\displaystyle 0\leq p_{i}<k}$) is called the set of coset beginnings. Two of these representatives are in the same coset if and only if ${\displaystyle \tau _{j}(\tau _{i})^{-1}=}$ ${\displaystyle (p_{j}k)\lambda _{k-1}(p_{j-1}k)\lambda _{k-1}\cdots }$ ${\displaystyle \lambda _{k-1}(p_{i+1}k)=}$ ${\displaystyle \varkappa _{ij}\in S_{k-1}},$ that is, ${\displaystyle \varkappa _{ij}(k)=k}.$ Concluding, permutations ${\displaystyle \tau _{i}\in S_{k}-S_{k-1}}$ are all representatives of distinct cosets [if and only if](https://en.wikipedia.org/wiki/If_and_only_if "If and only if") for any ${\displaystyle k>j>i\geq 1},$ ${\displaystyle (\lambda _{k-1})^{j-i}p_{i}\neq p_{j}}$ (no repeat condition). In particular, for all generated permutations to be distinct it is not necessary for the ${\displaystyle p_{i}}$ values to be distinct. In the process, one gets that ${\displaystyle \lambda _{k}=\lambda _{k-1}(p_{k-1}k)}$ ${\displaystyle \lambda _{k-1}(p_{k-2}k)}$ ${\displaystyle \lambda _{k-1}\cdots }$ ${\displaystyle \lambda _{k-1}(p_{1}k)}$ ${\displaystyle \lambda _{k-1}}$ and this provides the recursion procedure.

EXAMPLES: obviously, for ${\displaystyle \lambda _{2}}$ one has ${\displaystyle \lambda _{2}=(12)};$ to build ${\displaystyle \lambda _{3}}$ there are only two possibilities for the coset beginnings satisfying the no repeat condition; the choice ${\displaystyle p_{1}=p_{2}=1}$ leads to ${\displaystyle \lambda _{3}=\lambda _{2}(13)\lambda _{2}(13)\lambda _{2}=(13)}.$ To continue generating ${\displaystyle S_{4}}$ one needs appropriate coset beginnings (satisfying the no repeat condition): there is a convenient choice: ${\displaystyle p_{1}=1,p_{2}=2,p_{3}=3},$ leading to ${\displaystyle \lambda _{4}=(13)(1234)(13)=(1432)}.$ Then, to build ${\displaystyle \lambda _{5}}$ a convenient choice for the coset beginnings (satisfying the no repeat condition) is ${\displaystyle p_{1}=p_{2}=p_{3}=p_{4}=1},$ leading to ${\displaystyle \lambda _{5}=(15)}.$

From examples above one can inductively go to higher ${\displaystyle k}$ in a similar way, choosing coset beginnings of ${\displaystyle S_{k}}$ in ${\displaystyle S_{k+1}},$ as follows: for ${\displaystyle k}$ even choosing all coset beginnings equal to 1 and for ${\displaystyle k}$ odd choosing coset beginnings equal to ${\displaystyle (1,2,\dots ,k)}.$ With such choices the "last" permutation is ${\displaystyle \lambda _{k}=(1k)}$ for ${\displaystyle k}$ odd and ${\displaystyle \lambda _{k}=(1k_{-})(12\cdots k)(1k_{-})}$ for ${\displaystyle k}$ even (${\displaystyle k_{-}=k-1}$). Using these explicit formulae one can easily compute the permutation of certain index in the counting/generation steps with minimum computation. For this, writing the index in factorial base is useful. For example, the permutation for index ${\displaystyle 699=5(5!)+4(4!)+1(2!)+1(1!)}$ is: ${\displaystyle \sigma =\lambda _{2}(13)}$ ${\displaystyle \lambda _{2}(15)}$ ${\displaystyle \lambda _{4}(15)}$ ${\displaystyle \lambda _{4}(15)}$ ${\displaystyle \lambda _{4}(15)}$ ${\displaystyle \lambda _{4}(56)}$ ${\displaystyle \lambda _{5}(46)}$ ${\displaystyle \lambda _{5}(36)}$ ${\displaystyle \lambda _{5}(26)}$ ${\displaystyle \lambda _{5}(16)}$ ${\displaystyle \lambda _{5}=}$ ${\displaystyle \lambda _{2}(13)\lambda _{2}((15)\lambda _{4})^{4}(\lambda _{5})^{-1}\lambda _{6}=(23)}$ ${\displaystyle (14325)^{-1}}$ ${\displaystyle (15)}$ ${\displaystyle (15)}$ ${\displaystyle (123456)}$ ${\displaystyle (15)=}$ ${\displaystyle (23)}$ ${\displaystyle (15234)}$ ${\displaystyle (123456)(15)},$ yielding finally, ${\displaystyle \sigma =(1653)(24)}.$

Because multiplying by swap permutation takes short computing time and every new generated permutation requires only one such swap multiplication, this generation procedure is quite efficient. Moreover, as there is a simple formula, having the last permutation in each ${\displaystyle S_{k}}$ can save even more time to go directly to a permutation with certain index in fewer steps than expected as it can be done in blocks of subgroups rather than swap by swap.

### Applications

Permutations are used in the [interleaver](https://en.wikipedia.org/wiki/Interleaver "Interleaver") component of the [error detection and correction](https://en.wikipedia.org/wiki/Error_detection_and_correction "Error detection and correction") algorithms, such as [turbo codes](https://en.wikipedia.org/wiki/Turbo_codes "Turbo codes"), for example [3GPP Long Term Evolution](https://en.wikipedia.org/wiki/3GPP_Long_Term_Evolution "3GPP Long Term Evolution") mobile telecommunication standard uses these ideas (see 3GPP technical specification 36.212 [^72]). Such applications raise the question of fast generation of permutations satisfying certain desirable properties. One of the methods is based on the [permutation polynomials](https://en.wikipedia.org/wiki/Permutation_polynomials "Permutation polynomials"). Also as a base for optimal hashing in Unique Permutation Hashing.[^73]

[^1]: 1 is frequently used to represent the [identity element](https://en.wikipedia.org/wiki/Identity_element "Identity element") in a non-commutative group

[^2]: The order is often implicitly understood. A set of integers is naturally written from smallest to largest; a set of letters is written in lexicographic order. For other sets, a natural order needs to be specified explicitly.

[^3]: More precisely, *variations without repetition*. The term is still common in other languages and appears in modern English most often in translation.

[^4]: The natural order in this example is the order of the letters in the original word.

[^5]: In older texts *circular permutation* was sometimes used as a synonym for [cyclic permutation](https://en.wikipedia.org/wiki/Cyclic_permutation "Cyclic permutation"), but this is no longer done. See [Carmichael (1956](#CITEREFCarmichael1956), p. 7)

[^6]: [Webster (1969)](#CITEREFWebster1969)

[^7]: [McCoy (1968](#CITEREFMcCoy1968), p. 152)

[^8]: [Nering (1970](#CITEREFNering1970), p. 86)

[^9]: Heath, Thomas Little (1981). *A History of Greek Mathematics*. New York: Dover Publications. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [0-486-24073-8](https://en.wikipedia.org/wiki/Special:BookSources/0-486-24073-8 "Special:BookSources/0-486-24073-8"). [OCLC](https://en.wikipedia.org/wiki/OCLC_(identifier) "OCLC (identifier)") [7703465](https://search.worldcat.org/oclc/7703465).

[^10]: Broemeling, Lyle D. (1 November 2011). "An Account of Early Statistical Inference in Arab Cryptology". *The American Statistician*. **65** (4): 255–257. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1198/tas.2011.10191](https://doi.org/10.1198%2Ftas.2011.10191). [S2CID](https://en.wikipedia.org/wiki/S2CID_(identifier) "S2CID (identifier)") [123537702](https://api.semanticscholar.org/CorpusID:123537702).

[^11]: [Biggs, N. L.](https://en.wikipedia.org/wiki/Norman_L._Biggs "Norman L. Biggs") (1979). "The Roots of Combinatorics". *Historia Math*. **6** (2): 109–136. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1016/0315-0860(79)90074-0](https://doi.org/10.1016%2F0315-0860%2879%2990074-0).

[^12]: [Stedman 1677](#CITEREFStedman1677), p. 4.

[^13]: [Stedman 1677](#CITEREFStedman1677), p. 5.

[^14]: [Stedman 1677](#CITEREFStedman1677), pp. 6–7.

[^15]: [Stedman 1677](#CITEREFStedman1677), p. 8.

[^16]: [Stedman 1677](#CITEREFStedman1677), pp. 13–18.

[^17]: Rejewski, Marian (1980). ["An application of the theory of permutations in breaking the Enigma cipher"](https://eudml.org/doc/264403). *Applicationes Mathematicae*. **16** (4): 543–559. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.4064/am-16-4-543-559](https://doi.org/10.4064%2Fam-16-4-543-559). [ISSN](https://en.wikipedia.org/wiki/ISSN_(identifier) "ISSN (identifier)") [1233-7234](https://search.worldcat.org/issn/1233-7234).

[^18]: Cash, David (2019). ["CMSC 28400 Introduction to Cryptography Autumn 2019 - Notes #2: Permutations and Enigma"](https://people.cs.uchicago.edu/~davidcash/284-autumn-19/02-permutations-and-enigma.pdf) (PDF).

[^19]: Scheinerman, Edward A. (March 5, 2012). ["Chapter 5: Functions"](https://books.google.com/books?id=DZBHGD2sEYwC&pg=PA188). *Mathematics: A Discrete Introduction* (3rd ed.). Cengage Learning. p. 188. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0840049421](https://en.wikipedia.org/wiki/Special:BookSources/978-0840049421 "Special:BookSources/978-0840049421"). [Archived](https://web.archive.org/web/20200205212843/https://books.google.com/books?id=DZBHGD2sEYwC&pg=PA188) from the original on February 5, 2020. Retrieved February 5, 2020. It is customary to use lowercase Greek letters (especially π, σ, and τ) to stand for permutations.

[^20]: [Rotman 2002](#CITEREFRotman2002), p. 41

[^21]: [Bogart 1990](#CITEREFBogart1990), p. 487

[^22]: [Cameron 1994](#CITEREFCameron1994), p. 29, footnote 3.

[^23]: Conway, John H.; Burgiel, Heidi; Goodman-Strauss, Chaim (2008). *The Symmetries of Things*. A K Peters. p. 179. A permutation---say, of the names of a number of people---can be thought of as moving either the names or the people. The alias viewpoint regards the permutation as assigning a new name or *alias* to each person (from the Latin *alias* = otherwise). Alternatively, from the alibi viewoint we move the people to the places corresponding to their new names (from the Latin *alibi* = in another place.)

[^24]: ["Permutation notation - Wikiversity"](https://en.wikiversity.org/wiki/Permutation_notation). *en.wikiversity.org*. Retrieved 2024-08-04.

[^25]: Cauchy, A. L. (January 1815). ["Mémoire Sur le Nombre des Valeurs qu'une Fonction peut acquérir, lorsqu'on y permute de toutes les manières possibles les quantités qu'elle renferme"](https://babel.hathitrust.org/cgi/pt?id=mdp.39015074785612&seq=9) \[Memoir on the number of values which a function can acquire when one permutes within it, in all possible ways, the variables which it contains\]. *Journal de l'École polytechnique* (in French). **10**: 1–28. See p. 4.

[^26]: [English translation](https://nonagon.org/ExLibris/cauchys-memoire-sur-le-nombre-des-valeurs)

[^27]: Wussing, Hans (2007), [*The Genesis of the Abstract Group Concept: A Contribution to the History of the Origin of Abstract Group Theory*](https://books.google.com/books?id=Xp3JymnfAq4C&pg=PA94), Courier Dover Publications, p. 94, [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [9780486458687](https://en.wikipedia.org/wiki/Special:BookSources/9780486458687 "Special:BookSources/9780486458687"), Cauchy used his permutation notation—in which the arrangements are written one below the other and both are enclosed in parentheses—for the first time in 1815.

[^28]: [Bogart 1990](#CITEREFBogart1990), p. 17

[^29]: [Gerstein 1987](#CITEREFGerstein1987), p. 217

[^30]: Aigner, Martin (2007). [*A Course in Enumeration*](https://archive.org/details/courseenumeratio00aign_007). Springer GTM 238. pp. [24](https://archive.org/details/courseenumeratio00aign_007/page/n32) –25. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-3-540-39035-0](https://en.wikipedia.org/wiki/Special:BookSources/978-3-540-39035-0 "Special:BookSources/978-3-540-39035-0").

[^31]: [Hall 1959](#CITEREFHall1959), p. 54

[^32]: [Bona 2012](#CITEREFBona2012), p.87 \[The book has a typo/error here, as it gives (45) instead of (54).\]

[^33]: Stanley, Richard P. (2012). *Enumerative Combinatorics: Volume I, Second Edition*. Cambridge University Press. p. 30, Prop 1.3.1. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-1-107-01542-5](https://en.wikipedia.org/wiki/Special:BookSources/978-1-107-01542-5 "Special:BookSources/978-1-107-01542-5").

[^34]: Kitaev, Sergey (2011). *Patterns in Permutations and Words*. Springer Science & Business Media. p. 119. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-3-642-17333-2](https://en.wikipedia.org/wiki/Special:BookSources/978-3-642-17333-2 "Special:BookSources/978-3-642-17333-2").

[^35]: Biggs, Norman L.; White, A. T. (1979). *Permutation groups and combinatorial structures*. Cambridge University Press. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-521-22287-7](https://en.wikipedia.org/wiki/Special:BookSources/978-0-521-22287-7 "Special:BookSources/978-0-521-22287-7").

[^36]: Dixon, John D.; Mortimer, Brian (1996). [*Permutation Groups*](https://archive.org/details/permutationgroup0000dixo). Springer. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-387-94599-6](https://en.wikipedia.org/wiki/Special:BookSources/978-0-387-94599-6 "Special:BookSources/978-0-387-94599-6").

[^37]: Cameron, Peter J. (1999). [*Permutation groups*](https://archive.org/details/permutationgroup0000came). Cambridge University Press. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-521-65302-2](https://en.wikipedia.org/wiki/Special:BookSources/978-0-521-65302-2 "Special:BookSources/978-0-521-65302-2").

[^38]: Jerrum, M. (1986). "A compact representation of permutation groups". *J. Algorithms*. **7** (1): 60–78. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1016/0196-6774(86)90038-6](https://doi.org/10.1016%2F0196-6774%2886%2990038-6). [S2CID](https://en.wikipedia.org/wiki/S2CID_(identifier) "S2CID (identifier)") [18896625](https://api.semanticscholar.org/CorpusID:18896625).

[^39]: ["Combinations and Permutations"](https://www.mathsisfun.com/combinatorics/combinations-permutations.html). *www.mathsisfun.com*. Retrieved 2020-09-10.

[^40]: Weisstein, Eric W. ["Permutation"](https://mathworld.wolfram.com/Permutation.html). *mathworld.wolfram.com*. Retrieved 2020-09-10.

[^41]: [Uspensky 1937](#CITEREFUspensky1937), p. 18

[^42]: Charalambides, Ch A. (2002). [*Enumerative Combinatorics*](https://books.google.com/books?id=PDMGA-v5G54C&pg=PA42). CRC Press. p. 42. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-1-58488-290-9](https://en.wikipedia.org/wiki/Special:BookSources/978-1-58488-290-9 "Special:BookSources/978-1-58488-290-9").

[^43]: [Brualdi 2010](#CITEREFBrualdi2010), p. 46, Theorem 2.4.2

[^44]: [Brualdi 2010](#CITEREFBrualdi2010), p. 47

[^45]: Bays, Martin. ["Generating Functions"](https://people.maths.ox.ac.uk/bays/teaching/3u03/notes/10-generatingFunctions.pdf) (PDF). p. 4. Retrieved 17 May 2026.

[^46]: [Brualdi 2010](#CITEREFBrualdi2010), p. 39

[^47]: [Bona 2012](#CITEREFBona2012), pp. 97–103.

[^48]: Sagan, Bruce (2001), *The Symmetric Group* (2 ed.), Springer, p. 3

[^49]: [Humphreys 1996](#CITEREFHumphreys1996), p. 84.

[^50]: [Hall 1959](#CITEREFHall1959), p. 60

[^51]: [Bóna 2004](#CITEREFBóna2004), p. 4f.

[^52]: [Bona 2012](#CITEREFBona2012), pp. 4–5.

[^53]: [Bona 2012](#CITEREFBona2012), p. 25.

[^54]: [Bona 2012](#CITEREFBona2012), pp. 109–110.

[^55]: Slocum, Jerry; Weisstein, Eric W. (1999). ["15 – puzzle"](http://mathworld.wolfram.com/15Puzzle.html). *MathWorld*. Wolfram Research, Inc. Retrieved October 4, 2014.

[^56]: [Bóna 2004](#CITEREFBóna2004), p. 43.

[^57]: [Bóna 2004](#CITEREFBóna2004), pp. 43ff.

[^58]: [Knuth 1973](#CITEREFKnuth1973), p. 12.

[^59]: [H. A. Rothe](https://en.wikipedia.org/wiki/Heinrich_August_Rothe "Heinrich August Rothe"), *Sammlung combinatorisch-analytischer Abhandlungen* **2** (Leipzig, 1800), 263–305. Cited in [Knuth 1973](#CITEREFKnuth1973), p. 14

[^60]: Fisher, R.A.; Yates, F. (1948) \[1938\]. *Statistical tables for biological, agricultural and medical research* (3rd ed.). London: Oliver & Boyd. pp. 26–27. [OCLC](https://en.wikipedia.org/wiki/OCLC_(identifier) "OCLC (identifier)") [14222135](https://search.worldcat.org/oclc/14222135).

[^61]: Bacher, A.; Bodini, O.; Hwang, H.K.; Tsai, T.H. (2017). "Generating Random Permutations by Coin Tossing: Classical Algorithms, New Analysis, and Modern Implementation" (ACM Trans. Algorithms 13(2): 24:1–24:43 ed.). pp. 24–43.

[^62]: Sedgewick, R (1977). ["Permutation generation methods"](http://www.math.uiowa.edu/~goodman/22m150.dir/2007/Permutation%20Generation%20Methods.pdf) (PDF). *Computing Surveys*. **9** (2): 137–164. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1145/356689.356692](https://doi.org/10.1145%2F356689.356692). [S2CID](https://en.wikipedia.org/wiki/S2CID_(identifier) "S2CID (identifier)") [12139332](https://api.semanticscholar.org/CorpusID:12139332). [Archived](https://web.archive.org/web/20080221185652/http://www.math.uiowa.edu/~goodman/22m150.dir/2007/Permutation%20Generation%20Methods.pdf) (PDF) from the original on 2008-02-21.

[^63]: [Knuth 2005](#CITEREFKnuth2005), pp. 1–26.

[^64]: ["std::next\_permutation"](http://en.cppreference.com/w/cpp/algorithm/next_permutation). *cppreference.com*. 4 December 2017. Retrieved 31 March 2018.

[^65]: Heap, B. R. (1963). ["Permutations by Interchanges"](https://doi.org/10.1093%2Fcomjnl%2F6.3.293). *The Computer Journal*. **6** (3): 293–298. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1093/comjnl/6.3.293](https://doi.org/10.1093%2Fcomjnl%2F6.3.293).

[^66]: Mütze, Torsten; Sawada, Joe; Williams, Aaron. ["Generate permutations"](http://combos.org/perm). *Combinatorial Object Server*. Retrieved May 29, 2019.

[^67]: Zaks, S. (1984). "A new algorithm for generation of permutations". *[BIT Numerical Mathematics](https://en.wikipedia.org/wiki/BIT_Numerical_Mathematics "BIT Numerical Mathematics")*. **24** (2): 196–204. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1007/BF01937486](https://doi.org/10.1007%2FBF01937486). [S2CID](https://en.wikipedia.org/wiki/S2CID_(identifier) "S2CID (identifier)") [30234652](https://api.semanticscholar.org/CorpusID:30234652).

[^68]: Sawada, Joe; Williams, Aaron (2018). "A Hamilton path for the sigma-tau problem". *Proceedings of the 29th Annual ACM-SIAM Symposium on Discrete Algorithms, SODA 2018*. New Orleans, Louisiana: [Society for Industrial and Applied Mathematics](https://en.wikipedia.org/wiki/Society_for_Industrial_and_Applied_Mathematics "Society for Industrial and Applied Mathematics") (SIAM). pp. 568–575. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1137/1.9781611975031.37](https://doi.org/10.1137%2F1.9781611975031.37).

[^69]: Corbett, P. F. (1992). "Rotator graphs: An efficient topology for point-to-point multiprocessor networks". *IEEE Transactions on Parallel and Distributed Systems*. **3** (5): 622–626. [Bibcode](https://en.wikipedia.org/wiki/Bibcode_(identifier) "Bibcode (identifier)"):[1992ITPDS...3..622C](https://ui.adsabs.harvard.edu/abs/1992ITPDS...3..622C). [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1109/71.159045](https://doi.org/10.1109%2F71.159045).

[^70]: Arndt, Jörg (2011). *Matters Computational. Ideas, Algorithms, Source Code*. [Springer](https://en.wikipedia.org/wiki/Springer_Science+Business_Media "Springer Science+Business Media"). [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1007/978-3-642-14764-7](https://doi.org/10.1007%2F978-3-642-14764-7). [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-3-642-14763-0](https://en.wikipedia.org/wiki/Special:BookSources/978-3-642-14763-0 "Special:BookSources/978-3-642-14763-0").

[^71]: Popp, O.T. (2002). *Quickly Handling Big Permutations*. priv. comm.

[^72]: ["3GPP TS 36.212"](http://www.3gpp.org/ftp/Specs/html-info/36212.htm).

[^73]: Dolev, Shlomi; Lahiani, Limor; Haviv, Yinnon (2013). ["Unique permutation hashing"](https://doi.org/10.1016%2Fj.tcs.2012.12.047). *Theoretical Computer Science*. **475**: 59–65. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1016/j.tcs.2012.12.047](https://doi.org/10.1016%2Fj.tcs.2012.12.047).
