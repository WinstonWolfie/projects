---
title: "GF(2)"
source: "https://en.wikipedia.org/wiki/GF(2)"
author:
  - "[[Wikipedia]]"
published: 2007-05-09
created: 2026-09-22
description:
tags:
  - "clippings"
---

[[finite field of order 2]]

Notations **Z** <sub>2</sub> and ${\displaystyle \mathbb {Z} _{2}}$ may be encountered although they can be confused with the notation of [2-adic integers](https://en.wikipedia.org/wiki/P-adic_integer "P-adic integer").

## Properties

Because GF(2) is a field, many of the familiar properties of number systems such as the [rational numbers](https://en.wikipedia.org/wiki/Rational_number "Rational number") and [real numbers](https://en.wikipedia.org/wiki/Real_number "Real number") are retained:

- addition has an [identity element](https://en.wikipedia.org/wiki/Identity_element "Identity element") (0) and an inverse for every element;
- multiplication has an identity element (1) and an inverse for every element but 0;
- addition and multiplication are [commutative](https://en.wikipedia.org/wiki/Commutative "Commutative") and [associative](https://en.wikipedia.org/wiki/Associative "Associative");
- multiplication is [distributive](https://en.wikipedia.org/wiki/Distributive_property "Distributive property") over addition.

Properties that are not familiar from the real numbers include:

- every element *x* of GF(2) satisfies *x* + *x* = 0 and therefore − *x* = *x*; this means that the [characteristic](https://en.wikipedia.org/wiki/Characteristic_(algebra) "Characteristic (algebra)") of GF(2) is 2;
- every element *x* of GF(2) satisfies *x* <sup>2</sup> = *x* (i.e. is *[idempotent](https://en.wikipedia.org/wiki/Idempotent "Idempotent")* with respect to multiplication); this is an instance of [Fermat's little theorem](https://en.wikipedia.org/wiki/Fermat's_little_theorem "Fermat's little theorem"). GF(2) is the *only* field with this property (Proof: if *x* <sup>2</sup> = x, then either *x* = 0 or *x* ≠ 0. In the latter case, *x* must have a multiplicative inverse, in which case dividing both sides by *x* gives *x* = 1. All larger fields contain elements other than 0 and 1, and those elements cannot satisfy this property).

## Applications

Because of the algebraic properties above, many familiar and powerful tools of mathematics work in GF(2) just as well as other fields. For example, matrix operations, including [matrix inversion](https://en.wikipedia.org/wiki/Matrix_inversion "Matrix inversion"), can be applied to matrices with elements in GF(2) (*see* [matrix ring](https://en.wikipedia.org/wiki/Matrix_ring "Matrix ring")).

Any [group](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)") (*V*, +) with the property *v* + *v* = 0 for every v in V is necessarily [abelian](https://en.wikipedia.org/wiki/Abelian_group "Abelian group") and can be turned into a [vector space](https://en.wikipedia.org/wiki/Vector_space "Vector space") over GF(2) in a natural fashion, by defining 0 *v* = 0 and 1 *v* = *v* for all v in V. This vector space will have a [basis](https://en.wikipedia.org/wiki/Basis_(linear_algebra) "Basis (linear algebra)"), implying that the number of elements of V must be a power of 2 (or infinite).

In modern [computers](https://en.wikipedia.org/wiki/Computer "Computer"), data are represented with [bit strings](https://en.wikipedia.org/wiki/Bit_string "Bit string") of a fixed length, called *[machine words](https://en.wikipedia.org/wiki/Machine_word "Machine word")*. These are endowed with the structure of a [vector space](https://en.wikipedia.org/wiki/Vector_space "Vector space") over GF(2). The addition of this vector space is the [bitwise operation](https://en.wikipedia.org/wiki/Bitwise_operation "Bitwise operation") called [XOR](https://en.wikipedia.org/wiki/XOR "XOR") (exclusive or). The [bitwise AND](https://en.wikipedia.org/wiki/Bitwise_AND "Bitwise AND") is another operation on this vector space, which makes it a [Boolean algebra](https://en.wikipedia.org/wiki/Boolean_algebra_(structure) "Boolean algebra (structure)"), a structure that underlies all [computer science](https://en.wikipedia.org/wiki/Computer_science "Computer science"). These spaces can also be augmented with a multiplication operation that makes them into a field GF(2 <sup><i>n</i></sup>), but the multiplication operation cannot be a bitwise operation. When n is itself a power of two, the multiplication operation can be [nim-multiplication](https://en.wikipedia.org/wiki/Nimber "Nimber"); alternatively, for any n, one can use multiplication of polynomials over GF(2) modulo a [irreducible polynomial](https://en.wikipedia.org/wiki/Irreducible_polynomial "Irreducible polynomial") (as for instance for the field GF(2 <sup>8</sup>) in the description of the [Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard "Advanced Encryption Standard") cipher).

[Vector spaces](https://en.wikipedia.org/wiki/Vector_space "Vector space") and [polynomial rings](https://en.wikipedia.org/wiki/Polynomial_ring "Polynomial ring") over GF(2) are widely used in [coding theory](https://en.wikipedia.org/wiki/Coding_theory "Coding theory"), and in particular in [error correcting codes](https://en.wikipedia.org/wiki/Error_correcting_code "Error correcting code") and modern [cryptography](https://en.wikipedia.org/wiki/Cryptography "Cryptography"). For example, many common error correcting codes (such as [BCH codes](https://en.wikipedia.org/wiki/BCH_code "BCH code")) are [linear codes](https://en.wikipedia.org/wiki/Linear_code "Linear code") over GF(2) (codes defined from vector spaces over GF(2)), or [polynomial codes](https://en.wikipedia.org/wiki/Polynomial_code "Polynomial code") (codes defined as [quotients](https://en.wikipedia.org/wiki/Quotient_ring "Quotient ring") of polynomial rings over GF(2)).

## Algebraic closure

Like any field, GF(2) has an [algebraic closure](https://en.wikipedia.org/wiki/Algebraic_closure "Algebraic closure"). This is a field *F* which contains GF(2) as a [subfield](https://en.wikipedia.org/wiki/Field_extension "Field extension"), which is [algebraic](https://en.wikipedia.org/wiki/Algebraic_extension "Algebraic extension") over GF(2) (i.e. every element of *F* is a root of a polynomial with coefficients in GF(2)), and which is [algebraically closed](https://en.wikipedia.org/wiki/Algebraically_closed_field "Algebraically closed field") (any non-constant polynomial with coefficients in *F* has a root in *F*). The field *F* is uniquely determined by these properties, [up to](https://en.wikipedia.org/wiki/Up_to "Up to") a [field automorphism](https://en.wikipedia.org/wiki/Field_automorphism "Field automorphism") (i.e. essentially up to the notation of its elements).

*F* is countable and contains a single copy of each of the finite fields GF(2 <sup><i>n</i></sup>); the copy of GF(2 <sup><i>n</i></sup>) is contained in the copy of GF(2 <sup><i>m</i></sup>) if and only if *n* divides *m.* The field *F* is countable and is the union of all these finite fields.

Conway proved that *F* is isomorphic to the field of ordinals below ${\displaystyle \omega ^{\omega ^{\omega }}},$ with the addition and multiplication operations defined by [nimber addition](https://en.wikipedia.org/wiki/Nimber_addition "Nimber addition") and [nimber multiplication](https://en.wikipedia.org/wiki/Nimber_multiplication "Nimber multiplication") respectively. [^3] The addition in this field is simple to perform, and [Lenstra](https://en.wikipedia.org/wiki/Hendrik_Lenstra "Hendrik Lenstra") has shown that the multiplication can also be performed efficiently.[^4]

[^1]: GF is the [initialism](https://en.wikipedia.org/wiki/Initialism "Initialism") of *Galois field*, another name for finite fields.

[^2]: Lidl, Rudolf; [Niederreiter, Harald](https://en.wikipedia.org/wiki/Harald_Niederreiter "Harald Niederreiter") (1997). [*Finite fields*](https://archive.org/details/finitefields0000lidl_a8r3). Encyclopedia of Mathematics and Its Applications. Vol. 20 (2nd ed.). [Cambridge University Press](https://en.wikipedia.org/wiki/Cambridge_University_Press "Cambridge University Press"). [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [0-521-39231-4](https://en.wikipedia.org/wiki/Special:BookSources/0-521-39231-4 "Special:BookSources/0-521-39231-4"). [Zbl](https://en.wikipedia.org/wiki/Zbl_(identifier) "Zbl (identifier)") [0866.11069](https://zbmath.org/?format=complete&q=an:0866.11069).

[^3]: Conway, John H. (2000). *On Numbers and Games* (2nd ed.). Wellesley, Mass. p. 61. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-1-56881-127-7](https://en.wikipedia.org/wiki/Special:BookSources/978-1-56881-127-7 "Special:BookSources/978-1-56881-127-7").

[^4]: Lenstra, Hendrik (1977). ["On the Algebraic Closure of Two"](https://www.math.leidenuniv.nl/~hwl/PUBLICATIONS/1977e/art.pdf) (PDF). *Indagationes Mathematicae (Proceedings)*. **80** (5): 389–396. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1016/1385-7258(77)90053-1](https://doi.org/10.1016%2F1385-7258%2877%2990053-1).
