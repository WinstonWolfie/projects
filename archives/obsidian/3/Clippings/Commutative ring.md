---
title: "Commutative ring"
source: "https://en.wikipedia.org/wiki/Commutative_ring"
author:
  - "[[Wikipedia]]"
published: 2002-07-11
created: 2026-08-27
description:
tags:
  - "clippings"
---

In [mathematics](https://en.wikipedia.org/wiki/Mathematics "Mathematics"), [[commutative ring]] Complementarily, [noncommutative algebra](https://en.wikipedia.org/wiki/Noncommutative_algebra "Noncommutative algebra") is the study of ring properties that are not specific to commutative rings. This distinction results from the high number of fundamental properties of commutative rings that do not extend to noncommutative rings.

Commutative rings appear in the following chain of [class inclusions](https://en.wikipedia.org/wiki/Subclass_(set_theory) "Subclass (set theory)"):

**[rngs](https://en.wikipedia.org/wiki/Rng_(algebra) "Rng (algebra)")** ⊃ **[rings](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)")** ⊃ **[commutative rings](https://en.wikipedia.org/wiki/Commutative_ring)** ⊃ **[integral domains](https://en.wikipedia.org/wiki/Integral_domain "Integral domain")** ⊃ **[integrally closed domains](https://en.wikipedia.org/wiki/Integrally_closed_domain "Integrally closed domain")** ⊃ **[GCD domains](https://en.wikipedia.org/wiki/GCD_domain "GCD domain")** ⊃ **[unique factorization domains](https://en.wikipedia.org/wiki/Unique_factorization_domain "Unique factorization domain")** ⊃ **[principal ideal domains](https://en.wikipedia.org/wiki/Principal_ideal_domain "Principal ideal domain")** ⊃ **[Euclidean domains](https://en.wikipedia.org/wiki/Euclidean_domain "Euclidean domain")** ⊃ **[fields](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)")** ⊃ **[algebraically closed fields](https://en.wikipedia.org/wiki/Algebraically_closed_field "Algebraically closed field")**

## Definition and first examples

### Definition

A *ring* is a [set](https://en.wikipedia.org/wiki/Set_(mathematics) "Set (mathematics)") ${\displaystyle R}$ equipped with two [binary operations](https://en.wikipedia.org/wiki/Binary_operation "Binary operation"), i.e. operations combining any two elements of the ring to a third. They are called *addition* and *multiplication* and commonly denoted by " ${\displaystyle +}$ " and " ${\displaystyle \cdot }$ "; e.g. ${\displaystyle a+b}$ and ${\displaystyle a\cdot b}.$ To form a ring these two operations have to satisfy a number of properties: the ring has to be an [abelian group](https://en.wikipedia.org/wiki/Abelian_group "Abelian group") under addition as well as a [monoid](https://en.wikipedia.org/wiki/Monoid "Monoid") under multiplication, where multiplication [distributes](https://en.wikipedia.org/wiki/Distributive_law "Distributive law") over addition; i.e., ${\displaystyle a\cdot \left(b+c\right)=\left(a\cdot b\right)+\left(a\cdot c\right)}.$ The identity elements for addition and multiplication are denoted ${\displaystyle 0}$ and ${\displaystyle 1},$ respectively.

If the multiplication is commutative, i.e.

$$
{\displaystyle a\cdot b=b\cdot a,}
$$

 then the ring ${\displaystyle R}$ is called *commutative*. In the remainder of this article, all rings will be commutative, unless explicitly stated otherwise.

### First examples

An important example, and in some sense crucial, is the [ring of integers](https://en.wikipedia.org/wiki/Integer "Integer") ${\displaystyle \mathbb {Z} }$ with the two operations of addition and multiplication. As the multiplication of integers is a commutative operation, this is a commutative ring. It is usually denoted ${\displaystyle \mathbb {Z} }$ as an abbreviation of the [German](https://en.wikipedia.org/wiki/German_language "German language") word *Zahlen* (numbers).

A [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)") is a commutative ring where ${\displaystyle 0\neq 1}$ (0=1 only in the [trivial ring](https://en.wikipedia.org/wiki/Trivial_ring "Trivial ring")) and every [non-zero](https://en.wikipedia.org/wiki/0_(number) "0 (number)") element ${\displaystyle a}$ is invertible; i.e., has a multiplicative inverse ${\displaystyle b}$ such that ${\displaystyle a\cdot b=1}.$ Therefore, by definition, any field is a commutative ring. The [rational](https://en.wikipedia.org/wiki/Rational_number "Rational number"), [real](https://en.wikipedia.org/wiki/Real_number "Real number") and [complex numbers](https://en.wikipedia.org/wiki/Complex_number "Complex number") form fields.

If ${\displaystyle R}$ is a given commutative ring, then the set of all [polynomials](https://en.wikipedia.org/wiki/Polynomial "Polynomial") in the variable ${\displaystyle X}$ whose coefficients are in ${\displaystyle R}$ forms the [polynomial ring](https://en.wikipedia.org/wiki/Polynomial_ring "Polynomial ring"), denoted ${\displaystyle R\left[X\right]}.$ The same holds true for several variables.

If ${\displaystyle V}$ is some [topological space](https://en.wikipedia.org/wiki/Topological_space "Topological space"), for example a subset of some ${\displaystyle \mathbb {R} ^{n}},$ real- or complex-valued [continuous functions](https://en.wikipedia.org/wiki/Continuous_function "Continuous function") on ${\displaystyle V}$ form a commutative ring. The same is true for [differentiable](https://en.wikipedia.org/wiki/Differentiable_function "Differentiable function") or [holomorphic functions](https://en.wikipedia.org/wiki/Holomorphic_function "Holomorphic function"), when the two concepts are defined, such as for ${\displaystyle V}$ a [complex manifold](https://en.wikipedia.org/wiki/Complex_manifold "Complex manifold").

## Divisibility

In contrast to fields, where every nonzero element is multiplicatively invertible, the concept of [divisibility for rings](https://en.wikipedia.org/wiki/Divisibility_(ring_theory) "Divisibility (ring theory)") is richer. An element ${\displaystyle a}$ of ring ${\displaystyle R}$ is called a [unit](https://en.wikipedia.org/wiki/Unit_(algebra) "Unit (algebra)") if it possesses a multiplicative inverse. Another particular type of element is the [zero divisors](https://en.wikipedia.org/wiki/Zero_divisor "Zero divisor"), i.e. an element ${\displaystyle a}$ such that there exists a non-zero element ${\displaystyle b}$ of the ring such that ${\displaystyle ab=0}.$ If ${\displaystyle R}$ possesses no non-zero zero divisors, it is called an [integral domain](https://en.wikipedia.org/wiki/Integral_domain "Integral domain") (or domain). An element ${\displaystyle a}$ satisfying ${\displaystyle a^{n}=0}$ for some positive integer ${\displaystyle n}$ is called [nilpotent](https://en.wikipedia.org/wiki/Nilpotent_element "Nilpotent element").

### Localizations

The *localization* of a ring is a process in which some elements are rendered invertible, i.e. multiplicative inverses are added to the ring. Concretely, if ${\displaystyle S}$ is a [multiplicatively closed subset](https://en.wikipedia.org/wiki/Multiplicatively_closed_subset "Multiplicatively closed subset") of ${\displaystyle R}$ (i.e. whenever ${\displaystyle s,t\in S}$ then so is ${\displaystyle st}$) then the *localization* of ${\displaystyle R}$ at ${\displaystyle S},$ or *ring of fractions* with denominators in ${\displaystyle S},$ usually denoted ${\displaystyle S^{-1}R}$ consists of symbols

 ${\displaystyle {\frac {r}{s}}}$ with ${\displaystyle r\in R,s\in S}$

subject to certain rules that mimic the cancellation familiar from rational numbers. Indeed, in this language ${\displaystyle \mathbb {Q} }$ is the localization of ${\displaystyle \mathbb {Z} }$ at all nonzero integers. This construction works for any integral domain ${\displaystyle R}$ instead of ${\displaystyle \mathbb {Z} }.$ The localization ${\displaystyle \left(R\setminus \left\{0\right\}\right)^{-1}R}$ is a field, called the [quotient field](https://en.wikipedia.org/wiki/Quotient_field "Quotient field") of ${\displaystyle R}.$

## Ideals and modules

Many of the following notions also exist for not necessarily commutative rings, but the definitions and properties are usually more complicated. For example, all ideals in a commutative ring are automatically [two-sided](https://en.wikipedia.org/wiki/Two-sided_ideal "Two-sided ideal"), which simplifies the situation considerably.

### Modules

For a ring ${\displaystyle R},$ an ${\displaystyle R}$ - *module* ${\displaystyle M}$ is like what a vector space is to a field. That is, elements in a module can be added; they can be multiplied by elements of ${\displaystyle R}$ subject to the same axioms as for a vector space.

The study of modules is significantly more involved than the one of [vector spaces](https://en.wikipedia.org/wiki/Vector_space "Vector space"), since there are modules that do not have any [basis](https://en.wikipedia.org/wiki/Basis_(linear_algebra) "Basis (linear algebra)"), that is, do not contain a [spanning set](https://en.wikipedia.org/wiki/Spanning_set "Spanning set") whose elements are [linearly independents](https://en.wikipedia.org/wiki/Linearly_independent "Linearly independent"). A module that has a basis is called a [free module](https://en.wikipedia.org/wiki/Free_module "Free module"), and a submodule of a free module needs not to be free.

A [module of finite type](https://en.wikipedia.org/wiki/Module_of_finite_type "Module of finite type") is a module that has a finite spanning set. Modules of finite type play a fundamental role in the theory of commutative rings, similar to the role of the [finite-dimensional vector spaces](https://en.wikipedia.org/wiki/Finite-dimensional_vector_space "Finite-dimensional vector space") in [linear algebra](https://en.wikipedia.org/wiki/Linear_algebra "Linear algebra"). In particular, [Noetherian rings](https://en.wikipedia.org/wiki/Noetherian_rings "Noetherian rings") (see also *[§ Noetherian rings](#Noetherian_rings)*, below) can be defined as the rings such that every submodule of a module of finite type is also of finite type.

### Ideals

*Ideals* of a ring ${\displaystyle R}$ are the [submodules](https://en.wikipedia.org/wiki/Submodule "Submodule") of ${\displaystyle R},$ i.e., the modules contained in ${\displaystyle R}.$ In more detail, an ideal ${\displaystyle I}$ is a non-empty subset of ${\displaystyle R}$ such that for all ${\displaystyle r}$ in ${\displaystyle R},$ ${\displaystyle i}$ and ${\displaystyle j}$ in ${\displaystyle I},$ both ${\displaystyle ri}$ and ${\displaystyle i+j}$ are in ${\displaystyle I}.$ For various applications, understanding the ideals of a ring is of particular importance, but often one proceeds by studying modules in general.

Any ring has two ideals, namely the [zero ideal](https://en.wikipedia.org/wiki/0_(number) "0 (number)") ${\displaystyle \left\{0\right\}}$ and ${\displaystyle R},$ the whole ring. These two ideals are the only ones precisely if ${\displaystyle R}$ is a field. Given any subset ${\displaystyle F=\left\{f_{j}\right\}_{j\in J}}$ of ${\displaystyle R}$ (where ${\displaystyle J}$ is some index set), the ideal *generated by* ${\displaystyle F}$ is the smallest ideal that contains ${\displaystyle F}.$ Equivalently, it is given by finite [linear combinations](https://en.wikipedia.org/wiki/Linear_combination "Linear combination")

$$
{\displaystyle r_{1}f_{1}+r_{2}f_{2}+\dots +r_{n}f_{n}.}
$$

#### Principal ideal domains

If ${\displaystyle F}$ consists of a single element ${\displaystyle r},$ the ideal generated by ${\displaystyle F}$ consists of the multiples of ${\displaystyle r},$ i.e., the elements of the form ${\displaystyle rs}$ for arbitrary elements ${\displaystyle s}.$ Such an ideal is called a [principal ideal](https://en.wikipedia.org/wiki/Principal_ideal "Principal ideal"). If every ideal is a principal ideal, ${\displaystyle R}$ is called a [principal ideal ring](https://en.wikipedia.org/wiki/Principal_ideal_ring "Principal ideal ring"); two important cases are ${\displaystyle \mathbb {Z} }$ and ${\displaystyle k\left[X\right]},$ the polynomial ring over a field ${\displaystyle k}.$ These two are in addition domains, so they are called [principal ideal domains](https://en.wikipedia.org/wiki/Principal_ideal_domain "Principal ideal domain").

Unlike for general rings, for a principal ideal domain, the properties of individual elements are strongly tied to the properties of the ring as a whole. For example, any principal ideal domain ${\displaystyle R}$ is a [unique factorization domain](https://en.wikipedia.org/wiki/Unique_factorization_domain "Unique factorization domain") (UFD) which means that any element is a product of irreducible elements, in a (up to reordering of factors) unique way. Here, an element ${\displaystyle a}$ in a domain is called [irreducible](https://en.wikipedia.org/wiki/Irreducible_element "Irreducible element") if the only way of expressing it as a product

$$
{\displaystyle a=bc,}
$$

 is by either ${\displaystyle b}$ or ${\displaystyle c}$ being a unit. An example, important in [field theory](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)"), are [irreducible polynomials](https://en.wikipedia.org/wiki/Irreducible_polynomial "Irreducible polynomial"), i.e., irreducible elements in ${\displaystyle k\left[X\right]},$ for a field ${\displaystyle k}.$ The fact that ${\displaystyle \mathbb {Z} }$ is a UFD can be stated more elementarily by saying that any [natural number](https://en.wikipedia.org/wiki/Natural_number "Natural number") can be uniquely decomposed as product of powers of prime numbers. It is also known as the [fundamental theorem of arithmetic](https://en.wikipedia.org/wiki/Fundamental_theorem_of_arithmetic "Fundamental theorem of arithmetic").

An element ${\displaystyle a}$ is a [prime element](https://en.wikipedia.org/wiki/Prime_element "Prime element") if whenever ${\displaystyle a}$ divides a product ${\displaystyle bc},$ ${\displaystyle a}$ divides ${\displaystyle b}$ or ${\displaystyle c}.$ In a domain, being prime implies being irreducible. The converse is true in a unique factorization domain, but false in general.

#### Factor ring

The definition of ideals is such that "dividing" ${\displaystyle I}$ "out" gives another ring, the *factor ring* ${\displaystyle R/I}:$ it is the set of [cosets](https://en.wikipedia.org/wiki/Coset "Coset") of ${\displaystyle I}$ together with the operations

$$
{\displaystyle \left(a+I\right)+\left(b+I\right)=\left(a+b\right)+I}
$$

 and ${\displaystyle \left(a+I\right)\left(b+I\right)=ab+I}.$ For example, the ring ${\displaystyle \mathbb {Z} /n\mathbb {Z} }$ (also denoted ${\displaystyle \mathbb {Z} _{n}}$), where ${\displaystyle n}$ is an integer, is the ring of integers modulo ${\displaystyle n}.$ It is the basis of [modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic "Modular arithmetic").

An ideal is *proper* if it is strictly smaller than the whole ring. An ideal that is not strictly contained in any proper ideal is called [maximal](https://en.wikipedia.org/wiki/Maximal_ideal "Maximal ideal"). An ideal ${\displaystyle m}$ is maximal [if and only if](https://en.wikipedia.org/wiki/If_and_only_if "If and only if") ${\displaystyle R/m}$ is a field. Except for the [zero ring](https://en.wikipedia.org/wiki/Zero_ring "Zero ring"), any ring (with identity) possesses at least one maximal ideal; this follows from [Zorn's lemma](https://en.wikipedia.org/wiki/Zorn's_lemma "Zorn's lemma").

### Noetherian rings

A ring is called *Noetherian* (in honor of [Emmy Noether](https://en.wikipedia.org/wiki/Emmy_Noether "Emmy Noether"), who developed this concept) if every [ascending chain of ideals](https://en.wikipedia.org/wiki/Ascending_chain_condition "Ascending chain condition")

$$
{\displaystyle 0\subseteq I_{0}\subseteq I_{1}\subseteq \dots \subseteq I_{n}\subseteq I_{n+1}\dots }
$$

 becomes stationary, i.e. becomes constant beyond some index ${\displaystyle n}.$ Equivalently, any ideal is generated by finitely many elements, or, yet equivalent, [submodules](https://en.wikipedia.org/wiki/Submodule "Submodule") of finitely generated modules are finitely generated.

Being Noetherian is a highly important finiteness condition, and the condition is preserved under many operations that occur frequently in geometry. For example, if ${\displaystyle R}$ is Noetherian, then so is the polynomial ring ${\displaystyle R\left[X_{1},X_{2},\dots ,X_{n}\right]}$ (by [Hilbert's basis theorem](https://en.wikipedia.org/wiki/Hilbert's_basis_theorem "Hilbert's basis theorem")), any localization ${\displaystyle S^{-1}R},$ and also any factor ring ${\displaystyle R/I}.$

Any non-Noetherian ring ${\displaystyle R}$ is the [union](https://en.wikipedia.org/wiki/Union_(set_theory) "Union (set theory)") of its Noetherian subrings. This fact, known as [Noetherian approximation](https://en.wikipedia.org/wiki/Noetherian_approximation?action=edit&redlink=1 "Noetherian approximation (page does not exist)"), allows the extension of certain theorems to non-Noetherian rings.

### Artinian rings

A ring is called [Artinian](https://en.wikipedia.org/wiki/Artinian_ring "Artinian ring") (after [Emil Artin](https://en.wikipedia.org/wiki/Emil_Artin "Emil Artin")), if every descending chain of ideals

$$
{\displaystyle R\supseteq I_{0}\supseteq I_{1}\supseteq \dots \supseteq I_{n}\supseteq I_{n+1}\dots }
$$

 becomes stationary eventually. Despite the two conditions appearing symmetric, Noetherian rings are much more general than Artinian rings. For example, ${\displaystyle \mathbb {Z} }$ is Noetherian, since every ideal can be generated by one element, but is not Artinian, as the chain

$$
{\displaystyle \mathbb {Z} \supsetneq 2\mathbb {Z} \supsetneq 4\mathbb {Z} \supsetneq 8\mathbb {Z} \dots }
$$

 shows. In fact, by the [Hopkins–Levitzki theorem](https://en.wikipedia.org/wiki/Hopkins%E2%80%93Levitzki_theorem "Hopkins–Levitzki theorem"), every Artinian ring is Noetherian. More precisely, Artinian rings can be characterized as the Noetherian rings whose [Krull dimension](https://en.wikipedia.org/wiki/Krull_dimension "Krull dimension") is zero.

## Spectrum of a commutative ring

### Prime ideals

As was mentioned above, ${\displaystyle \mathbb {Z} }$ is a [unique factorization domain](https://en.wikipedia.org/wiki/Unique_factorization_domain "Unique factorization domain"). This is not true for more general rings, as algebraists realized in the 19th century. For example, in

$$
{\displaystyle \mathbb {Z} \left[{\sqrt {-5}}\right]}
$$

 there are two genuinely distinct ways of writing 6 as a product:

$$
{\displaystyle 6=2\cdot 3=\left(1+{\sqrt {-5}}\right)\left(1-{\sqrt {-5}}\right).}
$$

 Prime ideals, as opposed to prime elements, provide a way to circumvent this problem. A prime ideal is a proper (i.e., strictly contained in ${\displaystyle R}$) ideal ${\displaystyle p}$ such that, whenever the product ${\displaystyle ab}$ of any two ring elements ${\displaystyle a}$ and ${\displaystyle b}$ is in ${\displaystyle p,}$ at least one of the two elements is already in ${\displaystyle p.}$ (The opposite conclusion holds for any ideal, by definition.) Thus, if a prime ideal is principal, it is equivalently generated by a prime element. However, in rings such as ${\displaystyle \mathbb {Z} \left[{\sqrt {-5}}\right],}$ prime ideals need not be principal. This limits the usage of prime elements in ring theory. A cornerstone of algebraic number theory is, however, the fact that in any [Dedekind ring](https://en.wikipedia.org/wiki/Dedekind_ring "Dedekind ring") (which includes ${\displaystyle \mathbb {Z} \left[{\sqrt {-5}}\right]}$ and more generally the [ring of integers in a number field](https://en.wikipedia.org/wiki/Algebraic_integers "Algebraic integers")) any ideal (such as the one generated by 6) decomposes uniquely as a product of prime ideals.

Any maximal ideal is a prime ideal or, more briefly, is prime. Moreover, an ideal ${\displaystyle I}$ is prime if and only if the factor ring ${\displaystyle R/I}$ is an integral domain. Proving that an ideal is prime, or equivalently that a ring has no zero-divisors can be very difficult. Yet another way of expressing the same is to say that the [complement](https://en.wikipedia.org/wiki/Complement_(set_theory) "Complement (set theory)") ${\displaystyle R\setminus p}$ is multiplicatively closed. The localisation ${\displaystyle \left(R\setminus p\right)^{-1}R}$ is important enough to have its own notation: ${\displaystyle R_{p}}.$ This ring has only one maximal ideal, namely ${\displaystyle pR_{p}}.$ Such rings are called [local](https://en.wikipedia.org/wiki/Local_ring "Local ring").

### Spectrum

![](https://en.wikipedia.org/wiki/File:Spec_Z.png)

Spec ( Z ) contains a point for the zero ideal. The closure of this point is the entire space. The remaining points are the ones corresponding to ideals ( p ), where is a prime number. These points are closed.

The *spectrum of a ring* ${\displaystyle R},$[^1] denoted by ${\displaystyle {\text{Spec}}\ R},$ is the set of all prime ideals of ${\displaystyle R}.$ It is equipped with a topology, the [Zariski topology](https://en.wikipedia.org/wiki/Zariski_topology "Zariski topology"), which reflects the algebraic properties of ${\displaystyle R}:$ a basis of open subsets is given by

$$
{\displaystyle D\left(f\right)=\left\{p\in {\text{Spec}}\ R,f\not \in p\right\},}
$$

 where ${\displaystyle f}$ is any ring element. Interpreting ${\displaystyle f}$ as a function that takes the value *f* mod *p* (i.e., the image of *f* in the residue field *R* / *p*), this subset is the locus where *f* is non-zero. The spectrum also makes precise the intuition that localisation and factor rings are complementary: the natural maps *R* → *R* <sub><i>f</i></sub> and *R* → *R* / *fR* correspond, after endowing the spectra of the rings in question with their Zariski topology, to complementary [open](https://en.wikipedia.org/wiki/Open_immersion "Open immersion") and [closed immersions](https://en.wikipedia.org/wiki/Closed_immersion "Closed immersion") respectively. Even for basic rings, such as illustrated for *R* = **Z** at the right, the Zariski topology is quite different from the one on the set of real numbers.

The spectrum contains the set of maximal ideals, which is occasionally denoted mSpec (*R*). For an [algebraically closed field](https://en.wikipedia.org/wiki/Algebraically_closed_field "Algebraically closed field") *k*, mSpec (k\[*T* <sub>1</sub>,..., *T* <sub><i>n</i></sub>\] / (*f* <sub>1</sub>,..., *f* <sub><i>m</i></sub>)) is in bijection with the set

{ *x* =(*x* <sub>1</sub>,..., *x* <sub><i>n</i></sub>) ∊ *k* <sup><i>n</i></sup>

Thus, maximal ideals reflect the geometric properties of solution sets of polynomials, which is an initial motivation for the study of commutative rings. However, the consideration of non-maximal ideals as part of the geometric properties of a ring is useful for several reasons. For example, the minimal prime ideals (i.e., the ones not strictly containing smaller ones) correspond to the [irreducible components](https://en.wikipedia.org/wiki/Irreducible_component "Irreducible component") of Spec *R*. For a Noetherian ring *R*, Spec *R* has only finitely many irreducible components. This is a geometric restatement of [primary decomposition](https://en.wikipedia.org/wiki/Primary_decomposition "Primary decomposition"), according to which any ideal can be decomposed as a product of finitely many [primary ideals](https://en.wikipedia.org/wiki/Primary_ideal "Primary ideal"). This fact is the ultimate generalization of the decomposition into prime ideals in Dedekind rings.

### Affine schemes

The notion of a spectrum is the common basis of commutative algebra and [algebraic geometry](https://en.wikipedia.org/wiki/Algebraic_geometry "Algebraic geometry"). Algebraic geometry proceeds by endowing Spec *R* with a [sheaf](https://en.wikipedia.org/wiki/Sheaf_(mathematics) "Sheaf (mathematics)") ${\displaystyle {\mathcal {O}}}$ (an entity that collects functions defined locally, i.e. on varying open subsets). The datum of the space and the sheaf is called an [affine scheme](https://en.wikipedia.org/wiki/Affine_scheme "Affine scheme"). Given an affine scheme, the underlying ring *R* can be recovered as the [global sections](https://en.wikipedia.org/wiki/Global_section "Global section") of ${\displaystyle {\mathcal {O}}}.$ Moreover, this one-to-one correspondence between rings and affine schemes is also compatible with ring homomorphisms: any *f*: *R* → *S* gives rise to a [continuous map](https://en.wikipedia.org/wiki/Continuous_map "Continuous map") in the opposite direction

Spec *S* → Spec *R*, *q* ↦ *f* <sup>−1</sup> (*q*), i.e. any prime ideal of *S* is mapped to its [preimage](https://en.wikipedia.org/wiki/Preimage "Preimage") under *f*, which is a prime ideal of *R*.

The resulting [equivalence](https://en.wikipedia.org/wiki/Equivalence_of_categories "Equivalence of categories") of the two said categories aptly reflects algebraic properties of rings in a geometrical manner.

Similar to the fact that [manifolds](https://en.wikipedia.org/wiki/Manifold_(mathematics) "Manifold (mathematics)") are locally given by open subsets of **R** <sup><i>n</i></sup>, affine schemes are local models for [schemes](https://en.wikipedia.org/wiki/Scheme_(mathematics) "Scheme (mathematics)"), which are the object of study in algebraic geometry. Therefore, several notions concerning commutative rings stem from geometric intuition.

### Dimension

The *Krull dimension* (or dimension) dim *R* of a ring *R* measures the "size" of a ring by, roughly speaking, counting independent elements in *R*. The dimension of algebras over a field *k* can be axiomatized by four properties:

- The dimension is a local property: dim *R* = sup <sub>p ∊ Spec <i>R</i></sub> dim *R* <sub><i>p</i></sub>.
- The dimension is independent of nilpotent elements: if *I* ⊆ *R* is nilpotent then dim *R* = dim *R* / *I*.
- The dimension remains constant under a finite extension: if *S* is an *R* -algebra which is finitely generated as an *R* -module, then dim *S* = dim *R*.
- The dimension is calibrated by dim *k* \[*X* <sub>1</sub>,..., *X* <sub><i>n</i></sub>\] = *n*. This axiom is motivated by regarding the polynomial ring in *n* variables as an algebraic analogue of [*n* -dimensional space](https://en.wikipedia.org/wiki/Affine_space "Affine space").

The dimension is defined, for any ring *R*, as the supremum of lengths *n* of chains of prime ideals

*p* <sub>0</sub> ⊊ *p* <sub>1</sub> ⊊... ⊊ *p* <sub><i>n</i></sub>.

For example, a field is zero-dimensional, since the only prime ideal is the zero ideal. The integers are one-dimensional, since chains are of the form (0) ⊊ (*p*), where *p* is a [prime number](https://en.wikipedia.org/wiki/Prime_number "Prime number"). For non-Noetherian rings, and also non-local rings, the dimension may be infinite, but Noetherian local rings have finite dimension. Among the four axioms above, the first two are elementary consequences of the definition, whereas the remaining two hinge on important facts in [commutative algebra](https://en.wikipedia.org/wiki/Commutative_algebra "Commutative algebra"), the [going-up theorem](https://en.wikipedia.org/wiki/Going-up_theorem "Going-up theorem") and [Krull's principal ideal theorem](https://en.wikipedia.org/wiki/Krull's_principal_ideal_theorem "Krull's principal ideal theorem").

## Ring homomorphisms

A *ring homomorphism* or, more colloquially, simply a *map*, is a map *f*: *R* → *S* such that

*f* (*a* + *b*) = *f* (*a*) + *f* (*b*), *f* (*ab*) = *f* (*a*) *f* (*b*) and *f* (1) = 1.

These conditions ensure *f* (0) = 0. Similarly as for other algebraic structures, a ring homomorphism is thus a map that is compatible with the structure of the algebraic objects in question. In such a situation *S* is also called an *R* -algebra, by understanding that *s* in *S* may be multiplied by some *r* of *R*, by setting

*r* · *s*:= *f* (*r*) · *s*.

The *kernel* and *image* of *f* are defined by ker(*f*) = { *r* ∈ *R*, *f* (*r*) = 0} and im(*f*) = *f* (*R*) = { *f* (*r*), *r* ∈ *R* }. The kernel is an [ideal](https://en.wikipedia.org/wiki/Ring_ideal "Ring ideal") of *R*, and the image is a [subring](https://en.wikipedia.org/wiki/Subring "Subring") of *S*.

A ring homomorphism is called an isomorphism if it is bijective. An example of a ring isomorphism, known as the [Chinese remainder theorem](https://en.wikipedia.org/wiki/Chinese_remainder_theorem "Chinese remainder theorem"), is

$$
{\displaystyle \mathbf {Z} /n=\bigoplus _{i=0}^{k}\mathbf {Z} /p_{i},}
$$

 where *n* = *p* <sub>1</sub> *p* <sub>2</sub>...*p* <sub><i>k</i></sub> is a product of pairwise distinct [prime numbers](https://en.wikipedia.org/wiki/Prime_number "Prime number").

Commutative rings, together with ring homomorphisms, form a [category](https://en.wikipedia.org/wiki/Category_(mathematics) "Category (mathematics)"). The ring **Z** is the [initial object](https://en.wikipedia.org/wiki/Initial_object "Initial object") in this category, which means that for any commutative ring *R*, there is a unique ring homomorphism **Z** → *R*. By means of this map, an integer *n* can be regarded as an element of *R*. For example, the [binomial formula](https://en.wikipedia.org/wiki/Binomial_formula "Binomial formula")

$$
{\displaystyle (a+b)^{n}=\sum _{k=0}^{n}{\binom {n}{k}}a^{k}b^{n-k}}
$$

 which is valid for any two elements *a* and *b* in any commutative ring *R* is understood in this sense by interpreting the binomial coefficients as elements of *R* using this map.

![](https://en.wikipedia.org/wiki/File:Tensor_product_of_algebras.png)

The universal property of S ⊗ R T states that for any two maps → W and which make the outer quadrangle commute, there is a unique map that makes the entire diagram commute.

Given two *R* -algebras *S* and *T*, their [tensor product](https://en.wikipedia.org/wiki/Tensor_product_of_algebras "Tensor product of algebras")

*S* ⊗ <sub><i>R</i></sub> *T*

is again a commutative *R* -algebra. In some cases, the tensor product can serve to find a *T* -algebra which relates to *Z* as *S* relates to *R*. For example,

*R* \[*X*\] ⊗ <sub><i>R</i></sub> *T* = *T* \[*X*\].

### Finite generation

An *R* -algebra *S* is called [finitely generated (as an algebra)](https://en.wikipedia.org/wiki/Finitely_generated_algebra "Finitely generated algebra") if there are finitely many elements *s* <sub>1</sub>,..., *s* <sub><i>n</i></sub> such that any element of *s* is expressible as a polynomial in the *s* <sub><i>i</i></sub>. Equivalently, *S* is isomorphic to

*R* \[*T* <sub>1</sub>,..., *T* <sub><i>n</i></sub>\] / *I*.

A much stronger condition is that *S* is [finitely generated as an *R* -module](https://en.wikipedia.org/wiki/Finitely_generated_module "Finitely generated module"), which means that any *s* can be expressed as a *R* -linear combination of some finite set *s* <sub>1</sub>,..., *s* <sub><i>n</i></sub>.

## Local rings

A ring is called [local](https://en.wikipedia.org/wiki/Local_ring "Local ring") if it has only a single maximal ideal, denoted by *m*. For any (not necessarily local) ring *R*, the localization

*R* <sub><i>p</i></sub>

at a prime ideal *p* is local. This localization reflects the geometric properties of Spec *R* "around *p* ". Several notions and problems in commutative algebra can be reduced to the case when *R* is local, making local rings a particularly deeply studied class of rings. The [residue field](https://en.wikipedia.org/wiki/Residue_field "Residue field") of *R* is defined as

*k* = *R* / *m*.

Any *R* -module *M* yields a *k* -vector space given by *M* / *mM*. [Nakayama's lemma](https://en.wikipedia.org/wiki/Nakayama's_lemma "Nakayama's lemma") shows this passage is preserving important information: a finitely generated module *M* is zero if and only if *M* / *mM* is zero.

### Regular local rings

![](https://en.wikipedia.org/wiki/File:Node_(algebraic_geometry).png)

The cubic plane curve (red) defined by the equation y 2 = x ( + 1 ) is singular at the origin, i.e., the ring k \[, \] / − ), is not a regular ring. The tangent cone (blue) is a union of two lines, which also reflects the singularity.

The *k* -vector space *m* / *m* <sup>2</sup> is an algebraic incarnation of the [cotangent space](https://en.wikipedia.org/wiki/Cotangent_space "Cotangent space"). Informally, the elements of *m* can be thought of as functions which vanish at the point *p*, whereas *m* <sup>2</sup> contains the ones which vanish with order at least 2. For any Noetherian local ring *R*, the inequality

dim <sub><i>k</i></sub> *m* / *m* <sup>2</sup> ≥ dim *R*

holds true, reflecting the idea that the cotangent (or equivalently the tangent) space has at least the dimension of the space Spec *R*. If equality holds true in this estimate, *R* is called a [regular local ring](https://en.wikipedia.org/wiki/Regular_local_ring "Regular local ring"). A Noetherian local ring is regular if and only if the ring (which is the ring of functions on the [tangent cone](https://en.wikipedia.org/wiki/Tangent_cone "Tangent cone"))

$$
{\displaystyle \bigoplus _{n}m^{n}/m^{n+1}}
$$

 is isomorphic to a polynomial ring over *k*. Broadly speaking, regular local rings are somewhat similar to polynomial rings.[^2] Regular local rings are UFD's.[^3]

[Discrete valuation rings](https://en.wikipedia.org/wiki/Discrete_valuation_ring "Discrete valuation ring") are equipped with a function which assign an integer to any element *r*. This number, called the valuation of *r* can be informally thought of as a zero or pole order of *r*. Discrete valuation rings are precisely the one-dimensional regular local rings. For example, the ring of germs of holomorphic functions on a [Riemann surface](https://en.wikipedia.org/wiki/Riemann_surface "Riemann surface") is a discrete valuation ring.

### Complete intersections

![](https://en.wikipedia.org/wiki/File:Twisted_cubic_curve.png)

The twisted cubic (green) is a set-theoretic complete intersection, but not a complete intersection.

By [Krull's principal ideal theorem](https://en.wikipedia.org/wiki/Krull's_principal_ideal_theorem "Krull's principal ideal theorem"), a foundational result in the [dimension theory of rings](https://en.wikipedia.org/wiki/Dimension_theory_(algebra) "Dimension theory (algebra)"), the dimension of

*R* = *k* \[*T* <sub>1</sub>,..., *T* <sub><i>r</i></sub>\] / (*f* <sub>1</sub>,..., *f* <sub><i>n</i></sub>)

is at least *r* − *n*. A ring *R* is called a [complete intersection ring](https://en.wikipedia.org/wiki/Complete_intersection_ring "Complete intersection ring") if it can be presented in a way that attains this minimal bound. This notion is also mostly studied for local rings. Any regular local ring is a complete intersection ring, but not conversely.

A ring *R* is a *set-theoretic* complete intersection if the [reduced ring](https://en.wikipedia.org/wiki/Reduced_ring "Reduced ring") associated to *R*, i.e., the one obtained by dividing out all nilpotent elements, is a complete intersection. As of 2017, it is in general unknown, whether curves in three-dimensional space are set-theoretic complete intersections.[^4]

### Cohen–Macaulay rings

The [depth](https://en.wikipedia.org/wiki/Depth_(ring_theory) "Depth (ring theory)") of a local ring *R* is the number of elements in some (or, as can be shown, any) maximal regular sequence, i.e., a sequence *a* <sub>1</sub>,..., *a* <sub><i>n</i></sub> ∈ *m* such that all *a* <sub><i>i</i></sub> are non-zero divisors in

*R* / (*a* <sub>1</sub>,..., *a* <sub><i>i</i> −1</sub>).

For any local Noetherian ring, the inequality

depth(*R*) ≤ dim(*R*)

holds. A local ring in which equality takes place is called a [Cohen–Macaulay ring](https://en.wikipedia.org/wiki/Cohen%E2%80%93Macaulay_ring "Cohen–Macaulay ring"). Local complete intersection rings, and a fortiori, regular local rings are Cohen–Macaulay, but not conversely. Cohen–Macaulay combine desirable properties of regular rings (such as the property of being [universally catenary rings](https://en.wikipedia.org/wiki/Universally_catenary_ring "Universally catenary ring"), which means that the (co)dimension of primes is well-behaved), but are also more robust under taking quotients than regular local rings.[^5]

## Constructing commutative rings

There are several ways to construct new rings out of given ones. The aim of such constructions is often to improve certain properties of the ring so as to make it more readily understandable. For example, an integral domain that is [integrally closed](https://en.wikipedia.org/wiki/Integral_element#Equivalent_definitions "Integral element") in its [field of fractions](https://en.wikipedia.org/wiki/Field_of_fractions "Field of fractions") is called [normal](https://en.wikipedia.org/wiki/Normal_ring "Normal ring"). This is a desirable property, for example any normal one-dimensional ring is necessarily [regular](https://en.wikipedia.org/wiki/Regular_local_ring "Regular local ring"). Rendering a ring normal is known as *normalization*.

### Completions

If *I* is an ideal in a commutative ring *R*, the powers of *I* form [topological neighborhoods](https://en.wikipedia.org/wiki/Neighborhood_(topology) "Neighborhood (topology)") of *0* which allow *R* to be viewed as a [topological ring](https://en.wikipedia.org/wiki/Topological_ring "Topological ring"). This topology is called the [*I* -adic topology](https://en.wikipedia.org/wiki/I-adic_topology "I-adic topology"). *R* can then be completed with respect to this topology. Formally, the *I* -adic completion is the [inverse limit](https://en.wikipedia.org/wiki/Inverse_limit "Inverse limit") of the rings *R* / *I <sup>n</sup>*. For example, if *k* is a field, *k* \[\[*X*\]\], the [formal power series](https://en.wikipedia.org/wiki/Formal_power_series "Formal power series") ring in one variable over *k*, is the *I* -adic completion of *k* \[*X*\] where *I* is the principal ideal generated by *X*. This ring serves as an algebraic analogue of the disk. Analogously, the ring of [*p* -adic integers](https://en.wikipedia.org/wiki/P-adic_number "P-adic number") is the completion of **Z** with respect to the principal ideal (*p*). Any ring that is isomorphic to its own completion, is called [complete](https://en.wikipedia.org/wiki/Complete_ring "Complete ring").

Complete local rings satisfy [Hensel's lemma](https://en.wikipedia.org/wiki/Hensel's_lemma "Hensel's lemma"), which roughly speaking allows extending solutions (of various problems) over the residue field *k* to *R*.

## Homological notions

Several deeper aspects of commutative rings have been studied using methods from [homological algebra](https://en.wikipedia.org/wiki/Homological_algebra "Homological algebra"). [Hochster (2007)](#CITEREFHochster2007) lists some open questions in this area of active research.

### Projective modules and Ext functors

Projective modules can be defined to be the [direct summands](https://en.wikipedia.org/wiki/Direct_summand "Direct summand") of free modules. If *R* is local, any finitely generated projective module is actually free, which gives content to an analogy between projective modules and [vector bundles](https://en.wikipedia.org/wiki/Vector_bundle "Vector bundle").[^6] The [Quillen–Suslin theorem](https://en.wikipedia.org/wiki/Quillen%E2%80%93Suslin_theorem "Quillen–Suslin theorem") asserts that any finitely generated projective module over *k* \[*T* <sub>1</sub>,..., *T* <sub><i>n</i></sub>\] (*k* a field) is free, but in general these two concepts differ. A local Noetherian ring is regular if and only if its [global dimension](https://en.wikipedia.org/wiki/Global_dimension "Global dimension") is finite, say *n*, which means that any finitely generated *R* -module has a [resolution](https://en.wikipedia.org/wiki/Resolution_(homological_algebra) "Resolution (homological algebra)") by projective modules of length at most *n*.

The proof of this and other related statements relies on the usage of homological methods, such as the [Ext functor](https://en.wikipedia.org/wiki/Ext_functor "Ext functor"). This functor is the [derived functor](https://en.wikipedia.org/wiki/Derived_functor "Derived functor") of the functor

Hom <sub><i>R</i></sub> (*M*, −).

The latter functor is exact if *M* is projective, but not otherwise: for a surjective map *E* → *F* of *R* -modules, a map *M* → *F* need not extend to a map *M* → *E*. The higher Ext functors measure the non-exactness of the Hom-functor. The importance of this standard construction in homological algebra stems can be seen from the fact that a local Noetherian ring *R* with residue field *k* is regular if and only if

Ext <sup><i>n</i></sup> (*k*, *k*)

vanishes for all large enough *n*. Moreover, the dimensions of these Ext-groups, known as [Betti numbers](https://en.wikipedia.org/wiki/Betti_number "Betti number"), grow polynomially in *n* if and only if *R* is a [local complete intersection](https://en.wikipedia.org/wiki/Local_complete_intersection "Local complete intersection") ring.[^7] A key argument in such considerations is the [Koszul complex](https://en.wikipedia.org/wiki/Koszul_complex "Koszul complex"), which provides an explicit free resolution of the residue field *k* of a local ring *R* in terms of a regular sequence.

### Flatness

The [tensor product](https://en.wikipedia.org/wiki/Tensor_product "Tensor product") is another non-exact functor relevant in the context of commutative rings: for a general *R* -module *M*, the functor

*M* ⊗ <sub><i>R</i></sub> −

is only right exact. If it is exact, *M* is called [flat](https://en.wikipedia.org/wiki/Flat_module "Flat module"). If *R* is local, any finitely presented flat module is free of finite rank, thus projective. Despite being defined in terms of homological algebra, flatness has profound geometric implications. For example, if an *R* -algebra *S* is flat, the dimensions of the fibers

*S* / *pS* = *S* ⊗ <sub><i>R</i></sub> *R* / *p*

(for prime ideals *p* in *R*) have the "expected" dimension, namely dim *S* − dim *R* + dim(*R* / *p*).

## Properties

By [Wedderburn's theorem](https://en.wikipedia.org/wiki/Wedderburn's_little_theorem "Wedderburn's little theorem"), every finite [division ring](https://en.wikipedia.org/wiki/Division_ring "Division ring") is commutative, and therefore a [finite field](https://en.wikipedia.org/wiki/Finite_field "Finite field"). Another condition ensuring commutativity of a ring, due to [Jacobson](https://en.wikipedia.org/wiki/Nathan_Jacobson "Nathan Jacobson"), is the following: for every element *r* of *R* there exists an integer *n* > 1 such that *r* <sup><i>n</i></sup> = *r*.[^8] If, *r* <sup>2</sup> = *r* for every *r*, the ring is called [Boolean ring](https://en.wikipedia.org/wiki/Boolean_ring "Boolean ring"). More general conditions which guarantee commutativity of a ring are also known.[^9]

## Generalizations

### Graded-commutative rings

![](https://en.wikipedia.org/wiki/File:Pair_of_pants.png)

A pair of pants is a cobordism between a circle and two disjoint circles. Cobordism classes, with the cartesian product as multiplication and disjoint union as the sum, form the cobordism ring.

A [graded ring](https://en.wikipedia.org/wiki/Graded_ring "Graded ring") *R* = ⨁ <sub><i>i</i> ∊ <b>Z</b></sub> *R* <sub><i>i</i></sub> is called [graded-commutative](https://en.wikipedia.org/wiki/Graded-commutative_ring "Graded-commutative ring") if, for all homogeneous elements *a* and *b*,

*ab* = (−1) <sup>deg <i>a</i> ⋅ deg <i>b</i></sup> *ba*.

If the *R* <sub><i>i</i></sub> are connected by differentials ∂ such that an abstract form of the [product rule](https://en.wikipedia.org/wiki/Product_rule "Product rule") holds, i.e.,

∂(*ab*) = ∂(*a*) *b* + (−1) <sup>deg <i>a</i></sup> a∂(*b*),

*R* is called a [commutative differential graded algebra](https://en.wikipedia.org/wiki/Differential_graded_algebra "Differential graded algebra") (cdga). An example is the complex of [differential forms](https://en.wikipedia.org/wiki/Differential_form "Differential form") on a [manifold](https://en.wikipedia.org/wiki/Manifold_(mathematics) "Manifold (mathematics)"), with the multiplication given by the [exterior product](https://en.wikipedia.org/wiki/Exterior_product "Exterior product"), is a cdga. The cohomology of a cdga is a graded-commutative ring, sometimes referred to as the [cohomology ring](https://en.wikipedia.org/wiki/Cohomology_ring "Cohomology ring"). A broad range examples of graded rings arises in this way. For example, the [Lazard ring](https://en.wikipedia.org/wiki/Lazard's_universal_ring "Lazard's universal ring") is the ring of cobordism classes of complex manifolds.

A graded-commutative ring with respect to a grading by **Z** /2 (as opposed to **Z**) is called a [superalgebra](https://en.wikipedia.org/wiki/Superalgebra "Superalgebra").

A related notion is an [almost commutative ring](https://en.wikipedia.org/wiki/Almost_commutative_ring "Almost commutative ring"), which means that *R* is [filtered](https://en.wikipedia.org/wiki/Filtration_(mathematics) "Filtration (mathematics)") in such a way that the associated graded ring

gr *R*:= ⨁ *F* <sub><i>i</i></sub> *R* / ⨁ *F* <sub><i>i</i> −1</sub> *R*

is commutative. An example is the [Weyl algebra](https://en.wikipedia.org/wiki/Weyl_algebra "Weyl algebra") and more general rings of [differential operators](https://en.wikipedia.org/wiki/Differential_operator "Differential operator").

### Simplicial commutative rings

A [simplicial commutative ring](https://en.wikipedia.org/wiki/Simplicial_commutative_ring "Simplicial commutative ring") is a [simplicial object](https://en.wikipedia.org/wiki/Simplicial_object "Simplicial object") in the category of commutative rings. They are building blocks for (connective) [derived algebraic geometry](https://en.wikipedia.org/wiki/Derived_algebraic_geometry "Derived algebraic geometry"). A closely related but more general notion is that of [E <sub>∞</sub> -ring](https://en.wikipedia.org/wiki/E-infinity_ring "E-infinity ring").

## Applications of the commutative rings

- [Holomorphic functions](https://en.wikipedia.org/wiki/Holomorphic_function "Holomorphic function")
- [Algebraic K-theory](https://en.wikipedia.org/wiki/Algebraic_K-theory "Algebraic K-theory")
- [Topological K-theory](https://en.wikipedia.org/wiki/Topological_K-theory "Topological K-theory")
- [Divided power structures](https://en.wikipedia.org/wiki/Divided_power_structure "Divided power structure")
- [Witt vectors](https://en.wikipedia.org/wiki/Witt_vector "Witt vector")
- [Hecke algebra](https://en.wikipedia.org/wiki/Hecke_algebra "Hecke algebra") (used in [Wiles's proof of Fermat's Last Theorem](https://en.wikipedia.org/wiki/Wiles's_proof_of_Fermat's_Last_Theorem "Wiles's proof of Fermat's Last Theorem"))
- [Fontaine's period rings](https://en.wikipedia.org/wiki/Fontaine's_period_rings "Fontaine's period rings")
- [Cluster algebra](https://en.wikipedia.org/wiki/Cluster_algebra "Cluster algebra")
- [Convolution algebra](https://en.wikipedia.org/wiki/Convolution_algebra "Convolution algebra") (of a commutative group)
- [Fréchet algebra](https://en.wikipedia.org/wiki/Fr%C3%A9chet_algebra "Fréchet algebra")

[^1]: This notion can be related to the [spectrum](https://en.wikipedia.org/wiki/Spectrum_of_an_operator "Spectrum of an operator") of a linear operator; see *[Spectrum of a C\*-algebra](https://en.wikipedia.org/wiki/Spectrum_of_a_C*-algebra "Spectrum of a C*-algebra")* and *[Gelfand representation](https://en.wikipedia.org/wiki/Gelfand_representation "Gelfand representation")*.

[^2]: [Matsumura 1989](#CITEREFMatsumura1989), p. 143, §7, Remarks

[^3]: [Matsumura 1989](#CITEREFMatsumura1989), §19, Theorem 48

[^4]: [Lyubeznik 1989](#CITEREFLyubeznik1989)

[^5]: [Eisenbud 1995](#CITEREFEisenbud1995), Corollary 18.10, Proposition 18.13

[^6]: See also [Serre–Swan theorem](https://en.wikipedia.org/wiki/Serre%E2%80%93Swan_theorem "Serre–Swan theorem")

[^7]: [Christensen, Striuli & Veliche 2010](#CITEREFChristensenStriuliVeliche2010)

[^8]: [Jacobson 1945](#CITEREFJacobson1945)

[^9]: [Pinter-Lucke 2007](#CITEREFPinter-Lucke2007)
