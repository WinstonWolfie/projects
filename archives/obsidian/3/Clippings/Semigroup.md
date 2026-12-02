---
title: "Semigroup"
source: "https://en.wikipedia.org/wiki/Semigroup"
author:
  - "[[Wikipedia]]"
published: 2001-09-09
created: 2026-08-02
description:
tags:
  - "clippings"
---

In mathematics, a **semigroup** is an [algebraic structure](https://en.wikipedia.org/wiki/Algebraic_structure "Algebraic structure") consisting of a [set](https://en.wikipedia.org/wiki/Set_(mathematics) "Set (mathematics)") together with an [associative](https://en.wikipedia.org/wiki/Associative "Associative") internal [binary operation](https://en.wikipedia.org/wiki/Binary_operation "Binary operation") on it. In [mathematical analysis](https://en.wikipedia.org/wiki/Mathematical_analysis "Mathematical analysis"), the term also appears in the theory of one-parameter operator semigroups: see [C0-semigroup](https://en.wikipedia.org/wiki/C0-semigroup "C0-semigroup").

The binary operation of a semigroup is most often denoted multiplicatively: ${\displaystyle x\cdot y}$, or simply ${\displaystyle xy}$, denotes the result of applying the semigroup operation to the [ordered pair](https://en.wikipedia.org/wiki/Ordered_pair "Ordered pair") ${\displaystyle (x,y)}$. Associativity is formally expressed as that [[semigroup]]

The formal study of semigroups began in the early 20th century. Early results include [a Cayley theorem for semigroups](https://en.wikipedia.org/wiki/Transformation_semigroup#Cayley_representation "Transformation semigroup") realizing any semigroup as a [transformation semigroup](https://en.wikipedia.org/wiki/Transformation_semigroup "Transformation semigroup"), in which arbitrary functions replace the role of bijections in group theory. A deep result in the classification of finite semigroups is [Krohn–Rhodes theory](https://en.wikipedia.org/wiki/Krohn%E2%80%93Rhodes_theory "Krohn–Rhodes theory"), analogous to the [Jordan–Hölder decomposition](https://en.wikipedia.org/wiki/Jordan%E2%80%93H%C3%B6lder_decomposition "Jordan–Hölder decomposition") for finite groups. Some other techniques for studying semigroups, like [Green's relations](https://en.wikipedia.org/wiki/Green's_relations "Green's relations"), do not resemble anything in group theory.

The theory of finite semigroups has been of particular importance in [theoretical computer science](https://en.wikipedia.org/wiki/Theoretical_computer_science "Theoretical computer science") since the 1950s because of the natural link between finite semigroups and [finite automata](https://en.wikipedia.org/wiki/Finite_automata "Finite automata") via the [syntactic monoid](https://en.wikipedia.org/wiki/Syntactic_monoid "Syntactic monoid"). In [probability theory](https://en.wikipedia.org/wiki/Probability_theory "Probability theory"), semigroups are associated with [Markov processes](https://en.wikipedia.org/wiki/Markov_process "Markov process").[^4] In other areas of [applied mathematics](https://en.wikipedia.org/wiki/Applied_mathematics "Applied mathematics"), semigroups are fundamental models for [linear time-invariant systems](https://en.wikipedia.org/wiki/Linear_time-invariant_system "Linear time-invariant system"). In [partial differential equations](https://en.wikipedia.org/wiki/Partial_differential_equations "Partial differential equations"), a semigroup is associated to any equation whose spatial evolution is independent of time.

## Algebraic overview

![](https://upload.wikimedia.org/wikipedia/commons/thumb/d/d0/Magma_to_group2.svg/330px-Magma_to_group2.svg.png)

Algebraic structures between magmas and groups: A semigroup is a magma with associativity. A monoid with an identity element.

[[semigroup]][^1] As in the case of groups or magmas, the semigroup operation need not be [commutative](https://en.wikipedia.org/wiki/Commutativity "Commutativity"), so ${\displaystyle x\cdot y}$ is not necessarily equal to ${\displaystyle y\cdot x}$; a well-known example of an operation that is associative but non-commutative is [matrix multiplication](https://en.wikipedia.org/wiki/Matrix_multiplication "Matrix multiplication"). If the semigroup operation is commutative, then the semigroup is called a *commutative semigroup* or (less often than in the [analogous case of groups](https://en.wikipedia.org/wiki/Abelian_group "Abelian group")) it may be called an *abelian semigroup*.

A [monoid](https://en.wikipedia.org/wiki/Monoid "Monoid") is an algebraic structure intermediate between semigroups and groups, and is a semigroup having an [identity element](https://en.wikipedia.org/wiki/Identity_element "Identity element"), thus obeying all but one of the axioms of a group: existence of inverses is not required of a monoid. A natural example is [strings](https://en.wikipedia.org/wiki/String_(computer_science) "String (computer science)") with [concatenation](https://en.wikipedia.org/wiki/Concatenation "Concatenation") as the binary operation, and the empty string as the identity element. Restricting to non-empty [strings](https://en.wikipedia.org/wiki/String_(computer_science) "String (computer science)") gives an example of a semigroup that is not a monoid. Positive [integers](https://en.wikipedia.org/wiki/Integer "Integer") with addition form a commutative semigroup that is not a monoid, whereas the non-negative [integers](https://en.wikipedia.org/wiki/Integer "Integer") do form a monoid. A semigroup without an identity element can be easily turned into a monoid by just adding an identity element. Consequently, monoids are studied in the theory of semigroups rather than in group theory. Semigroups should not be confused with [quasigroups](https://en.wikipedia.org/wiki/Quasigroup "Quasigroup"), which are generalization of groups in a different direction; the operation in a quasigroup need not be associative but quasigroups [preserve from groups](https://en.wikipedia.org/wiki/Group_(mathematics)#Division "Group (mathematics)") the notion of [division](https://en.wikipedia.org/wiki/Division_(mathematics) "Division (mathematics)"). Division in semigroups (or in monoids) is not possible in general.

There are numerous [special classes of semigroups](https://en.wikipedia.org/wiki/Special_classes_of_semigroups "Special classes of semigroups"), semigroups with additional properties, which appear in particular applications. Some of these classes are even closer to groups by exhibiting some additional but not all properties of a group. Of these we mention: [regular semigroups](https://en.wikipedia.org/wiki/Regular_semigroup "Regular semigroup"), [orthodox semigroups](https://en.wikipedia.org/wiki/Orthodox_semigroup "Orthodox semigroup"), [semigroups with involution](https://en.wikipedia.org/wiki/Semigroup_with_involution "Semigroup with involution"), [inverse semigroups](https://en.wikipedia.org/wiki/Inverse_semigroup "Inverse semigroup") and [cancellative semigroups](https://en.wikipedia.org/wiki/Cancellative_semigroup "Cancellative semigroup"). There are also interesting classes of semigroups that do not contain any groups except the [trivial group](https://en.wikipedia.org/wiki/Trivial_group "Trivial group"); examples of the latter kind are [bands](https://en.wikipedia.org/wiki/Band_(mathematics) "Band (mathematics)") and their commutative subclass – [semilattices](https://en.wikipedia.org/wiki/Semilattice "Semilattice"), which are also [ordered algebraic structures](https://en.wikipedia.org/wiki/Category:Ordered_algebraic_structures "Category:Ordered algebraic structures").

## Definition

[[semigroup]]

## Examples of semigroups

- [Empty semigroup](https://en.wikipedia.org/wiki/Empty_semigroup "Empty semigroup"): the [empty set](https://en.wikipedia.org/wiki/Empty_set "Empty set") forms a semigroup with the [empty function](https://en.wikipedia.org/wiki/Empty_function "Empty function") as the binary operation.
- [Semigroup with one element](https://en.wikipedia.org/wiki/Semigroup_with_one_element "Semigroup with one element"): there is essentially only one (specifically, only one [up to](https://en.wikipedia.org/wiki/Up_to "Up to") [isomorphism](https://en.wikipedia.org/wiki/Isomorphism "Isomorphism")), the singleton ${\displaystyle \{a\}}$ with operation ${\displaystyle a\cdot a=a}$.
- [Semigroup with two elements](https://en.wikipedia.org/wiki/Semigroup_with_two_elements "Semigroup with two elements"): there are five that are essentially different.
- A [null semigroup](https://en.wikipedia.org/wiki/Null_semigroup "Null semigroup") on any nonempty set with a chosen zero, or a [left/right zero semigroup](https://en.wikipedia.org/wiki/Null_semigroup "Null semigroup") on any set.
- The "flip-flop" monoid: a [semigroup with three elements](https://en.wikipedia.org/wiki/Semigroup_with_three_elements "Semigroup with three elements") representing the three operations on a switch – set, reset, and do nothing. This monoid plays a central role in [Krohn-Rhodes theory.](https://en.wikipedia.org/wiki/Krohn%E2%80%93Rhodes_theory "Krohn–Rhodes theory")
[[semigroup]]
- Square [nonnegative matrices](https://en.wikipedia.org/wiki/Nonnegative_matrix "Nonnegative matrix") of a given size with matrix multiplication (this is a monoid).
- Any [ideal](https://en.wikipedia.org/wiki/Ring_ideal "Ring ideal") of a [ring](https://en.wikipedia.org/wiki/Ring_(algebra) "Ring (algebra)") with the multiplication of the ring.
- The set of all finite [strings](https://en.wikipedia.org/wiki/String_(computer_science) "String (computer science)") over a fixed alphabet ${\displaystyle \Sigma }$ with [concatenation](https://en.wikipedia.org/wiki/Concatenation "Concatenation") of strings as the semigroup operation—called the [free semigroup](https://en.wikipedia.org/wiki/Free_semigroup "Free semigroup") over ${\displaystyle \Sigma }$. With the empty string included, this semigroup becomes the [free monoid](https://en.wikipedia.org/wiki/Free_monoid "Free monoid") over ${\displaystyle \Sigma }$.
- A [probability distribution](https://en.wikipedia.org/wiki/Probability_distribution "Probability distribution") ${\displaystyle F}$ together with all [convolution powers](https://en.wikipedia.org/wiki/Convolution_power "Convolution power") of ${\displaystyle F}$, with convolution as the operation. This is called a convolution semigroup.
- [Transformation semigroups](https://en.wikipedia.org/wiki/Transformation_semigroup "Transformation semigroup") and [monoids](https://en.wikipedia.org/wiki/Transformation_monoid "Transformation monoid").
- The set of [continuous functions](https://en.wikipedia.org/wiki/Continuous_function "Continuous function") from a [topological space](https://en.wikipedia.org/wiki/Topological_space "Topological space") to itself with composition of functions forms a monoid with the [identity function](https://en.wikipedia.org/wiki/Identity_function "Identity function") acting as the identity. More generally, the [endomorphisms](https://en.wikipedia.org/wiki/Endomorphism "Endomorphism") of any object of a [category](https://en.wikipedia.org/wiki/Category_(mathematics) "Category (mathematics)") form a monoid under composition.
- The product of faces of an [arrangement of hyperplanes](https://en.wikipedia.org/wiki/Arrangement_of_hyperplanes "Arrangement of hyperplanes").

## Basic concepts

### Identity and zero

A **[left identity](https://en.wikipedia.org/wiki/Left_identity "Left identity")** of a semigroup ${\displaystyle S}$ (or more generally, [magma](https://en.wikipedia.org/wiki/Magma_(algebra) "Magma (algebra)")) is an element ${\displaystyle e}$ such that for all ${\displaystyle x}$ in ${\displaystyle S}$, ${\displaystyle e\cdot x=x}$. Similarly, a **[right identity](https://en.wikipedia.org/wiki/Right_identity "Right identity")** is an element ${\displaystyle f}$ such that for all ${\displaystyle x}$ in ${\displaystyle S}$, ${\displaystyle x\cdot f=x}$. Left and right identities are both called **one-sided identities**. A semigroup may have one or more left identities but no right identity, and vice versa.

A **two-sided identity** (or just **identity**) is an element that is both a left and right identity. Semigroups with a two-sided identity are called **[monoids](https://en.wikipedia.org/wiki/Monoid "Monoid")**. A semigroup may have at most one two-sided identity. If a semigroup has a two-sided identity, then the two-sided identity is the only one-sided identity in the semigroup. If a semigroup has both a left identity and a right identity, then it has a two-sided identity (which is therefore the unique one-sided identity).

A semigroup ${\displaystyle S}$ without identity may be [embedded](https://en.wikipedia.org/wiki/Embedding "Embedding") in a monoid formed by adjoining an element ${\displaystyle e\notin S}$ to ${\displaystyle S}$ and defining ${\displaystyle e\cdot s=s\cdot e=s}$ for all ${\displaystyle s\in S\cup \{e\}}$.[^5] [^6] The notation ${\displaystyle S^{1}}$ denotes a monoid obtained from ${\displaystyle S}$ by adjoining an identity if necessary (${\displaystyle S^{1}=S}$ for a monoid).[^6]

Similarly, every magma has at most one [absorbing element](https://en.wikipedia.org/wiki/Absorbing_element "Absorbing element"), which in semigroup theory is called a **zero**. Analogous to the above construction, for every semigroup ${\displaystyle S}$, one can define ${\displaystyle S^{0}}$, a semigroup with 0 that embeds ${\displaystyle S}$.

### Subsemigroups and ideals

The semigroup operation induces an operation on the collection of its subsets: given subsets ${\displaystyle A}$ and ${\displaystyle B}$ of a semigroup ${\displaystyle S}$, their product ${\displaystyle A\cdot B}$, written commonly as ${\displaystyle AB}$, is the set ${\displaystyle \{ab\mid a\in A{\text{ and }}b\in B\}}$. (This notion is defined identically as [it is for groups](https://en.wikipedia.org/wiki/Product_of_group_subsets "Product of group subsets").) In terms of this operation, a subset ${\displaystyle A}$ is called

- a **subsemigroup** if ${\displaystyle AA}$ is a subset of ${\displaystyle A}$,
- a **right ideal** if ${\displaystyle AS}$ is a subset of ${\displaystyle A}$, and
- a **left ideal** if ${\displaystyle SA}$ is a subset of ${\displaystyle A}$.

If ${\displaystyle A}$ is both a left ideal and a right ideal then it is called an **ideal** (or a **two-sided ideal**).

If ${\displaystyle S}$ is a semigroup, then the intersection of any collection of subsemigroups of ${\displaystyle S}$ is also a subsemigroup of ${\displaystyle S}$. So the subsemigroups of ${\displaystyle S}$ form a [complete lattice](https://en.wikipedia.org/wiki/Complete_lattice "Complete lattice").

An example of a semigroup with no minimal ideal is the set of positive integers under addition. The minimal ideal of a [commutative](https://en.wikipedia.org/wiki/Commutative "Commutative") semigroup, when it exists, is a group.

[Green's relations](https://en.wikipedia.org/wiki/Green's_relations "Green's relations"), a set of five [equivalence relations](https://en.wikipedia.org/wiki/Equivalence_relation "Equivalence relation") that characterise the elements in terms of the [principal ideals](https://en.wikipedia.org/wiki/Principal_ideal "Principal ideal") they generate, are important tools for analysing the ideals of a semigroup and related notions of structure.

The subset with the property that every element commutes with any other element of the semigroup is called the **[center](https://en.wikipedia.org/wiki/Center_(algebra) "Center (algebra)")** of the semigroup.[^7] The center of a semigroup is actually a subsemigroup.[^8]

### Homomorphisms and congruences

A **semigroup [homomorphism](https://en.wikipedia.org/wiki/Homomorphism "Homomorphism")** is a function that preserves semigroup structure. A function ${\displaystyle f:S\to T}$ between two semigroups is a homomorphism if the equation

${\displaystyle f(ab)=f(a)f(b)}$.

holds for all elements ${\displaystyle a}$, ${\displaystyle b}$ in ${\displaystyle S}$, i.e. the result is the same when performing the semigroup operation after or before applying the map ${\displaystyle f}$.

A semigroup homomorphism between monoids preserves identity if it is a [monoid homomorphism](https://en.wikipedia.org/wiki/Monoid_homomorphism "Monoid homomorphism"). But there are semigroup homomorphisms that are not monoid homomorphisms, e.g. the canonical embedding of a semigroup ${\displaystyle S}$ without identity into ${\displaystyle S^{1}}$. Conditions characterizing monoid homomorphisms are discussed further. Let ${\displaystyle f:S_{0}\to S_{1}}$ be a semigroup homomorphism. The image of ${\displaystyle f}$ is also a semigroup. If ${\displaystyle S_{0}}$ is a monoid with an identity element ${\displaystyle e_{0}}$, then ${\displaystyle f(e_{0})}$ is the identity element in the image of ${\displaystyle f}$. If ${\displaystyle S_{1}}$ is also a monoid with an identity element ${\displaystyle e_{1}}$ and ${\displaystyle e_{1}}$ belongs to the image of ${\displaystyle f}$, then ${\displaystyle f(e_{0})=e_{1}}$, i.e. ${\displaystyle f}$ is a monoid homomorphism. Particularly, if ${\displaystyle f}$ is [surjective](https://en.wikipedia.org/wiki/Surjective "Surjective"), then it is a monoid homomorphism.

Two semigroups ${\displaystyle S}$ and ${\displaystyle T}$ are said to be **[isomorphic](https://en.wikipedia.org/wiki/Isomorphism "Isomorphism")** if there exists a [bijective](https://en.wikipedia.org/wiki/Bijective "Bijective") semigroup homomorphism ${\displaystyle f:S\to T}$. Isomorphic semigroups have the same structure.

A **semigroup congruence** ${\displaystyle \sim }$ is an [equivalence relation](https://en.wikipedia.org/wiki/Equivalence_relation "Equivalence relation") that is compatible with the semigroup operation. That is, a subset ${\displaystyle \sim \,\subseteq S\times S}$ that is an equivalence relation and ${\displaystyle x\sim y}$ and ${\displaystyle u\sim v}$ implies ${\displaystyle xu\sim yv}$ for every ${\displaystyle x,y,u,v}$ in ${\displaystyle S}$. Like any equivalence relation, a semigroup congruence ${\displaystyle \sim }$ induces [congruence classes](https://en.wikipedia.org/wiki/Equivalence_class "Equivalence class")

${\displaystyle [a]=\{x\in S\mid x\sim a\}}$

and the semigroup operation induces a binary operation ${\displaystyle \circ }$ on the congruence classes:

${\displaystyle [u]\circ [v]=[uv]}$.

Because ${\displaystyle \sim }$ is a congruence, the set of all congruence classes of ${\displaystyle \sim }$ forms a semigroup with ${\displaystyle \circ }$, called the **quotient semigroup** or **factor semigroup**, and denoted ${\displaystyle S/\!\sim }$. The mapping ${\displaystyle x\mapsto [x]}$ is a semigroup homomorphism, called the **quotient map**, **canonical [surjection](https://en.wikipedia.org/wiki/Surjection "Surjection")** or **projection**; if ${\displaystyle S}$ is a monoid then quotient semigroup is a monoid with identity ${\displaystyle [1]}$. Conversely, the [kernel](https://en.wikipedia.org/wiki/Kernel_(set_theory) "Kernel (set theory)") of any semigroup homomorphism is a semigroup congruence. These results are nothing more than a particularization of the [first isomorphism theorem in universal algebra](https://en.wikipedia.org/wiki/Isomorphism_theorems#First_Isomorphism_Theorem_4 "Isomorphism theorems"). Congruence classes and factor monoids are the objects of study in [string rewriting systems](https://en.wikipedia.org/wiki/String_rewriting_system "String rewriting system").

A **nuclear congruence** on ${\displaystyle S}$ is one that is the kernel of an endomorphism of ${\displaystyle S}$.[^9]

A semigroup ${\displaystyle S}$ satisfies the **maximal condition on congruences** if any family of congruences on ${\displaystyle S}$, ordered by inclusion, has a maximal element. By [Zorn's lemma](https://en.wikipedia.org/wiki/Zorn's_lemma "Zorn's lemma"), this is equivalent to saying that the [ascending chain condition](https://en.wikipedia.org/wiki/Ascending_chain_condition "Ascending chain condition") holds: there is no infinite strictly ascending chain of congruences on ${\displaystyle S}$.[^10]

Every ideal ${\displaystyle I}$ of a semigroup induces a factor semigroup, the [Rees factor semigroup](https://en.wikipedia.org/wiki/Rees_factor_semigroup "Rees factor semigroup"), via the congruence ${\displaystyle \rho }$ defined by ${\displaystyle x\rho y}$ if either ${\displaystyle x=y}$, or both ${\displaystyle x}$ and ${\displaystyle y}$ are in ${\displaystyle I}$.

### Quotients and divisions

The following notions [^11] introduce the idea that a semigroup is contained in another one.

A semigroup *T* is a quotient of a semigroup *S* if there is a surjective semigroup morphism from *S* to *T*. For example, (**Z** /2 **Z**, +) is a quotient of (**Z** /4 **Z**, +), using the morphism consisting of taking the remainder modulo 2 of an integer.

A semigroup *T* divides a semigroup *S*, denoted *T* ≼ *S* if *T* is a quotient of a subsemigroup *S*. In particular, subsemigroups of *S* divides *T*, while it is not necessarily the case that there are a quotient of *S*.

Both of those relations are transitive.

## Structure of semigroups

For any subset *A* of *S* there is a smallest subsemigroup *T* of *S* that contains *A*, and we say that *A* **generates** *T*. A single element *x* of *S* generates the subsemigroup { *x* <sup><i>n</i></sup> | *n* ∈ **Z** <sup>+</sup> }. If this is finite, then *x* is said to be of **finite order**, otherwise it is of **infinite order**. A semigroup is said to be **periodic** if all of its elements are of finite order. A semigroup generated by a single element is said to be [monogenic](https://en.wikipedia.org/wiki/Monogenic_semigroup "Monogenic semigroup") (or [cyclic](https://en.wikipedia.org/wiki/Cyclic_semigroup "Cyclic semigroup")). If a monogenic semigroup is infinite then it is isomorphic to the semigroup of positive [integers](https://en.wikipedia.org/wiki/Integer "Integer") with the operation of addition. If it is finite and nonempty, then it must contain at least one [idempotent](https://en.wikipedia.org/wiki/Idempotent "Idempotent"). It follows that every nonempty periodic semigroup has at least one idempotent.

A subsemigroup that is also a group is called a **[subgroup](https://en.wikipedia.org/wiki/Subgroup "Subgroup")**. There is a close relationship between the subgroups of a semigroup and its idempotents. Each subgroup contains exactly one idempotent, namely the identity element of the subgroup. For each idempotent *e* of the semigroup there is a unique maximal subgroup containing *e*. Each maximal subgroup arises in this way, so there is a one-to-one correspondence between idempotents and maximal subgroups. Here the term *[maximal subgroup](https://en.wikipedia.org/wiki/Maximal_subgroup "Maximal subgroup")* differs from its standard use in group theory.

More can often be said when the order is finite. For example, every nonempty finite semigroup is periodic, and has a minimal [ideal](https://en.wikipedia.org/wiki/Ideal_(ring_theory) "Ideal (ring theory)") and at least one idempotent. The number of finite semigroups of a given size (greater than 1) is (obviously) larger than the number of groups of the same size. For example, of the sixteen possible "multiplication tables" for a set of two elements { *a*, *b* }, eight form semigroups [^2] whereas only four of these are monoids and only two form groups. For more on the structure of finite semigroups, see *[Krohn–Rhodes theory](https://en.wikipedia.org/wiki/Krohn%E2%80%93Rhodes_theory "Krohn–Rhodes theory")*.

## Special classes of semigroups

- A [monoid](https://en.wikipedia.org/wiki/Monoid "Monoid") is a semigroup with an [identity element](https://en.wikipedia.org/wiki/Identity_element "Identity element").
- A [group](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)") is a monoid in which every element has an [inverse element](https://en.wikipedia.org/wiki/Inverse_element "Inverse element").
- A subsemigroup is a [subset](https://en.wikipedia.org/wiki/Subset "Subset") of a semigroup that is closed under the semigroup operation.
- A [cancellative semigroup](https://en.wikipedia.org/wiki/Cancellative_semigroup "Cancellative semigroup") is one having the [cancellation property](https://en.wikipedia.org/wiki/Cancellation_property "Cancellation property"):[^12] *a* · *b* = *a* · *c* implies *b* = *c* and similarly for *b* · *a* = *c* · *a*. Every group is a cancellative semigroup, and every finite cancellative semigroup is a group.
- A [band](https://en.wikipedia.org/wiki/Band_(algebra) "Band (algebra)") is a semigroup whose operation is [idempotent](https://en.wikipedia.org/wiki/Idempotent "Idempotent").
- A [semilattice](https://en.wikipedia.org/wiki/Semilattice "Semilattice") is a semigroup whose operation is idempotent and [commutative](https://en.wikipedia.org/wiki/Commutativity "Commutativity").
- [0-simple](https://en.wikipedia.org/wiki/0-simple "0-simple") semigroups.
- [Transformation semigroups](https://en.wikipedia.org/wiki/Transformation_semigroup "Transformation semigroup"): any finite semigroup *S* can be represented by transformations of a (state-) set *Q* of at most | *S* | + 1 states. Each element *x* of *S* then maps *Q* into itself *x*: *Q* → *Q* and sequence *xy* is defined by *q* (*xy*) = (*qx*) *y* for each *q* in *Q*. Sequencing clearly is an associative operation, here equivalent to [function composition](https://en.wikipedia.org/wiki/Function_composition "Function composition"). This representation is basic for any [automaton](https://en.wikipedia.org/wiki/Automaton "Automaton") or [finite-state machine](https://en.wikipedia.org/wiki/Finite-state_machine "Finite-state machine") (FSM).
- The [bicyclic semigroup](https://en.wikipedia.org/wiki/Bicyclic_semigroup "Bicyclic semigroup") is in fact a monoid, which can be described as the [free semigroup](https://en.wikipedia.org/wiki/Free_semigroup "Free semigroup") on two generators *p* and *q*, under the relation *pq* = 1.
- [C <sub>0</sub> -semigroups](https://en.wikipedia.org/wiki/C0-semigroup "C0-semigroup").
- [Regular semigroups](https://en.wikipedia.org/wiki/Regular_semigroup "Regular semigroup"). Every element *x* has at least one inverse *y* that satisfies *xyx* = *x* and *yxy* = *y*; the elements *x* and *y* are sometimes called "mutually inverse".
- [Inverse semigroups](https://en.wikipedia.org/wiki/Inverse_semigroup "Inverse semigroup") are regular semigroups where every element has exactly one inverse. Alternatively, a regular semigroup is inverse if and only if any two idempotents commute.
- Affine semigroup: a semigroup that is isomorphic to a finitely-generated subsemigroup of Z <sup>d</sup>. These semigroups have applications to [commutative algebra](https://en.wikipedia.org/wiki/Commutative_algebra "Commutative algebra").

## Structure theorem for commutative semigroups

There is a structure theorem for commutative semigroups in terms of [semilattices](https://en.wikipedia.org/wiki/Semilattice "Semilattice").[^13] A semilattice (or more precisely a meet-semilattice) (*L*, ≤) is a [partially ordered set](https://en.wikipedia.org/wiki/Partially_ordered_set "Partially ordered set") where every pair of elements *a*, *b* ∈ *L* has a [greatest lower bound](https://en.wikipedia.org/wiki/Greatest_lower_bound "Greatest lower bound"), denoted *a* ∧ *b*. The operation ∧ makes *L* into a semigroup that satisfies the additional [idempotence](https://en.wikipedia.org/wiki/Idempotence "Idempotence") law *a* ∧ *a* = *a*.

Given a homomorphism *f*: *S* → *L* from an arbitrary semigroup to a semilattice, each inverse image *S* <sub><i>a</i></sub> = *f* <sup>−1</sup> { *a* } is a (possibly empty) semigroup. Moreover, *S* becomes **graded** by *L*, in the sense that *S* <sub><i>a</i></sub> *S* <sub><i>b</i></sub> ⊆ *S* <sub><i>a</i> ∧ <i>b</i></sub>.

If *f* is onto, the semilattice *L* is isomorphic to the [quotient](https://en.wikipedia.org/wiki/Quotient "Quotient") of *S* by the equivalence relation ~ such that *x* ~ *y* if and only if *f* (*x*) = *f* (*y*). This equivalence relation is a semigroup congruence, as defined above.

Whenever we take the quotient of a commutative semigroup by a congruence, we get another commutative semigroup. The structure theorem says that for any commutative semigroup *S*, there is a finest congruence ~ such that the quotient of *S* by this equivalence relation is a semilattice. Denoting this semilattice by *L*, we get a homomorphism *f* from *S* onto *L*. As mentioned, *S* becomes graded by this semilattice.

Furthermore, the components *S* <sub><i>a</i></sub> are all [Archimedean semigroups](https://en.wikipedia.org/wiki/Special_classes_of_semigroups "Special classes of semigroups"). An Archimedean semigroup is one where given any pair of elements *x*, *y* , there exists an element *z* and *n* > 0 such that *x* <sup><i>n</i></sup> = *yz*.

The Archimedean property follows immediately from the ordering in the semilattice *L*, since with this ordering we have *f* (*x*) ≤ *f* (*y*) if and only if *x* <sup><i>n</i></sup> = *yz* for some *z* and *n* > 0.

## Group of fractions

The **group of fractions** or **group completion** of a semigroup *S* is the [group](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)") *G* = *G* (*S*) generated by the elements of *S* as generators and all equations *xy* = *z* that hold true in *S* as [relations](https://en.wikipedia.org/wiki/Presentation_of_a_group "Presentation of a group").[^14] There is an obvious semigroup homomorphism *j*: *S* → *G* (*S*) that sends each element of *S* to the corresponding generator. This has a [universal property](https://en.wikipedia.org/wiki/Universal_property "Universal property") for morphisms from *S* to a group:[^15] given any group *H* and any semigroup homomorphism *k*: *S* → *H*, there exists a unique [group homomorphism](https://en.wikipedia.org/wiki/Group_homomorphism "Group homomorphism") *f*: *G* → *H* with *k* = *fj*. We may think of *G* as the "most general" group that contains a homomorphic image of *S*.

An important question is to characterize those semigroups for which this map is an embedding. This need not always be the case: for example, take *S* to be the semigroup of subsets of some set *X* with [set-theoretic intersection](https://en.wikipedia.org/wiki/Set-theoretic_intersection "Set-theoretic intersection") as the binary operation (this is an example of a semilattice). Since *A*.*A* = *A* holds for all elements of *S*, this must be true for all generators of *G* (*S*) as well, which is therefore the [trivial group](https://en.wikipedia.org/wiki/Trivial_group "Trivial group"). It is clearly necessary for embeddability that *S* have the [cancellation property](https://en.wikipedia.org/wiki/Cancellation_property "Cancellation property"). When *S* is commutative this condition is also sufficient,[^16] and the group of fractions can be constructed as the [Grothendieck group](https://en.wikipedia.org/wiki/Grothendieck_group "Grothendieck group") of the semigroup, or via a minor variant of the standard construction of the [field of fractions](https://en.wikipedia.org/wiki/Field_of_fractions "Field of fractions") of an integral domain.[^17] The problem for non-commutative semigroups can be traced to the first substantial paper on semigroups.[^18] [^19] [Anatoly Maltsev](https://en.wikipedia.org/wiki/Anatoly_Maltsev "Anatoly Maltsev") gave necessary and sufficient conditions for embeddability in 1937.[^20]

## Semigroup methods in partial differential equations

Semigroup theory can be used to study some problems in the field of [partial differential equations](https://en.wikipedia.org/wiki/Partial_differential_equations "Partial differential equations"). Roughly speaking, the semigroup approach is to regard a time-dependent partial differential equation as an [ordinary differential equation](https://en.wikipedia.org/wiki/Ordinary_differential_equation "Ordinary differential equation") on a function space. For example, consider the following initial/boundary value problem for the [heat equation](https://en.wikipedia.org/wiki/Heat_equation "Heat equation") on the spatial [interval](https://en.wikipedia.org/wiki/Interval_(mathematics) "Interval (mathematics)") (0, 1) ⊂ **R** and times *t* ≥ 0:

${\displaystyle {\begin{cases}\partial _{t}u(t,x)=\partial _{x}^{2}u(t,x),&x\in (0,1),t>0;\\u(t,x)=0,&x\in \{0,1\},t>0;\\u(t,x)=u_{0}(x),&x\in (0,1),t=0.\end{cases}}}$

Let *X* = *L* <sup>2</sup> ((0, 1) **R**) be the [*L* <sup><i>p</i></sup> space](https://en.wikipedia.org/wiki/Lp_space "Lp space") of square-integrable real-valued functions with domain the interval (0, 1) and let *A* be the second-derivative operator with [domain](https://en.wikipedia.org/wiki/Domain_of_a_function "Domain of a function")

${\displaystyle D(A)={\big \{}u\in H^{2}((0,1);\mathbf {R} ){\big |}u(0)=u(1)=0{\big \}},}$

where ${\displaystyle H^{2}}$ is a [Sobolev space](https://en.wikipedia.org/wiki/Sobolev_space "Sobolev space"). Then the above initial/boundary value problem can be interpreted as an initial value problem for an ordinary differential equation on the space *X*:

${\displaystyle {\begin{cases}{\dot {u}}(t)=Au(t);\\u(0)=u_{0}.\end{cases}}}$

On an heuristic level, the solution to this problem "ought" to be

$$
{\displaystyle u(t)=\exp(tA)u_{0}.}
$$

 However, for a rigorous treatment, a meaning must be given to the [exponential](https://en.wikipedia.org/wiki/Exponentiation "Exponentiation") of *tA*. As a function of *t*, exp(*tA*) is a semigroup of operators from *X* to itself, taking the initial state *u* <sub>0</sub> at time *t* = 0 to the state *u* (*t*) = exp(*tA*) *u* <sub>0</sub> at time *t*. The operator *A* is said to be the [infinitesimal generator](https://en.wikipedia.org/wiki/C0_semigroup#Infinitesimal_generator "C0 semigroup") of the semigroup.

## History

The study of semigroups trailed behind that of other algebraic structures with more complex axioms such as [groups](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)") or [rings](https://en.wikipedia.org/wiki/Ring_(algebra) "Ring (algebra)"). A number of sources [^21] [^22] attribute the first use of the term (in French) to J.-A. de Séguier in *Élements de la Théorie des Groupes Abstraits* (Elements of the Theory of Abstract Groups) in 1904. The term is used in English in 1908 in Harold Hinton's *Theory of Groups of Finite Order*.

[Anton Sushkevich](https://en.wikipedia.org/wiki/Anton_Sushkevich "Anton Sushkevich") obtained the first non-trivial results about semigroups. His 1928 paper "Über die endlichen Gruppen ohne das Gesetz der eindeutigen Umkehrbarkeit" ("On finite groups without the rule of unique invertibility") determined the structure of finite [simple semigroups](https://en.wikipedia.org/wiki/Simple_semigroup "Simple semigroup") and showed that the minimal ideal (or [Green's relations](https://en.wikipedia.org/wiki/Green's_relations "Green's relations") J-class) of a finite semigroup is simple.[^22] From that point on, the foundations of semigroup theory were further laid by [David Rees](https://en.wikipedia.org/wiki/David_Rees_(mathematician) "David Rees (mathematician)"), [James Alexander Green](https://en.wikipedia.org/wiki/James_Alexander_Green "James Alexander Green"), [Evgenii Sergeevich Lyapin](https://en.wikipedia.org/wiki/Evgenii_Sergeevich_Lyapin?action=edit&redlink=1 "Evgenii Sergeevich Lyapin (page does not exist)"), [Alfred H. Clifford](https://en.wikipedia.org/wiki/Alfred_H._Clifford "Alfred H. Clifford") and [Gordon Preston](https://en.wikipedia.org/wiki/Gordon_Preston "Gordon Preston"). The latter two published a two-volume monograph on semigroup theory in 1961 and 1967 respectively. In 1970, a new periodical called *[Semigroup Forum](https://en.wikipedia.org/wiki/Semigroup_Forum "Semigroup Forum")* (currently published by [Springer Verlag](https://en.wikipedia.org/wiki/Springer_Verlag "Springer Verlag")) became one of the few mathematical journals devoted entirely to semigroup theory.

The [representation theory](https://en.wikipedia.org/wiki/Representation_theory "Representation theory") of semigroups was developed in 1963 by [Boris Schein](https://en.wikipedia.org/wiki/Boris_Schein "Boris Schein") using [binary relations](https://en.wikipedia.org/wiki/Binary_relation "Binary relation") on a set *A* and [composition of relations](https://en.wikipedia.org/wiki/Composition_of_relations "Composition of relations") for the semigroup product.[^23] At an algebraic conference in 1972 Schein surveyed the literature on B <sub><i>A</i></sub>, the semigroup of relations on *A*.[^24] In 1997 Schein and [Ralph McKenzie](https://en.wikipedia.org/wiki/Ralph_McKenzie "Ralph McKenzie") proved that every semigroup is isomorphic to a transitive semigroup of binary relations.[^25]

In recent years researchers in the field have become more specialized with dedicated monographs appearing on important classes of semigroups, like [inverse semigroups](https://en.wikipedia.org/wiki/Inverse_semigroup "Inverse semigroup"), as well as monographs focusing on applications in [algebraic automata theory](https://en.wikipedia.org/wiki/Algebraic_automata_theory?action=edit&redlink=1 "Algebraic automata theory (page does not exist)"), particularly for finite automata, and also in [functional analysis](https://en.wikipedia.org/wiki/Functional_analysis "Functional analysis").

## Generalizations

|  | [Total](https://en.wikipedia.org/wiki/Total_function "Total function") | [Associative](https://en.wikipedia.org/wiki/Associative_property "Associative property") | [Identity](https://en.wikipedia.org/wiki/Identity_element "Identity element") | [Divisible](https://en.wikipedia.org/wiki/Quasigroup "Quasigroup") |
| --- | --- | --- | --- | --- |
| [Partial magma](https://en.wikipedia.org/wiki/Partial_groupoid "Partial groupoid") | Unneeded | Unneeded | Unneeded | Unneeded |
| [Semigroupoid](https://en.wikipedia.org/wiki/Semigroupoid "Semigroupoid") | Unneeded | Required | Unneeded | Unneeded |
| [Small category](https://en.wikipedia.org/wiki/Category_(mathematics) "Category (mathematics)") | Unneeded | Required | Required | Unneeded |
| [Groupoid](https://en.wikipedia.org/wiki/Groupoid "Groupoid") | Unneeded | Required | Required | Required |
| [Magma](https://en.wikipedia.org/wiki/Magma_(algebra) "Magma (algebra)") | Required | Unneeded | Unneeded | Unneeded |
| [Quasigroup](https://en.wikipedia.org/wiki/Quasigroup "Quasigroup") | Required | Unneeded | Unneeded | Required |
| [Unital magma](https://en.wikipedia.org/wiki/Unital_magma "Unital magma") | Required | Unneeded | Required | Unneeded |
| [Loop](https://en.wikipedia.org/wiki/Loop_(algebra) "Loop (algebra)") | Required | Unneeded | Required | Required |
| [Semigroup](https://en.wikipedia.org/wiki/Semigroup) | Required | Required | Unneeded | Unneeded |
| Associative [quasigroup](https://en.wikipedia.org/wiki/Quasigroup "Quasigroup") | Required | Required | Unneeded | Required |
| [Monoid](https://en.wikipedia.org/wiki/Monoid "Monoid") | Required | Required | Required | Unneeded |
| [Group](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)") | Required | Required | Required | Required |

If the associativity axiom of a semigroup is dropped, the result is a [magma](https://en.wikipedia.org/wiki/Magma_(mathematics) "Magma (mathematics)"), which is nothing more than a set *M* equipped with a [binary operation](https://en.wikipedia.org/wiki/Binary_operation "Binary operation") that is closed *M* × *M* → *M*.

Generalizing in a different direction, an ***n* -ary semigroup** (also ***n* -semigroup**, **polyadic semigroup** or **multiary semigroup**) is a generalization of a semigroup to a set *G* with a [*n* -ary operation](https://en.wikipedia.org/wiki/Arity "Arity") instead of a binary operation.[^26] The associative law is generalized as follows: ternary associativity is (*abc*) *de* = *a* (*bcd*) *e* = *ab* (*cde*), i.e. the string *abcde* with any three adjacent elements bracketed. *n* -ary associativity is a string of length *n* + (*n* − 1) with any *n* adjacent elements bracketed. A 2-ary semigroup is just a semigroup. Further axioms lead to an [*n* -ary group](https://en.wikipedia.org/wiki/N-ary_group "N-ary group").

A third generalization is the [semigroupoid](https://en.wikipedia.org/wiki/Semigroupoid "Semigroupoid"), in which the requirement that the binary relation be total is lifted. As categories generalize monoids in the same way, a semigroupoid behaves much like a category but lacks identities.

Infinitary generalizations of commutative semigroups have sometimes been considered by various authors.[^3]

[^1]: The closure axiom is implied by the definition of a binary operation on a set. Some authors thus omit it and specify three axioms for a group and only one axiom (associativity) for a semigroup.

[^2]: Namely: the trivial semigroup in which (for all *x* and *y*) *xy* = *a* and its counterpart in which *xy* = *b*, the semigroups based on multiplication modulo 2 (choosing *a* or *b* as the identity element 1), the groups equivalent to addition modulo 2 (choosing *a* or *b* to be the identity element 0), and the semigroups in which the elements are either both left identities or both right identities.

[^3]: See references in Udo Hebisch and Hanns Joachim Weinert, *Semirings and Semifields*, in particular, Section 10, *Semirings with infinite sums*, in [M. Hazewinkel](https://en.wikipedia.org/wiki/Michiel_Hazewinkel "Michiel Hazewinkel"), Handbook of Algebra, Vol. 1, Elsevier, 1996. Notice that in this context the authors use the term *semimodule* in place of *semigroup*.

[^4]: [Feller 1971](#CITEREFFeller1971)

[^5]: [Jacobson 2009](#CITEREFJacobson2009), p. 30, ex. 5

[^6]: [Lawson 1998](#CITEREFLawson1998), p. [20](https://books.google.com/books?id=_F78nQEACAAJ&pg=PA20&dq=%22adjoining+an+identity%22)

[^7]: Kilp, Mati; Knauer, U.; Mikhalev, Aleksandr V. (2000). [*Monoids, Acts, and Categories: With Applications to Wreath Products and Graphs: a Handbook for Students and Researchers*](https://books.google.com/books?id=4gPhmmW-EGcC&pg=PA25). Walter de Gruyter. p. 25. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-3-11-015248-7](https://en.wikipedia.org/wiki/Special:BookSources/978-3-11-015248-7 "Special:BookSources/978-3-11-015248-7"). [Zbl](https://en.wikipedia.org/wiki/Zbl_(identifier) "Zbl (identifier)") [0945.20036](https://zbmath.org/?format=complete&q=an:0945.20036).

[^8]: Li͡apin, E. S. (1968). [*Semigroups*](https://books.google.com/books?id=G8pWKPp4tKwC&pg=PA96). American Mathematical Soc. p. 96. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-8218-8641-0](https://en.wikipedia.org/wiki/Special:BookSources/978-0-8218-8641-0 "Special:BookSources/978-0-8218-8641-0").

[^9]: [Lothaire 2011](#CITEREFLothaire2011), p. 463

[^10]: [Lothaire 2011](#CITEREFLothaire2011), p. 465

[^11]: Pin, Jean-Éric (November 30, 2016). [*Mathematical Foundations of Automata Theory*](http://www.liafa.jussieu.fr/~jep/PDF/MPRI/MPRI.pdf) (PDF). p. 19.

[^12]: [Clifford & Preston 2010](#CITEREFCliffordPreston2010), p. 3

[^13]: [Grillet 2001](#CITEREFGrillet2001)

[^14]: Farb, B. (2006). *Problems on mapping class groups and related topics*. Amer. Math. Soc. p. 357. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-8218-3838-9](https://en.wikipedia.org/wiki/Special:BookSources/978-0-8218-3838-9 "Special:BookSources/978-0-8218-3838-9").

[^15]: Auslander, M.; Buchsbaum, D. A. (1974). *Groups, rings, modules*. Harper & Row. p. 50. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-06-040387-4](https://en.wikipedia.org/wiki/Special:BookSources/978-0-06-040387-4 "Special:BookSources/978-0-06-040387-4").

[^16]: [Clifford & Preston 1961](#CITEREFCliffordPreston1961), p. 34

[^17]: [Cain 2012](#CITEREFCain2012), Theorem 6.1.

[^18]: [Suschkewitsch 1928](#CITEREFSuschkewitsch1928)

[^19]: [Preston, G. B.](https://en.wikipedia.org/wiki/Gordon_Preston "Gordon Preston") (1990). [*Personal reminiscences of the early history of semigroups*](https://web.archive.org/web/20090109045100/http://www.gap-system.org/~history/Extras/Preston_semigroups.html). Archived from [the original](http://www.gap-system.org/~history/Extras/Preston_semigroups.html) on 2009-01-09. Retrieved 2009-05-12.

[^20]: [Maltsev, A.](https://en.wikipedia.org/wiki/Anatoly_Maltsev "Anatoly Maltsev") (1937). "On the immersion of an algebraic ring into a field". *Math. Annalen*. **113**: 686–691. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1007/BF01571659](https://doi.org/10.1007%2FBF01571659). [S2CID](https://en.wikipedia.org/wiki/S2CID_(identifier) "S2CID (identifier)") [122295935](https://api.semanticscholar.org/CorpusID:122295935).

[^21]: ["Earliest Known Uses of Some of the Words of Mathematics"](http://jeff560.tripod.com/s.html).

[^22]: ["An account of Suschkewitsch's paper by Christopher Hollings"](https://www.webcitation.org/5kmeaTTMB?url=http://uk.geocities.com/cdhollings/suschkewitsch3.pdf) (PDF). Archived from [the original](http://uk.geocities.com/cdhollings/suschkewitsch3.pdf) (PDF) on 2009-10-25.

[^23]: B. M. Schein (1963) "Representations of semigroups by means of binary relations" (Russian), [Matematicheskii Sbornik](https://en.wikipedia.org/wiki/Matematicheskii_Sbornik "Matematicheskii Sbornik") 60: 292–303 [MR](https://en.wikipedia.org/wiki/MR_(identifier) "MR (identifier)") [0153760](https://mathscinet.ams.org/mathscinet-getitem?mr=0153760)

[^24]: B. M. Schein (1972) *Miniconference on semigroup Theory*, [MR](https://en.wikipedia.org/wiki/MR_(identifier) "MR (identifier)") [0401970](https://mathscinet.ams.org/mathscinet-getitem?mr=0401970)

[^25]: B. M. Schein & R. McKenzie (1997) "Every semigroup is isomorphic to a transitive semigroup of binary relations", [Transactions of the American Mathematical Society](https://en.wikipedia.org/wiki/Transactions_of_the_American_Mathematical_Society "Transactions of the American Mathematical Society") 349(1): 271–85 [MR](https://en.wikipedia.org/wiki/MR_(identifier) "MR (identifier)") [1370647](https://mathscinet.ams.org/mathscinet-getitem?mr=1370647)

[^26]: Dudek, W.A. (2001). ["On some old problems in *n* -ary groups"](https://web.archive.org/web/20090714003319/http://www.quasigroups.eu/contents/contents8.php?m=trzeci). *Quasigroups and Related Systems*. **8**: 15–36. Archived from [the original](http://www.quasigroups.eu/contents/contents8.php?m=trzeci) on 2009-07-14.
