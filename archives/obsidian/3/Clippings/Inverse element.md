---
title: "Inverse element"
source: "https://en.wikipedia.org/wiki/Inverse_element"
author:
  - "[[Wikipedia]]"
published: 2002-03-21
created: 2026-08-11
description:
tags:
  - "clippings"
---

In [mathematics](https://en.wikipedia.org/wiki/Mathematics "Mathematics"), the concept of an **inverse element** generalises the concepts of [opposite](https://en.wikipedia.org/wiki/Additive_inverse "Additive inverse") (− *x*) and [reciprocal](https://en.wikipedia.org/wiki/Multiplicative_inverse "Multiplicative inverse") (1/ *x*) of numbers.

[[inverse element]] (An identity element is an element such that *x* ∗ *e* = *x* and *e* ∗ *y* = *y* for all x and y for which the left-hand sides are defined.[^1])

When the operation ∗ is [associative](https://en.wikipedia.org/wiki/Associative "Associative"), if an element x has both a left inverse and a right inverse, then these two inverses are equal and unique; they are called the *inverse element* or simply the *inverse*. Often an adjective is added for specifying the operation, such as in [additive inverse](https://en.wikipedia.org/wiki/Additive_inverse "Additive inverse"), [multiplicative inverse](https://en.wikipedia.org/wiki/Multiplicative_inverse "Multiplicative inverse"), and [functional inverse](https://en.wikipedia.org/wiki/Functional_inverse "Functional inverse"). In this case (associative operation), an **invertible element** is an element that has an inverse. In a [ring](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)"), an *invertible element*, also called a [unit](https://en.wikipedia.org/wiki/Unit_(ring_theory) "Unit (ring theory)"), is an element that is invertible under multiplication (this is not ambiguous, as every element is invertible under addition).

Inverses are commonly used in [groups](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)") —where every element is invertible, and [rings](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)") —where invertible elements are also called [units](https://en.wikipedia.org/wiki/Unit_(ring_theory) "Unit (ring theory)"). They are also commonly used for operations that are not defined for all possible operands, such as [inverse matrices](https://en.wikipedia.org/wiki/Inverse_matrices "Inverse matrices") and [inverse functions](https://en.wikipedia.org/wiki/Inverse_function "Inverse function"). This has been generalized to [category theory](https://en.wikipedia.org/wiki/Category_theory "Category theory"), where, by definition, an [isomorphism](https://en.wikipedia.org/wiki/Isomorphism "Isomorphism") is an invertible [morphism](https://en.wikipedia.org/wiki/Morphism "Morphism").

The word 'inverse' is derived from [Latin](https://en.wikipedia.org/wiki/Latin_language "Latin language"): *[inversus](https://en.wiktionary.org/wiki/inversus "wikt:inversus")* that means 'turned upside down', 'overturned'. This may take its origin from the case of [fractions](https://en.wikipedia.org/wiki/Fraction_(mathematics) "Fraction (mathematics)"), where the (multiplicative) inverse is obtained by exchanging the numerator and the denominator (the inverse of ${\displaystyle {\tfrac {x}{y}}}$ is ${\displaystyle {\tfrac {y}{x}}}$).

## Definitions and basic properties

The concepts of *inverse element* and *invertible element* are commonly defined for [binary operations](https://en.wikipedia.org/wiki/Binary_operations "Binary operations") that are everywhere defined (that is, the operation is defined for any two elements of its [domain](https://en.wikipedia.org/wiki/Domain_of_a_function "Domain of a function")). However, these concepts are also commonly used with [partial operations](https://en.wikipedia.org/wiki/Partial_operation "Partial operation"), that is operations that are not defined everywhere. Common examples are [matrix multiplication](https://en.wikipedia.org/wiki/Matrix_multiplication "Matrix multiplication"), [function composition](https://en.wikipedia.org/wiki/Function_composition "Function composition") and composition of [morphisms](https://en.wikipedia.org/wiki/Morphism "Morphism") in a [category](https://en.wikipedia.org/wiki/Category_(mathematics) "Category (mathematics)"). It follows that the common definitions of [associativity](https://en.wikipedia.org/wiki/Associativity "Associativity") and [identity element](https://en.wikipedia.org/wiki/Identity_element "Identity element") must be extended to partial operations; this is the object of the first subsections.

In this section, X is a [set](https://en.wikipedia.org/wiki/Set_(mathematics) "Set (mathematics)") (possibly a [proper class](https://en.wikipedia.org/wiki/Proper_class "Proper class")) on which a partial operation (possibly total) is defined, which is denoted with ${\displaystyle *.}$

### Associativity

A partial operation is [associative](https://en.wikipedia.org/wiki/Associative "Associative") if

${\displaystyle x*(y*z)=(x*y)*z}$

for every *x*, *y*, *z* in X for which one of the members of the equality is defined; the equality means that the other member of the equality must also be defined.

Examples of non-total associative operations are [multiplication of matrices](https://en.wikipedia.org/wiki/Matrix_multiplication "Matrix multiplication") of arbitrary size, and [function composition](https://en.wikipedia.org/wiki/Function_composition "Function composition").

### Identity elements

Let ${\displaystyle *}$ be a possibly [partial](https://en.wikipedia.org/wiki/Partial_operation "Partial operation") associative operation on a set X.

An *[identity element](https://en.wikipedia.org/wiki/Identity_element "Identity element")*, or simply an *identity* is an element e such that

${\displaystyle x*e=x\quad {\text{and}}\quad e*y=y}$

for every x and y for which the left-hand sides of the equalities are defined.

If e and f are two identity elements such that ${\displaystyle e*f}$ is defined, then ${\displaystyle e=f.}$ (This results immediately from the definition, by ${\displaystyle e=e*f=f.}$)

It follows that a total operation has at most one identity element, and if e and f are different identities, then ${\displaystyle e*f}$ is not defined.

For example, in the case of [matrix multiplication](https://en.wikipedia.org/wiki/Matrix_multiplication "Matrix multiplication"), there is one *n* × *n* [identity matrix](https://en.wikipedia.org/wiki/Identity_matrix "Identity matrix") for every positive integer n, and two identity matrices of different size cannot be multiplied together.

Similarly, [identity functions](https://en.wikipedia.org/wiki/Identity_function "Identity function") are identity elements for [function composition](https://en.wikipedia.org/wiki/Function_composition "Function composition"), and the composition of the identity functions of two different sets are not defined.

### Left and right inverses

If ${\displaystyle x*y=e,}$ where e is an identity element, one says that x is a *left inverse* of y, and y is a *right inverse* of x.

Left and right inverses do not always exist, even when the operation is total and associative. For example, addition is a total associative operation on [nonnegative integers](https://en.wikipedia.org/wiki/Nonnegative_integer "Nonnegative integer"), which has 0 as [additive identity](https://en.wikipedia.org/wiki/Additive_identity "Additive identity"), and 0 is the only element that has an [additive inverse](https://en.wikipedia.org/wiki/Additive_inverse "Additive inverse"). This lack of inverses is the main motivation for extending the [natural numbers](https://en.wikipedia.org/wiki/Natural_number "Natural number") into the integers.

An element can have several left inverses and several right inverses, even when the operation is total and associative. For example, consider the [functions](https://en.wikipedia.org/wiki/Function_(mathematics) "Function (mathematics)") from the integers to the integers. The *doubling function* ${\displaystyle x\mapsto 2x}$ has infinitely many left inverses under [function composition](https://en.wikipedia.org/wiki/Function_composition "Function composition"), which are the functions that divide by two the even numbers, and give any value to odd numbers. Similarly, every function that maps n to either ${\displaystyle 2n}$ or ${\displaystyle 2n+1}$ is a right inverse of the function ${\textstyle n\mapsto \left\lfloor {\frac {n}{2}}\right\rfloor ,}$ the [floor function](https://en.wikipedia.org/wiki/Floor_function "Floor function") that maps n to ${\textstyle {\frac {n}{2}}}$ or ${\textstyle {\frac {n-1}{2}},}$ depending whether n is even or odd.

More generally, a function has a left inverse for [function composition](https://en.wikipedia.org/wiki/Function_composition "Function composition") if and only if it is [injective](https://en.wikipedia.org/wiki/Injective "Injective"), and it has a right inverse if and only if it is [surjective](https://en.wikipedia.org/wiki/Surjective "Surjective").

In [category theory](https://en.wikipedia.org/wiki/Category_theory "Category theory"), right inverses are also called [sections](https://en.wikipedia.org/wiki/Section_(category_theory) "Section (category theory)"), and left inverses are called [retractions](https://en.wikipedia.org/wiki/Retraction_(category_theory) "Retraction (category theory)").

### Inverses

An element is *invertible* under an operation if it has a left inverse and a right inverse.

In the common case where the operation is associative, the left and right inverse of an element are equal and unique. Indeed, if l and r are respectively a left inverse and a right inverse of x, then

${\displaystyle l=l*(x*r)=(l*x)*r=r.}$

*The inverse* of an invertible element is its unique left or right inverse.

If the operation is denoted as an addition, the inverse, or [additive inverse](https://en.wikipedia.org/wiki/Additive_inverse "Additive inverse"), of an element x is denoted ${\displaystyle -x.}$ Otherwise, the inverse of x is generally denoted ${\displaystyle x^{-1},}$ or, in the case of a [commutative](https://en.wikipedia.org/wiki/Commutative "Commutative") multiplication ${\textstyle {\frac {1}{x}}.}$ When there may be a confusion between several operations, the symbol of the operation may be added before the exponent, such as in ${\displaystyle x^{*-1}.}$ The notation ${\displaystyle f^{\circ -1}}$ is not commonly used for [function composition](https://en.wikipedia.org/wiki/Function_composition "Function composition"), since ${\textstyle {\frac {1}{f}}}$ can be used for the [multiplicative inverse](https://en.wikipedia.org/wiki/Multiplicative_inverse "Multiplicative inverse").

If x and y are invertible, and ${\displaystyle x*y}$ is defined, then ${\displaystyle x*y}$ is invertible, and its inverse is ${\displaystyle y^{-1}x^{-1}.}$

An invertible [homomorphism](https://en.wikipedia.org/wiki/Homomorphism "Homomorphism") is called an [isomorphism](https://en.wikipedia.org/wiki/Isomorphism "Isomorphism"). In [category theory](https://en.wikipedia.org/wiki/Category_theory "Category theory"), an invertible [morphism](https://en.wikipedia.org/wiki/Morphism "Morphism") is also called an [isomorphism](https://en.wikipedia.org/wiki/Isomorphism "Isomorphism").

## In groups

A [group](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)") is a [set](https://en.wikipedia.org/wiki/Set_(mathematics) "Set (mathematics)") with an [associative operation](https://en.wikipedia.org/wiki/Associative_operation "Associative operation") that has an identity element, and for which every element has an inverse.

Thus, the inverse is a [function](https://en.wikipedia.org/wiki/Function_(mathematics) "Function (mathematics)") from the group to itself that may also be considered as an operation of [arity](https://en.wikipedia.org/wiki/Arity "Arity") one. It is also an [involution](https://en.wikipedia.org/wiki/Involution_(mathematics) "Involution (mathematics)"), since the inverse of the inverse of an element is the element itself.

A group may [act](https://en.wikipedia.org/wiki/Group_action "Group action") on a set as [transformations](https://en.wikipedia.org/wiki/Transformation_(mathematics) "Transformation (mathematics)") of this set. In this case, the inverse ${\displaystyle g^{-1}}$ of a group element ${\displaystyle g}$ defines a transformation that is the inverse of the transformation defined by ${\displaystyle g,}$ that is, the transformation that "undoes" the transformation defined by ${\displaystyle g.}$

For example, the [Rubik's Cube group](https://en.wikipedia.org/wiki/Rubik's_Cube_group "Rubik's Cube group") represents the finite sequences of elementary moves. The inverse of such a sequence is obtained by applying the inverse of each move in the reverse order.

## In monoids

A [monoid](https://en.wikipedia.org/wiki/Monoid "Monoid") is a set with an [associative operation](https://en.wikipedia.org/wiki/Associative_operation "Associative operation") that has an [identity element](https://en.wikipedia.org/wiki/Identity_element "Identity element").

The *invertible elements* in a monoid form a [group](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)") under monoid operation.

A [ring](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)") is a monoid for ring multiplication. In this case, the invertible elements are also called [units](https://en.wikipedia.org/wiki/Unit_(ring_theory) "Unit (ring theory)") and form the [group of units](https://en.wikipedia.org/wiki/Group_of_units "Group of units") of the ring.

If a monoid is not [commutative](https://en.wikipedia.org/wiki/Commutative_monoid "Commutative monoid"), there may exist non-invertible elements that have a left inverse or a right inverse (not both, as, otherwise, the element would be invertible).

For example, the set of the [functions](https://en.wikipedia.org/wiki/Function_(mathematics) "Function (mathematics)") from a set to itself is a monoid under [function composition](https://en.wikipedia.org/wiki/Function_composition "Function composition"). In this monoid, the invertible elements are the [bijective functions](https://en.wikipedia.org/wiki/Bijective_function "Bijective function"); the elements that have left inverses are the [injective functions](https://en.wikipedia.org/wiki/Injective_function "Injective function"), and those that have right inverses are the [surjective functions](https://en.wikipedia.org/wiki/Surjective_function "Surjective function").

Given a monoid, one may want extend it by adding inverse to some elements. This is generally impossible for non-commutative monoids, but, in a commutative monoid, it is possible to add inverses to the elements that have the [cancellation property](https://en.wikipedia.org/wiki/Cancellation_property "Cancellation property") (an element x has the cancellation property if ${\displaystyle xy=xz}$ implies ${\displaystyle y=z,}$ and ${\displaystyle yx=zx}$ implies ${\displaystyle y=z}$). This extension of a monoid is allowed by [Grothendieck group](https://en.wikipedia.org/wiki/Grothendieck_group "Grothendieck group") construction. This is the method that is commonly used for constructing [integers](https://en.wikipedia.org/wiki/Integer "Integer") from [natural numbers](https://en.wikipedia.org/wiki/Natural_number "Natural number"), [rational numbers](https://en.wikipedia.org/wiki/Rational_number "Rational number") from [integers](https://en.wikipedia.org/wiki/Integer "Integer") and, more generally, the [field of fractions](https://en.wikipedia.org/wiki/Field_of_fractions "Field of fractions") of an [integral domain](https://en.wikipedia.org/wiki/Integral_domain "Integral domain"), and [localizations](https://en.wikipedia.org/wiki/Localization_(commutative_algebra) "Localization (commutative algebra)") of [commutative rings](https://en.wikipedia.org/wiki/Commutative_ring "Commutative ring").

## In rings

A [ring](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)") is an [algebraic structure](https://en.wikipedia.org/wiki/Algebraic_structure "Algebraic structure") with two operations, *addition* and *multiplication*, which are denoted as the usual operations on numbers.

Under addition, a ring is an [abelian group](https://en.wikipedia.org/wiki/Abelian_group "Abelian group"), which means that addition is [commutative](https://en.wikipedia.org/wiki/Commutative "Commutative") and [associative](https://en.wikipedia.org/wiki/Associative "Associative"); it has an identity, called the [additive identity](https://en.wikipedia.org/wiki/Additive_identity "Additive identity"), and denoted 0; and every element x has an inverse, called its [additive inverse](https://en.wikipedia.org/wiki/Additive_inverse "Additive inverse") and denoted − *x*. Because of commutativity, the concepts of left and right inverses are meaningless since they do not differ from inverses.

Under multiplication, a ring is a [monoid](https://en.wikipedia.org/wiki/Monoid "Monoid"); this means that multiplication is associative and has an identity called the [multiplicative identity](https://en.wikipedia.org/wiki/Multiplicative_identity "Multiplicative identity") and denoted 1. An *invertible element* for multiplication is called a [unit](https://en.wikipedia.org/wiki/Unit_(ring_theory) "Unit (ring theory)"). The inverse or [multiplicative inverse](https://en.wikipedia.org/wiki/Multiplicative_inverse "Multiplicative inverse") (for avoiding confusion with additive inverses) of a unit x is denoted ${\displaystyle x^{-1},}$ or, when the multiplication is commutative, ${\textstyle {\frac {1}{x}}.}$

The additive identity 0 is never a unit, except when the ring is the [zero ring](https://en.wikipedia.org/wiki/Zero_ring "Zero ring"), which has 0 as its unique element.

If 0 is the only non-unit, the ring is a [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)") if the multiplication is commutative, or a [division ring](https://en.wikipedia.org/wiki/Division_ring "Division ring") otherwise.

In a [noncommutative ring](https://en.wikipedia.org/wiki/Noncommutative_ring "Noncommutative ring") (that is, a ring whose multiplication is not commutative), a non-invertible element may have one or several left or right inverses. This is, for example, the case of the [linear functions](https://en.wikipedia.org/wiki/Linear_function "Linear function") from an [infinite-dimensional vector space](https://en.wikipedia.org/wiki/Infinite-dimensional_vector_space "Infinite-dimensional vector space") to itself.

A [commutative ring](https://en.wikipedia.org/wiki/Commutative_ring "Commutative ring") (that is, a ring whose multiplication is commutative) may be extended by adding inverses to elements that are not [zero divisors](https://en.wikipedia.org/wiki/Zero_divisors "Zero divisors") (that is, their product with a nonzero element cannot be 0). This is the process of [localization](https://en.wikipedia.org/wiki/Localization_(commutative_algebra) "Localization (commutative algebra)"), which produces, in particular, the field of [rational numbers](https://en.wikipedia.org/wiki/Rational_number "Rational number") from the ring of integers, and, more generally, the [field of fractions](https://en.wikipedia.org/wiki/Field_of_fractions "Field of fractions") of an [integral domain](https://en.wikipedia.org/wiki/Integral_domain "Integral domain"). Localization is also used with zero divisors, but, in this case the original ring is not a [subring](https://en.wikipedia.org/wiki/Subring "Subring") of the localisation; instead, it is mapped non-injectively to the localization.

## Matrices

[Matrix multiplication](https://en.wikipedia.org/wiki/Matrix_multiplication "Matrix multiplication") is commonly defined for [matrices](https://en.wikipedia.org/wiki/Matrix_(mathematics) "Matrix (mathematics)") over a [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)"), and straightforwardly extended to matrices over [rings](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)"), [rngs](https://en.wikipedia.org/wiki/Rng_(algebra) "Rng (algebra)") and [semirings](https://en.wikipedia.org/wiki/Semiring "Semiring"). However, *in this section, only matrices over a [commutative ring](https://en.wikipedia.org/wiki/Commutative_ring "Commutative ring") are considered*, because of the use of the concept of [rank](https://en.wikipedia.org/wiki/Rank_(linear_algebra) "Rank (linear algebra)") and [determinant](https://en.wikipedia.org/wiki/Determinant "Determinant").

If A is a *m* × *n* matrix (that is, a matrix with m rows and n columns), and B is a *p* × *q* matrix, the product AB is defined if *n* = *p*, and only in this case. An [identity matrix](https://en.wikipedia.org/wiki/Identity_matrix "Identity matrix"), that is, an identity element for matrix multiplication is a [square matrix](https://en.wikipedia.org/wiki/Square_matrix "Square matrix") (same number for rows and columns) whose entries of the [main diagonal](https://en.wikipedia.org/wiki/Main_diagonal "Main diagonal") are all equal to 1, and all other entries are 0.

An [invertible matrix](https://en.wikipedia.org/wiki/Invertible_matrix "Invertible matrix") is an invertible element under matrix multiplication. A matrix over a commutative ring R is invertible if and only if its determinant is a [unit](https://en.wikipedia.org/wiki/Unit_(ring_theory) "Unit (ring theory)") in R (that is, is invertible in R. In this case, its [inverse matrix](https://en.wikipedia.org/wiki/Inverse_matrix "Inverse matrix") can be computed with [Cramer's rule](https://en.wikipedia.org/wiki/Cramer's_rule "Cramer's rule").

If R is a field, the determinant is invertible if and only if it is not zero. As the case of fields is more common, one see often invertible matrices defined as matrices with a nonzero determinant, but this is incorrect over rings.

In the case of [integer matrices](https://en.wikipedia.org/wiki/Integer_matrices "Integer matrices") (that is, matrices with integer entries), an invertible matrix is a matrix that has an inverse that is also an integer matrix. Such a matrix is called a [unimodular matrix](https://en.wikipedia.org/wiki/Unimodular_matrix "Unimodular matrix") for distinguishing it from matrices that are invertible over the [real numbers](https://en.wikipedia.org/wiki/Real_number "Real number"). A square integer matrix is unimodular if and only if its determinant is 1 or −1, since these two numbers are the only units in the ring of integers.

A matrix has a left inverse if and only if its rank equals its number of columns. This left inverse is not unique except for square matrices where the left inverse equal the inverse matrix. Similarly, a right inverse exists if and only if the rank equals the number of rows; it is not unique in the case of a rectangular matrix, and equals the inverse matrix in the case of a square matrix.

## Functions, homomorphisms and morphisms

[Composition](https://en.wikipedia.org/wiki/Function_composition "Function composition") is a [partial operation](https://en.wikipedia.org/wiki/Partial_operation "Partial operation") that generalizes to [homomorphisms](https://en.wikipedia.org/wiki/Homomorphism "Homomorphism") of [algebraic structures](https://en.wikipedia.org/wiki/Algebraic_structure "Algebraic structure") and [morphisms](https://en.wikipedia.org/wiki/Morphism "Morphism") of [categories](https://en.wikipedia.org/wiki/Category_(mathematics) "Category (mathematics)") into operations that are also called *composition*, and share many properties with function composition.

In all the case, composition is [associative](https://en.wikipedia.org/wiki/Associative "Associative").

If ${\displaystyle f\colon X\to Y}$ and ${\displaystyle g\colon Y'\to Z,}$ the composition ${\displaystyle g\circ f}$ is defined if and only if ${\displaystyle Y'=Y}$ or, in the function and homomorphism cases, ${\displaystyle Y\subset Y'.}$ In the function and homomorphism cases, this means that the [codomain](https://en.wikipedia.org/wiki/Codomain "Codomain") of ${\displaystyle f}$ equals or is included in the [domain](https://en.wikipedia.org/wiki/Domain_of_a_function "Domain of a function") of g. In the morphism case, this means that the [codomain](https://en.wikipedia.org/wiki/Codomain "Codomain") of ${\displaystyle f}$ equals the [domain](https://en.wikipedia.org/wiki/Domain_of_a_function "Domain of a function") of g.

There is an *identity* ${\displaystyle \operatorname {id} _{X}\colon X\to X}$ for every object X ([set](https://en.wikipedia.org/wiki/Set_(mathematics) "Set (mathematics)"), algebraic structure or [object](https://en.wikipedia.org/wiki/Object_(category_theory) "Object (category theory)")), which is called also an [identity function](https://en.wikipedia.org/wiki/Identity_function "Identity function") in the function case.

A function is invertible if and only if it is a [bijection](https://en.wikipedia.org/wiki/Bijection "Bijection"). An invertible homomorphism or morphism is called an [isomorphism](https://en.wikipedia.org/wiki/Isomorphism "Isomorphism"). An homomorphism of algebraic structures is an isomorphism if and only if it is a bijection. The inverse of a bijection is called an [inverse function](https://en.wikipedia.org/wiki/Inverse_function "Inverse function"). In the other cases, one talks of *inverse isomorphisms*.

A function has a left inverse or a right inverse if and only it is [injective](https://en.wikipedia.org/wiki/Injective "Injective") or [surjective](https://en.wikipedia.org/wiki/Surjective "Surjective"), respectively. An homomorphism of algebraic structures that has a left inverse or a right inverse is respectively injective or surjective, but the converse is not true in some algebraic structures. For example, the converse is true for [vector spaces](https://en.wikipedia.org/wiki/Vector_space "Vector space") but not for [modules](https://en.wikipedia.org/wiki/Module_(mathematics) "Module (mathematics)") over a ring: a homomorphism of modules that has a left inverse of a right inverse is called respectively a [split epimorphism](https://en.wikipedia.org/wiki/Split_epimorphism "Split epimorphism") or a [split monomorphism](https://en.wikipedia.org/wiki/Split_monomorphism "Split monomorphism"). This terminology is also used for morphisms in any category.

## Generalizations

### In a unital magma

Let ${\displaystyle S}$ be a unital [magma](https://en.wikipedia.org/wiki/Magma_(algebra) "Magma (algebra)"), that is, a [set](https://en.wikipedia.org/wiki/Set_(mathematics) "Set (mathematics)") with a [binary operation](https://en.wikipedia.org/wiki/Binary_operation "Binary operation") ${\displaystyle *}$ and an [identity element](https://en.wikipedia.org/wiki/Identity_element "Identity element") ${\displaystyle e\in S}$. If, for ${\displaystyle a,b\in S}$, we have ${\displaystyle a*b=e}$, then ${\displaystyle a}$ is called a **left inverse** of ${\displaystyle b}$ and ${\displaystyle b}$ is called a **right inverse** of ${\displaystyle a}$. If an element ${\displaystyle x}$ is both a left inverse and a right inverse of ${\displaystyle y}$, then ${\displaystyle x}$ is called a **two-sided inverse**, or simply an **inverse**, of ${\displaystyle y}$. An element with a two-sided inverse in ${\displaystyle S}$ is called **invertible** in ${\displaystyle S}$. An element with an inverse element only on one side is **left invertible** or **right invertible**.

Elements of a unital magma ${\displaystyle (S,*)}$ may have multiple left, right or two-sided inverses. For example, in the magma given by the Cayley table

| \* | 1 | 2 | 3 |
| --- | --- | --- | --- |
| 1 | 1 | 2 | 3 |
| 2 | 2 | 1 | 1 |
| 3 | 3 | 1 | 1 |

the elements 2 and 3 each have two two-sided inverses.

A unital magma in which all elements are invertible need not be a [loop](https://en.wikipedia.org/wiki/Loop_(algebra) "Loop (algebra)"). For example, in the magma ${\displaystyle (S,*)}$ given by the [Cayley table](https://en.wikipedia.org/wiki/Cayley_table "Cayley table")

| \* | 1 | 2 | 3 |
| --- | --- | --- | --- |
| 1 | 1 | 2 | 3 |
| 2 | 2 | 1 | 2 |
| 3 | 3 | 2 | 1 |

every element has a unique two-sided inverse (namely itself), but ${\displaystyle (S,*)}$ is not a loop because the Cayley table is not a [Latin square](https://en.wikipedia.org/wiki/Latin_square "Latin square").

Similarly, a loop need not have two-sided inverses. For example, in the loop given by the Cayley table

| \* | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| 1 | 1 | 2 | 3 | 4 | 5 |
| 2 | 2 | 3 | 1 | 5 | 4 |
| 3 | 3 | 4 | 5 | 1 | 2 |
| 4 | 4 | 5 | 2 | 3 | 1 |
| 5 | 5 | 1 | 4 | 2 | 3 |

the only element with a two-sided inverse is the identity element 1.

If the operation ${\displaystyle *}$ is [associative](https://en.wikipedia.org/wiki/Associative "Associative") then if an element has both a left inverse and a right inverse, they are equal. In other words, in a [monoid](https://en.wikipedia.org/wiki/Monoid "Monoid") (an associative unital magma) every element has at most one inverse (as defined in this section). In a monoid, the set of invertible elements is a [group](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)"), called the [group of units](https://en.wikipedia.org/wiki/Group_of_units "Group of units") of ${\displaystyle S}$, and denoted by ${\displaystyle U(S)}$ or *H* <sub>1</sub>.

### In a semigroup

The definition in the previous section generalizes the notion of inverse in group relative to the notion of identity. It's also possible, albeit less obvious, to generalize the notion of an inverse by dropping the identity element but keeping associativity; that is, in a [semigroup](https://en.wikipedia.org/wiki/Semigroup "Semigroup").

In a semigroup *S* an element *x* is called **(von Neumann) regular** if there exists some element *z* in *S* such that *xzx* = *x*; *z* is sometimes called a *[pseudoinverse](https://en.wikipedia.org/wiki/Generalized_inverse "Generalized inverse")*. An element *y* is called (simply) an **inverse** of *x* if *xyx* = *x* and *y* = *yxy*. Every regular element has at least one inverse: if *x* = *xzx* then it is easy to verify that *y* = *zxz* is an inverse of *x* as defined in this section. Another easy to prove fact: if *y* is an inverse of *x* then *e* = *xy* and *f* = *yx* are [idempotents](https://en.wikipedia.org/wiki/Idempotent_element "Idempotent element"), that is *ee* = *e* and *ff* = *f*. Thus, every pair of (mutually) inverse elements gives rise to two idempotents, and *ex* = *xf* = *x*, *ye* = *fy* = *y*, and *e* acts as a left identity on *x*, while *f* acts a right identity, and the left/right roles are reversed for *y*. This simple observation can be generalized using [Green's relations](https://en.wikipedia.org/wiki/Green's_relations "Green's relations"): every idempotent *e* in an arbitrary semigroup is a left identity for *R <sub>e</sub>* and right identity for *L <sub>e</sub>*.[^2] An intuitive description of this fact is that every pair of mutually inverse elements produces a local left identity, and respectively, a local right identity.

In a monoid, the notion of inverse as defined in the previous section is strictly narrower than the definition given in this section. Only elements in the Green class [*H* <sub>1</sub>](https://en.wikipedia.org/wiki/Green's_relations#The_H_and_D_relations "Green's relations") have an inverse from the unital magma perspective, whereas for any idempotent *e*, the elements of *H* <sub>e</sub> have an inverse as defined in this section. Under this more general definition, inverses need not be unique (or exist) in an arbitrary semigroup or monoid. If all elements are regular, then the semigroup (or monoid) is called regular, and every element has at least one inverse. If every element has exactly one inverse as defined in this section, then the semigroup is called an [inverse semigroup](https://en.wikipedia.org/wiki/Inverse_semigroup "Inverse semigroup"). Finally, an inverse semigroup with only one idempotent is a group. An inverse semigroup may have an [absorbing element](https://en.wikipedia.org/wiki/Absorbing_element "Absorbing element") 0 because 000 = 0, whereas a group may not.

Outside semigroup theory, a unique inverse as defined in this section is sometimes called a **quasi-inverse**. This is generally justified because in most applications (for example, all examples in this article) associativity holds, which makes this notion a generalization of the left/right inverse relative to an identity (see [Generalized inverse](https://en.wikipedia.org/wiki/Generalized_inverse "Generalized inverse")).

### U-semigroups

A natural generalization of the inverse semigroup is to define an (arbitrary) unary operation ° such that (*a* °)° = *a* for all a in S; this endows S with a type ⟨2,1⟩ algebra. A semigroup endowed with such an operation is called a ***U* -semigroup**. Although it may seem that *a* ° will be the inverse of a, this is not necessarily the case. In order to obtain interesting notion(s), the unary operation must somehow interact with the semigroup operation. Two classes of *U* -semigroups have been studied:[^3]

- ***I* -semigroups**, in which the interaction axiom is *aa* ° *a* = *a*
- **[\*-semigroups](https://en.wikipedia.org/wiki/Semigroup_with_involution "Semigroup with involution")**, in which the interaction axiom is (*ab*)° = *b* ° *a* °. Such an operation is typically denoted by *a* \*

Clearly a group is both an *I* -semigroup and a \*-semigroup. A class of semigroups important in semigroup theory are [completely regular semigroups](https://en.wikipedia.org/wiki/Completely_regular_semigroup "Completely regular semigroup"); these are *I* -semigroups in which one additionally has *aa* ° = *a* ° *a*; in other words every element has commuting pseudoinverse *a* °. There are few concrete examples of such semigroups however; most are [completely simple semigroups](https://en.wikipedia.org/wiki/Completely_simple_semigroup "Completely simple semigroup"). In contrast, a subclass of \*-semigroups, the [\*-regular semigroups](https://en.wikipedia.org/wiki/Semigroup_with_involution#Drazin "Semigroup with involution") (in the sense of Drazin), yield one of best known examples of a (unique) pseudoinverse, the [Moore–Penrose inverse](https://en.wikipedia.org/wiki/Moore%E2%80%93Penrose_inverse "Moore–Penrose inverse"). In this case however the involution *a* \* is not the pseudoinverse. Rather, the pseudoinverse of x is the unique element y such that *xyx* = *x*, *yxy* = *y*, (*xy*)\* = *xy*, (*yx*)\* = *yx*. Since \*-regular semigroups generalize inverse semigroups, the unique element defined this way in a \*-regular semigroup is called the *generalized inverse* or *Moore–Penrose inverse*.

### Semirings

### Examples

All examples in this section involve associative operators.

#### Galois connections

The lower and upper adjoints in a (monotone) [Galois connection](https://en.wikipedia.org/wiki/Galois_connection "Galois connection"), *L* and *G* are quasi-inverses of each other; that is, *LGL* = *L* and *GLG* = *G* and one uniquely determines the other. They are not left or right inverses of each other however.

#### Generalized inverses of matrices

A [square matrix](https://en.wikipedia.org/wiki/Square_matrix "Square matrix") ${\displaystyle M}$ with entries in a [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)") ${\displaystyle K}$ is invertible (in the set of all square matrices of the same size, under [matrix multiplication](https://en.wikipedia.org/wiki/Matrix_multiplication "Matrix multiplication")) if and only if its [determinant](https://en.wikipedia.org/wiki/Determinant "Determinant") is different from zero. If the determinant of ${\displaystyle M}$ is zero, it is impossible for it to have a one-sided inverse; therefore a left inverse or right inverse implies the existence of the other one. See [invertible matrix](https://en.wikipedia.org/wiki/Invertible_matrix "Invertible matrix") for more.

More generally, a square matrix over a [commutative ring](https://en.wikipedia.org/wiki/Commutative_ring "Commutative ring") ${\displaystyle R}$ is invertible [if and only if](https://en.wikipedia.org/wiki/If_and_only_if "If and only if") its determinant is invertible in ${\displaystyle R}$.

Non-square matrices of [full rank](https://en.wikipedia.org/wiki/Full_rank "Full rank") have several one-sided inverses:[^4]

- For ${\displaystyle A:m\times n\mid m>n}$ we have left inverses; for example, ${\displaystyle \underbrace {\left(A^{\text{T}}A\right)^{-1}A^{\text{T}}} _{A_{\text{left}}^{-1}}A=I_{n}}$
- For ${\displaystyle A:m\times n\mid m<n}$ we have right inverses; for example, ${\displaystyle A\underbrace {A^{\text{T}}\left(AA^{\text{T}}\right)^{-1}} _{A_{\text{right}}^{-1}}=I_{m}}$

The left inverse can be used to determine the least norm solution of ${\displaystyle Ax=b}$, which is also the [least squares](https://en.wikipedia.org/wiki/Least_squares "Least squares") formula for [regression](https://en.wikipedia.org/wiki/Regression_analysis "Regression analysis") and is given by ${\displaystyle x=\left(A^{\text{T}}A\right)^{-1}A^{\text{T}}b.}$

No [rank deficient](https://en.wikipedia.org/wiki/Rank_deficient "Rank deficient") matrix has any (even one-sided) inverse. However, the Moore–Penrose inverse exists for all matrices, and coincides with the left or right (or true) inverse when it exists.

As an example of matrix inverses, consider:

${\displaystyle A:2\times 3={\begin{bmatrix}1&2&3\\4&5&6\end{bmatrix}}}$

So, as *m* < *n*, we have a right inverse, ${\displaystyle A_{\text{right}}^{-1}=A^{\text{T}}\left(AA^{\text{T}}\right)^{-1}.}$ By components it is computed as

${\displaystyle {\begin{aligned}AA^{\text{T}}&={\begin{bmatrix}1&2&3\\4&5&6\end{bmatrix}}{\begin{bmatrix}1&4\\2&5\\3&6\end{bmatrix}}={\begin{bmatrix}14&32\\32&77\end{bmatrix}}\\[3pt]\left(AA^{\text{T}}\right)^{-1}&={\begin{bmatrix}14&32\\32&77\end{bmatrix}}^{-1}={\frac {1}{54}}{\begin{bmatrix}77&-32\\-32&14\end{bmatrix}}\\[3pt]A^{\text{T}}\left(AA^{\text{T}}\right)^{-1}&={\frac {1}{54}}{\begin{bmatrix}1&4\\2&5\\3&6\end{bmatrix}}{\begin{bmatrix}77&-32\\-32&14\end{bmatrix}}={\frac {1}{18}}{\begin{bmatrix}-17&8\\-2&2\\13&-4\end{bmatrix}}=A_{\text{right}}^{-1}\end{aligned}}}$

The left inverse doesn't exist, because

${\displaystyle A^{\text{T}}A={\begin{bmatrix}1&4\\2&5\\3&6\end{bmatrix}}{\begin{bmatrix}1&2&3\\4&5&6\end{bmatrix}}={\begin{bmatrix}17&22&27\\22&29&36\\27&36&45\end{bmatrix}}}$

which is a [singular matrix](https://en.wikipedia.org/wiki/Singular_matrix "Singular matrix"), and cannot be inverted.

[^1]: The usual definition of an identity element has been generalized for including the [identity functions](https://en.wikipedia.org/wiki/Identity_function "Identity function") as identity elements for [function composition](https://en.wikipedia.org/wiki/Function_composition "Function composition"), and [identity matrices](https://en.wikipedia.org/wiki/Identity_matrices "Identity matrices") as identity elements for [matrix multiplication](https://en.wikipedia.org/wiki/Matrix_multiplication "Matrix multiplication").

[^2]: Howie, prop. 2.3.3, p. 51

[^3]: Howie p. 102

[^4]: ["MIT Professor Gilbert Strang Linear Algebra Lecture #33 – Left and Right Inverses; Pseudoinverse"](http://ocw.mit.edu/OcwWeb/Mathematics/18-06Spring-2005/VideoLectures/detail/lecture33.htm).
