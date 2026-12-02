---
title: "Homomorphism"
source: "https://en.wikipedia.org/wiki/Homomorphism"
author:
  - "[[Wikipedia]]"
published: 2001-08-20
created: 2026-08-10
description:
tags:
  - "clippings"
---

[[homomorphism]] The word *homomorphism* comes from the [Ancient Greek language](https://en.wikipedia.org/wiki/Ancient_Greek_language "Ancient Greek language"): [ὁμός](https://en.wiktionary.org/wiki/%E1%BD%81%CE%BC%CF%8C%CF%82#Ancient_Greek "wikt:ὁμός") (*homos*) meaning "same" and [μορφή](https://en.wiktionary.org/wiki/%CE%BC%CE%BF%CF%81%CF%86%CE%AE#Ancient_Greek "wikt:μορφή") (*morphe*) meaning "form" or "shape". However, the word was apparently introduced to mathematics due to a (mis)translation of German *[ähnlich](https://en.wiktionary.org/wiki/%C3%A4hnlich#German "wikt:ähnlich")* meaning "similar" to ὁμός meaning "same".[^4] The term "homomorphism" appeared as early as 1892, when it was attributed to the German mathematician [Felix Klein](https://en.wikipedia.org/wiki/Felix_Klein "Felix Klein") (1849–1925).[^5]

Homomorphisms of vector spaces are also called [linear maps](https://en.wikipedia.org/wiki/Linear_map "Linear map"), and their study is the subject of [linear algebra](https://en.wikipedia.org/wiki/Linear_algebra "Linear algebra").

The concept of homomorphism has been generalized, under the name of [morphism](https://en.wikipedia.org/wiki/Morphism "Morphism"), to many other structures that either do not have an underlying set, or are not algebraic. This generalization is the starting point of [category theory](https://en.wikipedia.org/wiki/Category_theory "Category theory").

A homomorphism may also be an [isomorphism](https://en.wikipedia.org/wiki/Isomorphism "Isomorphism"), an [endomorphism](https://en.wikipedia.org/wiki/Endomorphism "Endomorphism"), an [automorphism](https://en.wikipedia.org/wiki/Automorphism "Automorphism"), etc. (see below). Each of those can be defined in a way that may be generalized to any class of morphisms.

## Definition

A homomorphism is a map between two [algebraic structures](https://en.wikipedia.org/wiki/Algebraic_structure "Algebraic structure") of the same type (e.g. two groups, two fields, two vector spaces), that preserves the [operations](https://en.wikipedia.org/wiki/Operation_(mathematics) "Operation (mathematics)") of the structures. This means a [map](https://en.wikipedia.org/wiki/Map_(mathematics) "Map (mathematics)") ${\displaystyle f:A\to B}$ between two [sets](https://en.wikipedia.org/wiki/Set_(mathematics) "Set (mathematics)") ${\displaystyle A}$, ${\displaystyle B}$ equipped with the same structure such that, if ${\displaystyle \cdot }$ is an operation of the structure (supposed here, for simplification, to be a [binary operation](https://en.wikipedia.org/wiki/Binary_operation "Binary operation")), then

$$
{\displaystyle f(x\cdot y)=f(x)\cdot f(y)}
$$

for every pair ${\displaystyle x}$, ${\displaystyle y}$ of elements of ${\displaystyle A}$.[^1] One says often that ${\displaystyle f}$ preserves the operation or is compatible with the operation.

Formally, a map ${\displaystyle f:A\to B}$ preserves an operation ${\displaystyle \mu }$ of [arity](https://en.wikipedia.org/wiki/Arity "Arity") ${\displaystyle k}$, defined on both ${\displaystyle A}$ and ${\displaystyle B}$ if

$$
{\displaystyle f(\mu _{A}(a_{1},\ldots ,a_{k}))=\mu _{B}(f(a_{1}),\ldots ,f(a_{k})),}
$$

for all elements ${\displaystyle a_{1},...,a_{k}}$ in ${\displaystyle A}$.

The operations that must be preserved by a homomorphism include [0-ary operations](https://en.wikipedia.org/wiki/0-ary_function "0-ary function"), that is the constants. In particular, when an [identity element](https://en.wikipedia.org/wiki/Identity_element "Identity element") is required by the type of structure, the identity element of the first structure must be mapped to the corresponding identity element of the second structure.

For example:

- A [semigroup homomorphism](https://en.wikipedia.org/wiki/Semigroup_homomorphism "Semigroup homomorphism") is a map between [semigroups](https://en.wikipedia.org/wiki/Semigroup "Semigroup") that preserves the semigroup operation.
- A [monoid homomorphism](https://en.wikipedia.org/wiki/Monoid_homomorphism "Monoid homomorphism") is a map between [monoids](https://en.wikipedia.org/wiki/Monoid "Monoid") that preserves the monoid operation and maps the identity element of the first monoid to that of the second monoid (the identity element is a [0-ary operation](https://en.wikipedia.org/wiki/0-ary_function "0-ary function")).
- A [group homomorphism](https://en.wikipedia.org/wiki/Group_homomorphism "Group homomorphism") is a map between [groups](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)") that preserves the group operation. This implies that the group homomorphism maps the identity element of the first group to the identity element of the second group, and maps the [inverse](https://en.wikipedia.org/wiki/Inverse_element "Inverse element") of an element of the first group to the inverse of the image of this element. Thus a semigroup homomorphism between groups is necessarily a group homomorphism.
- A [ring homomorphism](https://en.wikipedia.org/wiki/Ring_homomorphism "Ring homomorphism") is a map between [rings](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)") that preserves the ring addition, the ring multiplication, and the [multiplicative identity](https://en.wikipedia.org/wiki/Multiplicative_identity "Multiplicative identity"). Whether the multiplicative identity is to be preserved depends upon the definition of *ring* in use. If the multiplicative identity is not preserved, one has a [rng](https://en.wikipedia.org/wiki/Rng_(algebra) "Rng (algebra)") homomorphism.
- A [linear map](https://en.wikipedia.org/wiki/Linear_map "Linear map") is a homomorphism of [vector spaces](https://en.wikipedia.org/wiki/Vector_space "Vector space"); that is, a group homomorphism between vector spaces that preserves the abelian group structure and [scalar multiplication](https://en.wikipedia.org/wiki/Scalar_multiplication "Scalar multiplication").
- A [module homomorphism](https://en.wikipedia.org/wiki/Module_homomorphism "Module homomorphism"), also called a linear map between [modules](https://en.wikipedia.org/wiki/Module_(mathematics) "Module (mathematics)"), is defined similarly.
- An [algebra homomorphism](https://en.wikipedia.org/wiki/Algebra_homomorphism "Algebra homomorphism") is a map that preserves the [algebra](https://en.wikipedia.org/wiki/Algebra_over_a_field "Algebra over a field") operations.

An algebraic structure may have more than one operation, and a homomorphism is required to preserve each operation. Thus a map that preserves only some of the operations is not a homomorphism of the structure, but only a homomorphism of the substructure obtained by considering only the preserved operations. For example, a map between monoids that preserves the monoid operation and not the identity element, is not a monoid homomorphism, but only a semigroup homomorphism.

The notation for the operations does not need to be the same in the source and the target of a homomorphism. For example, [[homomorphism]] It is even an isomorphism (see below), as its [inverse function](https://en.wikipedia.org/wiki/Inverse_function "Inverse function"), the [natural logarithm](https://en.wikipedia.org/wiki/Natural_logarithm "Natural logarithm"), satisfies

$$
{\displaystyle \ln(xy)=\ln(x)+\ln(y),}
$$

 and is also a group homomorphism.

## Examples

![](https://upload.wikimedia.org/wikipedia/commons/thumb/a/a3/Exponentiation_as_monoid_homomorphism_svg.svg/250px-Exponentiation_as_monoid_homomorphism_svg.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Monoid homomorphism {\\displaystyle f} from the monoid ( N, +, 0) to the monoid, ×, 1), defined by {\\displaystyle f(x)=2^{x}}. It is injective, but not surjective.

The [real numbers](https://en.wikipedia.org/wiki/Real_number "Real number") are a [ring](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)"), having both addition and multiplication. The set of all 2×2 [matrices](https://en.wikipedia.org/wiki/Matrix_(mathematics) "Matrix (mathematics)") is also a ring, under [matrix addition](https://en.wikipedia.org/wiki/Matrix_addition "Matrix addition") and [matrix multiplication](https://en.wikipedia.org/wiki/Matrix_multiplication "Matrix multiplication"). If we define a function between these rings as follows:

$$
{\displaystyle f(r)={\begin{pmatrix}r&0\\0&r\end{pmatrix}}}
$$

where r is a real number, then f is a homomorphism of rings, since f preserves both addition:

$$
{\displaystyle f(r+s)={\begin{pmatrix}r+s&0\\0&r+s\end{pmatrix}}={\begin{pmatrix}r&0\\0&r\end{pmatrix}}+{\begin{pmatrix}s&0\\0&s\end{pmatrix}}=f(r)+f(s)}
$$

and multiplication:

$$
{\displaystyle f(rs)={\begin{pmatrix}rs&0\\0&rs\end{pmatrix}}={\begin{pmatrix}r&0\\0&r\end{pmatrix}}{\begin{pmatrix}s&0\\0&s\end{pmatrix}}=f(r)\,f(s).}
$$

For another example, the nonzero [complex numbers](https://en.wikipedia.org/wiki/Complex_number "Complex number") form a [group](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)") under the operation of multiplication, as do the nonzero real numbers. (Zero must be excluded from both groups since it does not have a [multiplicative inverse](https://en.wikipedia.org/wiki/Multiplicative_inverse "Multiplicative inverse"), which is required for elements of a group.) Define a function ${\displaystyle f}$ from the nonzero complex numbers to the nonzero real numbers by

$$
{\displaystyle f(z)=|z|.}
$$

That is, ${\displaystyle f}$ is the [absolute value](https://en.wikipedia.org/wiki/Absolute_value "Absolute value") (or modulus) of the complex number ${\displaystyle z}$. Then ${\displaystyle f}$ is a homomorphism of groups, since it preserves multiplication:

$$
{\displaystyle f(z_{1}z_{2})=|z_{1}z_{2}|=|z_{1}||z_{2}|=f(z_{1})f(z_{2}).}
$$

Note that *f* cannot be extended to a homomorphism of rings (from the complex numbers to the real numbers), since it does not preserve addition:

$$
{\displaystyle |z_{1}+z_{2}|\neq |z_{1}|+|z_{2}|.}
$$

As another example, the diagram shows a [monoid](https://en.wikipedia.org/wiki/Monoid "Monoid") homomorphism ${\displaystyle f}$ from the monoid ${\displaystyle (\mathbb {N} ,+,0)}$ to the monoid ${\displaystyle (\mathbb {N} ,\times ,1)}$. Due to the different names of corresponding operations, the structure preservation properties satisfied by ${\displaystyle f}$ amount to ${\displaystyle f(x+y)=f(x)\times f(y)}$ and ${\displaystyle f(0)=1}$.

A [composition algebra](https://en.wikipedia.org/wiki/Composition_algebra "Composition algebra") ${\displaystyle A}$ over a field ${\displaystyle F}$ has a [quadratic form](https://en.wikipedia.org/wiki/Quadratic_form "Quadratic form"), called a *norm*, ${\displaystyle N:A\to F}$, which is a group homomorphism from the [multiplicative group](https://en.wikipedia.org/wiki/Multiplicative_group "Multiplicative group") of ${\displaystyle A}$ to the multiplicative group of ${\displaystyle F}$.

## Special homomorphisms

Several kinds of homomorphisms have a specific name, which is also defined for general [morphisms](https://en.wikipedia.org/wiki/Morphism "Morphism").

![](https://upload.wikimedia.org/wikipedia/commons/thumb/c/c0/Venn_Diagram_of_Homomorphisms.jpg/250px-Venn_Diagram_of_Homomorphisms.jpg?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

General relationship of homomorphisms (including inner automorphisms, labelled as "Inner")

### Isomorphism

An [isomorphism](https://en.wikipedia.org/wiki/Isomorphism "Isomorphism") between [algebraic structures](https://en.wikipedia.org/wiki/Algebraic_structure "Algebraic structure") of the same type is commonly defined as a [bijective](https://en.wikipedia.org/wiki/Bijective "Bijective") homomorphism.[^8]<sup><span title="Page / location: 134">: 134</span> </sup> [^9]<sup><span title="Page / location: 28">: 28</span></sup>

In the more general context of [category theory](https://en.wikipedia.org/wiki/Category_theory "Category theory"), an isomorphism is defined as a [morphism](https://en.wikipedia.org/wiki/Morphism "Morphism") that has an [inverse](https://en.wikipedia.org/wiki/Inverse_function "Inverse function") that is also a morphism. In the specific case of algebraic structures, the two definitions are equivalent, although they may differ for non-algebraic structures, which have an underlying set.

More precisely, if

$$
{\displaystyle f:A\to B}
$$

is a (homo)morphism, it has an inverse if there exists a homomorphism

$$
{\displaystyle g:B\to A}
$$

such that

$$
{\displaystyle f\circ g=\operatorname {Id} _{B}\qquad {\text{and}}\qquad g\circ f=\operatorname {Id} _{A}.}
$$

If ${\displaystyle A}$ and ${\displaystyle B}$ have underlying sets, and ${\displaystyle f:A\to B}$ has an inverse ${\displaystyle g}$, then ${\displaystyle f}$ is bijective. In fact, ${\displaystyle f}$ is [injective](https://en.wikipedia.org/wiki/Injective "Injective"), as ${\displaystyle f(x)=f(y)}$ implies ${\displaystyle x=g(f(x))=g(f(y))=y}$, and ${\displaystyle f}$ is [surjective](https://en.wikipedia.org/wiki/Surjective "Surjective"), as, for any ${\displaystyle x}$ in ${\displaystyle B}$, one has ${\displaystyle x=f(g(x))}$, and ${\displaystyle x}$ is the image of an element of ${\displaystyle A}$.

Conversely, if ${\displaystyle f:A\to B}$ is a bijective homomorphism between algebraic structures, let ${\displaystyle g:B\to A}$ be the map such that ${\displaystyle g(y)}$ is the unique element ${\displaystyle x}$ of ${\displaystyle A}$ such that ${\displaystyle f(x)=y}$. One has ${\displaystyle f\circ g=\operatorname {Id} _{B}{\text{ and }}g\circ f=\operatorname {Id} _{A},}$ and it remains only to show that *g* is a homomorphism. If ${\displaystyle *}$ is a binary operation of the structure, for every pair ${\displaystyle x}$, ${\displaystyle y}$ of elements of ${\displaystyle B}$, one has

$$
{\displaystyle g(x*_{B}y)=g(f(g(x))*_{B}f(g(y)))=g(f(g(x)*_{A}g(y)))=g(x)*_{A}g(y),}
$$

and ${\displaystyle g}$ is thus compatible with ${\displaystyle *.}$ As the proof is similar for any [arity](https://en.wikipedia.org/wiki/Arity "Arity"), this shows that ${\displaystyle g}$ is a homomorphism.

This proof does not work for non-algebraic structures. For example, for [topological spaces](https://en.wikipedia.org/wiki/Topological_space "Topological space"), a morphism is a [continuous map](https://en.wikipedia.org/wiki/Continuous_map "Continuous map"), and the inverse of a bijective continuous map is not necessarily continuous. An isomorphism of topological spaces, called [homeomorphism](https://en.wikipedia.org/wiki/Homeomorphism "Homeomorphism") or bicontinuous map, is thus a bijective continuous map, whose inverse is also continuous.

### Endomorphism

An [endomorphism](https://en.wikipedia.org/wiki/Endomorphism "Endomorphism") is a homomorphism whose [domain](https://en.wikipedia.org/wiki/Domain_of_a_function "Domain of a function") equals the [codomain](https://en.wikipedia.org/wiki/Codomain "Codomain"), or, more generally, a [morphism](https://en.wikipedia.org/wiki/Morphism "Morphism") whose source is equal to its target.[^8]<sup><span title="Page / location: 135">: 135</span></sup>

The endomorphisms of an algebraic structure, or of an object of a [category](https://en.wikipedia.org/wiki/Category_(mathematics) "Category (mathematics)"), form a [monoid](https://en.wikipedia.org/wiki/Monoid "Monoid") under composition.

The endomorphisms of a [vector space](https://en.wikipedia.org/wiki/Vector_space "Vector space") or of a [module](https://en.wikipedia.org/wiki/Module_(mathematics) "Module (mathematics)") form a [ring](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)"). In the case of a vector space or a [free module](https://en.wikipedia.org/wiki/Free_module "Free module") of finite [dimension](https://en.wikipedia.org/wiki/Dimension_(vector_space) "Dimension (vector space)"), the choice of a [basis](https://en.wikipedia.org/wiki/Basis_(vector_space) "Basis (vector space)") induces a [ring isomorphism](https://en.wikipedia.org/wiki/Ring_isomorphism "Ring isomorphism") between the ring of endomorphisms and the ring of [square matrices](https://en.wikipedia.org/wiki/Square_matrices "Square matrices") of the same dimension.

### Automorphism

An [automorphism](https://en.wikipedia.org/wiki/Automorphism "Automorphism") is an endomorphism that is also an isomorphism.[^8]<sup><span title="Page / location: 135">: 135</span></sup>

The automorphisms of an algebraic structure or of an object of a category form a [group](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)") under composition, which is called the [automorphism group](https://en.wikipedia.org/wiki/Automorphism_group "Automorphism group") of the structure.

Many groups that have received a name are automorphism groups of some algebraic structure. For example, the [general linear group](https://en.wikipedia.org/wiki/General_linear_group "General linear group") ${\displaystyle \operatorname {GL} _{n}(k)}$ is the automorphism group of a [vector space](https://en.wikipedia.org/wiki/Vector_space "Vector space") of dimension ${\displaystyle n}$ over a [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)") ${\displaystyle k}$.

The automorphism groups of [fields](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)") were introduced by [Évariste Galois](https://en.wikipedia.org/wiki/%C3%89variste_Galois "Évariste Galois") for studying the [roots](https://en.wikipedia.org/wiki/Root_of_a_polynomial "Root of a polynomial") of [polynomials](https://en.wikipedia.org/wiki/Polynomial "Polynomial"), and are the basis of [Galois theory](https://en.wikipedia.org/wiki/Galois_theory "Galois theory").

### Monomorphism

For algebraic structures, [monomorphisms](https://en.wikipedia.org/wiki/Monomorphism "Monomorphism") are commonly defined as [injective](https://en.wikipedia.org/wiki/Injective "Injective") homomorphisms.[^8]<sup><span title="Page / location: 134">: 134</span> </sup> [^9]<sup><span title="Page / location: 29">: 29</span></sup>

In the more general context of [category theory](https://en.wikipedia.org/wiki/Category_theory "Category theory"), a monomorphism is defined as a [morphism](https://en.wikipedia.org/wiki/Morphism "Morphism") that is **[left cancelable](https://en.wikipedia.org/wiki/Cancellation_property "Cancellation property")**.[^10] This means that a (homo)morphism ${\displaystyle f:A\to B}$ is a monomorphism if, for any pair ${\displaystyle g}$, ${\displaystyle h}$ of morphisms from any other object ${\displaystyle C}$ to ${\displaystyle A}$, then ${\displaystyle f\circ g=f\circ h}$ implies ${\displaystyle g=h}$.

These two definitions of *monomorphism* are equivalent for all common algebraic structures. More precisely, they are equivalent for [fields](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)"), for which every homomorphism is a monomorphism, and for [varieties](https://en.wikipedia.org/wiki/Variety_(universal_algebra) "Variety (universal algebra)") of [universal algebra](https://en.wikipedia.org/wiki/Universal_algebra "Universal algebra"), that is algebraic structures for which operations and axioms (identities) are defined without any restriction (the fields do not form a variety, as the [multiplicative inverse](https://en.wikipedia.org/wiki/Multiplicative_inverse "Multiplicative inverse") is defined either as a [unary operation](https://en.wikipedia.org/wiki/Unary_operation "Unary operation") or as a property of the multiplication, which are, in both cases, defined only for nonzero elements).

In particular, the two definitions of a monomorphism are equivalent for [sets](https://en.wikipedia.org/wiki/Set_(mathematics) "Set (mathematics)"), [magmas](https://en.wikipedia.org/wiki/Magma_(algebra) "Magma (algebra)"), [semigroups](https://en.wikipedia.org/wiki/Semigroup "Semigroup"), [monoids](https://en.wikipedia.org/wiki/Monoid "Monoid"), [groups](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)"), [rings](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)"), [fields](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)"), [vector spaces](https://en.wikipedia.org/wiki/Vector_space "Vector space") and [modules](https://en.wikipedia.org/wiki/Module_(mathematics) "Module (mathematics)").

A **[split monomorphism](https://en.wikipedia.org/wiki/Split_monomorphism "Split monomorphism")** is a homomorphism that has a [left inverse](https://en.wikipedia.org/wiki/Inverse_function#Left_and_right_inverses "Inverse function") and thus it is itself a right inverse of that other homomorphism. That is, a homomorphism ${\displaystyle f\colon A\to B}$ is a split monomorphism if there exists a homomorphism ${\displaystyle g\colon B\to A}$ such that ${\displaystyle g\circ f=\operatorname {Id} _{A}.}$ A split monomorphism is always a monomorphism, for both meanings of *monomorphism*. For sets and vector spaces, every monomorphism is a split monomorphism, but this property does not hold for most common algebraic structures.

| show  Proof of the equivalence of the two definitions of monomorphisms |
| --- |
| *An injective homomorphism is left cancelable*: If ${\displaystyle f\circ g=f\circ h,}$ one has ${\displaystyle f(g(x))=f(h(x))}$ for every ${\displaystyle x}$ in ${\displaystyle C}$, the common source of ${\displaystyle g}$ and ${\displaystyle h}$. If ${\displaystyle f}$ is injective, then ${\displaystyle g(x)=h(x)}$, and thus ${\displaystyle g=h}$. This proof works not only for algebraic structures, but also for any [category](https://en.wikipedia.org/wiki/Category_(mathematics) "Category (mathematics)") whose objects are sets and arrows are maps between these sets. For example, an injective continuous map is a monomorphism in the category of [topological spaces](https://en.wikipedia.org/wiki/Topological_space "Topological space").  For proving that, conversely, a left cancelable homomorphism is injective, it is useful to consider a *[free object](https://en.wikipedia.org/wiki/Free_object "Free object") on ${\displaystyle x}$*. Given a [variety](https://en.wikipedia.org/wiki/Variety_(universal_algebra) "Variety (universal algebra)") of algebraic structures a free object on ${\displaystyle x}$ is a pair consisting of an algebraic structure ${\displaystyle L}$ of this variety and an element ${\displaystyle x}$ of ${\displaystyle L}$ satisfying the following [universal property](https://en.wikipedia.org/wiki/Universal_property "Universal property"): for every structure ${\displaystyle S}$ of the variety, and every element ${\displaystyle s}$ of ${\displaystyle S}$, there is a unique homomorphism ${\displaystyle f:L\to S}$ such that ${\displaystyle f(x)=s}$. For example, for sets, the free object on ${\displaystyle x}$ is simply ${\displaystyle \{x\}}$; for [semigroups](https://en.wikipedia.org/wiki/Semigroup "Semigroup"), the free object on ${\displaystyle x}$ is ${\displaystyle \{x,x^{2},\ldots ,x^{n},\ldots \},}$ which, as, a semigroup, is isomorphic to the additive semigroup of the positive integers; for [monoids](https://en.wikipedia.org/wiki/Monoid "Monoid"), the free object on ${\displaystyle x}$ is ${\displaystyle \{1,x,x^{2},\ldots ,x^{n},\ldots \},}$ which, as, a monoid, is isomorphic to the additive monoid of the nonnegative integers; for [groups](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)"), the free object on ${\displaystyle x}$ is the [infinite cyclic group](https://en.wikipedia.org/wiki/Infinite_cyclic_group "Infinite cyclic group") ${\displaystyle \{\ldots ,x^{-n},\ldots ,x^{-1},1,x,x^{2},\ldots ,x^{n},\ldots \},}$ which, as, a group, is isomorphic to the additive group of the integers; for [rings](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)"), the free object on ${\displaystyle x}$ is the [polynomial ring](https://en.wikipedia.org/wiki/Polynomial_ring "Polynomial ring") ${\displaystyle \mathbb {Z} [x];}$ for [vector spaces](https://en.wikipedia.org/wiki/Vector_space "Vector space") or [modules](https://en.wikipedia.org/wiki/Module_(mathematics) "Module (mathematics)"), the free object on ${\displaystyle x}$ is the vector space or free module that has ${\displaystyle x}$ as a basis.  *If a free object over ${\displaystyle x}$ exists, then every left cancelable homomorphism is injective*: let ${\displaystyle f\colon A\to B}$ be a left cancelable homomorphism, and ${\displaystyle a}$ and ${\displaystyle b}$ be two elements of ${\displaystyle A}$ such ${\displaystyle f(a)=f(b)}$. By definition of the free object ${\displaystyle F}$, there exist homomorphisms ${\displaystyle g}$ and ${\displaystyle h}$ from ${\displaystyle F}$ to ${\displaystyle A}$ such that ${\displaystyle g(x)=a}$ and ${\displaystyle h(x)=b}$. As ${\displaystyle f(g(x))=f(h(x))}$, one has ${\displaystyle f\circ g=f\circ h,}$ by the uniqueness in the definition of a universal property. As ${\displaystyle f}$ is left cancelable, one has ${\displaystyle g=h}$, and thus ${\displaystyle a=b}$. Therefore, ${\displaystyle f}$ is injective.  *Existence of a free object on ${\displaystyle x}$ for a [variety](https://en.wikipedia.org/wiki/Variety_(universal_algebra) "Variety (universal algebra)")* (see also [Free object § Existence](https://en.wikipedia.org/wiki/Free_object#Existence "Free object")): For building a free object over ${\displaystyle x}$, consider the set ${\displaystyle W}$ of the [well-formed formulas](https://en.wikipedia.org/wiki/Well-formed_formula "Well-formed formula") built up from ${\displaystyle x}$ and the operations of the structure. Two such formulas are said equivalent if one may pass from one to the other by applying the axioms ([identities](https://en.wikipedia.org/wiki/Identity_(mathematics) "Identity (mathematics)") of the structure). This defines an [equivalence relation](https://en.wikipedia.org/wiki/Equivalence_relation "Equivalence relation"), if the identities are not subject to conditions, that is if one works with a variety. Then the operations of the variety are well defined on the set of [equivalence classes](https://en.wikipedia.org/wiki/Equivalence_class "Equivalence class") of ${\displaystyle W}$ for this relation. It is straightforward to show that the resulting object is a free object on ${\displaystyle x}$. |

### Epimorphism

In [algebra](https://en.wikipedia.org/wiki/Algebra "Algebra"), **epimorphisms** are often defined as [surjective](https://en.wikipedia.org/wiki/Surjective "Surjective") homomorphisms.[^8]<sup><span title="Page / location: 134">: 134</span> </sup> [^9]<sup><span title="Page / location: 43">: 43</span> </sup> On the other hand, in [category theory](https://en.wikipedia.org/wiki/Category_theory "Category theory"), [epimorphisms](https://en.wikipedia.org/wiki/Epimorphism "Epimorphism") are defined as **right cancelable** [morphisms](https://en.wikipedia.org/wiki/Morphism "Morphism").[^10] This means that a (homo)morphism ${\displaystyle f:A\to B}$ is an epimorphism if, for any pair ${\displaystyle g}$, ${\displaystyle h}$ of morphisms from ${\displaystyle B}$ to any other object ${\displaystyle C}$, the equality ${\displaystyle g\circ f=h\circ f}$ implies ${\displaystyle g=h}$.

A surjective homomorphism is always right cancelable, but the converse is not always true for algebraic structures. However, the two definitions of *epimorphism* are equivalent for [sets](https://en.wikipedia.org/wiki/Set_(mathematics) "Set (mathematics)"), [vector spaces](https://en.wikipedia.org/wiki/Vector_space "Vector space"), [abelian groups](https://en.wikipedia.org/wiki/Abelian_group "Abelian group"), [modules](https://en.wikipedia.org/wiki/Module_(mathematics) "Module (mathematics)") (see below for a proof), and [groups](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)").[^6] The importance of these structures in all mathematics, especially in [linear algebra](https://en.wikipedia.org/wiki/Linear_algebra "Linear algebra") and [homological algebra](https://en.wikipedia.org/wiki/Homological_algebra "Homological algebra"), may explain the coexistence of two non-equivalent definitions.

Algebraic structures for which there exist non-surjective epimorphisms include [semigroups](https://en.wikipedia.org/wiki/Semigroup "Semigroup") and [rings](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)"). The most basic example is the inclusion of [integers](https://en.wikipedia.org/wiki/Integer "Integer") into [rational numbers](https://en.wikipedia.org/wiki/Rational_number "Rational number"), which is a homomorphism of rings and of multiplicative semigroups. For both structures it is a monomorphism and a non-surjective epimorphism, but not an isomorphism.[^10] [^7]

A wide generalization of this example is the [localization of a ring](https://en.wikipedia.org/wiki/Localization_of_a_ring "Localization of a ring") by a multiplicative set. Every localization is a ring epimorphism, which is not, in general, surjective. As localizations are fundamental in [commutative algebra](https://en.wikipedia.org/wiki/Commutative_algebra "Commutative algebra") and [algebraic geometry](https://en.wikipedia.org/wiki/Algebraic_geometry "Algebraic geometry"), this may explain why in these areas, the definition of epimorphisms as right cancelable homomorphisms is generally preferred.

A **[split epimorphism](https://en.wikipedia.org/wiki/Split_epimorphism "Split epimorphism")** is a homomorphism that has a [right inverse](https://en.wikipedia.org/wiki/Inverse_function#Left_and_right_inverses "Inverse function") and thus it is itself a left inverse of that other homomorphism. That is, a homomorphism ${\displaystyle f\colon A\to B}$ is a split epimorphism if there exists a homomorphism ${\displaystyle g\colon B\to A}$ such that ${\displaystyle f\circ g=\operatorname {Id} _{B}.}$ A split epimorphism is always an epimorphism, for both meanings of *epimorphism*. For sets and vector spaces, every epimorphism is a split epimorphism, but this property does not hold for most common algebraic structures.

In summary, one has

$$
{\displaystyle {\text{split epimorphism}}\implies {\text{epimorphism (surjective)}}\implies {\text{epimorphism (right cancelable)}};}
$$

the last implication is an equivalence for sets, vector spaces, modules, abelian groups, and groups; the first implication is an equivalence for sets and vector spaces.

| show  Equivalence of the two definitions of epimorphism |
| --- |
| Let ${\displaystyle f\colon A\to B}$ be a homomorphism. We want to prove that if it is not surjective, it is not right cancelable.  In the case of sets, let ${\displaystyle b}$ be an element of ${\displaystyle B}$ that not belongs to ${\displaystyle f(A)}$, and define ${\displaystyle g,h\colon B\to B}$ such that ${\displaystyle g}$ is the [identity function](https://en.wikipedia.org/wiki/Identity_function "Identity function"), and that ${\displaystyle h(x)=x}$ for every ${\displaystyle x\in B,}$ except that ${\displaystyle h(b)}$ is any other element of ${\displaystyle B}$. Clearly ${\displaystyle f}$ is not right cancelable, as ${\displaystyle g\neq h}$ and ${\displaystyle g\circ f=h\circ f.}$  In the case of vector spaces, abelian groups and modules, the proof relies on the existence of [cokernels](https://en.wikipedia.org/wiki/Cokernel "Cokernel") and on the fact that the [zero maps](https://en.wikipedia.org/wiki/Zero_map "Zero map") are homomorphisms: let ${\displaystyle C}$ be the cokernel of ${\displaystyle f}$, and ${\displaystyle g\colon B\to C}$ be the canonical map, such that ${\displaystyle g(f(A))=0}$. Let ${\displaystyle h\colon B\to C}$ be the zero map. If ${\displaystyle f}$ is not surjective, ${\displaystyle C\neq 0}$, and thus ${\displaystyle g\neq h}$ (one is a zero map, while the other is not). Thus ${\displaystyle f}$ is not cancelable, as ${\displaystyle g\circ f=h\circ f}$ (both are the zero map from ${\displaystyle A}$ to ${\displaystyle C}$). |

## Kernel

Any homomorphism ${\displaystyle f:X\to Y}$ defines an [equivalence relation](https://en.wikipedia.org/wiki/Equivalence_relation "Equivalence relation") ${\displaystyle \sim }$ on ${\displaystyle X}$ by ${\displaystyle a\sim b}$ if and only if ${\displaystyle f(a)=f(b)}$. The relation ${\displaystyle \sim }$ is called the **kernel** of ${\displaystyle f}$. It is a [congruence relation](https://en.wikipedia.org/wiki/Congruence_relation "Congruence relation") on ${\displaystyle X}$. The [quotient set](https://en.wikipedia.org/wiki/Quotient_set "Quotient set") ${\displaystyle X/{\sim }}$ can then be given a structure of the same type as ${\displaystyle X}$, in a natural way, by defining the operations of the quotient set by ${\displaystyle [x]\ast [y]=[x\ast y]}$, for each operation ${\displaystyle \ast }$ of ${\displaystyle X}$. In that case the image of ${\displaystyle X}$ in ${\displaystyle Y}$ under the homomorphism ${\displaystyle f}$ is necessarily [isomorphic](https://en.wikipedia.org/wiki/Isomorphic "Isomorphic") to ${\displaystyle X/\!\sim }$; this fact is one of the [isomorphism theorems](https://en.wikipedia.org/wiki/Isomorphism_theorem "Isomorphism theorem").

When the algebraic structure is a [group](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)") for some operation, the [equivalence class](https://en.wikipedia.org/wiki/Equivalence_class "Equivalence class") ${\displaystyle K}$ of the [identity element](https://en.wikipedia.org/wiki/Identity_element "Identity element") of this operation suffices to characterize the equivalence relation. In this case, the quotient by the equivalence relation is denoted by ${\displaystyle X/K}$ (usually read as " ${\displaystyle X}$ [mod](https://en.wikipedia.org/wiki/Ideal_(ring_theory) "Ideal (ring theory)") ${\displaystyle K}$ "). Also in this case, it is ${\displaystyle K}$, rather than ${\displaystyle \sim }$, that is called the [kernel](https://en.wikipedia.org/wiki/Kernel_(algebra) "Kernel (algebra)") of ${\displaystyle f}$. The kernels of homomorphisms of a given type of algebraic structure are naturally equipped with some structure. This structure type of the kernels is the same as the considered structure, in the case of [abelian groups](https://en.wikipedia.org/wiki/Abelian_group "Abelian group"), [vector spaces](https://en.wikipedia.org/wiki/Vector_space "Vector space") and [modules](https://en.wikipedia.org/wiki/Module_(mathematics) "Module (mathematics)"), but is different and has received a specific name in other cases, such as [normal subgroup](https://en.wikipedia.org/wiki/Normal_subgroup "Normal subgroup") for kernels of [group homomorphisms](https://en.wikipedia.org/wiki/Group_homomorphisms "Group homomorphisms") and [ideals](https://en.wikipedia.org/wiki/Ideal_(ring_theory) "Ideal (ring theory)") for kernels of [ring homomorphisms](https://en.wikipedia.org/wiki/Ring_homomorphism "Ring homomorphism") (in the case of non-commutative rings, the kernels are the [two-sided ideals](https://en.wikipedia.org/wiki/Two-sided_ideal "Two-sided ideal")).

## Relational structures

In [model theory](https://en.wikipedia.org/wiki/Model_theory "Model theory"), the notion of an algebraic structure is generalized to structures involving both operations and relations. Let *L* be a signature consisting of function and relation symbols, and *A*, *B* be two *L* -structures. Then a **homomorphism** from *A* to *B* is a mapping *h* from the domain of *A* to the domain of *B* such that

- *h* (*F* <sup><i>A</i></sup> (*a* <sub>1</sub>,...,*a* <sub><i>n</i></sub>)) = *F* <sup><i>B</i></sup> (*h* (*a* <sub>1</sub>),...,*h* (*a* <sub><i>n</i></sub>)) for each *n* -ary function symbol *F* in *L*,
- *R* <sup><i>A</i></sup> (*a* <sub>1</sub>,...,*a* <sub><i>n</i></sub>) implies *R* <sup><i>B</i></sup> (*h* (*a* <sub>1</sub>),...,*h* (*a* <sub><i>n</i></sub>)) for each *n* -ary relation symbol *R* in *L*.

In the special case with just one binary relation, we obtain the notion of a [graph homomorphism](https://en.wikipedia.org/wiki/Graph_homomorphism "Graph homomorphism").[^13]

## Formal language theory

Homomorphisms are also used in the study of [formal languages](https://en.wikipedia.org/wiki/Formal_language "Formal language") [^14] and are often briefly referred to as *morphisms*.[^15] Given alphabets ${\displaystyle \Sigma _{1}}$ and ${\displaystyle \Sigma _{2}}$, a function ${\displaystyle h\colon \Sigma _{1}^{*}\to \Sigma _{2}^{*}}$ such that ${\displaystyle h(uv)=h(u)h(v)}$ for all ${\displaystyle u,v\in \Sigma _{1}}$ is called a *homomorphism* on ${\displaystyle \Sigma _{1}^{*}}$.[^2] If ${\displaystyle h}$ is a homomorphism on ${\displaystyle \Sigma _{1}^{*}}$ and ${\displaystyle \varepsilon }$ denotes the empty string, then ${\displaystyle h}$ is called an ${\displaystyle \varepsilon }$ *\-free homomorphism* when ${\displaystyle h(x)\neq \varepsilon }$ for all ${\displaystyle x\neq \varepsilon }$ in ${\displaystyle \Sigma _{1}^{*}}$.

A homomorphism ${\displaystyle h\colon \Sigma _{1}^{*}\to \Sigma _{2}^{*}}$ on ${\displaystyle \Sigma _{1}^{*}}$ that satisfies ${\displaystyle |h(a)|=k}$ for all ${\displaystyle a\in \Sigma _{1}}$ is called a ${\displaystyle k}$ *\-uniform* homomorphism.[^16] If ${\displaystyle |h(a)|=1}$ for all ${\displaystyle a\in \Sigma _{1}}$ (that is, ${\displaystyle h}$ is 1-uniform), then ${\displaystyle h}$ is also called a *coding* or a *projection*.

The set ${\displaystyle \Sigma ^{*}}$ of words formed from the alphabet ${\displaystyle \Sigma }$ may be thought of as the [free monoid](https://en.wikipedia.org/wiki/Free_monoid "Free monoid") generated by ${\displaystyle \Sigma }$. Here the monoid operation is [concatenation](https://en.wikipedia.org/wiki/Concatenation "Concatenation") and the identity element is the empty word. From this perspective, a language homomorphism is precisely a monoid homomorphism.[^3]

[^1]: As it is often the case, but not always, the same symbol for the operation of both ${\displaystyle A}$ and ${\displaystyle B}$ was used here.

[^2]: The ∗ denotes the [Kleene star](https://en.wikipedia.org/wiki/Kleene_star "Kleene star") operation, while Σ <sup>∗</sup> denotes the set of words formed from the alphabet Σ, including the empty word. Juxtaposition of terms denotes [concatenation](https://en.wikipedia.org/wiki/Concatenation "Concatenation"). For example, *h* (*u*) *h* (*v*) denotes the concatenation of *h* (*u*) with *h* (*v*).

[^3]: We are assured that a language homomorphism *h* maps the empty word *ε* to the empty word. Since *h* (*ε*) = *h* (*εε*) = *h* (*ε*) *h* (*ε*), the number *w* of characters in *h* (*ε*) equals the number 2 *w* of characters in *h* (*ε*) *h* (*ε*). Hence *w* = 0 and *h* (*ε*) has null length.

[^4]: Fricke, Robert (1897–1912). [*Vorlesungen über die Theorie der automorphen Functionen*](https://archive.org/details/vorlesungenber01fricuoft/page/n5/mode/2up) (in German). B. G. Teubner. [OCLC](https://en.wikipedia.org/wiki/OCLC_(identifier) "OCLC (identifier)") [29857037](https://search.worldcat.org/oclc/29857037).

[^5]: See:

[^6]: Ritter, Ernst (1892). ["Die eindeutigen automorphen Formen vom Geschlecht Null, eine Revision und Erweiterung der Poincaré'schen Sätze"](https://babel.hathitrust.org/cgi/pt?id=hvd.32044102918109&view=1up&seq=15) \[The unique automorphic forms of genus zero, a revision and extension of Poincaré's theorem\]. *Mathematische Annalen* (in German). **41**: 1–82. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1007/BF01443449](https://doi.org/10.1007%2FBF01443449). [S2CID](https://en.wikipedia.org/wiki/S2CID_(identifier) "S2CID (identifier)") [121524108](https://api.semanticscholar.org/CorpusID:121524108). \[footnote p. 22:\] Ich will nach einem Vorschlage von Hrn. Prof. Klein statt der umständlichen und nicht immer ausreichenden Bezeichnungen: 'holoedrisch, bezw. hemiedrisch u.s.w. isomorph' die Benennung 'isomorph' auf den Fall des *holoedrischen* Isomorphismus zweier Gruppen einschränken, sonst aber von 'Homomorphismus' sprechen,... \[Following a suggestion of Prof. Klein, instead of the cumbersome and not always satisfactory designations "holohedric, or hemihedric, etc. isomorphic", I will limit the denomination "isomorphic" to the case of a *holohedric* isomorphism of two groups; otherwise, however, \[I will\] speak of a "homomorphism",...\]

[^7]: Fricke, Robert (1892). ["Ueber den arithmetischen Charakter der zu den Verzweigungen (2,3,7) und (2,4,7) gehörenden Dreiecksfunctionen"](https://babel.hathitrust.org/cgi/pt?id=hvd.32044102918109&view=1up&seq=471) \[On the arithmetic character of the triangle functions belonging to the branch points (2,3,7) and (2,4,7)\]. *Mathematische Annalen* (in German). **41** (3): 443–468. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1007/BF01443421](https://doi.org/10.1007%2FBF01443421). [S2CID](https://en.wikipedia.org/wiki/S2CID_(identifier) "S2CID (identifier)") [120022176](https://api.semanticscholar.org/CorpusID:120022176). \[p. 466\] Hierdurch ist, wie man sofort überblickt, eine homomorphe\*) Beziehung der Gruppe Γ <sub>(63)</sub> auf die Gruppe der mod. n incongruenten Substitutionen mit rationalen ganzen Coefficienten der Determinante 1 begründet.... \*) Im Anschluss an einen von Hrn. Klein bei seinen neueren Vorlesungen eingeführten Brauch schreibe ich an Stelle der bisherigen Bezeichnung 'meroedrischer Isomorphismus' die sinngemässere 'Homomorphismus'. \[Thus, as one immediately sees, a homomorphic relation of the group Γ <sub>(63)</sub> is based on the group of modulo n incongruent substitutions with rational whole coefficients of the determinant 1.... Following a usage that has been introduced by Mr. Klein during his more recent lectures, I write in place of the earlier designation 'merohedral isomorphism' the more logical 'homomorphism'.\]

[^8]: [Birkhoff, Garrett](https://en.wikipedia.org/wiki/Garrett_Birkhoff "Garrett Birkhoff") (1967) \[1940\]. *Lattice theory*. American Mathematical Society Colloquium Publications. Vol. 25 (3rd ed.). Providence, Rhode Island: [American Mathematical Society](https://en.wikipedia.org/wiki/American_Mathematical_Society "American Mathematical Society"). [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-8218-1025-5](https://en.wikipedia.org/wiki/Special:BookSources/978-0-8218-1025-5 "Special:BookSources/978-0-8218-1025-5"). [MR](https://en.wikipedia.org/wiki/MR_(identifier) "MR (identifier)") [0598630](https://mathscinet.ams.org/mathscinet-getitem?mr=0598630).

[^9]: Burris, Stanley N.; Sankappanavar, H. P. (2012). [*A Course in Universal Algebra*](http://www.math.uwaterloo.ca/~snburris/htdocs/UALG/univ-algebra2012.pdf) (PDF). S. Burris and H.P. Sankappanavar. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-9880552-0-9](https://en.wikipedia.org/wiki/Special:BookSources/978-0-9880552-0-9 "Special:BookSources/978-0-9880552-0-9").

[^10]: [Mac Lane, Saunders](https://en.wikipedia.org/wiki/Saunders_Mac_Lane "Saunders Mac Lane") (1971). *[Categories for the Working Mathematician](https://en.wikipedia.org/wiki/Categories_for_the_Working_Mathematician "Categories for the Working Mathematician")*. [Graduate Texts in Mathematics](https://en.wikipedia.org/wiki/Graduate_Texts_in_Mathematics "Graduate Texts in Mathematics"). Vol. 5. Springer. Exercise 4 in section I.5. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [0-387-90036-5](https://en.wikipedia.org/wiki/Special:BookSources/0-387-90036-5 "Special:BookSources/0-387-90036-5"). [Zbl](https://en.wikipedia.org/wiki/Zbl_(identifier) "Zbl (identifier)") [0232.18001](https://zbmath.org/?format=complete&q=an:0232.18001).

[^11]: Linderholm, C. E. (1970). "A group epimorphism is surjective". *The American Mathematical Monthly*. **77** (2): 176–177. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1080/00029890.1970.11992448](https://doi.org/10.1080%2F00029890.1970.11992448).

[^12]: Dăscălescu, Sorin; Năstăsescu, Constantin; Raianu, Șerban (2001). *Hopf Algebra: An Introduction*. Pure and Applied Mathematics. Vol. 235. New York City: Marcel Dekker. p. 363. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [0824704819](https://en.wikipedia.org/wiki/Special:BookSources/0824704819 "Special:BookSources/0824704819"). [Zbl](https://en.wikipedia.org/wiki/Zbl_(identifier) "Zbl (identifier)") [0962.16026](https://zbmath.org/?format=complete&q=an:0962.16026).

[^13]: For a detailed discussion of relational homomorphisms and isomorphisms see [Schmidt, Gunther](https://en.wikipedia.org/wiki/Gunther_Schmidt "Gunther Schmidt") (2010). *Relational Mathematics*. Cambridge University Press. Section 17.3. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-521-76268-7](https://en.wikipedia.org/wiki/Special:BookSources/978-0-521-76268-7 "Special:BookSources/978-0-521-76268-7").

[^14]: [Ginsburg, Seymour](https://en.wikipedia.org/wiki/Seymour_Ginsburg "Seymour Ginsburg") (1975). *Algebraic and automata theoretic properties of formal languages*. North-Holland. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [0-7204-2506-9](https://en.wikipedia.org/wiki/Special:BookSources/0-7204-2506-9 "Special:BookSources/0-7204-2506-9").

[^15]: Harju, T.; Karhumӓki, J. (1997). "Morphisms". In Rozenberg, G.; Salomaa, A. (eds.). *Handbook of Formal Languages*. Vol. I. Springer. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [3-540-61486-9](https://en.wikipedia.org/wiki/Special:BookSources/3-540-61486-9 "Special:BookSources/3-540-61486-9").

[^16]: [Krieger 2006](#CITEREFKrieger2006), p. 287.
