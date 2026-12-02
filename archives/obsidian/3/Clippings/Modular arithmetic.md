---
title: Modular arithmetic
source: https://en.wikipedia.org/wiki/Modular_arithmetic
author:
  - "[[Wikipedia]]"
published: 2001-11-12
created: 2026-09-02
description:
tags:
  - clippings
  - modular-arithmetic
---
{% raw %}

![Left: Analog clock reading 9 o'clock. Right: After four hours have passed, the clock now reads 1 o'clock.](https://upload.wikimedia.org/wikipedia/commons/thumb/a/a4/Clock_group.svg/330px-Clock_group.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Time-keeping on this clock uses arithmetic modulo 12. Adding 4 hours to 9 o'clock gives 1 o'clock, since 13 is congruent to 1 modulo 12.

In [mathematics](https://en.wikipedia.org/wiki/Mathematics "Mathematics"), **modular arithmetic** is a system of [arithmetic](https://en.wikipedia.org/wiki/Arithmetic "Arithmetic") operations for [integers](https://en.wikipedia.org/wiki/Integer "Integer"), differing from the usual ones in that numbers "wrap around" when reaching or exceeding a certain value, called the **modulus**. The modern approach to [number theory](https://en.wikipedia.org/wiki/Number_theory "Number theory") using modular arithmetic was developed by [Carl Friedrich Gauss](https://en.wikipedia.org/wiki/Carl_Friedrich_Gauss "Carl Friedrich Gauss") in his book *[Disquisitiones Arithmeticae](https://en.wikipedia.org/wiki/Disquisitiones_Arithmeticae "Disquisitiones Arithmeticae")*, published in 1801.[^1]

*Modular arithmetic modulo* m consists of systematically replacing the results of additions, multiplications, and subtractions by the remainder of the division by m. A remarkable property of modular arithmetic is that the result of a computation does not depend on whether the division by m is performed after each operation, only once at the end of the computation, or at the end of the computation and after some intermediate results—typically when an intermediate result becomes too large.

## Motivating example

A familiar setting exhibiting modular arithmetic is the [hour hand](https://en.wikipedia.org/wiki/Hour_hand "Hour hand") on a [12-hour clock](https://en.wikipedia.org/wiki/12-hour_clock "12-hour clock"). If the hour hand points to 7 now, then 8 hours later it will point to 3. Ordinary addition would result in 7 + 8 = 15, but 15 reads as 3 on the clock face. This is because the hour hand makes one rotation every 12 hours and the hour number starts over when the hour hand passes 12. We say that 15 is *congruent* to 3 modulo 12, and we write 15 ≡ 3 (mod 12), so 7 + 8 ≡ 3 (mod 12).

Similarly, if one waits 8 hours and then 8 more hours (thus 16 hours in total), the clock will show the same time change as if one waited 4 hours. This is reflected by the identity 2 × 8 ≡ 4 (mod 12). After a wait of exactly 12 hours, the hour hand will be right where it started, so 12 acts as 0; one writes 12 ≡ 0 (mod 12).

## Congruence

Given an [integer](https://en.wikipedia.org/wiki/Integer "Integer") *m* ≥ 1, called a **modulus**, two integers a and b are said to be **congruent** modulo m, if their difference *a* − *b* is an [integer multiple](https://en.wikipedia.org/wiki/Integer_multiple "Integer multiple") of m; that is, if there is an integer *k* such that

*a* − *b* = *km*.

Congruence modulo m is a [congruence relation](https://en.wikipedia.org/wiki/Congruence_relation "Congruence relation"), meaning that it is an [equivalence relation](https://en.wikipedia.org/wiki/Equivalence_relation "Equivalence relation") compatible with [addition](https://en.wikipedia.org/wiki/Addition "Addition"), [subtraction](https://en.wikipedia.org/wiki/Subtraction "Subtraction"), and [multiplication](https://en.wikipedia.org/wiki/Multiplication "Multiplication"). Congruence modulo m is denoted by

${\displaystyle a\equiv b{\pmod {m}}.}$

The parentheses mean that (mod *m*) applies to the entire equation, not just to the right-hand side (here, b).

This notation is not to be confused with the notation *b* mod *m* or (*b* mod *m*) (without parentheses immediately before "mod"), which refers to the remainder of *b* when divided by *m*, known as the [modulo](https://en.wikipedia.org/wiki/Modulo "Modulo") operation; that is, *b* mod *m* denotes the unique integer r such that 0 ≤ *r* < *m* and *r* ≡ *b* (mod *m*). So, the relation

$$
{\displaystyle a\equiv b{\pmod {m}}}
$$

 must be read

$$
{\displaystyle (a\equiv b){\bmod {m}},}
$$

 and is equivalent with

$$
{\displaystyle a{\bmod {m}}=b{\bmod {m}}.}
$$

The congruence relation *a* ≡ *b* (mod *m*) may be rewritten as

$$
{\displaystyle \exists k\in \mathbb {Z} \quad a=km+b,}
$$

 explicitly showing its relationship with [Euclidean division](https://en.wikipedia.org/wiki/Euclidean_division "Euclidean division"). However, the *b* here need not be the remainder in the division of *a* by *m*. Rather, *a* ≡ *b* (mod *m*) asserts that *a* and *b* have the same [remainder](https://en.wikipedia.org/wiki/Remainder "Remainder") when divided by *m*. That is,

*a* = *p m* + *r*,

*b* = *q m* + *r*,

where 0 ≤ *r* < *m* is the common remainder. We recover the previous relation (*a* − *b* = *k m*) by subtracting these two expressions and setting *k* = *p* − *q*.

Because the congruence modulo m is defined by the [divisibility](https://en.wikipedia.org/wiki/Divisor#Further_notions_and_facts "Divisor") by m and because −1 is a [unit](https://en.wikipedia.org/wiki/Unit_(ring_theory)#Integer_ring "Unit (ring theory)") in the ring of integers, a number is divisible by − *m* exactly if it is divisible by m. This means that every non-zero integer m may be taken as a modulus.

### Examples

In modulus 12, one can assert that:

38 ≡ 14 (mod 12)

because the difference is 38 − 14 = 24 = 2 × 12, a multiple of 12. Equivalently, 38 and 14 have the same remainder 2 when divided by 12.

The definition of congruence also applies to negative values. For example:

${\displaystyle {\begin{aligned}2&\equiv -3{\pmod {5}}\\-8&\equiv {\phantom {+}}7{\pmod {5}}\\-3&\equiv -8{\pmod {5}}.\end{aligned}}}$

[[modular arithmetic]]

## Advanced properties

Some of the more advanced properties of congruence relations are the following:

- [Fermat's little theorem](https://en.wikipedia.org/wiki/Fermat's_little_theorem "Fermat's little theorem"): If *p* is prime and does not divide *a*, then *a* <sup><i>p</i> −1</sup> ≡ 1 (mod *p*).
- [Euler's theorem](https://en.wikipedia.org/wiki/Euler's_theorem "Euler's theorem"): If *a* and *m* are coprime, then *a* <sup><i>φ</i> (<i>m</i>)</sup> ≡ 1 (mod *m*), where *φ* is [Euler's totient function](https://en.wikipedia.org/wiki/Euler's_totient_function "Euler's totient function").
- A simple consequence of Fermat's little theorem is that if *p* is prime, then *a* <sup>−1</sup> ≡ *a* <sup><i>p</i> −2</sup> (mod *p*) is the multiplicative inverse of 0 < *a* < *p*. More generally, from Euler's theorem, if *a* and *m* are coprime, then *a* <sup>−1</sup> ≡ *a* <sup><i>φ</i> (<i>m</i>)−1</sup> (mod *m*). Hence, if *ax* ≡ *1* (mod *m*), then *x* ≡ *a* <sup><i>φ</i> (<i>m</i>)−1</sup> (mod *m*).
- Another simple consequence is that if *a* ≡ *b* (mod *φ* (*m*)), where *φ* is Euler's totient function, then *k* <sup><i>a</i></sup> ≡ *k* <sup><i>b</i></sup> (mod *m*) provided *k* is [coprime](https://en.wikipedia.org/wiki/Coprime "Coprime") with *m*.
- [Wilson's theorem](https://en.wikipedia.org/wiki/Wilson's_theorem "Wilson's theorem"): *p* is prime if and only if (*p* − 1)! ≡ −1 (mod *p*).
- [Chinese remainder theorem](https://en.wikipedia.org/wiki/Chinese_remainder_theorem "Chinese remainder theorem"): For any *a*, *b* and coprime *m*, *n*, there exists a unique *x* (mod *mn*) such that *x* ≡ *a* (mod *m*) and *x* ≡ *b* (mod *n*). In fact, *x* ≡ *b m* <sub><i>n</i></sub> <sup>−1</sup> *m* + *a n* <sub><i>m</i></sub> <sup>−1</sup> *n* (mod *mn*) where *m* <sub><i>n</i></sub> <sup>−1</sup> is the inverse of *m* modulo *n* and *n* <sub><i>m</i></sub> <sup>−1</sup> is the inverse of *n* modulo *m*.
- [Lagrange's theorem](https://en.wikipedia.org/wiki/Lagrange's_theorem_(number_theory) "Lagrange's theorem (number theory)"): If *p* is prime and *f* (*x*) = *a* <sub>0</sub> *x* <sup><i>d</i></sup> +... + *a* <sub><i>d</i></sub> is a [polynomial](https://en.wikipedia.org/wiki/Polynomial "Polynomial") with integer coefficients such that p is not a divisor of *a* <sub>0</sub>, then the congruence *f* (*x*) ≡ 0 (mod *p*) has at most *d* non-congruent solutions.
- [Primitive root modulo *m*](https://en.wikipedia.org/wiki/Primitive_root_modulo_n "Primitive root modulo n"): A number *g* is a primitive root modulo *m* if, for every integer *a* coprime to *m*, there is an integer *k* such that *g* <sup><i>k</i></sup> ≡ *a* (mod *m*). A primitive root modulo *m* exists if and only if *m* is equal to 2, 4, *p* <sup><i>k</i></sup> or 2 *p* <sup><i>k</i></sup>, where *p* is an odd prime number and *k* is a positive integer. If a primitive root modulo *m* exists, then there are exactly *φ* (*φ* (*m*)) such primitive roots, where *φ* is the Euler's totient function.
- [Quadratic residue](https://en.wikipedia.org/wiki/Quadratic_residue "Quadratic residue"): An integer *a* is a quadratic residue modulo *m*, if there exists an integer *x* such that *x* <sup>2</sup> ≡ *a* (mod *m*). [Euler's criterion](https://en.wikipedia.org/wiki/Euler's_criterion "Euler's criterion") asserts that, if *p* is an odd prime, and a is not a multiple of p, then *a* is a quadratic residue modulo *p* if and only if
	*a* <sup>(<i>p</i> −1)/2</sup> ≡ 1 (mod *p*).

## Congruence classes

The congruence relation is an [equivalence relation](https://en.wikipedia.org/wiki/Equivalence_relation "Equivalence relation"). The [equivalence class](https://en.wikipedia.org/wiki/Equivalence_class "Equivalence class") modulo m of an integer *a* is the set of all integers of the form *a* + *k m*, where k is any integer. It is called the **congruence class** or **residue class** of *a* modulo *m*, and may be denoted (*a* mod *m*), or as *a* or \[*a*\] when the modulus *m* is known from the context.

Each residue class modulo *m* contains exactly one integer in the range ${\displaystyle 0,...,|m|-1}$. Thus, these ${\displaystyle |m|}$ integers are [representatives](https://en.wikipedia.org/wiki/Representative_(mathematics) "Representative (mathematics)") of their respective residue classes.

It is generally easier to work with integers than sets of integers; that is, the representatives most often considered, rather than their residue classes.

Consequently, (*a* mod *m*) denotes generally the unique integer r such that 0 ≤ *r* < *m* and *r* ≡ *a* (mod *m*); it is called the **residue** of *a* modulo *m*.

In particular, (*a* mod *m*) = (*b* mod *m*) is equivalent to *a* ≡ *b* (mod *m*), and this explains why "=" is often used instead of "≡" in this context.

## Residue systems

Each residue class modulo *m* may be represented by any one of its members, although we usually represent each residue class by the smallest nonnegative integer which belongs to that class [^3] (since this is the proper remainder which results from division). Any two members of different residue classes modulo *m* are incongruent modulo *m*. Furthermore, every integer belongs to one and only one residue class modulo *m*.[^4]

The set of integers {0, 1, 2,..., *m* − 1} is called the **least residue system modulo *m***. Any set of *m* integers, no two of which are congruent modulo *m*, is called a **complete residue system modulo *m***.

The least residue system is a complete residue system, and a complete residue system is simply a set containing precisely one [representative](https://en.wikipedia.org/wiki/Representative_(mathematics) "Representative (mathematics)") of each residue class modulo *m*.[^5] For example, the least residue system modulo 4 is {0, 1, 2, 3}. Some other complete residue systems modulo 4 include:

- {1, 2, 3, 4}
- {13, 14, 15, 16}
- {−2, −1, 0, 1}
- {−13, 4, 17, 18}
- {−5, 0, 6, 21}
- {27, 32, 37, 42}

Some sets that are *not* complete residue systems modulo 4 are:

- {−5, 0, 6, 22}, since 6 is congruent to 22 modulo 4.
- {5, 15}, since a complete residue system modulo 4 must have exactly 4 incongruent residue classes.

### Reduced residue systems

Given the [Euler's totient function](https://en.wikipedia.org/wiki/Euler's_totient_function "Euler's totient function") *φ* (*m*), any set of *φ* (*m*) integers that are [relatively prime](https://en.wikipedia.org/wiki/Coprime_integers "Coprime integers") to *m* and mutually incongruent under modulus *m* is called a **reduced residue system modulo *m***.[^6] The set {5, 15} from above, for example, is an instance of a reduced residue system modulo 4.

### Covering systems

Covering systems represent yet another type of residue system that may contain residues with varying moduli.

## Integers modulo m

In the context of this paragraph, the modulus *m* is almost always taken as positive.

The set of all [congruence classes](#Congruence_classes) modulo *m* is a [ring](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)") called the **ring of integers modulo *m***, and is denoted ${\textstyle \mathbb {Z} /m\mathbb {Z} }$, ${\displaystyle \mathbb {Z} /(m)}$, ${\displaystyle \mathbb {Z} /m}$, or ${\displaystyle \mathbb {Z} _{m}}$.[^7] The ring ${\displaystyle \mathbb {Z} /m\mathbb {Z} }$ is fundamental to various branches of mathematics (see *[§ Applications](#Applications)* below). (In some parts of [number theory](https://en.wikipedia.org/wiki/Number_theory "Number theory") the notation ${\displaystyle \mathbb {Z} _{m}}$ is avoided because it can be confused with the set of [*m* -adic integers](https://en.wikipedia.org/wiki/P-adic_integer "P-adic integer").)

For *m* > 0 one has

${\displaystyle \mathbb {Z} /m\mathbb {Z} =\left\{{\overline {a}}_{m}\mid a\in \mathbb {Z} \right\}=\left\{{\overline {0}}_{m},{\overline {1}}_{m},{\overline {2}}_{m},\ldots ,{\overline {m{-}1}}_{m}\right\}.}$

When *m* = 1, ${\displaystyle \mathbb {Z} /m\mathbb {Z} }$ is the [zero ring](https://en.wikipedia.org/wiki/Zero_ring "Zero ring"); when *m* = 0, ${\displaystyle \mathbb {Z} /m\mathbb {Z} }$ is not an [empty set](https://en.wikipedia.org/wiki/Empty_set "Empty set"); rather, it is [isomorphic](https://en.wikipedia.org/wiki/Isomorphism "Isomorphism") to ${\displaystyle \mathbb {Z} }$, since *a* <sub>0</sub> = { *a* }.

Addition, subtraction, and multiplication are defined on ${\displaystyle \mathbb {Z} /m\mathbb {Z} }$ by the following rules:

- ${\displaystyle {\overline {a}}_{m}+{\overline {b}}_{m}={\overline {(a+b)}}_{m}}$
- ${\displaystyle {\overline {a}}_{m}-{\overline {b}}_{m}={\overline {(a-b)}}_{m}}$
- ${\displaystyle {\overline {a}}_{m}{\overline {b}}_{m}={\overline {(ab)}}_{m}.}$

The properties given before imply that, with these operations, ${\displaystyle \mathbb {Z} /m\mathbb {Z} }$ is a [commutative ring](https://en.wikipedia.org/wiki/Commutative_ring "Commutative ring"). For example, in the ring ${\displaystyle \mathbb {Z} /24\mathbb {Z} }$, one has

${\displaystyle {\overline {12}}_{24}+{\overline {21}}_{24}={\overline {33}}_{24}={\overline {9}}_{24}}$

as in the arithmetic for the 24-hour clock.

The notation ${\displaystyle \mathbb {Z} /m\mathbb {Z} }$ is used because this ring is the [quotient ring](https://en.wikipedia.org/wiki/Quotient_ring "Quotient ring") of ${\displaystyle \mathbb {Z} }$ by the [ideal](https://en.wikipedia.org/wiki/Ideal_(ring_theory) "Ideal (ring theory)") ${\displaystyle m\mathbb {Z} }$, the set formed by all multiples of *m*, that is, all numbers *k m* with ${\displaystyle k\in \mathbb {Z} .}$

Under addition, ${\displaystyle \mathbb {Z} /m\mathbb {Z} }$ is a [cyclic group](https://en.wikipedia.org/wiki/Cyclic_group "Cyclic group"). All finite cyclic groups are isomorphic with ${\displaystyle \mathbb {Z} /m\mathbb {Z} }$ for some m.[^8]

The ring of integers modulo *m* is a [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)"); that is, every nonzero element has a [multiplicative inverse](https://en.wikipedia.org/wiki/Modular_multiplicative_inverse "Modular multiplicative inverse"), if and only if *m* is [prime](https://en.wikipedia.org/wiki/Prime_number "Prime number"). If *m* = *p* <sup><i>k</i></sup> is a [prime power](https://en.wikipedia.org/wiki/Prime_power "Prime power") with *k* > 1, there exists a unique (up to isomorphism) finite field ${\displaystyle \mathrm {GF} (m)=\mathbb {F} _{m}}$ with *m* elements, which is *not* isomorphic to ${\displaystyle \mathbb {Z} /m\mathbb {Z} }$, which fails to be a field because it has [zero-divisors](https://en.wikipedia.org/wiki/Zero-divisor "Zero-divisor").

If *m* > 1, ${\displaystyle (\mathbb {Z} /m\mathbb {Z} )^{\times }}$ denotes the [multiplicative group of the integers modulo *m*](https://en.wikipedia.org/wiki/Multiplicative_group_of_integers_modulo_n "Multiplicative group of integers modulo n") that are invertible. It consists of the congruence classes *a* <sub><i>m</i></sub>, where *a* [is coprime](https://en.wikipedia.org/wiki/Coprime_integers "Coprime integers") to *m*; these are precisely the classes possessing a multiplicative inverse. They form an [abelian group](https://en.wikipedia.org/wiki/Abelian_group "Abelian group") under multiplication; its order is *φ* (*m*), where φ is [Euler's totient function](https://en.wikipedia.org/wiki/Euler's_totient_function "Euler's totient function").

## Applications

In pure mathematics, modular arithmetic is one of the foundations of [number theory](https://en.wikipedia.org/wiki/Number_theory "Number theory"), touching on almost every aspect of its study, and it is also used extensively in [group theory](https://en.wikipedia.org/wiki/Group_theory "Group theory"), [ring theory](https://en.wikipedia.org/wiki/Ring_theory "Ring theory"), [knot theory](https://en.wikipedia.org/wiki/Knot_theory "Knot theory"), and [abstract algebra](https://en.wikipedia.org/wiki/Abstract_algebra "Abstract algebra"). In applied mathematics, it is used in [computer algebra](https://en.wikipedia.org/wiki/Computer_algebra "Computer algebra"), [cryptography](https://en.wikipedia.org/wiki/Cryptography "Cryptography"), [computer science](https://en.wikipedia.org/wiki/Computer_science "Computer science"), [chemistry](https://en.wikipedia.org/wiki/Chemistry "Chemistry") and the [visual](https://en.wikipedia.org/wiki/Visual_arts "Visual arts") and [musical](https://en.wikipedia.org/wiki/Music "Music") arts.

A very practical application is to calculate checksums within serial number identifiers. For example, [International Standard Book Number](https://en.wikipedia.org/wiki/International_Standard_Book_Number "International Standard Book Number") (ISBN) uses modulo 11 (for 10-digit ISBN) or modulo 10 (for 13-digit ISBN) arithmetic for error detection. Likewise, [International Bank Account Numbers](https://en.wikipedia.org/wiki/International_Bank_Account_Number "International Bank Account Number") (IBANs) use modulo 97 arithmetic to spot user input errors in bank account numbers. In chemistry, the last digit of the [CAS registry number](https://en.wikipedia.org/wiki/CAS_registry_number "CAS registry number") (a unique identifying number for each chemical compound) is a [check digit](https://en.wikipedia.org/wiki/Check_digit "Check digit"), which is calculated by taking the last digit of the first two parts of the CAS registry number times 1, the previous digit times 2, the previous digit times 3 etc., adding all these up and computing the sum modulo 10.

In cryptography, modular arithmetic directly underpins [public key](https://en.wikipedia.org/wiki/Public-key_cryptography "Public-key cryptography") systems such as [RSA](https://en.wikipedia.org/wiki/RSA_(algorithm) "RSA (algorithm)") and [Diffie–Hellman](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange "Diffie–Hellman key exchange"), and provides [finite fields](https://en.wikipedia.org/wiki/Finite_field "Finite field") which underlie [elliptic curves](https://en.wikipedia.org/wiki/Elliptic_curve "Elliptic curve"), and is used in a variety of [symmetric key algorithms](https://en.wikipedia.org/wiki/Symmetric_key_algorithm "Symmetric key algorithm") including [Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard "Advanced Encryption Standard") (AES), [International Data Encryption Algorithm](https://en.wikipedia.org/wiki/International_Data_Encryption_Algorithm "International Data Encryption Algorithm") (IDEA), and [RC4](https://en.wikipedia.org/wiki/RC4 "RC4"). RSA and Diffie–Hellman use [modular exponentiation](https://en.wikipedia.org/wiki/Modular_exponentiation "Modular exponentiation").

In computer algebra, modular arithmetic is commonly used to limit the size of integer coefficients in intermediate calculations and data. It is used in [polynomial factorization](https://en.wikipedia.org/wiki/Polynomial_factorization "Polynomial factorization"), a problem for which all known efficient algorithms use modular arithmetic. It is used by the most efficient implementations of [polynomial greatest common divisor](https://en.wikipedia.org/wiki/Polynomial_greatest_common_divisor "Polynomial greatest common divisor"), exact [linear algebra](https://en.wikipedia.org/wiki/Linear_algebra "Linear algebra") and [Gröbner basis](https://en.wikipedia.org/wiki/Gr%C3%B6bner_basis "Gröbner basis") algorithms over the integers and the rational numbers. As posted on [Fidonet](https://en.wikipedia.org/wiki/Fidonet "Fidonet") in the 1980s and archived at [Rosetta Code](https://en.wikipedia.org/wiki/Rosetta_Code "Rosetta Code"), modular arithmetic was used to disprove [Euler's sum of powers conjecture](https://en.wikipedia.org/wiki/Euler's_sum_of_powers_conjecture "Euler's sum of powers conjecture") on a [Sinclair QL](https://en.wikipedia.org/wiki/Sinclair_QL "Sinclair QL") [microcomputer](https://en.wikipedia.org/wiki/Microcomputer "Microcomputer") using just one-fourth of the integer precision used by a [CDC 6600](https://en.wikipedia.org/wiki/CDC_6600 "CDC 6600") [supercomputer](https://en.wikipedia.org/wiki/Supercomputer "Supercomputer") to disprove it two decades earlier via a [brute force search](https://en.wikipedia.org/wiki/Brute_force_search "Brute force search").[^9]

In computer science, modular arithmetic is often applied in [bitwise operations](https://en.wikipedia.org/wiki/Bitwise_operation "Bitwise operation") and other operations involving fixed-width, cyclic [data structures](https://en.wikipedia.org/wiki/Data_structure "Data structure"). The modulo operation, as implemented in many [programming languages](https://en.wikipedia.org/wiki/Programming_language "Programming language") and [calculators](https://en.wikipedia.org/wiki/Calculator "Calculator"), is an application of modular arithmetic that is often used in this context. The logical operator [XOR](https://en.wikipedia.org/wiki/XOR "XOR") sums 2 bits, modulo 2.

The use of [long division](https://en.wikipedia.org/wiki/Long_division "Long division") to turn a fraction into a [repeating decimal](https://en.wikipedia.org/wiki/Repeating_decimal "Repeating decimal") in any base *b* is equivalent to modular multiplication of *b* modulo the denominator. For example, for decimal, *b* = 10.

In music, arithmetic modulo 12 is used in the consideration of the system of [twelve-tone equal temperament](https://en.wikipedia.org/wiki/Twelve-tone_equal_temperament "Twelve-tone equal temperament"), where [octave](https://en.wikipedia.org/wiki/Octave "Octave") and [enharmonic](https://en.wikipedia.org/wiki/Enharmonic "Enharmonic") equivalency occurs (that is, pitches in a 1:2 or 2:1 ratio are equivalent, and C- [sharp](https://en.wikipedia.org/wiki/Sharp_(music) "Sharp (music)") is considered the same as D- [flat](https://en.wikipedia.org/wiki/Flat_(music) "Flat (music)")).

The method of [casting out nines](https://en.wikipedia.org/wiki/Casting_out_nines "Casting out nines") offers a quick check of decimal arithmetic computations performed by hand. It is based on modular arithmetic modulo 9, and specifically on the crucial property that 10 ≡ 1 (mod 9).

Arithmetic modulo 7 is used in algorithms that determine the day of the week for a given date. In particular, [Zeller's congruence](https://en.wikipedia.org/wiki/Zeller's_congruence "Zeller's congruence") and the [Doomsday algorithm](https://en.wikipedia.org/wiki/Doomsday_algorithm "Doomsday algorithm") make heavy use of modulo-7 arithmetic.

More generally, modular arithmetic also has application in disciplines such as [politics](https://en.wikipedia.org/wiki/Politics "Politics") (for example, [apportionment](https://en.wikipedia.org/wiki/Apportionment_(politics) "Apportionment (politics)")), [economics](https://en.wikipedia.org/wiki/Economics "Economics") (for example, [game theory](https://en.wikipedia.org/wiki/Game_theory "Game theory")) and other areas of the [social sciences](https://en.wikipedia.org/wiki/Social_science "Social science"), where [proportional](https://en.wikipedia.org/wiki/Proportional_(fair_division) "Proportional (fair division)") division and allocation of resources plays a central part of the analysis.

## Computational complexity

Since modular arithmetic has such a wide range of applications, it is important to know how hard it is to solve a system of congruences. A linear system of congruences can be solved in [polynomial time](https://en.wikipedia.org/wiki/Polynomial_time "Polynomial time") with a form of [Gaussian elimination](https://en.wikipedia.org/wiki/Gaussian_elimination "Gaussian elimination"), for details see [linear congruence theorem](https://en.wikipedia.org/wiki/Linear_congruence_theorem "Linear congruence theorem"). Algorithms, such as [Montgomery reduction](https://en.wikipedia.org/wiki/Montgomery_reduction "Montgomery reduction"), also exist to allow simple arithmetic operations, such as multiplication and [exponentiation modulo *m*](https://en.wikipedia.org/wiki/Modular_exponentiation "Modular exponentiation"), to be performed efficiently on large numbers.

Some operations, like finding a [discrete logarithm](https://en.wikipedia.org/wiki/Discrete_logarithm "Discrete logarithm") or a [quadratic congruence](https://en.wikipedia.org/wiki/Quadratic_congruences "Quadratic congruences") appear to be as hard as [integer factorization](https://en.wikipedia.org/wiki/Integer_factorization "Integer factorization") and thus are a starting point for [cryptographic algorithms](https://en.wikipedia.org/wiki/Cryptography "Cryptography") and [encryption](https://en.wikipedia.org/wiki/Encryption "Encryption"). These problems might be [NP-intermediate](https://en.wikipedia.org/wiki/NP-intermediate "NP-intermediate").

Solving a system of non-linear modular arithmetic equations is [NP-complete](https://en.wikipedia.org/wiki/NP-complete "NP-complete").[^10]

[^1]: [Gray, Jeremy](https://en.wikipedia.org/wiki/Jeremy_Gray_(mathematician) "Jeremy Gray (mathematician)"). *A History of Abstract Algebra: From Algebraic Equations to Modern Algebra*. Germany, Springer International Publishing, 2018. 143.

[^2]: [Lehoczky & Rusczky 2006](#CITEREFLehoczkyRusczky2006).

[^3]: [Weisstein](#CITEREFWeisstein).

[^4]: [Pettofrezzo & Byrkit 1970](#CITEREFPettofrezzoByrkit1970), p. 90.

[^5]: [Long 1972](#CITEREFLong1972), p. 78.

[^6]: [Long 1972](#CITEREFLong1972), p. 85.

[^7]: [Denton 2013](#CITEREFDenton2013).

[^8]: Sengadir T., *[Discrete Mathematics and Combinatorics](https://books.google.com/books?id=nglisrt9IewC&pg=PA293&dq=%22Zn+is+generated+by+1%22)*, p. 293, at [Google Books](https://en.wikipedia.org/wiki/Google_Books "Google Books")

[^9]: ["Euler's sum of powers conjecture"](https://rosettacode.org/wiki/Euler%27s_sum_of_powers_conjecture#QL_SuperBASIC). *rosettacode.org*. [Archived](https://web.archive.org/web/20230326025754/https://rosettacode.org/wiki/Euler%27s_sum_of_powers_conjecture#QL_SuperBASIC) from the original on 26 March 2023. Retrieved 11 November 2020.

[^10]: [Garey & Johnson 1979](#CITEREFGareyJohnson1979).
{% endraw %}
