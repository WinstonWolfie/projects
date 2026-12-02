---
title: "Monoid"
source: "https://en.wikipedia.org/wiki/Monoid"
author:
  - "[[Wikipedia]]"
published: 2001-10-09
created: 2026-08-11
description:
tags:
  - "clippings"
---
{% raw %}

![](https://upload.wikimedia.org/wikipedia/commons/thumb/d/d0/Magma_to_group2.svg/250px-Magma_to_group2.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Algebraic structures between magmas and groups. For example, monoids are semigroups with identity.

In [abstract algebra](https://en.wikipedia.org/wiki/Abstract_algebra "Abstract algebra"), a **monoid** is a set equipped with an [associative](https://en.wikipedia.org/wiki/Associative "Associative") [binary operation](https://en.wikipedia.org/wiki/Binary_operation "Binary operation") and an [identity element](https://en.wikipedia.org/wiki/Identity_element "Identity element"). [[monoid]]

Monoids are [semigroups](https://en.wikipedia.org/wiki/Semigroup "Semigroup") with identity. Such [algebraic structures](https://en.wikipedia.org/wiki/Algebraic_structure "Algebraic structure") occur in several branches of mathematics.

The functions from a set into itself form a monoid with respect to function composition. More generally, in [category theory](https://en.wikipedia.org/wiki/Category_theory "Category theory"), the morphisms of an [object](https://en.wikipedia.org/wiki/Object_(category_theory) "Object (category theory)") to itself form a monoid, and, conversely, a monoid may be viewed as a category with a single object.

In [computer science](https://en.wikipedia.org/wiki/Computer_science "Computer science") and [computer programming](https://en.wikipedia.org/wiki/Computer_programming "Computer programming"), the set of [strings](https://en.wikipedia.org/wiki/String_(computer_science) "String (computer science)") built from a given set of [characters](https://en.wikipedia.org/wiki/Character_(computing) "Character (computing)") is a [free monoid](https://en.wikipedia.org/wiki/Free_monoid "Free monoid"). [Transition monoids](https://en.wikipedia.org/wiki/Transition_monoid "Transition monoid") and [syntactic monoids](https://en.wikipedia.org/wiki/Syntactic_monoid "Syntactic monoid") are used in describing [finite-state machines](https://en.wikipedia.org/wiki/Finite-state_machine "Finite-state machine"). [Trace monoids](https://en.wikipedia.org/wiki/Trace_monoid "Trace monoid") and [history monoids](https://en.wikipedia.org/wiki/History_monoid "History monoid") provide a foundation for [process calculi](https://en.wikipedia.org/wiki/Process_calculi "Process calculi") and [concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing "Concurrent computing").

In [theoretical computer science](https://en.wikipedia.org/wiki/Theoretical_computer_science "Theoretical computer science"), the study of monoids is fundamental for [automata theory](https://en.wikipedia.org/wiki/Automata_theory "Automata theory") ([Krohn–Rhodes theory](https://en.wikipedia.org/wiki/Krohn%E2%80%93Rhodes_theory "Krohn–Rhodes theory")), and [formal language theory](https://en.wikipedia.org/wiki/Formal_language_theory "Formal language theory") ([star height problem](https://en.wikipedia.org/wiki/Star_height_problem "Star height problem")).

See [semigroup](https://en.wikipedia.org/wiki/Semigroup "Semigroup") for the history of the subject, and some other general properties of monoids.

## Definition

A [set](https://en.wikipedia.org/wiki/Set_(mathematics) "Set (mathematics)") *S* equipped with a [binary operation](https://en.wikipedia.org/wiki/Binary_operation "Binary operation") *S* × *S* → *S*, which we will denote •, is a **monoid** if it satisfies the following two axioms:

Associativity

For all *a*, *b* and *c* in *S*, the equation (*a* • *b*) • *c* = *a* • (*b* • *c*) holds.

Identity element

There exists an element *e* in *S* such that for every element *a* in *S*, the equalities *e* • *a* = *a* and *a* • *e* = *a* hold.

In other words, a monoid is a [semigroup](https://en.wikipedia.org/wiki/Semigroup "Semigroup") with an [identity element](https://en.wikipedia.org/wiki/Identity_element "Identity element"). It can also be thought of as a [magma](https://en.wikipedia.org/wiki/Magma_(algebra) "Magma (algebra)") with associativity and identity. The identity element of a monoid is unique.[^1] For this reason the identity is regarded as a [constant](https://en.wikipedia.org/wiki/Constant_(mathematics) "Constant (mathematics)"), i. e. 0-ary (or nullary) operation. The monoid therefore is characterized by specification of the [triple](https://en.wikipedia.org/wiki/Tuple "Tuple") (*S*, •, *e*).

Depending on the context, the symbol for the binary operation may be omitted, so that the operation is denoted by [juxtaposition](https://en.wikipedia.org/wiki/Juxtaposition "Juxtaposition"); for example, the monoid axioms may be written (*ab*) *c* = *a* (*bc*) and *ea* = *ae* = *a*. This notation does not imply that it is numbers being multiplied.

A [group](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)") is a special case of a monoid where every element has an inverse.

## Monoid structures

### Submonoids

A **submonoid** of a monoid (*M*, •) is a [subset](https://en.wikipedia.org/wiki/Subset "Subset") *N* of *M* that is closed under the monoid operation and contains the identity element *e* of *M*.[^5] [^2] Symbolically, *N* is a submonoid of *M* if *e* ∈ *N* ⊆ *M*, and *x* • *y* ∈ *N* whenever *x*, *y* ∈ *N*. In this case, *N* is a monoid under the binary operation inherited from *M*.

On the other hand, if *N* is a subset of a monoid that is [closed](https://en.wikipedia.org/wiki/Closure_(mathematics) "Closure (mathematics)") under the monoid operation, and is a monoid for this inherited operation, then *N* is not always a submonoid, since the identity elements may differ. For example, the [singleton set](https://en.wikipedia.org/wiki/Singleton_set "Singleton set") {0} is closed under multiplication, and is not a submonoid of the (multiplicative) monoid of the [nonnegative integers](https://en.wikipedia.org/wiki/Nonnegative_integer "Nonnegative integer").

### Generators

A subset *S* of *M* is said to *generate* *M* if the smallest submonoid of *M* containing *S* is *M*. If there is a finite set that generates *M*, then *M* is said to be a **finitely generated monoid**.

### Commutative monoid

A monoid whose operation is [commutative](https://en.wikipedia.org/wiki/Commutative "Commutative") is called a **commutative monoid** (or, less commonly, an **abelian monoid**). Commutative monoids are often written additively. Any commutative monoid is endowed with its *algebraic* [preordering](https://en.wikipedia.org/wiki/Preorder "Preorder") ≤, defined by *x* ≤ *y* if there exists *z* such that *x* + *z* = *y*.[^6] An *order-unit* of a commutative monoid *M* is an element *u* of *M* such that for any element *x* of *M*, there exists *v* in the set generated by *u* such that *x* ≤ *v*. This is often used in case *M* is the [positive cone](https://en.wikipedia.org/wiki/Ordered_group "Ordered group") of a [partially ordered](https://en.wikipedia.org/wiki/Partially_ordered_set "Partially ordered set") [abelian group](https://en.wikipedia.org/wiki/Abelian_group "Abelian group") *G*, in which case we say that *u* is an order-unit of *G*.

### Partially commutative monoid

A monoid for which the operation is commutative for some, but not all elements is a [trace monoid](https://en.wikipedia.org/wiki/Trace_monoid "Trace monoid"); trace monoids commonly occur in the theory of [concurrent computation](https://en.wikipedia.org/wiki/Concurrent_computation "Concurrent computation").

## Examples

- Out of the 16 possible [binary Boolean operators](https://en.wikipedia.org/wiki/Truth_table#Truth_table_for_all_binary_logical_operators "Truth table"), four have a two-sided identity that is also commutative and associative. These four each make the set {False, True} a commutative monoid. Under the standard definitions, [AND](https://en.wikipedia.org/wiki/Logical_conjunction "Logical conjunction") and [XNOR](https://en.wikipedia.org/wiki/Logical_biconditional "Logical biconditional") have the identity True while [XOR](https://en.wikipedia.org/wiki/Exclusive_disjunction "Exclusive disjunction") and [OR](https://en.wikipedia.org/wiki/Logical_disjunction "Logical disjunction") have the identity False. The monoids from AND and OR are also [idempotent](https://en.wikipedia.org/wiki/Idempotent "Idempotent") while those from XOR and XNOR are not.
- The set of [natural numbers](https://en.wikipedia.org/wiki/Natural_number "Natural number") **N** = {0, 1, 2,...} is a commutative monoid under addition (identity element [0](https://en.wikipedia.org/wiki/0_(number) "0 (number)")) or multiplication (identity element [1](https://en.wikipedia.org/wiki/1_(number) "1 (number)")). A submonoid of **N** under addition is called a [numerical monoid](https://en.wikipedia.org/wiki/Numerical_monoid "Numerical monoid").
- The set of [positive integers](https://en.wikipedia.org/wiki/Positive_integer "Positive integer") **N** ∖ {0} is a commutative monoid under multiplication (identity element 1).
- Given a set *A*, the set of subsets of *A* is a commutative monoid under intersection (identity element is *A* itself).
- Given a set *A*, the set of subsets of *A* is a commutative monoid under union (identity element is the [empty set](https://en.wikipedia.org/wiki/Empty_set "Empty set")).
- Generalizing the previous example, every bounded [semilattice](https://en.wikipedia.org/wiki/Semilattice "Semilattice") is an [idempotent](https://en.wikipedia.org/wiki/Idempotent "Idempotent") commutative monoid.
	- In particular, any bounded [lattice](https://en.wikipedia.org/wiki/Lattice_(order) "Lattice (order)") can be endowed with both a [meet](https://en.wikipedia.org/wiki/Join_and_meet "Join and meet") - and a [join](https://en.wikipedia.org/wiki/Join_and_meet "Join and meet") - monoid structure. The identity elements are the lattice's top and its bottom, respectively. Being lattices, [Heyting algebras](https://en.wikipedia.org/wiki/Heyting_algebra "Heyting algebra") and [Boolean algebras](https://en.wikipedia.org/wiki/Boolean_algebra_(structure) "Boolean algebra (structure)") are endowed with these monoid structures.
- Every [singleton set](https://en.wikipedia.org/wiki/Singleton_set "Singleton set") { *x* } closed under a binary operation • forms the trivial (one-element) monoid, which is also the [trivial group](https://en.wikipedia.org/wiki/Trivial_group "Trivial group").
- Every [group](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)") is a monoid and every [abelian group](https://en.wikipedia.org/wiki/Abelian_group "Abelian group") a commutative monoid.
- Any [semigroup](https://en.wikipedia.org/wiki/Semigroup "Semigroup") *S* may be turned into a monoid simply by adjoining an element *e* not in *S* and defining *e* • *s* = *s* = *s* • *e* for all *s* ∈ *S*. This conversion of any semigroup to the monoid is done by the [free functor](https://en.wikipedia.org/wiki/Free_functor "Free functor") between the category of semigroups and the category of monoids.[^7]
	- Thus, an idempotent monoid (sometimes known as *find-first*) may be formed by adjoining an identity element *e* to the [left zero semigroup](https://en.wikipedia.org/wiki/Left_zero_semigroup "Left zero semigroup") over a set *S*. The opposite monoid (sometimes called *find-last*) is formed from the [right zero semigroup](https://en.wikipedia.org/wiki/Right_zero_semigroup "Right zero semigroup") over *S*.
		- Adjoin an identity *e* to the left-zero semigroup with two elements {lt, gt}. Then the resulting idempotent monoid {lt, *e*, gt} models the [lexicographical order](https://en.wikipedia.org/wiki/Lexicographical_order "Lexicographical order") of a sequence given the orders of its elements, with *e* representing equality.
- The underlying set of any [ring](https://en.wikipedia.org/wiki/Ring_(algebra) "Ring (algebra)"), with addition or multiplication as the operation. (By definition, a ring has a multiplicative identity 1.)
	- The [integers](https://en.wikipedia.org/wiki/Integer "Integer"), [rational numbers](https://en.wikipedia.org/wiki/Rational_number "Rational number"), [real numbers](https://en.wikipedia.org/wiki/Real_number "Real number") or [complex numbers](https://en.wikipedia.org/wiki/Complex_number "Complex number"), with addition or multiplication as operation.[^8]
		- The set of all *n* by *n* [matrices](https://en.wikipedia.org/wiki/Matrix_(mathematics) "Matrix (mathematics)") over a given ring, with [matrix addition](https://en.wikipedia.org/wiki/Matrix_addition "Matrix addition") or [matrix multiplication](https://en.wikipedia.org/wiki/Matrix_multiplication "Matrix multiplication") as the operation.
- The set of all finite [strings](https://en.wikipedia.org/wiki/String_(computer_science) "String (computer science)") over some fixed alphabet Σ forms a monoid with [string concatenation](https://en.wikipedia.org/wiki/String_concatenation "String concatenation") as the operation. The [empty string](https://en.wikipedia.org/wiki/Empty_string "Empty string") serves as the identity element. This monoid is denoted Σ <sup>∗</sup> and is called the *[free monoid](https://en.wikipedia.org/wiki/Free_monoid "Free monoid")* over Σ. It is not commutative if Σ has at least two elements.
- Given any monoid *M*, the *opposite monoid* *M* <sup>op</sup> has the same carrier set and identity element as *M*, and its operation is defined by *x* • <sup>op</sup> *y* = *y* • *x*. Any commutative monoid is the opposite monoid of itself.
- Given two sets *M* and *N* endowed with monoid structure (or, in general, any finite number of monoids, *M* <sub>1</sub>,..., *M <sub>k</sub>*), their [Cartesian product](https://en.wikipedia.org/wiki/Cartesian_product "Cartesian product") *M* × *N*, with the binary operation and identity element defined on corresponding coordinates, called the [direct product](https://en.wikipedia.org/wiki/Direct_product "Direct product"), is also a monoid (respectively, *M* <sub>1</sub> × ⋅⋅⋅ × *M* <sub><i>k</i></sub>).[^9]
- Fix a monoid *M*. The set of all functions from a given set to *M* is also a monoid. The identity element is a [constant function](https://en.wikipedia.org/wiki/Constant_function "Constant function") mapping any value to the identity of *M*; the associative operation is defined [pointwise](https://en.wikipedia.org/wiki/Pointwise "Pointwise").
- Fix a monoid *M* with the operation • and identity element *e*, and consider its [power set](https://en.wikipedia.org/wiki/Power_set "Power set") *P* (*M*) consisting of all [subsets](https://en.wikipedia.org/wiki/Subset "Subset") of *M*. A binary operation for such subsets can be defined by *S* • *T* = { *s* • *t*: *s* ∈ *S*, *t* ∈ *T* }. This turns *P* (*M*) into a monoid with identity element { *e* }. In the same way the power set of a group *G* is a monoid under the [product of group subsets](https://en.wikipedia.org/wiki/Product_of_group_subsets "Product of group subsets").
- Let *S* be a set. The set of all functions *S* → *S* forms a monoid under [function composition](https://en.wikipedia.org/wiki/Function_composition "Function composition"). The identity is just the [identity function](https://en.wikipedia.org/wiki/Identity_function "Identity function"). It is also called the *[full transformation monoid](https://en.wikipedia.org/wiki/Full_transformation_monoid "Full transformation monoid")* of *S*. If *S* is finite with *n* elements, the monoid of functions on *S* is finite with *n* <sup><i>n</i></sup> elements.
- Generalizing the previous example, let *C* be a [category](https://en.wikipedia.org/wiki/Category_(mathematics) "Category (mathematics)") and *X* an object of *C*. The set of all [endomorphisms](https://en.wikipedia.org/wiki/Endomorphism "Endomorphism") of *X*, denoted End <sub><i>C</i></sub> (*X*), forms a monoid under composition of [morphisms](https://en.wikipedia.org/wiki/Morphism "Morphism"). For more on the relationship between category theory and monoids see below.
- The set of [homeomorphism](https://en.wikipedia.org/wiki/Homeomorphism "Homeomorphism") [classes](https://en.wikipedia.org/wiki/Class_(set_theory) "Class (set theory)") of [compact surfaces](https://en.wikipedia.org/wiki/Compact_surface "Compact surface") with the [connected sum](https://en.wikipedia.org/wiki/Connected_sum "Connected sum"). Its unit element is the class of the ordinary 2-sphere. Furthermore, if *a* denotes the class of the [torus](https://en.wikipedia.org/wiki/Torus "Torus"), and *b* denotes the class of the projective plane, then every element *c* of the monoid has a unique expression in the form *c* = *na* + *mb* where *n* is a positive integer and *m* = 0, 1, or 2. We have 3 *b* = *a* + *b*.
- Let ⟨ *f* ⟩ be a cyclic monoid of order *n*, that is, ⟨ *f* ⟩ = { *f* <sup>0</sup>, *f* <sup>1</sup>,..., *f* <sup><i>n</i> −1</sup> }. Then *f* <sup><i>n</i></sup> = *f* <sup><i>k</i></sup> for some 0 ≤ *k* < *n*. Each such *k* gives a distinct monoid of order *n*, and every cyclic monoid is isomorphic to one of these.
	Moreover, *f* can be considered as a function on the points {0, 1, 2,..., *n* −1} given by

$$
{\displaystyle {\begin{bmatrix}0&1&2&\cdots &n-2&n-1\\1&2&3&\cdots &n-1&k\end{bmatrix}}}
$$

 or, equivalently

$$
{\displaystyle f(i):={\begin{cases}i+1,&{\text{if }}0\leq i<n-1\\k,&{\text{if }}i=n-1.\end{cases}}}
$$

Multiplication of elements in ⟨ *f* ⟩ is then given by function composition.

When *k* = 0 then the function *f* is a permutation of {0, 1, 2,..., *n* −1}, and gives the unique [cyclic group](https://en.wikipedia.org/wiki/Cyclic_group "Cyclic group") of order *n*.

## Properties

By the monoid axioms the identity element *e* is unique, since if *e* and *f* were identity elements of a monoid, then *e* = *ef* = *f*.

### Products and powers

For each nonnegative integer *n*, one can define the product ${\displaystyle p_{n}=\textstyle \prod _{i=1}^{n}a_{i}}$ of any sequence (*a* <sub>1</sub>,..., *a* <sub><i>n</i></sub>) of *n* elements of a monoid recursively: let *p* <sub>0</sub> = *e* and let *p* <sub><i>m</i></sub> = *p* <sub><i>m</i> −1</sub> • *a* <sub><i>m</i></sub> for 1 ≤ *m* ≤ *n*.

As a special case, one can define nonnegative integer powers of an element *x* of a monoid: *x* <sup>0</sup> = 1 and *x* <sup><i>n</i></sup> = *x* <sup><i>n</i> −1</sup> • *x* for *n* ≥ 1. Then *x* <sup><i>m</i> + <i>n</i></sup> = *x* <sup><i>m</i></sup> • *x* <sup><i>n</i></sup> for all *m*, *n* ≥ 0.

### Invertible elements

An element *x* is called [invertible](https://en.wikipedia.org/wiki/Inverse_element "Inverse element") if there exists an element *y* such that *x* • *y* = *e* and *y* • *x* = *e*. The element *y* is called the inverse of *x*. Inverses, if they exist, are unique: if *y* and *z* are inverses of *x*, then by associativity *y* = *ey* = (*zx*) *y* = *z* (*xy*) = *ze* = *z*.[^10]

If *x* is invertible, say with inverse *y*, then one can define negative powers of *x* by setting *x* <sup>− <i>n</i></sup> = *y* <sup><i>n</i></sup> for each *n* ≥ 1; this makes the equation *x* <sup><i>m</i> + <i>n</i></sup> = *x* <sup><i>m</i></sup> • *x* <sup><i>n</i></sup> hold for all *m*, *n* ∈ **Z**.

The set of all invertible elements in a monoid, together with the operation •, forms a [group](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)").

### Grothendieck group

Not every monoid sits inside a group. For instance, it is perfectly possible to have a monoid in which two elements *a* and *b* exist such that *a* • *b* = *a* holds even though *b* is not the identity element (for example, take *a* = 0 and *b* = 5 in the multiplicative monoid of nonnegative integers.) Such a monoid cannot be embedded in a group, because in the group multiplying both sides with the inverse of *a* would get that *b* = *e*, which is not true.

A monoid (*M*, •) has the [cancellation property](https://en.wikipedia.org/wiki/Cancellation_property "Cancellation property") (or is cancellative) if for all *a*, *b* and *c* in *M*, the equality *a* • *b* = *a* • *c* implies *b* = *c*, and the equality *b* • *a* = *c* • *a* implies *b* = *c*.

A commutative monoid with the cancellation property can always be embedded in a group via the *Grothendieck group construction*. That is how the additive group of the integers (a group with operation +) is constructed from the additive monoid of natural numbers (a commutative monoid with operation + and cancellation property). However, a non-commutative cancellative monoid need not be embeddable in a group.

If a monoid has the cancellation property and is *finite*, then it is in fact a group.[^3]

The right- and left-cancellative elements of a monoid each in turn form a submonoid (i.e. are closed under the operation and obviously include the identity). This means that the cancellative elements of any commutative monoid can be extended to a group.

The cancellative property in a monoid is not necessary to perform the Grothendieck construction – commutativity is sufficient. However, if a commutative monoid does not have the cancellation property, the homomorphism of the monoid into its Grothendieck group is not injective. More precisely, if *a* • *b* = *a* • *c*, then *b* and *c* have the same image in the Grothendieck group, even if *b* ≠ *c*. In particular, if the monoid has an [absorbing element](https://en.wikipedia.org/wiki/Absorbing_element "Absorbing element"), then its Grothendieck group is the [trivial group](https://en.wikipedia.org/wiki/Trivial_group "Trivial group").

### Types of monoids

An **inverse monoid** is a monoid where for every *a* in *M*, there exists a unique *a* <sup>−1</sup> in *M* such that *a* = *a* • *a* <sup>−1</sup> • *a* and *a* <sup>−1</sup> = *a* <sup>−1</sup> • *a* • *a* <sup>−1</sup>. If an inverse monoid is cancellative, then it is a group.

In the opposite direction, a *[zerosumfree monoid](https://en.wikipedia.org/wiki/Zerosumfree_monoid "Zerosumfree monoid")* is an additively written monoid in which *a* + *b* = 0 implies that *a* = 0 and *b* = 0:[^11] equivalently, that no element other than zero has an additive inverse.

## Acts and operator monoids

Let *M* be a monoid, with the binary operation denoted by • and the identity element denoted by *e*. Then a (left) ***M* -act** (or left act over *M*) is a set *X* together with an operation ⋅: *M* × *X* → *X* which is compatible with the monoid structure as follows:

- for all *x* in *X*: *e* ⋅ *x* = *x*;
- for all *a*, *b* in *M* and *x* in *X*: *a* ⋅ (*b* ⋅ *x*) = (*a* • *b*) ⋅ *x*.

This is the analogue in monoid theory of a (left) [group action](https://en.wikipedia.org/wiki/Group_action "Group action"). Right *M* -acts are defined in a similar way. A monoid with an act is also known as an *[operator monoid](https://en.wikipedia.org/wiki/Operator_monoid "Operator monoid")*. Important examples include [transition systems](https://en.wikipedia.org/wiki/Transition_system "Transition system") of [semiautomata](https://en.wikipedia.org/wiki/Semiautomata "Semiautomata"). A [transformation semigroup](https://en.wikipedia.org/wiki/Transformation_semigroup "Transformation semigroup") can be made into an operator monoid by adjoining the identity transformation.

## Monoid homomorphisms

![](https://upload.wikimedia.org/wikipedia/commons/thumb/a/a3/Exponentiation_as_monoid_homomorphism_svg.svg/250px-Exponentiation_as_monoid_homomorphism_svg.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Example monoid homomorphism x ↦ 2 from ( N, +, 0) to, ×, 1). It is injective, but not surjective.

A [homomorphism](https://en.wikipedia.org/wiki/Homomorphism "Homomorphism") between two monoids (*M*, ∗) and (*N*, •) is a function *f*: *M* → *N* such that

- *f* (*x* ∗ *y*) = *f* (*x*) • *f* (*y*) for all *x*, *y* in *M*
- *f* (*e* <sub><i>M</i></sub>) = *e* <sub><i>N</i></sub>,

where *e* <sub><i>M</i></sub> and *e* <sub><i>N</i></sub> are the identities on *M* and *N* respectively. Monoid homomorphisms are sometimes simply called **monoid morphisms**.

Not every [semigroup homomorphism](https://en.wikipedia.org/wiki/Semigroup_homomorphism "Semigroup homomorphism") between monoids is a monoid homomorphism, since it may not map the identity to the identity of the target monoid, even though the identity is the identity of the image of the homomorphism.[^4] For example, consider \[**Z**\] <sub><i>n</i></sub>, the set of [residue classes](https://en.wikipedia.org/wiki/Residue_class "Residue class") modulo *n* equipped with multiplication. In particular, \[1\] <sub><i>n</i></sub> is the identity element. Function *f*: \[**Z**\] <sub>3</sub> → \[**Z**\] <sub>6</sub> given by \[*k*\] <sub>3</sub> ↦ \[3 *k*\] <sub>6</sub> is a semigroup homomorphism, since \[3 *k* ⋅ 3 *l*\] <sub>6</sub> = \[9 *kl*\] <sub>6</sub> = \[3 *kl*\] <sub>6</sub>. However, *f* (\[1\] <sub>3</sub>) = \[3\] <sub>6</sub> ≠ \[1\] <sub>6</sub>, so a monoid homomorphism is a semigroup homomorphism between monoids that maps the identity of the first monoid to the identity of the second monoid and the latter condition cannot be omitted.

In contrast, a semigroup homomorphism between groups is always a [group homomorphism](https://en.wikipedia.org/wiki/Group_homomorphism "Group homomorphism"), as it necessarily preserves the identity (because, in the target group of the homomorphism, the identity element is the only element *x* such that *x* ⋅ *x* = *x*).

A [bijective](https://en.wikipedia.org/wiki/Bijective "Bijective") monoid homomorphism is called a monoid [isomorphism](https://en.wikipedia.org/wiki/Isomorphism "Isomorphism"). Two monoids are said to be isomorphic if there is a monoid isomorphism between them.

## Equational presentation

Monoids may be given a *presentation*, much in the same way that groups can be specified by means of a [group presentation](https://en.wikipedia.org/wiki/Group_presentation "Group presentation"). One does this by specifying a set of generators Σ, and a set of relations on the [free monoid](https://en.wikipedia.org/wiki/Free_monoid "Free monoid") Σ <sup>∗</sup>. One does this by extending (finite) [binary relations](https://en.wikipedia.org/wiki/Binary_relation "Binary relation") on Σ <sup>∗</sup> to monoid congruences, and then constructing the quotient monoid, as above.

Given a binary relation *R* ⊂ Σ <sup>∗</sup> × Σ <sup>∗</sup>, one defines its symmetric closure as *R* ∪ *R* <sup>−1</sup>. This can be extended to a symmetric relation *E* ⊂ Σ <sup>∗</sup> × Σ <sup>∗</sup> by defining *x* ~ <sub><i>E</i></sub> *y* if and only if *x* = *sut* and *y* = *svt* for some strings *u*, *v*, *s*, *t* ∈ Σ <sup>∗</sup> with (*u*,*v*) ∈ *R* ∪ *R* <sup>−1</sup>. Finally, one takes the reflexive and transitive closure of *E*, which is then a monoid congruence.

In the typical situation, the relation *R* is simply given as a set of equations, so that *R* = { *u* <sub>1</sub> = *v* <sub>1</sub>,..., *u* <sub><i>n</i></sub> = *v* <sub><i>n</i></sub> }. Thus, for example,

${\displaystyle \langle p,q\,\vert \;pq=1\rangle }$

is the equational presentation for the [bicyclic monoid](https://en.wikipedia.org/wiki/Bicyclic_monoid "Bicyclic monoid"), and

${\displaystyle \langle a,b\,\vert \;aba=baa,bba=bab\rangle }$

is the [plactic monoid](https://en.wikipedia.org/wiki/Plactic_monoid "Plactic monoid") of degree 2 (it has infinite order). Elements of this plactic monoid may be written as ${\displaystyle a^{i}b^{j}(ba)^{k}}$ for integers *i*, *j*, *k*, as the relations show that *ba* commutes with both *a* and *b*.

## Relation to category theory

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
| [Semigroup](https://en.wikipedia.org/wiki/Semigroup "Semigroup") | Required | Required | Unneeded | Unneeded |
| Associative [quasigroup](https://en.wikipedia.org/wiki/Quasigroup "Quasigroup") | Required | Required | Unneeded | Required |
| [Monoid](https://en.wikipedia.org/wiki/Monoid) | Required | Required | Required | Unneeded |
| [Group](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)") | Required | Required | Required | Required |

Monoids can be viewed as a special class of [categories](https://en.wikipedia.org/wiki/Category_theory "Category theory"). Indeed, the axioms required of a monoid operation are exactly those required of [morphism](https://en.wikipedia.org/wiki/Morphism "Morphism") composition when restricted to the set of all morphisms whose source and target is a given object.[^12] That is,

*A monoid is, essentially, the same thing as a category with a single object.*

More precisely, given a monoid (*M*, •), one can construct a small category with only one object and whose morphisms are the elements of *M*. The composition of morphisms is given by the monoid operation •.

Likewise, monoid homomorphisms are just [functors](https://en.wikipedia.org/wiki/Functor "Functor") between single object categories.[^12] So this construction gives an [equivalence](https://en.wikipedia.org/wiki/Equivalence_of_categories "Equivalence of categories") between the [category of (small) monoids](https://en.wikipedia.org/wiki/Category_of_monoids "Category of monoids") **Mon** and a full subcategory of the category of (small) categories **Cat**. Similarly, the [category of groups](https://en.wikipedia.org/wiki/Category_of_groups "Category of groups") is equivalent to another full subcategory of **Cat**.

In this sense, category theory can be thought of as an extension of the concept of a monoid. Many definitions and theorems about monoids can be generalised to small categories with more than one object. For example, a quotient of a category with one object is just a quotient monoid.

Monoids, just like other algebraic structures, also form their own category, **Mon**, whose objects are monoids and whose morphisms are monoid homomorphisms.[^12]

There is also a notion of [monoid object](https://en.wikipedia.org/wiki/Monoid_(category_theory) "Monoid (category theory)") which is an abstract definition of what is a monoid in a category. A monoid object in [**Set**](https://en.wikipedia.org/wiki/Category_of_sets "Category of sets") is just a monoid.

## Monoids in computer science

In computer science, many [abstract data types](https://en.wikipedia.org/wiki/Abstract_data_types "Abstract data types") can be endowed with a monoid structure. In a common pattern, a [sequence](https://en.wikipedia.org/wiki/Sequence "Sequence") of elements of a monoid is " [folded](https://en.wikipedia.org/wiki/Fold_(higher-order_function) "Fold (higher-order function)") " or "accumulated" to produce a final value. For instance, many iterative algorithms need to update some kind of "running total" at each iteration; this pattern may be elegantly expressed by a monoid operation. Alternatively, the associativity of monoid operations ensures that the operation can be [parallelized](https://en.wikipedia.org/wiki/Parallelization "Parallelization") by employing a [prefix sum](https://en.wikipedia.org/wiki/Prefix_sum "Prefix sum") or similar algorithm, in order to utilize multiple cores or processors efficiently.

Given a sequence of values of type *M* with identity element *ε* and associative operation •, the *fold* operation is defined as follows:

$$
{\displaystyle \mathrm {fold} :M^{*}\rightarrow M=\ell \mapsto {\begin{cases}\varepsilon &{\text{if }}\ell =\mathrm {nil} \\m\bullet \mathrm {fold} \,\ell '&{\text{if }}\ell =\mathrm {cons} \,m\,\ell '\end{cases}}}
$$

In addition, any [data structure](https://en.wikipedia.org/wiki/Data_structure "Data structure") can be 'folded' in a similar way, given a serialization of its elements. For instance, the result of "folding" a [binary tree](https://en.wikipedia.org/wiki/Binary_tree "Binary tree") might differ depending on pre-order vs. post-order [tree traversal](https://en.wikipedia.org/wiki/Tree_traversal "Tree traversal").

## MapReduce

An application of monoids in computer science is the so-called [MapReduce](https://en.wikipedia.org/wiki/MapReduce "MapReduce") programming model (see [Encoding Map-Reduce As A Monoid With Left Folding](https://erikerlandson.github.io/blog/2016/09/05/expressing-map-reduce-as-a-left-folding-monoid/)). MapReduce, in computing, consists of two or three operations. Given a dataset, "Map" consists of mapping arbitrary data to elements of a specific monoid. "Reduce" consists of folding those elements, so that in the end we produce just one element.

For example, if we have a [multiset](https://en.wikipedia.org/wiki/Multiset "Multiset"), in a program it is represented as a map from elements to their numbers. Elements are called keys in this case. The number of distinct keys may be too big, and in this case, the [multiset](https://en.wikipedia.org/wiki/Multiset "Multiset") is being sharded. To finalize reduction properly, the "Shuffling" stage regroups the data among the nodes. If we do not need this step, the whole Map/Reduce consists of mapping and reducing; both operations are parallelizable, the former due to its element-wise nature, the latter due to associativity of the monoid.

## Complete monoids

A **complete monoid** is a commutative monoid equipped with an [infinitary](https://en.wikipedia.org/wiki/Finitary "Finitary") sum operation ${\displaystyle \Sigma _{I}}$ for any [index set](https://en.wikipedia.org/wiki/Index_set "Index set") *I* such that [^13] [^14] [^15] [^16]

$$
{\displaystyle \sum _{i\in \emptyset }{m_{i}}=0;\quad \sum _{i\in \{j\}}{m_{i}}=m_{j};\quad \sum _{i\in \{j,k\}}{m_{i}}=m_{j}+m_{k}\quad {\text{ for }}j\neq k}
$$

 and

$$
{\displaystyle \sum _{j\in J}{\sum _{i\in I_{j}}{m_{i}}}=\sum _{i\in I}m_{i}\quad {\text{ if }}\bigcup _{j\in J}I_{j}=I{\text{ and }}I_{j}\cap I_{j'}=\emptyset \quad {\text{ for }}j\neq j'}
$$

.

An **ordered commutative monoid** is a commutative monoid *M* together with a [partial ordering](https://en.wikipedia.org/wiki/Partial_ordering "Partial ordering") ≤ such that *a* ≥ 0 for every *a* ∈ *M*, and *a* ≤ *b* implies *a* + *c* ≤ *b* + *c* for all *a*, *b*, *c* ∈ *M*.

A **continuous monoid** is an ordered commutative monoid (*M*, ≤) in which every [directed subset](https://en.wikipedia.org/wiki/Directed_set "Directed set") has a [least upper bound](https://en.wikipedia.org/wiki/Least_upper_bound "Least upper bound"), and these least upper bounds are compatible with the monoid operation:

$$
{\displaystyle a+\sup S=\sup(a+S)}
$$

 for every *a* ∈ *M* and directed subset *S* of *M*.

If (*M*, ≤) is a continuous monoid, then for any index set *I* and collection of elements (*a* <sub><i>i</i></sub>) <sub><i>i</i> ∈ <i>I</i></sub>, one can define

$$
{\displaystyle \sum _{I}a_{i}=\sup _{{\text{finite }}E\subset I}\;\sum _{E}a_{i},}
$$

 and *M* together with this infinitary sum operation is a complete monoid.[^16]

[^1]: If both *e* <sub>1</sub> and *e* <sub>2</sub> satisfy the above equations, then *e* <sub>1</sub> = *e* <sub>1</sub> • *e* <sub>2</sub> = *e* <sub>2</sub>.

[^2]: Some authors omit the requirement that a submonoid must contain the identity element from its definition, requiring only that it have *an* identity element, which can be distinct from that of *M*.

[^3]: Proof: Fix an element *x* in the monoid. Since the monoid is finite, *x* <sup><i>n</i></sup> = *x* <sup><i>m</i></sup> for some *m* > *n* > 0. But then, by cancellation we have that *x* <sup><i>m</i> − <i>n</i></sup> = *e* where *e* is the identity. Therefore, *x* • *x* <sup><i>m</i> − <i>n</i> −1</sup> = *e*, so *x* has an inverse.

[^4]: *f* (*x*) ∗ *f* (*e* <sub><i>M</i></sub>) = *f* (*x* ∗ *e* <sub><i>M</i></sub>) = *f* (*x*) for each *x* in *M*, when *f* is a semigroup homomorphism and *e* <sub><i>M</i></sub> is the identity of its domain monoid *M*.

[^5]: [Jacobson 2009](#CITEREFJacobson2009)

[^6]: [Gondran & Minoux 2008](#CITEREFGondranMinoux2008), p. 13

[^7]: [Rhodes & Steinberg 2009](#CITEREFRhodesSteinberg2009), p. [22](https://books.google.com/books?id=8L0QIEj0PI4C&pg=PA22)

[^8]: [Jacobson 2009](#CITEREFJacobson2009), p. 29, examples 1, 2, 4 & 5

[^9]: [Jacobson 2009](#CITEREFJacobson2009), p. 35

[^10]: [Jacobson 2009](#CITEREFJacobson2009), p. 31, §1.2

[^11]: [Wehrung 1996](#CITEREFWehrung1996)

[^12]: [Awodey 2006](#CITEREFAwodey2006), p. 10

[^13]: [Droste & Kuich 2009](#CITEREFDrosteKuich2009), pp. 7–10

[^14]: [Hebisch 1992](#CITEREFHebisch1992)

[^15]: [Kuich 1990](#CITEREFKuich1990)

[^16]: [Kuich 2011](#CITEREFKuich2011).
{% endraw %}
