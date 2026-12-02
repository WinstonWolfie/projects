---
title: "Power set"
source: "https://en.wikipedia.org/wiki/Power_set"
author:
  - "[[Wikipedia]]"
published: 2001-07-16
created: 2026-10-02
description:
tags:
  - "clippings"
---
{% raw %}

In [mathematics](https://en.wikipedia.org/wiki/Mathematics "Mathematics"), the **power set** (or **powerset**) of a [set](https://en.wikipedia.org/wiki/Set_(mathematics) "Set (mathematics)") S is [[power set]].[^2] In [axiomatic set theory](https://en.wikipedia.org/wiki/Axiomatic_set_theory "Axiomatic set theory") (as developed, for example, in the [ZFC](https://en.wikipedia.org/wiki/ZFC "ZFC") axioms), the existence of the power set of any set is [postulated](https://en.wikipedia.org/wiki/Postulated "Postulated") by the [axiom of power set](https://en.wikipedia.org/wiki/Axiom_of_power_set "Axiom of power set").[^3] The powerset of S is variously denoted as P(*S*), 𝒫(*S*), *P* (*S*), ${\displaystyle \mathbb {P} (S)},$ or 2 <sup><i>S</i></sup>.[^1] Any subset of P(*S*) is called a *[family of sets](https://en.wikipedia.org/wiki/Family_of_sets "Family of sets")* over S.

## Example

If S is the set { *x*, *y*, *z* }, then all the subsets of S are

- {} (the [empty set](https://en.wikipedia.org/wiki/Empty_set "Empty set"), also denoted ${\displaystyle \varnothing }$ or ${\displaystyle \emptyset }$)
- { *x* }
- { *y* }
- { *z* }
- { *x*, *y* }
- { *x*, *z* }
- { *y*, *z* }
- { *x*, *y*, *z* }

and hence the power set of S is {{}, { *x* }, { *y* }, { *z* }, { *x*, *y* }, { *x*, *z* }, { *y*, *z* }, { *x*, *y*, *z* }}.[^4]

## Properties

If *S* is a finite set with the [cardinality](https://en.wikipedia.org/wiki/Cardinality "Cardinality") | *S* | = *n* (i.e., the number of all elements in the set *S* is *n*), then the number of all the subsets of *S* is |P(*S*)| = 2 <sup><i>n</i></sup>. This fact, as well as the reason for the notation 2 <sup><i>S</i></sup> denoting the power set P(*S*), are demonstrated below.

An [indicator function](https://en.wikipedia.org/wiki/Indicator_function "Indicator function") or a characteristic function of a subset *A* of a set *S* with the cardinality | *S* | = *n* is a function from *S* to the two-element set {0, 1}, denoted as *I* <sub><i>A</i></sub>: *S* → {0, 1}, and it indicates whether an element of *S* belongs to *A* or not; If *x* in *S* belongs to *A*, then *I* <sub><i>A</i></sub> (*x*) = 1, and 0 otherwise. Each subset *A* of *S* is identified by or equivalent to the indicator function *I* <sub><i>A</i></sub>, and {0,1} <sup><i>S</i></sup> as the set of all the functions from *S* to {0, 1} consists of all the indicator functions of all the subsets of *S*. In other words, {0, 1} <sup><i>S</i></sup> is equivalent or [bijective](https://en.wikipedia.org/wiki/Bijection "Bijection") to the power set P(*S*). Since each element in *S* corresponds to either 0 or 1 under any function in {0, 1} <sup><i>S</i></sup>, the number of all the functions in {0, 1} <sup><i>S</i></sup> is 2 <sup><i>n</i></sup>. Since the number 2 can be defined as {0, 1} (see, for example, [von Neumann ordinals](https://en.wikipedia.org/wiki/Von_Neumann_ordinals "Von Neumann ordinals")), the P(*S*) is also denoted as 2 <sup><i>S</i></sup>. Obviously |2 <sup><i>S</i></sup> | = 2 <sup>| <i>S</i> |</sup> holds. Generally speaking, *X* <sup><i>Y</i></sup> is the set of all functions from *Y* to *X* and | *X* <sup><i>Y</i></sup> | = | *X* | <sup>| <i>Y</i> |</sup>.

[Cantor's diagonal argument](https://en.wikipedia.org/wiki/Cantor's_diagonal_argument#General_sets "Cantor's diagonal argument") shows that the power set of a set (whether infinite or not) always has strictly higher [cardinality](https://en.wikipedia.org/wiki/Cardinality "Cardinality") than the set itself (or informally, the power set must be larger than the original set). In particular, [Cantor's theorem](https://en.wikipedia.org/wiki/Cantor's_theorem "Cantor's theorem") shows that the power set of a [countably infinite](https://en.wikipedia.org/wiki/Countable_set "Countable set") set is [uncountably](https://en.wikipedia.org/wiki/Uncountable "Uncountable") infinite. The power set of the set of [natural numbers](https://en.wikipedia.org/wiki/Natural_number "Natural number") can be put in a [one-to-one correspondence](https://en.wikipedia.org/wiki/Bijection "Bijection") with the set of [real numbers](https://en.wikipedia.org/wiki/Real_number "Real number") (see [Cardinality of the continuum](https://en.wikipedia.org/wiki/Cardinality_of_the_continuum "Cardinality of the continuum")).

The power set of a set *S*, together with the operations of [union](https://en.wikipedia.org/wiki/Union_(set_theory) "Union (set theory)"), [intersection](https://en.wikipedia.org/wiki/Intersection_(set_theory) "Intersection (set theory)") and [complement](https://en.wikipedia.org/wiki/Complement_(set_theory) "Complement (set theory)"), is a [σ-algebra](https://en.wikipedia.org/wiki/%CE%A3-algebra "Σ-algebra") over *S* and can be viewed as the prototypical example of a [Boolean algebra](https://en.wikipedia.org/wiki/Boolean_algebra_(structure) "Boolean algebra (structure)"). In fact, one can show that any *finite* Boolean algebra is [isomorphic](https://en.wikipedia.org/wiki/Isomorphic "Isomorphic") to the Boolean algebra of the power set of a finite set. For *infinite* Boolean algebras, this is no longer true, but every infinite Boolean algebra can be represented as a [subalgebra](https://en.wikipedia.org/wiki/Subalgebra "Subalgebra") of a power set Boolean algebra (see [Stone's representation theorem](https://en.wikipedia.org/wiki/Stone's_representation_theorem "Stone's representation theorem")).

The power set of a set *S* forms an [abelian group](https://en.wikipedia.org/wiki/Abelian_group "Abelian group") when it is considered with the operation of [symmetric difference](https://en.wikipedia.org/wiki/Symmetric_difference "Symmetric difference") (with the empty set as the identity element and each set being its own inverse), and a [commutative](https://en.wikipedia.org/wiki/Commutative "Commutative") [monoid](https://en.wikipedia.org/wiki/Monoid "Monoid") when considered with the operation of intersection (with the entire set *S* as the identity element). It can hence be shown, by proving the [distributive laws](https://en.wikipedia.org/wiki/Distributive_property "Distributive property"), that the power set considered together with both of these operations forms a [Boolean ring](https://en.wikipedia.org/wiki/Boolean_ring "Boolean ring").

## Representing subsets as functions

In [set theory](https://en.wikipedia.org/wiki/Set_theory "Set theory"), [*X* <sup><i>Y</i></sup>](https://en.wikipedia.org/wiki/Function_(mathematics)#Function_space "Function (mathematics)") is the notation representing the set of all [functions](https://en.wikipedia.org/wiki/Function_(mathematics) "Function (mathematics)") from Y to X. As "2" can be defined as {0, 1} (see, for example, [von Neumann ordinals](https://en.wikipedia.org/wiki/Von_Neumann_ordinals "Von Neumann ordinals")), 2 <sup><i>S</i></sup> (i.e., {0, 1} <sup><i>S</i></sup>) is the set of all [functions](https://en.wikipedia.org/wiki/Function_(mathematics) "Function (mathematics)") from *S* to {0, 1}. As [shown above](#Properties), 2 <sup><i>S</i></sup> and the power set of *S*, P(*S*), are considered identical set-theoretically.

This equivalence can be applied to the example [above](#Example), in which *S* = { *x*, *y*, *z* }, to get the [isomorphism](https://en.wikipedia.org/wiki/Isomorphism "Isomorphism") with the binary representations of numbers from 0 to 2 <sup><i>n</i></sup> − 1, with n being the number of elements in the set *S* or | *S* | = *n*. First, the enumerated set { (*x*, 1), (*y*, 2), (*z*, 3) } is defined in which the number in each ordered pair represents the position of the paired element of *S* in a sequence of binary digits such as { *x*, *y* } = 011 <sub>(2)</sub>; *x* of *S* is located at the first from the right of this sequence and *y* is at the second from the right, and 1 in the sequence means the element of *S* corresponding to the position of it in the sequence exists in the subset of *S* for the sequence while 0 means it does not.

For the whole power set of *S*, we get:

| Subset | Sequence   of binary digits | Binary   interpretation | Decimal   equivalent |
| --- | --- | --- | --- |
| { } | 0, 0, 0 | 000 <sub>(2)</sub> | 0 <sub>(10)</sub> |
| { *x* } | 0, 0, 1 | 001 <sub>(2)</sub> | 1 <sub>(10)</sub> |
| { *y* } | 0, 1, 0 | 010 <sub>(2)</sub> | 2 <sub>(10)</sub> |
| { *x*, *y* } | 0, 1, 1 | 011 <sub>(2)</sub> | 3 <sub>(10)</sub> |
| { *z* } | 1, 0, 0 | 100 <sub>(2)</sub> | 4 <sub>(10)</sub> |
| { *x*, *z* } | 1, 0, 1 | 101 <sub>(2)</sub> | 5 <sub>(10)</sub> |
| { *y*, *z* } | 1, 1, 0 | 110 <sub>(2)</sub> | 6 <sub>(10)</sub> |
| { *x*, *y*, *z* } | 1, 1, 1 | 111 <sub>(2)</sub> | 7 <sub>(10)</sub> |

Such an [injective mapping](https://en.wikipedia.org/wiki/Injective_function "Injective function") from P(*S*) to integers is arbitrary, so this representation of all the subsets of *S* is not unique, but the sort order of the enumerated set does not change its cardinality. (E.g., { (*y*, 1), (*z*, 2), (*x*, 3) } can be used to construct another injective mapping from P(*S*) to the integers without changing the number of one-to-one correspondences.)

However, such finite binary representation is only possible if *S* can be enumerated. (In this example, *x*, *y*, and *z* are enumerated with 1, 2, and 3 respectively as the position of binary digit sequences.) The enumeration is possible even if *S* has an infinite cardinality (i.e., the number of elements in *S* is infinite), such as the set of integers or rationals, but not possible for example if *S* is the set of real numbers, in which case we cannot enumerate all irrational numbers.

## Relation to binomial theorem

The [binomial theorem](https://en.wikipedia.org/wiki/Binomial_theorem "Binomial theorem") is closely related to the power set. A *k* –elements combination from some set is another name for a *k* –elements subset, so the number of [combinations](https://en.wikipedia.org/wiki/Combination "Combination"), denoted as C(*n*, *k*) (also called [binomial coefficient](https://en.wikipedia.org/wiki/Binomial_coefficient "Binomial coefficient")) is a number of subsets with k elements in a set with n elements; in other words it's the number of sets with k elements which are elements of the power set of a set with n elements.

For example, the power set of a set with three elements, has:

- C(3, 0) = 1 subset with 0 elements (the empty subset),
- C(3, 1) = 3 subsets with 1 element (the singleton subsets),
- C(3, 2) = 3 subsets with 2 elements (the complements of the singleton subsets),
- C(3, 3) = 1 subset with 3 elements (the original set itself).

Using this relationship, we can compute |2 <sup><i>S</i></sup> | using the formula:

$$
{\displaystyle \left|2^{S}\right|=\sum _{k=0}^{|S|}{\binom {|S|}{k}}}
$$

Therefore, one can deduce the following identity, assuming | *S* | = *n*:

$$
{\displaystyle \left|2^{S}\right|=2^{n}=\sum _{k=0}^{n}{\binom {n}{k}}}
$$

## Recursive definition

If *S* is a [finite set](https://en.wikipedia.org/wiki/Finite_set "Finite set"), then a [recursive definition](https://en.wikipedia.org/wiki/Recursive_definition "Recursive definition") of P(*S*) proceeds as follows:

- If *S* = {}, then P(*S*) = { {} }.
- Otherwise, let *e* ∈ *S* and *T* = *S* ∖ { *e* }; then P(*S*) = P(*T*) ∪ { *t* ∪ { *e* }: *t* ∈ P(*T*)}.

In words:

- The power set of the [empty set](https://en.wikipedia.org/wiki/Empty_set "Empty set") is a [singleton](https://en.wikipedia.org/wiki/Singleton_(mathematics) "Singleton (mathematics)") whose only element is the empty set.
- For a non-empty set *S*, let ${\displaystyle e}$ be any element of the set and *T* its [relative complement](https://en.wikipedia.org/wiki/Relative_complement "Relative complement"); then the power set of *S* is a [union](https://en.wikipedia.org/wiki/Union_(set_theory) "Union (set theory)") of a power set of *T* and a power set of *T* whose each element is expanded with the *e* element.

## Subsets of limited cardinality

The set of subsets of *S* of [cardinality](https://en.wikipedia.org/wiki/Cardinality "Cardinality") less than or equal to *κ* is sometimes denoted by P <sub><i>κ</i></sub> (*S*) or \[*S*\] <sup><i>κ</i></sup>, and the set of subsets with cardinality strictly less than *κ* is sometimes denoted P <sub>&lt; <i>κ</i></sub> (*S*) or \[*S*\] <sup>&lt; <i>κ</i></sup>. Similarly, the set of non-empty subsets of *S* might be denoted by P <sub>≥1</sub> (*S*) or P <sup>+</sup> (*S*).

## Power object

A set can be regarded as an [algebra](https://en.wikipedia.org/wiki/Algebra_(universal_algebra) "Algebra (universal algebra)") having no nontrivial operations or defining equations. From this perspective, the concept of the power set of *X* as the set of all subsets of *X* generalizes naturally to the set to all subalgebras of an [algebraic structure](https://en.wikipedia.org/wiki/Algebraic_structure "Algebraic structure") or algebra.[^5] [^6]

The power set of a set, when ordered by inclusion, is always a complete atomic Boolean algebra, and every complete atomic Boolean algebra arises as the [lattice](https://en.wikipedia.org/wiki/Lattice_(order) "Lattice (order)") of all subsets of some set. The generalization to arbitrary algebras is that the set of subalgebras of an algebra, again ordered by inclusion, is always an [algebraic lattice](https://en.wikipedia.org/wiki/Algebraic_lattice "Algebraic lattice"), and every algebraic lattice arises as the lattice of subalgebras of some algebra.[^7] So in that regard, subalgebras behave analogously to subsets.

However, there are two important properties of subsets that do not carry over to subalgebras in general. First, although the subsets of a set form a set (as well as a lattice), in some classes it may not be possible to organize the subalgebras of an algebra as itself an algebra in that class, although they can always be organized as a lattice. Secondly, whereas the subsets of a set are in bijection with the functions from that set to the set {0, 1} = 2, there is no guarantee that a class of algebras contains an algebra that can play the role of 2 in this way.

Certain classes of algebras enjoy both of these properties. The first property is more common; the case of having both is relatively rare. One class that does have both is that of [multigraphs](https://en.wikipedia.org/wiki/Multigraph "Multigraph"). Given two multigraphs *G* and *H*, a [homomorphism](https://en.wikipedia.org/wiki/Homomorphism "Homomorphism") *h*: *G* → *H* consists of two functions, one mapping vertices to vertices and the other mapping edges to edges. The set *H* <sup><i>G</i></sup> of homomorphisms from *G* to *H* can then be organized as the graph whose vertices and edges are respectively the vertex and edge functions appearing in that set. Furthermore, the subgraphs of a multigraph *G* are in bijection with the graph homomorphisms from *G* to the multigraph Ω definable as the [complete directed graph](https://en.wikipedia.org/wiki/Complete_graph "Complete graph") on two vertices (hence four edges, namely two self-loops and two more edges forming a cycle) augmented with a fifth edge, namely a second self-loop at one of the vertices. We can therefore organize the subgraphs of *G* as the multigraph Ω <sup><i>G</i></sup>, called the **power object** of *G*.

What is special about a multigraph as an algebra is that its operations are unary. A multigraph has two sorts of elements forming a set *V* of vertices and *E* of edges, and has two unary operations *s*, *t*: *E* → *V* giving the source (start) and target (end) vertices of each edge. An algebra all of whose operations are unary is called a [presheaf](https://en.wikipedia.org/wiki/Presheaf "Presheaf"). Every class of presheaves contains a presheaf Ω that plays the role for subalgebras that 2 plays for subsets. Such a class is a special case of the more general notion of [elementary topos](https://en.wikipedia.org/wiki/Elementary_topos "Elementary topos") as a [category](https://en.wikipedia.org/wiki/Category_(mathematics) "Category (mathematics)") that is [closed](https://en.wikipedia.org/wiki/Closed_category "Closed category") (and moreover [cartesian closed](https://en.wikipedia.org/wiki/Cartesian_closed_category "Cartesian closed category")) and has an object Ω, called a [subobject classifier](https://en.wikipedia.org/wiki/Subobject_classifier "Subobject classifier"). Although the term "power object" is sometimes used synonymously with [exponential object](https://en.wikipedia.org/wiki/Exponential_object "Exponential object") *Y* <sup><i>X</i></sup>, in topos theory *Y* is required to be Ω. [^8]

## Functors and quantifiers

There is both a covariant and contravariant power set [functor](https://en.wikipedia.org/wiki/Functor "Functor"), P: Set → Set and P: Set <sup>op</sup> → Set. The covariant functor is defined more simply as the functor which sends a set *S* to P(*S*) and a morphism *f*: *S* → *T* (here, a function between sets) to the image morphism. That is, for *A* = { *x* <sub>1</sub>, *x* <sub>2</sub>,...} ∈ P(*S*), P *f* (*A*) = { *f* (*x* <sub>1</sub>), *f* (*x* <sub>2</sub>),...} ∈ P(*T*). Elsewhere in this article, the power set was defined as the set of functions of *S* into the set with 2 elements. Formally, this defines a natural isomorphism P ≅ Set(-,2). The contravariant power set functor is different from the covariant version in that it sends *f* to the *pre* image morphism, so that if *f* (*A*) = *B* ⊆ *T*, P *f* (*B*) = *A*. This is because a general functor C(-,*c*) takes a morphism *h*: *a* → *b* to precomposition by *h*, so a function *h* \*: C(*b*,*c*) → C(*a*,*c*), which takes morphisms from *b* to *c* and takes them to morphisms from *a* to *c*, through *b* via *h*.[^9]

In [category theory](https://en.wikipedia.org/wiki/Category_theory "Category theory") and the theory of [elementary topoi](https://en.wikipedia.org/wiki/Elementary_topos "Elementary topos"), the [universal quantifier](https://en.wikipedia.org/wiki/Universal_quantifier "Universal quantifier") can be understood as the [right adjoint](https://en.wikipedia.org/wiki/Right_adjoint "Right adjoint") of a [functor](https://en.wikipedia.org/wiki/Functor "Functor") between power sets, the [inverse image](https://en.wikipedia.org/wiki/Inverse_image "Inverse image") functor of a function between sets; likewise, the [existential quantifier](https://en.wikipedia.org/wiki/Existential_quantifier "Existential quantifier") is the [left adjoint](https://en.wikipedia.org/wiki/Left_adjoint "Left adjoint").[^10]

[^1]: The notation 2 <sup><i>S</i></sup>, meaning the set of all functions from *S* to a given set of two elements (e.g., {0, 1}), is used because the powerset of S can be identified with, is equivalent to, or bijective to the set of all the functions from S to the given two-element set.[^2]

[^2]: [Weisstein](#CITEREFWeisstein)

[^3]: [Devlin 1979](#CITEREFDevlin1979), p. 50

[^4]: [Puntambekar 2007](#CITEREFPuntambekar2007), pp. 1–2

[^5]: Bergman, George M. ["An invitation to General Algebra and Universal Algebra"](https://math.berkeley.edu/~gbergman/245/3.1.pdf) (PDF). *UC Berkeley Math*. Retrieved 2025-11-23.

[^6]: ["Subalgebra lattice"](https://encyclopediaofmath.org/wiki/Subalgebra_lattice). *Encyclopedia of Mathematics*. Retrieved 2025-11-23.

[^7]: [Birkhoff, Garrett](https://en.wikipedia.org/wiki/Garrett_Birkhoff "Garrett Birkhoff"); Frink, Orrin, Jr. (1948). ["Representations of Lattices by Sets"](https://www.ams.org/journals/tran/1948-064-02/S0002-9947-1948-0027263-2/S0002-9947-1948-0027263-2.pdf) (PDF). *Transactions of the American Mathematical Society*. **64** (2): 299–316. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1090/S0002-9947-1948-0027263-2](https://doi.org/10.1090%2FS0002-9947-1948-0027263-2).

[^8]: Mac Lane, Saunders; Moerdijk, Ieke (1992). *Sheaves in geometry and logic: a first introduction to topos theory*. Universitext. New York: Springer-Verlag. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-387-97710-2](https://en.wikipedia.org/wiki/Special:BookSources/978-0-387-97710-2 "Special:BookSources/978-0-387-97710-2").

[^9]: Riehl, Emily (16 November 2016). *Category Theory in Context*. Courier Dover Publications. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0486809038](https://en.wikipedia.org/wiki/Special:BookSources/978-0486809038 "Special:BookSources/978-0486809038").

[^10]: [Mac Lane & Moerdijk 1992](#CITEREFMac_LaneMoerdijk1992), p. 58
{% endraw %}
