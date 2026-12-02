---
title: "Isomorphism"
source: "https://en.wikipedia.org/wiki/Isomorphism"
author:
  - "[[Wikipedia]]"
published: 2001-08-20
created: 2026-08-20
description:
tags:
  - "clippings"
---

[[isomorphism between 5th roots of unity and rotations of a pentagon]]

In [mathematics](https://en.wikipedia.org/wiki/Mathematics "Mathematics"), an **isomorphism** is a structure-preserving [mapping](https://en.wikipedia.org/wiki/Map_(mathematics) "Map (mathematics)") or [morphism](https://en.wikipedia.org/wiki/Morphism "Morphism") between two [structures](https://en.wikipedia.org/wiki/Mathematical_structure "Mathematical structure") of the same type that can be reversed by an [inverse mapping](https://en.wikipedia.org/wiki/Inverse_function "Inverse function"). Two mathematical structures are **isomorphic** if an isomorphism exists between them, and this is often denoted as ⁠ ${\displaystyle A\cong B}$ ⁠. The word is derived from [Ancient Greek](https://en.wikipedia.org/wiki/Ancient_Greek_language "Ancient Greek language") [ἴσος](https://en.wiktionary.org/wiki/%E1%BC%B4%CF%83%CE%BF%CF%82#Ancient_Greek "wikt:ἴσος") *(*isos*)* 'equal' and [μορφή](https://en.wiktionary.org/wiki/%CE%BC%CE%BF%CF%81%CF%86%CE%AE#Ancient_Greek "wikt:μορφή") *(*morphe*)* 'form, shape'.

The interest in isomorphisms lies in the fact that two isomorphic objects have the same properties (excluding further information such as additional structure or names of objects). Thus isomorphic structures cannot be distinguished from the point of view of structure only, and may often be *identified*, that is, considered the same. One says says also that the two structure are *the same [up to](https://en.wikipedia.org/wiki/Up_to "Up to") an isomorphism.* For example, there are several different ways for [defining the real numbers](https://en.wikipedia.org/wiki/Construction_of_the_real_numbers "Construction of the real numbers"), and despite the different nature of the resulting objects (sequences of digits, subsets of the rational numbers, sequences of rational numbers, etc.), they are identified to form a unique set of the [real numbers](https://en.wikipedia.org/wiki/Real_number "Real number"). On the other hand, a common case where isomorphic structures cannot be identified is when the structures are substructures of a larger one. For example, all subspaces of dimension one of a [vector space](https://en.wikipedia.org/wiki/Vector_space "Vector space") are isomorphic and cannot be identified.

An [automorphism](https://en.wikipedia.org/wiki/Automorphism "Automorphism") is an isomorphism from a structure to itself. An isomorphism between two structures is a **canonical isomorphism** (a [canonical map](https://en.wikipedia.org/wiki/Canonical_map "Canonical map") that is an isomorphism) if there is only one isomorphism between the two structures (as is the case for solutions of a [universal property](https://en.wikipedia.org/wiki/Universal_property "Universal property")), or if the isomorphism is much more natural (in some sense) than other isomorphisms. For example, for every [prime number](https://en.wikipedia.org/wiki/Prime_number "Prime number") p, all [fields](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)") with p elements are canonically isomorphic, with a unique isomorphism. The [isomorphism theorems](https://en.wikipedia.org/wiki/Isomorphism_theorems "Isomorphism theorems") provide canonical isomorphisms that are not unique.

The term *isomorphism* is mainly used for [algebraic structures](https://en.wikipedia.org/wiki/Algebraic_structure "Algebraic structure") and [categories](https://en.wikipedia.org/wiki/Category_(mathematics) "Category (mathematics)"). In the case of algebraic structures, mappings are called [homomorphisms](https://en.wikipedia.org/wiki/Homomorphism "Homomorphism"), and a homomorphism is an isomorphism [if and only if](https://en.wikipedia.org/wiki/If_and_only_if "If and only if") it is [bijective](https://en.wikipedia.org/wiki/Bijective "Bijective").

In various areas of mathematics, isomorphisms have received specialized names, depending on the type of structure under consideration. For example:

- An [isometry](https://en.wikipedia.org/wiki/Isometry "Isometry") is an isomorphism of [metric spaces](https://en.wikipedia.org/wiki/Metric_space "Metric space").
- A [homeomorphism](https://en.wikipedia.org/wiki/Homeomorphism "Homeomorphism") is an isomorphism of [topological spaces](https://en.wikipedia.org/wiki/Topological_space "Topological space").
- A [diffeomorphism](https://en.wikipedia.org/wiki/Diffeomorphism "Diffeomorphism") is an isomorphism of spaces equipped with a [differential structure](https://en.wikipedia.org/wiki/Differential_structure "Differential structure"), typically [differentiable manifolds](https://en.wikipedia.org/wiki/Differentiable_manifold "Differentiable manifold").
- A [symplectomorphism](https://en.wikipedia.org/wiki/Symplectomorphism "Symplectomorphism") is an isomorphism of [symplectic manifolds](https://en.wikipedia.org/wiki/Symplectic_manifold "Symplectic manifold").
- A [permutation](https://en.wikipedia.org/wiki/Permutation "Permutation") is an automorphism of a [set](https://en.wikipedia.org/wiki/Set_(mathematics) "Set (mathematics)").
- In [geometry](https://en.wikipedia.org/wiki/Geometry "Geometry"), isomorphisms and automorphisms are often called [transformations](https://en.wikipedia.org/wiki/Transformation_(function) "Transformation (function)"), for example [rigid transformations](https://en.wikipedia.org/wiki/Rigid_transformation "Rigid transformation"), [affine transformations](https://en.wikipedia.org/wiki/Affine_transformation "Affine transformation"), [projective transformations](https://en.wikipedia.org/wiki/Projective_transformation "Projective transformation").

[Category theory](https://en.wikipedia.org/wiki/Category_theory "Category theory"), which can be viewed as a formalization of the concept of mapping between structures, provides a language that may be used to unify the approach to these different aspects of the basic idea.

## Examples

[[isomorphism]]

### Integers modulo 6

Consider the [ring](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)") ${\displaystyle \mathbb {Z} _{6}}$ of the integers from 0 to 5 with addition and multiplication [modulo](https://en.wikipedia.org/wiki/Modular_arithmetic "Modular arithmetic") 6. Also consider the ring ${\displaystyle \mathbb {Z} _{2}\times \mathbb {Z} _{3}}$ of the ordered pairs where the first element is an integer modulo 2 and the second element is an integer modulo 3, with component-wise addition and multiplication modulo 2 and 3.

These rings are isomorphic under the following map:

$$
{\displaystyle {\begin{alignedat}{4}(0,0)&\mapsto 0\\(1,1)&\mapsto 1\\(0,2)&\mapsto 2\\(1,0)&\mapsto 3\\(0,1)&\mapsto 4\\(1,2)&\mapsto 5\\\end{alignedat}}}
$$

 or in general ${\displaystyle (a,b)\mapsto (3a+4b)\mod 6.}$

For example, ${\displaystyle (1,1)+(1,0)=(0,1),}$ which translates in the other system as ${\displaystyle 1+3=4.}$

This is a special case of the [Chinese remainder theorem](https://en.wikipedia.org/wiki/Chinese_remainder_theorem "Chinese remainder theorem") which asserts that, if ⁠ ${\displaystyle m}$ ⁠ and ⁠ ${\displaystyle n}$ ⁠ are [coprime](https://en.wikipedia.org/wiki/Coprime "Coprime") integers, the ring of the integers modulo ⁠ ${\displaystyle mn}$ ⁠ is isomorphic to the direct product of the integers modulo ⁠ ${\displaystyle m}$ ⁠ and the integers modulo ⁠ ${\displaystyle n}$ ⁠.

### Relation-preserving isomorphism

If one object consists of a set *X* with a [binary relation](https://en.wikipedia.org/wiki/Binary_relation "Binary relation") R and the other object consists of a set *Y* with a binary relation S then an isomorphism from *X* to *Y* is a bijective function ${\displaystyle f:X\to Y}$ such that:[^2]

$$
{\displaystyle \operatorname {S} (f(u),f(v))\quad {\text{ if and only if }}\quad \operatorname {R} (u,v)}
$$

S is [reflexive](https://en.wikipedia.org/wiki/Reflexive_relation "Reflexive relation"), [irreflexive](https://en.wikipedia.org/wiki/Irreflexive_relation "Irreflexive relation"), [symmetric](https://en.wikipedia.org/wiki/Symmetric_relation "Symmetric relation"), [antisymmetric](https://en.wikipedia.org/wiki/Antisymmetric_relation "Antisymmetric relation"), [asymmetric](https://en.wikipedia.org/wiki/Asymmetric_relation "Asymmetric relation"), [transitive](https://en.wikipedia.org/wiki/Transitive_relation "Transitive relation"), [total](https://en.wikipedia.org/wiki/Connected_relation "Connected relation"), [trichotomous](https://en.wikipedia.org/wiki/Homogeneous_relation#Properties "Homogeneous relation"), a [partial order](https://en.wikipedia.org/wiki/Partial_order "Partial order"), [total order](https://en.wikipedia.org/wiki/Total_order "Total order"), [well-order](https://en.wikipedia.org/wiki/Well-order "Well-order"), [strict weak order](https://en.wikipedia.org/wiki/Strict_weak_order "Strict weak order"), [total preorder](https://en.wikipedia.org/wiki/Strict_weak_order#Total_preorders "Strict weak order") (weak order), an [equivalence relation](https://en.wikipedia.org/wiki/Equivalence_relation "Equivalence relation"), or a relation with any other special properties, if and only if R is.

For example, R is an [ordering](https://en.wikipedia.org/wiki/Order_theory "Order theory") ≤ and S an ordering ${\displaystyle \scriptstyle \sqsubseteq ,}$ then an isomorphism from *X* to *Y* is a bijective function ${\displaystyle f:X\to Y}$ such that

$$
{\displaystyle f(u)\sqsubseteq f(v)\quad {\text{ if and only if }}\quad u\leq v.}
$$

 Such an isomorphism is called an *[order isomorphism](https://en.wikipedia.org/wiki/Order_isomorphism "Order isomorphism")* or (less commonly) an *isotone isomorphism*.

If ${\displaystyle X=Y,}$ then this is a relation-preserving [automorphism](https://en.wikipedia.org/wiki/Automorphism "Automorphism").

## Applications

In [algebra](https://en.wikipedia.org/wiki/Algebra "Algebra"), isomorphisms are defined for all [algebraic structures](https://en.wikipedia.org/wiki/Algebraic_structure "Algebraic structure"). Some are more specifically studied; for example:

- [Linear isomorphisms](https://en.wikipedia.org/wiki/Linear_isomorphism "Linear isomorphism") between [vector spaces](https://en.wikipedia.org/wiki/Vector_space "Vector space"); they are specified by [invertible matrices](https://en.wikipedia.org/wiki/Invertible_matrices "Invertible matrices").
- [Group isomorphisms](https://en.wikipedia.org/wiki/Group_isomorphism "Group isomorphism") between [groups](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)"); the classification of [isomorphism classes](https://en.wikipedia.org/wiki/Isomorphism_class "Isomorphism class") of [finite groups](https://en.wikipedia.org/wiki/Finite_group "Finite group") is an open problem.
- [Ring isomorphisms](https://en.wikipedia.org/wiki/Ring_isomorphism "Ring isomorphism") between [rings](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)").
- Field isomorphisms are the same as ring isomorphism between [fields](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)"); their study, and more specifically the study of [field automorphisms](https://en.wikipedia.org/wiki/Field_automorphism "Field automorphism") is an important part of [Galois theory](https://en.wikipedia.org/wiki/Galois_theory "Galois theory").

Just as the [automorphisms](https://en.wikipedia.org/wiki/Automorphism "Automorphism") of an [algebraic structure](https://en.wikipedia.org/wiki/Algebraic_structure "Algebraic structure") form a [group](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)"), the isomorphisms between two algebras sharing a common structure form a [heap](https://en.wikipedia.org/wiki/Heap_(mathematics) "Heap (mathematics)"). Letting a particular isomorphism identify the two structures turns this heap into a group.

In [mathematical analysis](https://en.wikipedia.org/wiki/Mathematical_analysis "Mathematical analysis"), the [Laplace transform](https://en.wikipedia.org/wiki/Laplace_transform "Laplace transform") is an isomorphism mapping hard [differential equations](https://en.wikipedia.org/wiki/Differential_equations "Differential equations") into easier [algebraic](https://en.wikipedia.org/wiki/Algebra "Algebra") equations.

In [graph theory](https://en.wikipedia.org/wiki/Graph_theory "Graph theory"), an isomorphism between two graphs *G* and *H* is a [bijective](https://en.wikipedia.org/wiki/Bijective "Bijective") map *f* from the vertices of *G* to the vertices of *H* that preserves the "edge structure" in the sense that there is an edge from [vertex](https://en.wikipedia.org/wiki/Vertex_(graph_theory) "Vertex (graph theory)") *u* to vertex *v* in *G* if and only if there is an edge from ${\displaystyle f(u)}$ to ${\displaystyle f(v)}$ in *H*. See [graph isomorphism](https://en.wikipedia.org/wiki/Graph_isomorphism "Graph isomorphism").

In [order theory](https://en.wikipedia.org/wiki/Order_theory "Order theory"), an isomorphism between two partially ordered sets *P* and *Q* is a [bijective](https://en.wikipedia.org/wiki/Bijective "Bijective") map ${\displaystyle f}$ from *P* to *Q* that preserves the order structure in the sense that for any elements ${\displaystyle x}$ and ${\displaystyle y}$ of *P* we have ${\displaystyle x}$ less than ${\displaystyle y}$ in *P* if and only if ${\displaystyle f(x)}$ is less than ${\displaystyle f(y)}$ in *Q*. As an example, the set {1,2,3,6} of whole numbers ordered by the *is-a-factor-of* relation is isomorphic to the set { *O*, *A*, *B*, *AB* } of [blood types](https://en.wikipedia.org/wiki/ABO_blood_group_system "ABO blood group system") ordered by the *can-donate-to* relation. See [order isomorphism](https://en.wikipedia.org/wiki/Order_isomorphism "Order isomorphism").

In mathematical analysis, an isomorphism between two [Hilbert spaces](https://en.wikipedia.org/wiki/Hilbert_space "Hilbert space") is a bijection preserving addition, scalar multiplication, and inner product.

In early theories of [logical atomism](https://en.wikipedia.org/wiki/Logical_atomism "Logical atomism"), the formal relationship between facts and true propositions was theorized by [Bertrand Russell](https://en.wikipedia.org/wiki/Bertrand_Russell "Bertrand Russell") and [Ludwig Wittgenstein](https://en.wikipedia.org/wiki/Ludwig_Wittgenstein "Ludwig Wittgenstein") to be isomorphic. An example of this line of thinking can be found in Russell's *[Introduction to Mathematical Philosophy](https://en.wikipedia.org/wiki/Introduction_to_Mathematical_Philosophy "Introduction to Mathematical Philosophy")*.

In [cybernetics](https://en.wikipedia.org/wiki/Cybernetics "Cybernetics"), the [good regulator theorem](https://en.wikipedia.org/wiki/Good_regulator_theorem "Good regulator theorem") or Conant–Ashby theorem is stated as "Every good regulator of a system must be a model of that system". Whether regulated or self-regulating, an isomorphism is required between the regulator and processing parts of the system.

## Category theoretic view

In [category theory](https://en.wikipedia.org/wiki/Category_theory "Category theory"), given a [category](https://en.wikipedia.org/wiki/Category_(mathematics) "Category (mathematics)") *C*, an isomorphism is a morphism ${\displaystyle f:a\to b}$ that has an inverse morphism ${\displaystyle g:b\to a,}$ that is, ${\displaystyle fg=1_{b}}$ and ${\displaystyle gf=1_{a}.}$

Two categories C and D are [isomorphic](https://en.wikipedia.org/wiki/Isomorphism_of_categories "Isomorphism of categories") if there exist [functors](https://en.wikipedia.org/wiki/Functor "Functor") ${\displaystyle F:C\to D}$ and ${\displaystyle G:D\to C}$ which are mutually inverse to each other, that is, ${\displaystyle FG=1_{D}}$ (the identity functor on D) and ${\displaystyle GF=1_{C}}$ (the identity functor on C).

### Isomorphism vs. bijective morphism

In a [concrete category](https://en.wikipedia.org/wiki/Concrete_category "Concrete category") (roughly, a category whose objects are sets (perhaps with extra structure) and whose morphisms are structure-preserving functions), such as the [category of topological spaces](https://en.wikipedia.org/wiki/Category_of_topological_spaces "Category of topological spaces") or categories of algebraic objects (like the [category of groups](https://en.wikipedia.org/wiki/Category_of_groups "Category of groups"), the [category of rings](https://en.wikipedia.org/wiki/Category_of_rings "Category of rings"), and the [category of modules](https://en.wikipedia.org/wiki/Category_of_modules "Category of modules")), an isomorphism must be bijective on the [underlying sets](https://en.wikipedia.org/wiki/Underlying_set "Underlying set"). In algebraic categories (specifically, categories of [varieties in the sense of universal algebra](https://en.wikipedia.org/wiki/Variety_(universal_algebra) "Variety (universal algebra)")), an isomorphism is the same as a homomorphism which is bijective on underlying sets. However, there are concrete categories in which bijective morphisms are not necessarily isomorphisms (such as the [category of topological spaces](https://en.wikipedia.org/wiki/Category_of_topological_spaces "Category of topological spaces")).

## Isomorphism classes

Since a composition of isomorphisms is an isomorphism, the identity is an isomorphism, and the inverse of an isomorphism is an isomorphism, the relation that two mathematical objects are isomorphic is an [equivalence relation](https://en.wikipedia.org/wiki/Equivalence_relation "Equivalence relation"). An [equivalence class](https://en.wikipedia.org/wiki/Equivalence_class "Equivalence class") given by isomorphisms is commonly called an **isomorphism class**.[^3]

### Examples

Examples of isomorphism classes are plentiful in mathematics.

- Two sets are isomorphic if there is a [bijection](https://en.wikipedia.org/wiki/Bijection "Bijection") between them. The isomorphism class of a finite set can be identified with the non-negative integer representing the number of elements it contains.
- The isomorphism class of a [finite-dimensional vector space](https://en.wikipedia.org/wiki/Finite-dimensional_vector_space "Finite-dimensional vector space") can be identified with the non-negative integer representing its dimension.
- The [classification of finite simple groups](https://en.wikipedia.org/wiki/Classification_of_finite_simple_groups "Classification of finite simple groups") enumerates the isomorphism classes of all [finite simple groups](https://en.wikipedia.org/wiki/Finite_simple_groups "Finite simple groups").
- The [classification of closed surfaces](https://en.wikipedia.org/wiki/Surface_(topology)#Classification_of_closed_surfaces "Surface (topology)") enumerates the isomorphism classes of all connected [closed surfaces](https://en.wikipedia.org/wiki/Closed_surface "Closed surface").
- [Ordinals](https://en.wikipedia.org/wiki/Ordinal_number "Ordinal number") intuitively correspond to isomorphism classes of well-ordered sets (though there are technical set-theoretic issues involved).
- There are three isomorphism classes of the planar [subalgebras](https://en.wikipedia.org/wiki/Subalgebra "Subalgebra") of M(2,**R**), the 2 x 2 real matrices.

However, there are circumstances in which the isomorphism class of an object conceals vital information about it.

- Given a [mathematical structure](https://en.wikipedia.org/wiki/Mathematical_structure "Mathematical structure"), it is common that two [substructures](https://en.wikipedia.org/wiki/Substructure_(mathematics) "Substructure (mathematics)") belong to the same isomorphism class. However, the way they are included in the whole structure can not be studied if they are identified. For example, in a finite-dimensional vector space, all [subspaces](https://en.wikipedia.org/wiki/Linear_subspace "Linear subspace") of the same dimension are isomorphic, but must be distinguished to consider their intersection, sum, etc.
- In [homotopy theory](https://en.wikipedia.org/wiki/Homotopy_theory "Homotopy theory"), the [fundamental group](https://en.wikipedia.org/wiki/Fundamental_group "Fundamental group") of a [space](https://en.wikipedia.org/wiki/Topological_space "Topological space") ${\displaystyle X}$ at a point ${\displaystyle p}$, though technically denoted ${\displaystyle \pi _{1}(X,p)}$ to emphasize the dependence on the base point, is often written lazily as simply ${\displaystyle \pi _{1}(X)}$ if ${\displaystyle X}$ is [path connected](https://en.wikipedia.org/wiki/Connected_space#Path_connectedness "Connected space"). The reason for this is that the existence of a path between two points allows one to identify [loops](https://en.wikipedia.org/wiki/Loop_(topology) "Loop (topology)") at one with loops at the other; however, unless ${\displaystyle \pi _{1}(X,p)}$ is [abelian](https://en.wikipedia.org/wiki/Abelian_group "Abelian group") this isomorphism is non-unique. Furthermore, the classification of [covering spaces](https://en.wikipedia.org/wiki/Covering_space "Covering space") makes strict reference to particular [subgroups](https://en.wikipedia.org/wiki/Subgroup "Subgroup") of ${\displaystyle \pi _{1}(X,p)}$, specifically distinguishing between isomorphic but [conjugate](https://en.wikipedia.org/wiki/Conjugacy_class "Conjugacy class") subgroups, and therefore amalgamating the elements of an isomorphism class into a single featureless object seriously decreases the level of detail provided by the theory.

[[isomorphism]]

Also, [integers](https://en.wikipedia.org/wiki/Integer "Integer") and [even numbers](https://en.wikipedia.org/wiki/Even_number "Even number") are isomorphic as [ordered sets](https://en.wikipedia.org/wiki/Ordered_set "Ordered set") and [abelian groups](https://en.wikipedia.org/wiki/Abelian_group "Abelian group") (for addition), but cannot be considered equal sets, since one is a [proper subset](https://en.wikipedia.org/wiki/Proper_subset "Proper subset") of the other.

On the other hand, when sets (or other [mathematical objects](https://en.wikipedia.org/wiki/Mathematical_object "Mathematical object")) are specified only by their properties, one often considers two different concrete realizations to be equal and will use the equal sign = to identify them, even if the sets arising from these constructions contain elements that are not set-theoretically equal (or, in some cases, even comparable). This is generally the case for objects defined by [universal properties](https://en.wikipedia.org/wiki/Universal_properties "Universal properties"). For example, the [polynomial rings](https://en.wikipedia.org/wiki/Polynomial_ring "Polynomial ring") ⁠ ${\displaystyle \mathbb {Z} [X,Y]}$ ⁠, ⁠ ${\displaystyle (\mathbb {Z} [X])[Y]}$ ⁠, and ⁠ ${\displaystyle (\mathbb {Z} [Y])[X]}$ ⁠ are considered as equal, since they all satisfy the same universal property. As another example, the [ring localizations](https://en.wikipedia.org/wiki/Localization_of_rings_and_modules "Localization of rings and modules") ${\displaystyle R_{f}}$, ${\displaystyle R_{f^{2}}}$, and ${\displaystyle R[X]/(1-fX)}$ are considered equal for the same reason. In these examples, the "equal" objects contain elements that are not set-theoretically identical, so they are not equal in this strict sense. However, because they are unique up to unique isomorphism, they can be canonically identified and treated as the same mathematical object.

When objects defined by their properties are equated in this way, we can speak of them as unique entities (e.g., *the* Klein four-group or *the* complex numbers), even though two people may have different constructions or realizations in mind. The [rational numbers](https://en.wikipedia.org/wiki/Rational_number "Rational number"), for instance, are formally defined as [equivalence classes](https://en.wikipedia.org/wiki/Equivalence_class "Equivalence class") of pairs of integers. The universal property of the rational numbers is essentially that they form a [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)") that contains the integers and does not contain any proper subfield. Given two fields with these properties, there is a unique field isomorphism between them. This allows identifying these two fields, since every property of one of them can be transferred to the other through the isomorphism. The [real numbers](https://en.wikipedia.org/wiki/Real_number "Real number") that can be expressed as a quotient of integers form the smallest subfield of the reals. There is thus a unique isomorphism from this subfield of the reals to the rational numbers defined by equivalence classes. So, the rational numbers may be identified to the elements of a subset of the real numbers. However, in some contexts this identification is not allowed. For example, in [computer languages](https://en.wikipedia.org/wiki/Computer_language "Computer language") and [type theory](https://en.wikipedia.org/wiki/Type_theory "Type theory"), real numbers and rational numbers have different representations, and the identification must be replaced with a [type conversion](https://en.wikipedia.org/wiki/Type_conversion "Type conversion").

## Notation

The most common notation to denote that two objects *A* and *B* are isomorphic is ${\displaystyle A\cong B}$, and if ${\displaystyle f:A\to B}$ maps *A* isomorphically to *B*, then one can also write ${\displaystyle f:A\;{\overset {\sim }{\longrightarrow }}\;B}$. However, depending on context, some authors may also use symbols including ${\displaystyle \simeq }$, or ${\displaystyle \approx }$ to denote an isomorphism.

[[isomorphism]]

[^2]: Vinberg, Ėrnest Borisovich (2003). [*A Course in Algebra*](https://books.google.com/books?id=kd24d3mwaecC&pg=PA3). American Mathematical Society. p. 3. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [9780821834138](https://en.wikipedia.org/wiki/Special:BookSources/9780821834138 "Special:BookSources/9780821834138").

[^3]: [Awodey, Steve](https://en.wikipedia.org/wiki/Steve_Awodey "Steve Awodey") (2006). ["Isomorphisms"](https://books.google.com/books?id=IK_sIDI2TCwC&pg=PA11). *Category theory*. Oxford University Press. p. 11. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [9780198568612](https://en.wikipedia.org/wiki/Special:BookSources/9780198568612 "Special:BookSources/9780198568612").

[^4]: [Mazur 2007](#CITEREFMazur2007)
