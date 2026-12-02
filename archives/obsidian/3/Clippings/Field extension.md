---
title: "Field extension"
source: "https://en.wikipedia.org/wiki/Field_extension"
author:
  - "[[Wikipedia]]"
published: 2001-12-14
created: 2026-09-22
description:
tags:
  - "clippings"
---

In [mathematics](https://en.wikipedia.org/wiki/Mathematics "Mathematics"), particularly in [algebra](https://en.wikipedia.org/wiki/Algebra "Algebra"), [[field extension]][^1] [^2] [^3] For example, under the usual notions of [addition](https://en.wikipedia.org/wiki/Addition "Addition") and [multiplication](https://en.wikipedia.org/wiki/Multiplication "Multiplication"), the [complex numbers](https://en.wikipedia.org/wiki/Complex_number "Complex number") are an extension field of the [real numbers](https://en.wikipedia.org/wiki/Real_number "Real number"); the real numbers are a subfield of the complex numbers.

Field extensions are fundamental in [algebraic number theory](https://en.wikipedia.org/wiki/Algebraic_number_theory "Algebraic number theory"), and in the study of [polynomial roots](https://en.wikipedia.org/wiki/Polynomial_roots "Polynomial roots") through [Galois theory](https://en.wikipedia.org/wiki/Galois_theory "Galois theory"), and are widely used in [algebraic geometry](https://en.wikipedia.org/wiki/Algebraic_geometry "Algebraic geometry").

## Subfield

[[subfield]]

As 1 – 1 = 0, the latter definition implies ${\displaystyle K}$ and ${\displaystyle L}$ have the same [zero element](https://en.wikipedia.org/wiki/Zero_element "Zero element").

For example, the field of [rational numbers](https://en.wikipedia.org/wiki/Rational_number "Rational number") is a subfield of the [real numbers](https://en.wikipedia.org/wiki/Real_number "Real number"), which is itself a subfield of the complex numbers. More generally, the field of rational numbers is (or is [isomorphic](https://en.wikipedia.org/wiki/Isomorphism "Isomorphism") to) a subfield of any field of [characteristic](https://en.wikipedia.org/wiki/Characteristic_of_a_ring "Characteristic of a ring") ${\displaystyle 0}.$

The [characteristic](https://en.wikipedia.org/wiki/Characteristic_(algebra) "Characteristic (algebra)") of a subfield is the same as the characteristic of the larger field.

## Extension field

If ${\displaystyle K}$ is a subfield of ${\displaystyle L},$ then ${\displaystyle L}$ is an **extension field** or simply **extension** of ${\displaystyle K},$ and this pair of fields is a **field extension**. Such a field extension is denoted ${\displaystyle L/K}$ (read as " ${\displaystyle L}$ over ${\displaystyle K}$ ").

If ${\displaystyle L}$ is an extension of ${\displaystyle F},$ which is in turn an extension of ${\displaystyle K},$ then ${\displaystyle F}$ is said to be an **intermediate field** (or **intermediate extension** or **subextension**) of ${\displaystyle L/K}.$

Given a field extension ${\displaystyle L/K},$ the larger field ${\displaystyle L}$ is a ${\displaystyle K}$ - [vector space](https://en.wikipedia.org/wiki/Vector_space "Vector space"). The [dimension](https://en.wikipedia.org/wiki/Dimension_(vector_space) "Dimension (vector space)") of this vector space is called the [**degree** of the extension](https://en.wikipedia.org/wiki/Degree_of_a_field_extension "Degree of a field extension") and is denoted by ${\displaystyle [L:K]}.$

The degree of an extension is 1 if and only if the two fields are equal. In this case, the extension is a **trivial extension**. Extensions of degree 2 and 3 are called **quadratic extensions** and **cubic extensions**, respectively. A **finite extension** is an extension that has a finite degree.

Given two extensions ${\displaystyle L/K}$ and ${\displaystyle M/L},$ the extension ${\displaystyle M/K}$ is finite if and only if both ${\displaystyle L/K}$ and ${\displaystyle M/L}$ are finite. In this case, one has

${\displaystyle [M:K]=[M:L]\cdot [L:K].}$

Given a field extension ${\displaystyle L/K}$ and a subset ${\displaystyle S}$ of ${\displaystyle L},$ there is a smallest subfield of ${\displaystyle L}$ that contains ${\displaystyle K}$ and ${\displaystyle S}.$ It is the intersection of all subfields of ${\displaystyle L}$ that contain ${\displaystyle K}$ and ${\displaystyle S},$ and is denoted by ${\displaystyle K(S)}$ (read as " ${\displaystyle K}$ *adjoin* ${\displaystyle S}$ "). One says that ${\displaystyle K(S)}$ is the field *generated* by ${\displaystyle S}$ over ${\displaystyle K},$ and that ${\displaystyle S}$ is a [generating set](https://en.wikipedia.org/wiki/Generating_set "Generating set") of ${\displaystyle K(S)}$ over ${\displaystyle K}.$ When ${\displaystyle S=\{x_{1},\ldots ,x_{n}\}}$ is finite, one writes ${\displaystyle K(x_{1},\ldots ,x_{n})}$ instead of ${\displaystyle K(\{x_{1},\ldots ,x_{n}\}),}$ and one says that ${\displaystyle K(S)}$ is finitely generated over ${\displaystyle K}.$ If ${\displaystyle S}$ consists of a single element ${\displaystyle s},$ the extension ${\displaystyle K(s)/K}$ is called a [simple extension](https://en.wikipedia.org/wiki/Simple_extension "Simple extension") [^4] [^5] and ${\displaystyle s}$ is called a [primitive element](https://en.wikipedia.org/wiki/Primitive_element_(field_theory) "Primitive element (field theory)") of the extension.[^6]

An extension field of the form ${\displaystyle K(S)}$ is often said to result from the *adjunction* of ${\displaystyle S}$ to ${\displaystyle K}.$[^7] [^8]

In [characteristic](https://en.wikipedia.org/wiki/Characteristic_of_a_ring "Characteristic of a ring") 0, every finite extension is a simple extension. This is the [primitive element theorem](https://en.wikipedia.org/wiki/Primitive_element_theorem "Primitive element theorem"), which does not hold true for fields of non-zero characteristic.

If a simple extension ${\displaystyle K(s)/K}$ is not finite, the field ${\displaystyle K(s)}$ is isomorphic to the field of [rational fractions](https://en.wikipedia.org/wiki/Rational_fraction "Rational fraction") in ${\displaystyle s}$ over ${\displaystyle K}.$

## Caveat

The notation *L* / *K* is purely formal and does not imply the formation of a [quotient ring](https://en.wikipedia.org/wiki/Quotient_ring "Quotient ring") or [quotient group](https://en.wikipedia.org/wiki/Quotient_group "Quotient group") or any other kind of division. Instead the slash expresses the word "over". Some authors use the notations *L*: *K* or *L* | *K*, while others may simply indicate verbally that ${\displaystyle L\supset K}$ is a field extension. Towers of extensions are often depicted diagrammatically. For example, the diagram below depicts the situation where *L* is an extension of *K* and *K* is an extension of *F*:

${\displaystyle {\begin{array}{c}L\\{\Big |}\\K\\{\Big |}\\F\end{array}}}$

It is often useful to talk about field extensions in situations where the smaller field is not actually contained in the larger one, but is "naturally embedded", where a *natural embedding* is an [injective](https://en.wikipedia.org/wiki/Injective_function "Injective function") [ring homomorphism](https://en.wikipedia.org/wiki/Ring_homomorphism "Ring homomorphism") of the smaller field into the larger one that is either unique or uniquely defined by the context. Considering such a natural embedding as a field extension is an [abuse of terminology](https://en.wikipedia.org/wiki/Abuse_of_terminology "Abuse of terminology") that makes often the wording much simpler.

For example, there is a unique field homomorphism from ⁠ ${\displaystyle \mathbb {Q} }$ ⁠, the field rational numbers, into any field of characteristic 0, and one says commonly that every field of characteristic zero is an extension of ⁠ ${\displaystyle \mathbb {Q} }$ ⁠. On the other hand, there are two injective homomorphisms of the field ⁠ ${\displaystyle K=\mathbb {Q} [X]/(X^{2}-X-1)}$ ⁠ into ⁠ ${\displaystyle \mathbb {R} }$ ⁠, which map ⁠ ${\displaystyle X}$ ⁠ either to the [golden ratio](https://en.wikipedia.org/wiki/Golden_ratio "Golden ratio") ⁠ ${\displaystyle \omega ={\tfrac {1+{\sqrt {5}}}{2}}}$ ⁠ or to ⁠ ${\displaystyle -1/\omega }$ ⁠. Although the two homomorphisms have the same [image](https://en.wikipedia.org/wiki/Image_of_a_function "Image of a function"), it would be confusing to say that ⁠ ${\displaystyle \mathbb {R} }$ ⁠ is an extension of ⁠ ${\displaystyle K}$ ⁠.

Henceforth, we will consider field homomorphisms—always injective—as inclusions, when no confusion can arise.

## Examples

The field of complex numbers ${\displaystyle \mathbb {C} }$ is an extension field of the field of [real numbers](https://en.wikipedia.org/wiki/Real_number "Real number") ${\displaystyle \mathbb {R} },$ and ${\displaystyle \mathbb {R} }$ in turn is an extension field of the field of rational numbers ${\displaystyle \mathbb {Q} }.$ Clearly then, ${\displaystyle \mathbb {C} /\mathbb {Q} }$ is also a field extension. We have ${\displaystyle [\mathbb {C}$ because ${\displaystyle \{1,i\}}$ is a basis, so the extension ${\displaystyle \mathbb {C} /\mathbb {R} }$ is finite. This is a simple extension because ${\displaystyle \mathbb {C} =\mathbb {R} (i).}$ ${\displaystyle [\mathbb {R}$ (the [cardinality of the continuum](https://en.wikipedia.org/wiki/Cardinality_of_the_continuum "Cardinality of the continuum")), so this extension is infinite.

The field

${\displaystyle \mathbb {Q} ({\sqrt {2}})=\left\{a+b{\sqrt {2}}\mid a,b\in \mathbb {Q} \right\},}$

is an extension field of ${\displaystyle \mathbb {Q} ,}$ also clearly a simple extension. The degree is 2 because ${\displaystyle \left\{1,{\sqrt {2}}\right\}}$ can serve as a basis.

The field

${\displaystyle {\begin{aligned}\mathbb {Q} \left({\sqrt {2}},{\sqrt {3}}\right)&=\mathbb {Q} \left({\sqrt {2}}\right)\left({\sqrt {3}}\right)\\&=\left\{a+b{\sqrt {3}}\mid a,b\in \mathbb {Q} \left({\sqrt {2}}\right)\right\}\\&=\left\{a+b{\sqrt {2}}+c{\sqrt {3}}+d{\sqrt {6}}\mid a,b,c,d\in \mathbb {Q} \right\},\end{aligned}}}$

is an extension field of both ${\displaystyle \mathbb {Q} ({\sqrt {2}})}$ and ${\displaystyle \mathbb {Q} ,}$ of degree 2 and 4 respectively. It is also a simple extension, as one can show that

${\displaystyle {\begin{aligned}\mathbb {Q} ({\sqrt {2}},{\sqrt {3}})&=\mathbb {Q} ({\sqrt {2}}+{\sqrt {3}})\\&=\left\{a+b({\sqrt {2}}+{\sqrt {3}})+c({\sqrt {2}}+{\sqrt {3}})^{2}+d({\sqrt {2}}+{\sqrt {3}})^{3}\mid a,b,c,d\in \mathbb {Q} \right\}.\end{aligned}}}$

Finite extensions of ${\displaystyle \mathbb {Q} }$ are also called [algebraic number fields](https://en.wikipedia.org/wiki/Algebraic_number_field "Algebraic number field") and are important in [number theory](https://en.wikipedia.org/wiki/Number_theory "Number theory"). Another extension field of the rationals, which is also important in number theory, although not a finite extension, is the field of [p-adic numbers](https://en.wikipedia.org/wiki/P-adic_number "P-adic number") ${\displaystyle \mathbb {Q} _{p}}$ for a prime number *p*.

It is common to construct an extension field of a given field *K* as a [quotient ring](https://en.wikipedia.org/wiki/Quotient_ring "Quotient ring") of the [polynomial ring](https://en.wikipedia.org/wiki/Polynomial_ring "Polynomial ring") *K* \[*X*\] in order to "create" a [root](https://en.wikipedia.org/wiki/Root_of_a_function "Root of a function") for a given polynomial *f* (*X*). Suppose for instance that *K* does not contain any element *x* with *x* <sup>2</sup> = −1. Then the polynomial ${\displaystyle X^{2}+1}$ is [irreducible](https://en.wikipedia.org/wiki/Irreducible_polynomial "Irreducible polynomial") in *K* \[*X*\], consequently the [ideal](https://en.wikipedia.org/wiki/Ideal_(ring_theory) "Ideal (ring theory)") generated by this polynomial is [maximal](https://en.wikipedia.org/wiki/Maximal_ideal "Maximal ideal"), and ${\displaystyle L=K[X]/(X^{2}+1)}$ is an extension field of *K* which *does* contain an element whose square is −1 (namely the [residue class](https://en.wikipedia.org/wiki/Modular_arithmetic "Modular arithmetic") of *X*).

By iterating the above construction, one can construct a [splitting field](https://en.wikipedia.org/wiki/Splitting_field "Splitting field") of any polynomial from *K* \[*X*\]. This is an extension field *L* of *K* in which the given polynomial splits into a product of linear factors.

If *p* is any [prime number](https://en.wikipedia.org/wiki/Prime_number "Prime number") and *n* is a positive integer, there is a unique (up to isomorphism) [finite field](https://en.wikipedia.org/wiki/Finite_field "Finite field") ${\displaystyle GF(p^{n})=\mathbb {F} _{p^{n}}}$ with *p <sup>n</sup>* elements; this is an extension field of the [prime field](https://en.wikipedia.org/wiki/Prime_field "Prime field") ${\displaystyle \operatorname {GF} (p)=\mathbb {F} _{p}=\mathbb {Z} /p\mathbb {Z} }$ with *p* elements.

Given a field *K*, we can consider the field *K* (*X*) of all [rational functions](https://en.wikipedia.org/wiki/Rational_function "Rational function") in the variable *X* with coefficients in *K*; the elements of *K* (*X*) are fractions of two [polynomials](https://en.wikipedia.org/wiki/Polynomial "Polynomial") over *K*, and indeed *K* (*X*) is the [field of fractions](https://en.wikipedia.org/wiki/Field_of_fractions "Field of fractions") of the polynomial ring *K* \[*X*\]. This field of rational functions is an extension field of *K*. This extension is infinite.

Given a [Riemann surface](https://en.wikipedia.org/wiki/Riemann_surface "Riemann surface") *M*, the set of all [meromorphic functions](https://en.wikipedia.org/wiki/Meromorphic_function "Meromorphic function") defined on *M* is a field, denoted by ${\displaystyle \mathbb {C} (M).}$ It is a transcendental extension field of ${\displaystyle \mathbb {C} }$ if we identify every complex number with the corresponding [constant function](https://en.wikipedia.org/wiki/Constant_function "Constant function") defined on *M*. More generally, given an [algebraic variety](https://en.wikipedia.org/wiki/Algebraic_variety "Algebraic variety") *V* over some field *K*, the [function field](https://en.wikipedia.org/wiki/Function_field_of_an_algebraic_variety "Function field of an algebraic variety") *K* (*V*), consisting of the rational functions defined on *V*, is an extension field of *K*.

## Algebraic extension

An element *x* of a field extension ${\displaystyle L/K}$ is algebraic over *K* if it is a [root](https://en.wikipedia.org/wiki/Root_of_a_function "Root of a function") of a nonzero [polynomial](https://en.wikipedia.org/wiki/Polynomial "Polynomial") with coefficients in *K*. For example, ${\displaystyle {\sqrt {2}}}$ is algebraic over the rational numbers, because it is a root of ${\displaystyle x^{2}-2.}$ If an element *x* of *L* is algebraic over *K*, the [monic polynomial](https://en.wikipedia.org/wiki/Monic_polynomial "Monic polynomial") of lowest degree that has *x* as a root is called the [minimal polynomial](https://en.wikipedia.org/wiki/Minimal_polynomial_(field_theory) "Minimal polynomial (field theory)") of *x*. This minimal polynomial is [irreducible](https://en.wikipedia.org/wiki/Irreducible_polynomial "Irreducible polynomial") over *K*.

An element *s* of *L* is algebraic over *K* if and only if the simple extension *K* (*s*) / *K* is a finite extension. In this case the degree of the extension equals the degree of the minimal polynomial, and a basis of the *K* - [vector space](https://en.wikipedia.org/wiki/Vector_space "Vector space") *K* (*s*) consists of ${\displaystyle 1,s,s^{2},\ldots ,s^{d-1},}$ where *d* is the degree of the minimal polynomial.

The set of the elements of *L* that are algebraic over *K* form a subextension, which is called the [algebraic closure](https://en.wikipedia.org/wiki/Algebraic_closure "Algebraic closure") of *K* in *L*. This results from the preceding characterization: if *s* and *t* are algebraic, the extensions *K* (*s*) / *K* and *K* (*s*)(*t*) / *K* (*s*) are finite. Thus *K* (*s*, *t*) / *K* is also finite, as well as the sub extensions *K* (*s* ± *t*) / *K*, *K* (*st*) / *K* and *K* (1/ *s*) / *K* (if *s* ≠ 0). It follows that *s* ± *t*, *st* and 1/ *s* are all algebraic.

An *algebraic extension* ${\displaystyle L/K}$ is an extension such that every element of *L* is algebraic over *K*. Equivalently, an algebraic extension is an extension that is generated by algebraic elements. For example, ${\displaystyle \mathbb {Q} ({\sqrt {2}},{\sqrt {3}})}$ is an algebraic extension of ${\displaystyle \mathbb {Q} },$ because ${\displaystyle {\sqrt {2}}}$ and ${\displaystyle {\sqrt {3}}}$ are algebraic over ${\displaystyle \mathbb {Q} .}$

A simple extension is algebraic [if and only if](https://en.wikipedia.org/wiki/If_and_only_if "If and only if") it is finite. This implies that an extension is algebraic if and only if it is the union of its finite subextensions, and that every finite extension is algebraic.

Every field *K* has an algebraic closure, which is [up to](https://en.wikipedia.org/wiki/Up_to "Up to") an isomorphism the largest extension field of *K* which is algebraic over *K*, and also the smallest extension field such that every polynomial with coefficients in *K* has a root in it. For example, ${\displaystyle \mathbb {C} }$ is an algebraic closure of ${\displaystyle \mathbb {R} },$ but not an algebraic closure of ${\displaystyle \mathbb {Q} },$ as it is not algebraic over ${\displaystyle \mathbb {Q} }$ (for example π is not algebraic over ${\displaystyle \mathbb {Q} }$).

## Transcendental extension

Given a field extension ${\displaystyle L/K},$ a subset *S* of *L* is called [algebraically independent](https://en.wikipedia.org/wiki/Algebraically_independent "Algebraically independent") over *K* if no non-trivial polynomial relation with coefficients in *K* exists among the elements of *S*. The largest cardinality of an algebraically independent set is called the [transcendence degree](https://en.wikipedia.org/wiki/Transcendence_degree "Transcendence degree") of *L* / *K*. It is always possible to find a set *S*, algebraically independent over *K*, such that *L* / *K* (*S*) is algebraic. Such a set *S* is called a [transcendence basis](https://en.wikipedia.org/wiki/Transcendence_basis "Transcendence basis") of *L* / *K*. All transcendence bases have the same cardinality, equal to the transcendence degree of the extension. An extension ${\displaystyle L/K}$ is said to be **purely transcendental** if and only if there exists a transcendence basis *S* of ${\displaystyle L/K}$ such that *L* = *K* (*S*). Such an extension has the property that all elements of *L* except those of *K* are transcendental over *K*, but, however, there are extensions with this property which are not purely transcendental—a class of such extensions take the form *L* / *K* where both *L* and *K* are algebraically closed.

If *L* / *K* is purely transcendental and *S* is a transcendence basis of the extension, it doesn't necessarily follow that *L* = *K* (*S*). On the opposite, even when one knows a transcendence basis, it may be difficult to decide whether the extension is purely separable, and if it is so, it may be difficult to find a transcendence basis *S* such that *L* = *K* (*S*).

For example, consider the extension ${\displaystyle \mathbb {Q} (x,y)/\mathbb {Q} ,}$ where ${\displaystyle x}$ is transcendental over ${\displaystyle \mathbb {Q} ,}$ and ${\displaystyle y}$ is a [root](https://en.wikipedia.org/wiki/Polynomial_root "Polynomial root") of the equation ${\displaystyle y^{2}-x^{3}=0.}$ Such an extension can be defined as ${\displaystyle \mathbb {Q} (X)[Y]/\langle Y^{2}-X^{3}\rangle ,}$ in which ${\displaystyle x}$ and ${\displaystyle y}$ are the [equivalence classes](https://en.wikipedia.org/wiki/Equivalence_class "Equivalence class") of ${\displaystyle X}$ and ${\displaystyle Y.}$ Obviously, the singleton set ${\displaystyle \{x\}}$ is transcendental over ${\displaystyle \mathbb {Q} }$ and the extension ${\displaystyle \mathbb {Q} (x,y)/\mathbb {Q} (x)}$ is algebraic; hence ${\displaystyle \{x\}}$ is a transcendence basis that does not generate the extension ${\displaystyle \mathbb {Q} (x,y)/\mathbb {Q} (x)}.$ Similarly, ${\displaystyle \{y\}}$ is a transcendence basis that does not generate the whole extension. However the extension is purely transcendental since, if one set ${\displaystyle t=y/x,}$ one has ${\displaystyle x=t^{2}}$ and ${\displaystyle y=t^{3},}$ and thus ${\displaystyle t}$ generates the whole extension.

Purely transcendental extensions of an algebraically closed field occur as [function fields](https://en.wikipedia.org/wiki/Function_field_of_an_algebraic_variety "Function field of an algebraic variety") of [rational varieties](https://en.wikipedia.org/wiki/Rational_varieties "Rational varieties"). The problem of finding a [rational parametrization](https://en.wikipedia.org/wiki/Rational_parametrization "Rational parametrization") of a rational variety is equivalent with the problem of finding a transcendence basis that generates the whole extension.

## Normal, separable and Galois extensions

An algebraic extension ${\displaystyle L/K}$ is called [normal](https://en.wikipedia.org/wiki/Normal_extension "Normal extension") if every [irreducible polynomial](https://en.wikipedia.org/wiki/Irreducible_polynomial "Irreducible polynomial") in *K* \[*X*\] that has a root in *L* completely factors into linear factors over *L*. Every algebraic extension *F* / *K* admits a normal closure *L*, which is an extension field of *F* such that ${\displaystyle L/K}$ is normal and which is minimal with this property.

An algebraic extension ${\displaystyle L/K}$ is called [separable](https://en.wikipedia.org/wiki/Separable_extension "Separable extension") if the minimal polynomial of every element of *L* over *K* is [separable](https://en.wikipedia.org/wiki/Separable_polynomial "Separable polynomial"), i.e., has no repeated roots in an algebraic closure over *K*. A [Galois extension](https://en.wikipedia.org/wiki/Galois_extension "Galois extension") is a field extension that is both normal and separable.

A consequence of the [primitive element theorem](https://en.wikipedia.org/wiki/Primitive_element_theorem "Primitive element theorem") states that every finite separable extension has a primitive element (i.e. is simple).

Given any field extension ${\displaystyle L/K},$ we can consider its **automorphism group** ${\displaystyle {\text{Aut}}(L/K)},$ consisting of all field [automorphisms](https://en.wikipedia.org/wiki/Automorphism "Automorphism") *α*: *L* → *L* with *α* (*x*) = *x* for all *x* in *K*. When the extension is Galois this automorphism group is called the [Galois group](https://en.wikipedia.org/wiki/Galois_group "Galois group") of the extension. Extensions whose Galois group is [abelian](https://en.wikipedia.org/wiki/Abelian_group "Abelian group") are called [abelian extensions](https://en.wikipedia.org/wiki/Abelian_extension "Abelian extension").

For a given field extension ${\displaystyle L/K},$ one is often interested in the intermediate fields *F* (subfields of *L* that contain *K*). The significance of Galois extensions and Galois groups is that they allow a complete description of the intermediate fields: there is a [bijection](https://en.wikipedia.org/wiki/Bijection "Bijection") between the intermediate fields and the [subgroups](https://en.wikipedia.org/wiki/Subgroup "Subgroup") of the Galois group, described by the [fundamental theorem of Galois theory](https://en.wikipedia.org/wiki/Fundamental_theorem_of_Galois_theory "Fundamental theorem of Galois theory").

## Generalizations

Field extensions can be generalized to [ring extensions](https://en.wikipedia.org/wiki/Ring_extensions "Ring extensions") which consist of a [ring](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)") and one of its [subrings](https://en.wikipedia.org/wiki/Subring "Subring"). A closer non-commutative analog are [central simple algebras](https://en.wikipedia.org/wiki/Central_simple_algebra "Central simple algebra") (CSAs) – ring extensions over a field, which are [simple algebra](https://en.wikipedia.org/wiki/Simple_algebra "Simple algebra") (no non-trivial 2-sided ideals, just as for a field) and where the [center of the ring](https://en.wikipedia.org/wiki/Center_(ring_theory) "Center (ring theory)") is exactly the field. For example, the only finite field extension of the real numbers is the complex numbers, while the quaternions are a central simple algebra over the reals, and all CSAs over the reals are [Brauer equivalent](https://en.wikipedia.org/wiki/Brauer_equivalent "Brauer equivalent") to the reals or the quaternions. CSAs can be further generalized to [Azumaya algebras](https://en.wikipedia.org/wiki/Azumaya_algebra "Azumaya algebra"), where the base field is replaced by a commutative [local ring](https://en.wikipedia.org/wiki/Local_ring "Local ring").

## Extension of scalars

Given a field extension, one can " [extend scalars](https://en.wikipedia.org/wiki/Extension_of_scalars "Extension of scalars") " on associated algebraic objects. For example, given a real vector space, one can produce a complex vector space via [complexification](https://en.wikipedia.org/wiki/Complexification "Complexification"). In addition to vector spaces, one can perform extension of scalars for [associative algebras](https://en.wikipedia.org/wiki/Associative_algebra "Associative algebra") defined over the field, such as polynomials or [group algebras](https://en.wikipedia.org/wiki/Group_ring "Group ring") and the associated [group representations](https://en.wikipedia.org/wiki/Group_representation "Group representation"). Extension of scalars of polynomials is often used implicitly, by just considering the coefficients as being elements of a larger field, but may also be considered more formally. Extension of scalars has numerous applications, as discussed in [extension of scalars: applications](https://en.wikipedia.org/wiki/Extension_of_scalars#Applications "Extension of scalars").

[^1]: [Fraleigh (1976](#CITEREFFraleigh1976), p. 293)

[^2]: [Herstein (1964](#CITEREFHerstein1964), p. 167)

[^3]: [McCoy (1968](#CITEREFMcCoy1968), p. 116)

[^4]: [Fraleigh (1976](#CITEREFFraleigh1976), p. 298)

[^5]: [Herstein (1964](#CITEREFHerstein1964), p. 193)

[^6]: [Fraleigh (1976](#CITEREFFraleigh1976), p. 363)

[^7]: [Fraleigh (1976](#CITEREFFraleigh1976), p. 319)

[^8]: [Herstein (1964](#CITEREFHerstein1964), p. 169)
