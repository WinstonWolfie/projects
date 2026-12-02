---
title: "Root of unity"
source: "https://en.wikipedia.org/wiki/Root_of_unity"
author:
  - "[[Wikipedia]]"
published: 2003-01-21
created: 2026-08-20
description:
tags:
  - "clippings"
---

![](https://upload.wikimedia.org/wikipedia/commons/thumb/4/40/One5Root.svg/250px-One5Root.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

The 5th roots of unity (blue points) in the complex plane

In [mathematics](https://en.wikipedia.org/wiki/Mathematics "Mathematics"), a **root of unity** is any [complex number](https://en.wikipedia.org/wiki/Complex_number "Complex number") that yields 1 when [raised](https://en.wikipedia.org/wiki/Exponentiation "Exponentiation") to some positive [integer](https://en.wikipedia.org/wiki/Integer "Integer") power n. Roots of unity are used in many branches of mathematics, and are especially important in [number theory](https://en.wikipedia.org/wiki/Number_theory "Number theory"), the theory of [group characters](https://en.wikipedia.org/wiki/Group_character "Group character"), and the [discrete Fourier transform](https://en.wikipedia.org/wiki/Discrete_Fourier_transform "Discrete Fourier transform"). It is occasionally called a **de Moivre number** after French mathematician [Abraham de Moivre](https://en.wikipedia.org/wiki/Abraham_de_Moivre "Abraham de Moivre").

Roots of unity can be defined in any [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)"). If the [characteristic](https://en.wikipedia.org/wiki/Characteristic_of_a_field "Characteristic of a field") of the field is zero, the roots are complex numbers that are also [algebraic integers](https://en.wikipedia.org/wiki/Algebraic_integer "Algebraic integer"). For fields with a positive characteristic, the roots belong to a [finite field](https://en.wikipedia.org/wiki/Finite_field "Finite field"), and, [conversely](https://en.wikipedia.org/wiki/Converse_(logic) "Converse (logic)"), every nonzero element of a finite field is a root of unity. Any [algebraically closed field](https://en.wikipedia.org/wiki/Algebraically_closed_field "Algebraically closed field") contains exactly n nth roots of unity, except when n is a multiple of the (positive) characteristic of the field.

## General definition

![](https://upload.wikimedia.org/wikipedia/commons/thumb/a/aa/Visualisation_complex_number_roots.svg/250px-Visualisation_complex_number_roots.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Geometric representation of the 2nd to 6th root of a general complex number in polar form. For the n th root of unity, set r = 1 and φ 0. The principal root is in black.

[[root of unity]]

 Unless otherwise specified, the roots of unity may be taken to be [complex numbers](https://en.wikipedia.org/wiki/Complex_number "Complex number") (including the number 1, and the number −1 if n is [even](https://en.wikipedia.org/wiki/Parity_(mathematics) "Parity (mathematics)"), which are complex with a zero [imaginary part](https://en.wikipedia.org/wiki/Complex_number "Complex number")), and in this case, the nth roots of unity are [^3]

$$
{\displaystyle \exp \left({\frac {2k\pi i}{n}}\right)=\cos {\frac {2k\pi }{n}}+i\sin {\frac {2k\pi }{n}},\qquad k=0,1,\dots ,n-1.}
$$

However, the defining equation of roots of unity is meaningful over any [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)") (and even over any [ring](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)")) *F*, and this allows considering roots of unity in *F*. If the [characteristic](https://en.wikipedia.org/wiki/Characteristic_(algebra) "Characteristic (algebra)") of *F* is not 0, these roots belong to a [finite field](https://en.wikipedia.org/wiki/Finite_field "Finite field"). Conversely, every nonzero element in a finite field is a root of unity in that field. See [Root of unity modulo *n*](https://en.wikipedia.org/wiki/Root_of_unity_modulo_n "Root of unity modulo n") and [Finite field](https://en.wikipedia.org/wiki/Finite_field "Finite field") for further details.

An nth root of unity is said to be **primitive** if it is not an mth root of unity for some smaller m, that is if [^4] [^5]

${\displaystyle z^{n}=1\quad {\text{and}}\quad z^{m}\neq 1{\text{ for }}m=1,2,3,\ldots ,n-1.}$

If *n* is a [prime number](https://en.wikipedia.org/wiki/Prime_number "Prime number"), then all *n* th roots of unity, except 1, are primitive.[^6]

In the above formula in terms of exponential and trigonometric functions, the primitive nth roots of unity are those for which k and n are [coprime integers](https://en.wikipedia.org/wiki/Coprime_integers "Coprime integers").

Subsequent sections of this article will comply with complex roots of unity. For the case of roots of unity in fields of nonzero characteristic, see [Finite field § Roots of unity](https://en.wikipedia.org/wiki/Finite_field#Roots_of_unity "Finite field"). For the case of roots of unity in rings of [modular integers](https://en.wikipedia.org/wiki/Modular_arithmetic "Modular arithmetic"), see [Root of unity modulo *n*](https://en.wikipedia.org/wiki/Root_of_unity_modulo_n "Root of unity modulo n").

## Elementary properties

Every *n* th root of unity *z* is a primitive *a* th root of unity for some *a* ≤ *n*, which is the smallest positive integer such that *z* <sup><i>a</i></sup> = 1.

Any integer power of an *n* th root of unity is also an *n* th root of unity,[^7] as

${\displaystyle {\bigl (}z^{k}{\bigr )}^{n}=z^{kn}={\bigl (}z^{n}{\bigr )}^{k}=1^{k}=1.}$

This is also true for negative exponents. In particular, the [reciprocal](https://en.wikipedia.org/wiki/Multiplicative_inverse "Multiplicative inverse") of an *n* th root of unity is its [complex conjugate](https://en.wikipedia.org/wiki/Complex_conjugate "Complex conjugate"), and is also an *n* th root of unity:[^8]

${\displaystyle {\frac {1}{z}}=z^{-1}=z^{n-1}={\bar {z}}.}$

If *z* is an *n* th root of unity and *a* ≡ *b* (mod *n*) then *z* <sup><i>a</i></sup> = *z* <sup><i>b</i></sup>. Indeed, by the definition of [congruence modulo *n*](https://en.wikipedia.org/wiki/Modular_arithmetic "Modular arithmetic"), *a* = *b* + *kn* for some integer *k*, and hence

${\displaystyle z^{a}=z^{b+kn}=z^{b}z^{kn}=z^{b}{\bigl (}z^{n}{\bigr )}^{k}=z^{b}1^{k}=z^{b}.}$

Therefore, given a power *z* <sup><i>a</i></sup> of *z*, one has *z* <sup><i>a</i></sup> = *z* <sup><i>r</i></sup>, where 0 ≤ *r* < *n* is the remainder of the [Euclidean division](https://en.wikipedia.org/wiki/Euclidean_division "Euclidean division") of a by n.

Let *z* be a primitive *n* th root of unity. Then the powers *z*, *z* <sup>2</sup>,..., *z* <sup><i>n</i> −1</sup>, *z* <sup><i>n</i></sup> = *z* <sup>0</sup> = 1 are *n* th roots of unity and are all distinct. (If *z* <sup><i>a</i></sup> = *z* <sup><i>b</i></sup> where 1 ≤ *a* < *b* ≤ *n*, then *z* <sup><i>b</i> − <i>a</i></sup> = 1, which would imply that *z* would not be primitive.) This implies that *z*, *z* <sup>2</sup>,..., *z* <sup><i>n</i> −1</sup>, *z* <sup><i>n</i></sup> = *z* <sup>0</sup> = 1 are all of the *n* th roots of unity, since an *n* th- [degree](https://en.wikipedia.org/wiki/Degree_of_a_polynomial "Degree of a polynomial") [polynomial equation](https://en.wikipedia.org/wiki/Polynomial_equation "Polynomial equation") over a field (in this case the field of complex numbers) has at most *n* solutions.

From the preceding, it follows that, if *z* is a primitive *n* th root of unity, then ${\displaystyle z^{a}=z^{b}}$ [if and only if](https://en.wikipedia.org/wiki/If_and_only_if "If and only if") ${\displaystyle a\equiv b{\pmod {n}}.}$ If *z* is not primitive then ${\displaystyle a\equiv b{\pmod {n}}}$ implies ${\displaystyle z^{a}=z^{b},}$ but the converse may be false, as shown by the following example. If *n* = 4, a non-primitive *n* th root of unity is *z* = −1, and one has ${\displaystyle z^{2}=z^{4}=1}$, although ${\displaystyle 2\not \equiv 4{\pmod {4}}.}$

Let *z* be a primitive *n* th root of unity. A power *w* = *z* <sup><i>k</i></sup> of z is a primitive *a* th root of unity for

${\displaystyle a={\frac {n}{\gcd(k,n)}},}$

where ${\displaystyle \gcd(k,n)}$ is the [greatest common divisor](https://en.wikipedia.org/wiki/Greatest_common_divisor "Greatest common divisor") of n and k. This results from the fact that *ka* is the smallest multiple of k that is also a multiple of n. In other words, *ka* is the [least common multiple](https://en.wikipedia.org/wiki/Least_common_multiple "Least common multiple") of k and n. Thus

${\displaystyle a={\frac {\operatorname {lcm} (k,n)}{k}}={\frac {kn}{k\gcd(k,n)}}={\frac {n}{\gcd(k,n)}}.}$

Thus, if *k* and *n* are [coprime](https://en.wikipedia.org/wiki/Coprime "Coprime"), *z <sup>k</sup>* is also a primitive *n* th root of unity, and therefore there are *φ* (*n*) distinct primitive *n* th roots of unity (where *φ* is [Euler's totient function](https://en.wikipedia.org/wiki/Euler's_totient_function "Euler's totient function")). This implies that if *n* is a prime number, all the roots except +1 are primitive.

In other words, if R(*n*) is the set of all *n* th roots of unity and P(*n*) is the set of primitive ones, R(*n*) is a [disjoint union](https://en.wikipedia.org/wiki/Disjoint_union "Disjoint union") of the P(*n*):

${\displaystyle \operatorname {R} (n)=\bigcup _{d\,|\,n}\operatorname {P} (d),}$

where the notation means that *d* goes through all the positive [divisors](https://en.wikipedia.org/wiki/Divisor "Divisor") of *n*, including 1 and *n*.

Since the [cardinality](https://en.wikipedia.org/wiki/Cardinality "Cardinality") of R(*n*) is *n*, and that of P(*n*) is *φ* (*n*), this demonstrates the classical formula

${\displaystyle \sum _{d\,|\,n}\varphi (d)=n.}$

## Group properties

### Group of all roots of unity

The product and the [multiplicative inverse](https://en.wikipedia.org/wiki/Multiplicative_inverse "Multiplicative inverse") of two roots of unity are also roots of unity. In fact, if *x <sup>m</sup>* = 1 and *y <sup>n</sup>* = 1, then (*x* <sup>−1</sup>) <sup><i>m</i></sup> = 1, and (*xy*) <sup><i>k</i></sup> = 1, where *k* is the [least common multiple](https://en.wikipedia.org/wiki/Least_common_multiple "Least common multiple") of *m* and *n*.

Therefore, the roots of unity form an [abelian group](https://en.wikipedia.org/wiki/Abelian_group "Abelian group") under multiplication. This [group](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)") is the [torsion subgroup](https://en.wikipedia.org/wiki/Torsion_subgroup "Torsion subgroup") of the [circle group](https://en.wikipedia.org/wiki/Circle_group "Circle group").

### Group of nth roots of unity

For an integer *n*, the product and the multiplicative inverse of two *n* th roots of unity are also *n* th roots of unity. Therefore, the *n* th roots of unity form an abelian group under multiplication.

Given a primitive *n* th root of unity *ω*, the other *n* th roots are powers of *ω*. This means that the group of the *n* th roots of unity is a [cyclic group](https://en.wikipedia.org/wiki/Cyclic_group "Cyclic group"). It is worth remarking that the term of *cyclic group* originated from the fact that this group is a [subgroup](https://en.wikipedia.org/wiki/Subgroup "Subgroup") of the [circle group](https://en.wikipedia.org/wiki/Circle_group "Circle group").

### Galois group of the primitive nth roots of unity

Let ${\displaystyle \mathbb {Q} (\omega )}$ be the [field extension](https://en.wikipedia.org/wiki/Field_extension "Field extension") of the [rational numbers](https://en.wikipedia.org/wiki/Rational_number "Rational number") generated over ${\displaystyle \mathbb {Q} }$ by a primitive *n* th root of unity *ω*. As every *n* th root of unity is a power of *ω*, the [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)") ${\displaystyle \mathbb {Q} (\omega )}$ contains all *n* th roots of unity, and ${\displaystyle \mathbb {Q} (\omega )}$ is a [Galois extension](https://en.wikipedia.org/wiki/Galois_extension "Galois extension") of ${\displaystyle \mathbb {Q} .}$

If *k* is an integer, *ω <sup>k</sup>* is a primitive *n* th root of unity if and only if *k* and *n* are [coprime](https://en.wikipedia.org/wiki/Coprime "Coprime"). In this case, the map

${\displaystyle \omega \mapsto \omega ^{k}}$

induces an [automorphism](https://en.wikipedia.org/wiki/Field_automorphism "Field automorphism") of ${\displaystyle \mathbb {Q} (\omega )}$, which maps every *n* th root of unity to its *k* th power. Every automorphism of ${\displaystyle \mathbb {Q} (\omega )}$ is obtained in this way, and these automorphisms form the [Galois group](https://en.wikipedia.org/wiki/Galois_group "Galois group") of ${\displaystyle \mathbb {Q} (\omega )}$ over the field of the rationals.

The rules of exponentiation imply that the [composition](https://en.wikipedia.org/wiki/Function_composition "Function composition") of two such automorphisms is obtained by multiplying the exponents. It follows that the map

${\displaystyle k\mapsto \left(\omega \mapsto \omega ^{k}\right)}$

defines a [group isomorphism](https://en.wikipedia.org/wiki/Group_isomorphism "Group isomorphism") between the [units](https://en.wikipedia.org/wiki/Unit_(ring_theory) "Unit (ring theory)") of the ring of [integers modulo *n*](https://en.wikipedia.org/wiki/Integers_modulo_n "Integers modulo n") and the Galois group of ${\displaystyle \mathbb {Q} (\omega ).}$

This shows that this Galois group is [abelian](https://en.wikipedia.org/wiki/Abelian_group "Abelian group"), and implies thus that the primitive roots of unity may be expressed in terms of [radicals](https://en.wikipedia.org/wiki/Radical_expression "Radical expression").

### Galois group of the real part of the primitive roots of unity

The real part of the primitive roots of unity are related to one another as roots of the [minimal polynomial](https://en.wikipedia.org/wiki/Minimal_polynomial_(field_theory) "Minimal polynomial (field theory)") of ${\displaystyle 2\cos(2\pi /n).}$ The roots of the minimal polynomial are just twice the real part; these roots form a cyclic Galois group.

## Trigonometric expression

![](https://upload.wikimedia.org/wikipedia/commons/thumb/6/6f/3rd_roots_of_unity_correction.svg/250px-3rd_roots_of_unity_correction.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

The cube roots of unity

[De Moivre's formula](https://en.wikipedia.org/wiki/De_Moivre's_formula "De Moivre's formula"), which is valid for all [real](https://en.wikipedia.org/wiki/Real_number "Real number") x and integers n, is

${\displaystyle \left(\cos x+i\sin x\right)^{n}=\cos nx+i\sin nx.}$

Setting *x* = ⁠2π *n* ⁠ gives a primitive nth root of unity – one gets

${\displaystyle \left(\cos {\frac {2\pi }{n}}+i\sin {\frac {2\pi }{n}}\right)^{\!n}=\cos 2\pi +i\sin 2\pi =1,}$

but

${\displaystyle \left(\cos {\frac {2\pi }{n}}+i\sin {\frac {2\pi }{n}}\right)^{\!k}=\cos {\frac {2k\pi }{n}}+i\sin {\frac {2k\pi }{n}}\neq 1}$

for *k* = 1, 2, …, *n* − 1. In other words,

${\displaystyle \cos {\frac {2\pi }{n}}+i\sin {\frac {2\pi }{n}}}$

is a primitive nth root of unity.

This formula shows that in the [complex plane](https://en.wikipedia.org/wiki/Complex_plane "Complex plane") the nth roots of unity are at the vertices of a [regular n-sided polygon](https://en.wikipedia.org/wiki/Regular_polygon "Regular polygon") inscribed in the [unit circle](https://en.wikipedia.org/wiki/Unit_circle "Unit circle"), with one vertex at 1 (see the plot for *n* = 3 on the right). This geometric fact accounts for the term "cyclotomic" in such phrases as [cyclotomic field](https://en.wikipedia.org/wiki/Cyclotomic_field "Cyclotomic field") and [cyclotomic polynomial](https://en.wikipedia.org/wiki/Cyclotomic_polynomial "Cyclotomic polynomial"); it is from the Greek roots " [cyclo](https://en.wiktionary.org/wiki/%CE%BA%CF%8D%CE%BA%CE%BB%CE%BF%CF%82 "wikt:κύκλος") " (circle) plus " [tomos](https://en.wiktionary.org/wiki/%CF%84%CF%8C%CE%BC%CE%BF%CF%82 "wikt:τόμος") " (cut, divide).

[Euler's formula](https://en.wikipedia.org/wiki/Euler's_formula "Euler's formula")

${\displaystyle e^{ix}=\cos x+i\sin x,}$

which is valid for all real x, can be used to put the formula for the nth roots of unity into the form

${\displaystyle e^{2\pi i{\frac {k}{n}}},\quad 0\leq k<n.}$

It follows from the discussion in the previous section that this is a primitive nth-root if and only if the fraction ⁠ *k* *n* ⁠ is in lowest terms; that is, that k and n are coprime. An [irrational number](https://en.wikipedia.org/wiki/Irrational_number "Irrational number") that can be expressed as the [real part](https://en.wikipedia.org/wiki/Complex_number "Complex number") of the root of unity; that is, as ${\displaystyle \cos(2\pi k/n)}$, is called a [trigonometric number](https://en.wikipedia.org/wiki/Trigonometric_number "Trigonometric number").

## Algebraic expression

The *n* th roots of unity are, by definition, the [roots](https://en.wikipedia.org/wiki/Root_of_a_polynomial "Root of a polynomial") of the [polynomial](https://en.wikipedia.org/wiki/Polynomial "Polynomial") *x <sup>n</sup>* − 1, and are thus [algebraic numbers](https://en.wikipedia.org/wiki/Algebraic_number "Algebraic number"). As this polynomial is not [irreducible](https://en.wikipedia.org/wiki/Irreducible_polynomial "Irreducible polynomial") (except for *n* = 1), the primitive *n* th roots of unity are roots of an irreducible polynomial (over the integers) of lower degree, called the *n* th [cyclotomic polynomial](https://en.wikipedia.org/wiki/Cyclotomic_polynomial "Cyclotomic polynomial"), and often denoted Φ <sub><i>n</i></sub>. The degree of Φ <sub><i>n</i></sub> is given by [Euler's totient function](https://en.wikipedia.org/wiki/Euler's_totient_function "Euler's totient function"), which counts (among other things) the number of primitive *n* th roots of unity.[^9] The roots of Φ <sub><i>n</i></sub> are exactly the primitive *n* th roots of unity.

[Galois theory](https://en.wikipedia.org/wiki/Galois_theory "Galois theory") can be used to show that the cyclotomic polynomials may be conveniently solved in terms of radicals. (The trivial form ${\displaystyle {\sqrt[{n}]{1}}}$ is not convenient, because it contains non-primitive roots, such as 1, which are not roots of the cyclotomic polynomial, and because it does not give the real and imaginary parts separately.) This means that, for each positive integer n, there exists an expression built from integers by root extractions, additions, subtractions, multiplications, and divisions (and nothing else), such that the primitive nth roots of unity are exactly the set of values that can be obtained by choosing values for the root extractions (k possible values for a kth root). (For more details see [§ Cyclotomic fields](#Cyclotomic_fields), below.)

Gauss [proved](https://en.wikipedia.org/wiki/Mathematical_proof "Mathematical proof") that a primitive nth root of unity can be expressed using only [square roots](https://en.wikipedia.org/wiki/Square_root "Square root"), addition, subtraction, multiplication and division if and only if it is possible to [construct with compass and straightedge](https://en.wikipedia.org/wiki/Compass-and-straightedge_construction "Compass-and-straightedge construction") the [regular n-gon](https://en.wikipedia.org/wiki/Regular_polygon "Regular polygon"). This is the case [if and only if](https://en.wikipedia.org/wiki/If_and_only_if "If and only if") *n* is either a [power of two](https://en.wikipedia.org/wiki/Power_of_two "Power of two") or the product of a power of two and [Fermat primes](https://en.wikipedia.org/wiki/Fermat_prime "Fermat prime") that are all different.

If z is a primitive nth root of unity, the same is true for 1/ *z*, and ${\displaystyle r=z+{\frac {1}{z}}}$ is twice the real part of z. In other words, Φ <sub><i>n</i></sub> is a [reciprocal polynomial](https://en.wikipedia.org/wiki/Reciprocal_polynomial "Reciprocal polynomial"), the polynomial ${\displaystyle R_{n}}$ that has r as a root may be deduced from Φ <sub><i>n</i></sub> by the standard manipulation on reciprocal polynomials, and the primitive nth roots of unity may be deduced from the roots of ${\displaystyle R_{n}}$ by solving the [quadratic equation](https://en.wikipedia.org/wiki/Quadratic_equation "Quadratic equation") ${\displaystyle z^{2}-rz+1=0.}$ That is, the real part of the primitive root is ${\displaystyle {\frac {r}{2}},}$ and its imaginary part is ${\displaystyle \pm i{\sqrt {1-\left({\frac {r}{2}}\right)^{2}}}.}$

The polynomial ${\displaystyle R_{n}}$ is an irreducible polynomial whose roots are all real. Its degree is a power of two, if and only if n is a product of a power of two by a product (possibly [empty](https://en.wikipedia.org/wiki/Empty_product "Empty product")) of distinct Fermat primes, and the regular n-gon is constructible with compass and straightedge. Otherwise, it is solvable in radicals, but one are in the [casus irreducibilis](https://en.wikipedia.org/wiki/Casus_irreducibilis "Casus irreducibilis"), that is, every expression of the roots in terms of radicals involves *nonreal radicals*.

### Explicit expressions in low degrees

- For *n* = 1, the cyclotomic polynomial is Φ <sub>1</sub> (*x*) = *x* − 1 Therefore, the only primitive first root of unity is 1, which is a non-primitive *n* th root of unity for every *n* > 1.
- As Φ <sub>2</sub> (*x*) = *x* + 1, the only primitive second (square) root of unity is −1, which is also a non-primitive *n* th root of unity for every even *n* > 2. With the preceding case, this completes the list of [real](https://en.wikipedia.org/wiki/Real_number "Real number") roots of unity.
- As Φ <sub>3</sub> (*x*) = *x* <sup>2</sup> + *x* + 1, the primitive third ([cube](https://en.wikipedia.org/wiki/Cube_root "Cube root")) roots of unity, which are the roots of this [quadratic polynomial](https://en.wikipedia.org/wiki/Quadratic_polynomial "Quadratic polynomial"), are
	$$
	{\displaystyle {\frac {-1+i{\sqrt {3}}}{2}},\ {\frac {-1-i{\sqrt {3}}}{2}}.}
	$$
- As Φ <sub>4</sub> (*x*) = *x* <sup>2</sup> + 1, the two primitive fourth roots of unity are *i* and − *i*.
- As Φ <sub>5</sub> (*x*) = *x* <sup>4</sup> + *x* <sup>3</sup> + *x* <sup>2</sup> + *x* + 1, the four primitive fifth roots of unity are the roots of this [quartic polynomial](https://en.wikipedia.org/wiki/Quartic_polynomial "Quartic polynomial"), which may be explicitly solved in terms of radicals, giving the roots
	$$
	{\displaystyle {\frac {\varepsilon {\sqrt {5}}-1}{4}}\pm i{\frac {\sqrt {10+2\varepsilon {\sqrt {5}}}}{4}},}
	$$

	 where ${\displaystyle \varepsilon }$ may take the two values 1 and −1 (the same value in the two occurrences).

- As Φ <sub>6</sub> (*x*) = *x* <sup>2</sup> − *x* + 1, there are two primitive sixth roots of unity, which are the negatives (and also the square roots) of the two primitive cube roots:
	$$
	{\displaystyle {\frac {1+i{\sqrt {3}}}{2}},\ {\frac {1-i{\sqrt {3}}}{2}}.}
	$$
- As 7 is not a Fermat prime, the seventh roots of unity are the first that require [cube roots](https://en.wikipedia.org/wiki/Cube_root "Cube root"). There are 6 primitive seventh roots of unity, which are pairwise [complex conjugate](https://en.wikipedia.org/wiki/Complex_conjugate "Complex conjugate"). The sum of a root and its conjugate is twice its real part. These three sums are the three real roots of the cubic polynomial ${\displaystyle r^{3}+r^{2}-2r-1,}$ and the primitive seventh roots of unity are
	$$
	{\displaystyle {\frac {r}{2}}\pm i{\sqrt {1-{\frac {r^{2}}{4}}}},}
	$$

	 where r runs over the roots of the above polynomial. As for every cubic polynomial, these roots may be expressed in terms of square and cube roots. However, as these three roots are all real, this is [casus irreducibilis](https://en.wikipedia.org/wiki/Casus_irreducibilis "Casus irreducibilis"), and any such expression involves non-real cube roots.

- As Φ <sub>8</sub> (*x*) = *x* <sup>4</sup> + 1, the four primitive eighth roots of unity are the square roots of the primitive fourth roots, ±  *i*. They are thus
	$$
	{\displaystyle \pm {\frac {\sqrt {2}}{2}}\pm i{\frac {\sqrt {2}}{2}}.}
	$$
- See [Heptadecagon](https://en.wikipedia.org/wiki/Heptadecagon "Heptadecagon") for the real part of a 17th root of unity.

## Periodicity

If z is a primitive nth root of unity, then the sequence of powers

…, *z* <sup>−1</sup>, *z* <sup>0</sup>, *z* <sup>1</sup>, …

is n-periodic (because *z* <sup><i>j</i>  +  <i>n</i></sup> = *z* <sup><i>j</i></sup> *z* <sup><i>n</i></sup> = *z* <sup><i>j</i></sup> for all values of j), and the n sequences of powers

*s <sub>k</sub>*: …, *z* <sup><i>k</i> ⋅(−1)</sup>, *z* <sup><i>k</i> ⋅0</sup>, *z* <sup><i>k</i> ⋅1</sup>, …

for *k* = 1, …, *n* are all n-periodic (because *z* <sup><i>k</i> ⋅(<i>j</i>  +  <i>n</i>)</sup> = *z* <sup><i>k</i> ⋅ <i>j</i></sup>). Furthermore, the set { *s* <sub>1</sub>, …, *s <sub>n</sub>* } of these sequences is a [basis](https://en.wikipedia.org/wiki/Basis_(linear_algebra) "Basis (linear algebra)") of the [linear space](https://en.wikipedia.org/wiki/Linear_space "Linear space") of all n-periodic sequences. This means that *any* n-periodic sequence of complex numbers

…, *x* <sub>−1</sub>, *x* <sub>0</sub>, *x* <sub>1</sub>, …

can be expressed as a [linear combination](https://en.wikipedia.org/wiki/Linear_combination "Linear combination") of powers of a primitive nth root of unity:

${\displaystyle x_{j}=\sum _{k}X_{k}\cdot z^{k\cdot j}=X_{1}z^{1\cdot j}+\cdots +X_{n}\cdot z^{n\cdot j}}$

for some complex numbers *X* <sub>1</sub>, …, *X* <sub><i>n</i></sub> and every integer j.

This is a form of [Fourier analysis](https://en.wikipedia.org/wiki/Fourier_analysis "Fourier analysis"). If j is a (discrete) time variable, then k is a [frequency](https://en.wikipedia.org/wiki/Frequency "Frequency") and *X* <sub><i>k</i></sub> is a complex [amplitude](https://en.wikipedia.org/wiki/Amplitude "Amplitude").

Choosing for the primitive nth root of unity

${\displaystyle z=e^{\frac {2\pi i}{n}}=\cos {\frac {2\pi }{n}}+i\sin {\frac {2\pi }{n}}}$

allows *x* <sub><i>j</i></sub> to be expressed as a linear combination of cos and sin:

${\displaystyle x_{j}=\sum _{k}A_{k}\cos {\frac {2\pi jk}{n}}+\sum _{k}B_{k}\sin {\frac {2\pi jk}{n}}.}$

This is a [discrete Fourier transform](https://en.wikipedia.org/wiki/Discrete_Fourier_transform "Discrete Fourier transform").

## Summation

Let SR(*n*) be the sum of all the nth roots of unity, primitive or not. Then

${\displaystyle \operatorname {SR} (n)={\begin{cases}1,&n=1\\0,&n>1.\end{cases}}}$

This is an immediate consequence of [Vieta's formulas](https://en.wikipedia.org/wiki/Vieta's_formulas "Vieta's formulas"). In fact, the nth roots of unity being the roots of the polynomial *X* <sup><i>n</i></sup> − 1, their sum is the [coefficient](https://en.wikipedia.org/wiki/Coefficient "Coefficient") of degree *n* − 1, which is either 1 or 0 according whether *n* = 1 or *n* > 1.

Alternatively, for *n* = 1 there is nothing to prove, and for *n* > 1 there exists a root *z* ≠ 1 – since the set *S* of all the nth roots of unity is a [group](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)"), *z S* = *S*, so the sum satisfies *z* SR(*n*) = SR(*n*), whence SR(*n*) = 0.

Let SP(*n*) be the sum of all the primitive nth roots of unity. Then

${\displaystyle \operatorname {SP} (n)=\mu (n),}$

where *μ* (*n*) is the [Möbius function](https://en.wikipedia.org/wiki/M%C3%B6bius_function "Möbius function").

In the section [Elementary properties](#Elementary_properties), it was shown that if R(*n*) is the set of all nth roots of unity and P(*n*) is the set of primitive ones, R(*n*) is a disjoint union of the P(*n*):

${\displaystyle \operatorname {R} (n)=\bigcup _{d\,|\,n}\operatorname {P} (d),}$

This implies

${\displaystyle \operatorname {SR} (n)=\sum _{d\,|\,n}\operatorname {SP} (d).}$

Applying the [Möbius inversion formula](https://en.wikipedia.org/wiki/M%C3%B6bius_inversion_formula "Möbius inversion formula") gives

${\displaystyle \operatorname {SP} (n)=\sum _{d\,|\,n}\mu (d)\operatorname {SR} \left({\frac {n}{d}}\right).}$

In this formula, if *d* < *n*, then SR(⁠ *n* *d* ⁠) = 0, and for *d* = *n*: SR(⁠ *n* *d* ⁠) = 1. Therefore, SP(*n*) = *μ* (*n*).

This is the special case *c* <sub><i>n</i></sub> (1) of [Ramanujan's sum](https://en.wikipedia.org/wiki/Ramanujan's_sum "Ramanujan's sum") *c* <sub><i>n</i></sub> (*s*),[^10] defined as the sum of the sth powers of the primitive nth roots of unity:

${\displaystyle c_{n}(s)=\sum _{a=1 \atop \gcd(a,n)=1}^{n}e^{2\pi i{\frac {a}{n}}s}.}$

## Orthogonality

From the summation formula follows an [orthogonality](https://en.wikipedia.org/wiki/Orthogonality "Orthogonality") relationship: for *j* = 1, …, *n* and *j′* = 1, …, *n*

${\displaystyle \sum _{k=1}^{n}{\overline {z^{j\cdot k}}}\cdot z^{j'\cdot k}=n\cdot \delta _{j,j'}}$

where δ is the [Kronecker delta](https://en.wikipedia.org/wiki/Kronecker_delta "Kronecker delta") and z is any primitive nth root of unity.

The *n* × *n* [matrix](https://en.wikipedia.org/wiki/Matrix_(mathematics) "Matrix (mathematics)") U whose (*j*, *k*)th entry is

${\displaystyle U_{j,k}=n^{-{\frac {1}{2}}}\cdot z^{j\cdot k}}$

defines a [discrete Fourier transform](https://en.wikipedia.org/wiki/Discrete_Fourier_transform "Discrete Fourier transform"). Computing the inverse transformation using [Gaussian elimination](https://en.wikipedia.org/wiki/Gaussian_elimination "Gaussian elimination") requires *[O](https://en.wikipedia.org/wiki/Big-O_notation "Big-O notation")* (*n* <sup>3</sup>) operations. However, it follows from the orthogonality that U is [unitary](https://en.wikipedia.org/wiki/Unitary_matrix "Unitary matrix"). That is,

${\displaystyle \sum _{k=1}^{n}{\overline {U_{j,k}}}\cdot U_{k,j'}=\delta _{j,j'},}$

and thus the inverse of U is simply the complex conjugate. (This fact was first noted by [Gauss](https://en.wikipedia.org/wiki/Carl_Friedrich_Gauss "Carl Friedrich Gauss") when solving the problem of [trigonometric interpolation](https://en.wikipedia.org/wiki/Trigonometric_interpolation "Trigonometric interpolation").) The straightforward application of U or its inverse to a given vector requires *O* (*n* <sup>2</sup>) operations. The [fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform "Fast Fourier transform") algorithms reduces the number of operations further to *O* (*n*  log  *n*).

## Cyclotomic polynomials

The [zeros](https://en.wikipedia.org/wiki/Zero_of_a_function "Zero of a function") of the polynomial

${\displaystyle p(z)=z^{n}-1}$

are precisely the nth roots of unity, each with [multiplicity](https://en.wikipedia.org/wiki/Multiplicity_of_a_root "Multiplicity of a root") 1. The nth *[cyclotomic polynomial](https://en.wikipedia.org/wiki/Cyclotomic_polynomial "Cyclotomic polynomial")* is defined by the fact that its zeros are precisely the *primitive* nth roots of unity, each with multiplicity 1.

${\displaystyle \Phi _{n}(z)=\prod _{k=1}^{\varphi (n)}(z-z_{k})}$

where *z* <sub>1</sub>, *z* <sub>2</sub>, *z* <sub>3</sub>, …, *z* <sub>φ(<i>n</i>)</sub> are the primitive nth roots of unity, and φ(*n*) is [Euler's totient function](https://en.wikipedia.org/wiki/Euler's_totient_function "Euler's totient function"). The polynomial Φ <sub><i>n</i></sub> (*z*) has integer coefficients and is an [irreducible polynomial](https://en.wikipedia.org/wiki/Irreducible_polynomial "Irreducible polynomial") over the rational numbers (that is, it cannot be written as the product of two positive-degree polynomials with rational coefficients).[^9] The case of prime n, which is easier than the general assertion, follows by applying [Eisenstein's criterion](https://en.wikipedia.org/wiki/Eisenstein's_criterion "Eisenstein's criterion") to the polynomial

${\displaystyle {\frac {(z+1)^{n}-1}{(z+1)-1}},}$

and expanding via the [binomial theorem](https://en.wikipedia.org/wiki/Binomial_theorem "Binomial theorem").

Every nth root of unity is a primitive dth root of unity for exactly one positive [divisor](https://en.wikipedia.org/wiki/Divisor "Divisor") d of n. This implies that [^9]

${\displaystyle z^{n}-1=\prod _{d\,|\,n}\Phi _{d}(z).}$

This formula represents the [factorization](https://en.wikipedia.org/wiki/Factorization_of_polynomials "Factorization of polynomials") of the polynomial *z* <sup><i>n</i></sup> − 1 into irreducible factors:

${\displaystyle {\begin{aligned}z^{1}-1&=z-1\\z^{2}-1&=(z-1)(z+1)\\z^{3}-1&=(z-1)(z^{2}+z+1)\\z^{4}-1&=(z-1)(z+1)(z^{2}+1)\\z^{5}-1&=(z-1)(z^{4}+z^{3}+z^{2}+z+1)\\z^{6}-1&=(z-1)(z+1)(z^{2}+z+1)(z^{2}-z+1)\\z^{7}-1&=(z-1)(z^{6}+z^{5}+z^{4}+z^{3}+z^{2}+z+1)\\z^{8}-1&=(z-1)(z+1)(z^{2}+1)(z^{4}+1)\\\end{aligned}}}$

Applying [Möbius inversion](https://en.wikipedia.org/wiki/M%C3%B6bius_inversion "Möbius inversion") to the formula gives

${\displaystyle \Phi _{n}(z)=\prod _{d\,|\,n}\left(z^{\frac {n}{d}}-1\right)^{\mu (d)}=\prod _{d\,|\,n}\left(z^{d}-1\right)^{\mu \left({\frac {n}{d}}\right)},}$

where *μ* is the [Möbius function](https://en.wikipedia.org/wiki/M%C3%B6bius_function "Möbius function"). So the first few cyclotomic polynomials are

Φ <sub>1</sub> (*z*) = *z* − 1

Φ <sub>2</sub> (*z*) = (*z* <sup>2</sup> − 1)⋅(*z* − 1) <sup>−1</sup> = *z* + 1

Φ <sub>3</sub> (*z*) = (*z* <sup>3</sup> − 1)⋅(*z* − 1) <sup>−1</sup> = *z* <sup>2</sup> + *z* + 1

Φ <sub>4</sub> (*z*) = (*z* <sup>4</sup> − 1)⋅(*z* <sup>2</sup> − 1) <sup>−1</sup> = *z* <sup>2</sup> + 1

Φ <sub>5</sub> (*z*) = (*z* <sup>5</sup> − 1)⋅(*z* − 1) <sup>−1</sup> = *z* <sup>4</sup> + *z* <sup>3</sup> + *z* <sup>2</sup> + *z* + 1

Φ <sub>6</sub> (*z*) = (*z* <sup>6</sup> − 1)⋅(*z* <sup>3</sup> − 1) <sup>−1</sup> ⋅(*z* <sup>2</sup> − 1) <sup>−1</sup> ⋅(*z* − 1) = *z* <sup>2</sup> − *z* + 1

Φ <sub>7</sub> (*z*) = (*z* <sup>7</sup> − 1)⋅(*z* − 1) <sup>−1</sup> = *z* <sup>6</sup> + *z* <sup>5</sup> + *z* <sup>4</sup> + *z* <sup>3</sup> + *z* <sup>2</sup> + *z* + 1

Φ <sub>8</sub> (*z*) = (*z* <sup>8</sup> − 1)⋅(*z* <sup>4</sup> − 1) <sup>−1</sup> = *z* <sup>4</sup> + 1

If p is a [prime number](https://en.wikipedia.org/wiki/Prime_number "Prime number"), then all the pth roots of unity except 1 are primitive pth roots. Therefore,[^6]

$$
{\displaystyle \Phi _{p}(z)={\frac {z^{p}-1}{z-1}}=\sum _{k=0}^{p-1}z^{k}.}
$$

 Substituting any positive integer ≥ 2 for z, this sum becomes a [base z](https://en.wikipedia.org/wiki/Radix "Radix") [repunit](https://en.wikipedia.org/wiki/Repunit "Repunit"). Thus a necessary (but not sufficient) condition for a repunit to be prime is that its length be prime.

Note that, contrary to first appearances, *not* all coefficients of all cyclotomic polynomials are 0, 1, or −1. The first exception is Φ <sub><a href="https://en.wikipedia.org/wiki/105_(number)" title="105 (number)">105</a></sub>. It is not a surprise it takes this long to get an example, because the behavior of the coefficients depends not so much on n as on how many [odd](https://en.wikipedia.org/wiki/Parity_(mathematics) "Parity (mathematics)") prime factors appear in n. More precisely, it can be shown that if n has 1 or 2 odd prime factors (for example, *n* = 150) then the nth cyclotomic polynomial only has coefficients 0, 1 or −1. Thus the first conceivable n for which there could be a coefficient besides 0, 1, or −1 is a product of the three smallest odd primes, and that is 3 ⋅ 5 ⋅ 7 = 105. This by itself doesn't prove the 105th polynomial has another coefficient, but does show it is the first one which even has a chance of working (and then a computation of the coefficients shows it does). A theorem of Schur says that there are cyclotomic polynomials with coefficients arbitrarily large in [absolute value](https://en.wikipedia.org/wiki/Absolute_value "Absolute value"). In particular, if ${\displaystyle n=p_{1}p_{2}\cdots p_{t},}$ where ${\displaystyle p_{1}<p_{2}<\cdots <p_{t}}$ are odd primes, ${\displaystyle p_{1}+p_{2}>p_{t},}$ and *t* is odd, then 1 − *t* occurs as a coefficient in the nth cyclotomic polynomial.[^11]

Many restrictions are known about the values that cyclotomic polynomials can assume at integer values. For example, if p is prime, then *d*  ∣ Φ <sub><i>p</i></sub> (*d*) if and only if *d* ≡ 1 (mod *p*).

Cyclotomic polynomials are solvable in [radicals](https://en.wikipedia.org/wiki/Radical_expression "Radical expression"), as roots of unity are themselves radicals. Moreover, there exist more informative radical expressions for nth roots of unity with the additional property [^12] that every value of the expression obtained by choosing values of the radicals (for example, signs of square roots) is a primitive nth root of unity. This was already shown by [Gauss](https://en.wikipedia.org/wiki/Carl_Friedrich_Gauss "Carl Friedrich Gauss") in 1797.[^13] Efficient [algorithms](https://en.wikipedia.org/wiki/Algorithm "Algorithm") exist for calculating such expressions.[^14]

## Cyclic groups

The nth roots of unity form under multiplication a [cyclic group](https://en.wikipedia.org/wiki/Cyclic_group "Cyclic group") of [order](https://en.wikipedia.org/wiki/Order_(group_theory) "Order (group theory)") n, and in fact these groups comprise all of the [finite](https://en.wikipedia.org/wiki/Finite_group "Finite group") subgroups of the [multiplicative group](https://en.wikipedia.org/wiki/Multiplicative_group "Multiplicative group") of the complex number field. A [generator](https://en.wikipedia.org/wiki/Generating_set_of_a_group "Generating set of a group") for this cyclic group is a primitive nth root of unity.

The nth roots of unity form an irreducible [representation](https://en.wikipedia.org/wiki/Group_representation "Group representation") of any cyclic group of order n. The orthogonality relationship also follows from [group-theoretic](https://en.wikipedia.org/wiki/Group_theory "Group theory") principles as described in [Character group](https://en.wikipedia.org/wiki/Character_group "Character group").

The roots of unity appear as entries of the [eigenvectors](https://en.wikipedia.org/wiki/Eigenvector "Eigenvector") of any [circulant matrix](https://en.wikipedia.org/wiki/Circulant_matrix "Circulant matrix"); that is, matrices that are invariant under cyclic shifts, a fact that also follows from [group representation theory](https://en.wikipedia.org/wiki/Group_representation_theory "Group representation theory") as a variant of [Bloch's theorem](https://en.wikipedia.org/wiki/Bloch's_theorem "Bloch's theorem").[^15] In particular, if a circulant [Hermitian matrix](https://en.wikipedia.org/wiki/Hermitian_matrix "Hermitian matrix") is considered (for example, a discretized one-dimensional [Laplacian](https://en.wikipedia.org/wiki/Laplacian "Laplacian") with periodic boundaries [^16]), the orthogonality property immediately follows from the usual orthogonality of eigenvectors of Hermitian matrices.

## Cyclotomic fields

By [adjoining](https://en.wikipedia.org/wiki/Field_extension#adjunction "Field extension") a primitive nth root of unity to ${\displaystyle \mathbb {Q} ,}$ one obtains the nth [cyclotomic field](https://en.wikipedia.org/wiki/Cyclotomic_field "Cyclotomic field") ${\displaystyle \mathbb {Q} (\exp(2\pi i/n)).}$ This [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)") contains all nth roots of unity and is the [splitting field](https://en.wikipedia.org/wiki/Splitting_field "Splitting field") of the nth cyclotomic polynomial over ${\displaystyle \mathbb {Q} .}$ The [field extension](https://en.wikipedia.org/wiki/Field_extension "Field extension") ${\displaystyle \mathbb {Q} (\exp(2\pi i/n))/\mathbb {Q} }$ has degree φ(*n*) and its [Galois group](https://en.wikipedia.org/wiki/Galois_group "Galois group") is [naturally](https://en.wikipedia.org/wiki/Natural_transformation "Natural transformation") [isomorphic](https://en.wikipedia.org/wiki/Group_isomorphism "Group isomorphism") to the multiplicative [group of units](https://en.wikipedia.org/wiki/Group_of_units "Group of units") of the ring ${\displaystyle \mathbb {Z} /n\mathbb {Z} .}$

As the Galois group of ${\displaystyle \mathbb {Q} (\exp(2\pi i/n))/\mathbb {Q} }$ is abelian, this is an [abelian extension](https://en.wikipedia.org/wiki/Abelian_extension "Abelian extension"). Every [subfield](https://en.wikipedia.org/wiki/Field_extension "Field extension") of a cyclotomic field is an abelian extension of the rationals. It follows that every *n* th root of unity may be expressed in term of *k* -roots, with various *k* not exceeding φ(*n*). In these cases [Galois theory](https://en.wikipedia.org/wiki/Galois_theory "Galois theory") can be written out explicitly in terms of [Gaussian periods](https://en.wikipedia.org/wiki/Gaussian_period "Gaussian period"): this theory from the *[Disquisitiones Arithmeticae](https://en.wikipedia.org/wiki/Disquisitiones_Arithmeticae "Disquisitiones Arithmeticae")* of [Gauss](https://en.wikipedia.org/wiki/Carl_Friedrich_Gauss "Carl Friedrich Gauss") was published many years before Galois.[^17]

Conversely, *every* abelian extension of the rationals is such a subfield of a cyclotomic field – this is the content of a theorem of [Kronecker](https://en.wikipedia.org/wiki/Leopold_Kronecker "Leopold Kronecker"), usually called the *[Kronecker–Weber theorem](https://en.wikipedia.org/wiki/Kronecker%E2%80%93Weber_theorem "Kronecker–Weber theorem")* on the grounds that Weber completed the proof.

## Relation to quadratic integers

![](https://upload.wikimedia.org/wikipedia/commons/thumb/a/af/Roots_of_unity%2C_golden_ratio.svg/250px-Roots_of_unity%2C_golden_ratio.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

In the complex plane, the red points are the fifth roots of unity, and the black points are the sums of a fifth root of unity and its complex conjugate.

![](https://upload.wikimedia.org/wikipedia/commons/thumb/7/76/Star_polygon_8-2.svg/250px-Star_polygon_8-2.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

In the complex plane, the corners of the two squares are the eighth roots of unity.

For *n* = 1, 2, both roots of unity [1](https://en.wikipedia.org/wiki/1_(number) "1 (number)") and [−1](https://en.wikipedia.org/wiki/%E2%88%921_(number) "−1 (number)") are [integers](https://en.wikipedia.org/wiki/Integer "Integer").

For three values of n, the roots of unity are [quadratic integers](https://en.wikipedia.org/wiki/Quadratic_integer "Quadratic integer"):

- For *n* = 3, 6 they are [Eisenstein integers](https://en.wikipedia.org/wiki/Eisenstein_integer "Eisenstein integer") ([*D*](https://en.wikipedia.org/wiki/Discriminant "Discriminant") = −3).
- For *n* = 4 they are [Gaussian integers](https://en.wikipedia.org/wiki/Gaussian_integer "Gaussian integer") (*D* = −1): see [Imaginary unit](https://en.wikipedia.org/wiki/Imaginary_unit "Imaginary unit").

For four other values of n, the primitive roots of unity are not quadratic integers, but the sum of any root of unity with its [complex conjugate](https://en.wikipedia.org/wiki/Complex_conjugate "Complex conjugate") (also an nth root of unity) is a quadratic integer.

For *n* = 5, 10, none of the non-real roots of unity (which satisfy a [quartic equation](https://en.wikipedia.org/wiki/Quartic_equation "Quartic equation")) is a quadratic integer, but the sum *z* + *z* = 2  [Re](https://en.wikipedia.org/wiki/Real_part "Real part") *z* of each root with its complex conjugate (also a 5th root of unity) is an element of the [ring](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)") [**Z** \[⁠1 + √52⁠\]](https://en.wikipedia.org/wiki/Quadratic_integer "Quadratic integer") (*D* = 5). For two pairs of non-real 5th roots of unity these sums are [inverse](https://en.wikipedia.org/wiki/Multiplicative_inverse "Multiplicative inverse") [golden ratio](https://en.wikipedia.org/wiki/Golden_ratio "Golden ratio") and [minus](https://en.wikipedia.org/wiki/Additive_inverse "Additive inverse") golden ratio.

For *n* = 8, for any root of unity *z* + *z* equals to either 0, ±2, or ± [√2](https://en.wikipedia.org/wiki/Square_root_of_2 "Square root of 2") (*D* = 2).

For *n* = 12, for any root of unity, *z* + *z* equals to either 0, ±1, ±2 or ± [√3](https://en.wikipedia.org/wiki/Square_root_of_3 "Square root of 3") (*D* = 3).

[^1]: [Hadlock, Charles R.](https://en.wikipedia.org/wiki/Charles_Robert_Hadlock "Charles Robert Hadlock") (2000). [*Field Theory and Its Classical Problems, Volume 14*](https://books.google.com/books?id=5s1p0CyafnEC&pg=PA84). Cambridge University Press. pp. 84–86. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-88385-032-9](https://en.wikipedia.org/wiki/Special:BookSources/978-0-88385-032-9 "Special:BookSources/978-0-88385-032-9").

[^2]: Lang, Serge (2002). ["Roots of unity"](https://books.google.com/books?id=Fge-BwqhqIYC&pg=PA276). *Algebra*. Springer. pp. 276–277. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-387-95385-4](https://en.wikipedia.org/wiki/Special:BookSources/978-0-387-95385-4 "Special:BookSources/978-0-387-95385-4").

[^3]: Meserve, Bruce E. (1982). *Fundamental Concepts of Algebra*. Dover Publications. p. 52.

[^4]: Moskowitz, Martin A. (2003). [*Adventure in Mathematics*](https://books.google.com/books?id=YT2_Kqsnn9wC&pg=PA36). World Scientific. p. 36. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [9789812794949](https://en.wikipedia.org/wiki/Special:BookSources/9789812794949 "Special:BookSources/9789812794949").

[^5]: Lidl, Rudolf; [Pilz, Günter](https://en.wikipedia.org/wiki/G%C3%BCnter_Pilz "Günter Pilz") (1984). [*Applied Abstract Algebra*](https://books.google.com/books?id=irXSBwAAQBAJ&pg=PA149). Undergraduate Texts in Mathematics. Springer. p. 149. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1007/978-1-4615-6465-2](https://doi.org/10.1007%2F978-1-4615-6465-2). [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-387-96166-8](https://en.wikipedia.org/wiki/Special:BookSources/978-0-387-96166-8 "Special:BookSources/978-0-387-96166-8").

[^6]: Morandi, Patrick (1996). [*Field and Galois theory*](https://books.google.com/books?id=jQ7c8Xqpqk0C&pg=PA74). Graduate Texts in Mathematics. Vol. 167. Springer. p. 74. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1007/978-1-4612-4040-2](https://doi.org/10.1007%2F978-1-4612-4040-2). [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-387-94753-2](https://en.wikipedia.org/wiki/Special:BookSources/978-0-387-94753-2 "Special:BookSources/978-0-387-94753-2").

[^7]: Reilly, Norman R. (2009). [*Introduction to Applied Algebraic Systems*](https://books.google.com/books?id=q33he4hOlKcC&pg=PA137). Oxford University Press. p. 137. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-19-536787-4](https://en.wikipedia.org/wiki/Special:BookSources/978-0-19-536787-4 "Special:BookSources/978-0-19-536787-4").

[^8]: [Rotman, Joseph J.](https://en.wikipedia.org/wiki/Joseph_J._Rotman "Joseph J. Rotman") (2015). [*Advanced Modern Algebra*](https://books.google.com/books?id=SugUCwAAQBAJ&pg=PA129). Vol. 1 (3rd ed.). American Mathematical Society. p. 129. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [9781470415549](https://en.wikipedia.org/wiki/Special:BookSources/9781470415549 "Special:BookSources/9781470415549").

[^9]: [Riesel, Hans](https://en.wikipedia.org/wiki/Hans_Riesel "Hans Riesel") (1994). [*Prime Factorization and Computer Methods for Factorization*](https://books.google.com/books?id=ITvaBwAAQBAJ&pg=PA306). Springer. p. 306. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [0-8176-3743-5](https://en.wikipedia.org/wiki/Special:BookSources/0-8176-3743-5 "Special:BookSources/0-8176-3743-5").

[^10]: [Apostol, Tom M.](https://en.wikipedia.org/wiki/Tom_M._Apostol "Tom M. Apostol") (1976). [*Introduction to Analytic Number Theory*](https://books.google.com/books?id=3yoBCAAAQBAJ&pg=PA160). Undergraduate Texts in Mathematics. Springer. p. 160. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1007/978-1-4757-5579-4](https://doi.org/10.1007%2F978-1-4757-5579-4). [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-1-4419-2805-4](https://en.wikipedia.org/wiki/Special:BookSources/978-1-4419-2805-4 "Special:BookSources/978-1-4419-2805-4").

[^11]: [Lehmer, Emma](https://en.wikipedia.org/wiki/Emma_Lehmer "Emma Lehmer") (1936). ["On the magnitude of the coefficients of the cyclotomic polynomial"](https://doi.org/10.1090%2FS0002-9904-1936-06309-3). *Bulletin of the American Mathematical Society*. **42** (6): 389–392. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1090/S0002-9904-1936-06309-3](https://doi.org/10.1090%2FS0002-9904-1936-06309-3).

[^12]: [Landau, Susan](https://en.wikipedia.org/wiki/Susan_Landau "Susan Landau"); [Miller, Gary L.](https://en.wikipedia.org/wiki/Gary_Miller_(computer_scientist) "Gary Miller (computer scientist)") (1985). "Solvability by radicals is in polynomial time". *Journal of Computer and System Sciences*. **30** (2): 179–208. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1016/0022-0000(85)90013-3](https://doi.org/10.1016%2F0022-0000%2885%2990013-3).

[^13]: [Gauss, Carl F.](https://en.wikipedia.org/wiki/Carl_Friedrich_Gauss "Carl Friedrich Gauss") (1965). *Disquisitiones Arithmeticae*. Yale University Press. pp. §§359–360. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [0-300-09473-6](https://en.wikipedia.org/wiki/Special:BookSources/0-300-09473-6 "Special:BookSources/0-300-09473-6").

[^14]: Weber, Andreas; Keckeisen, Michael. ["Solving Cyclotomic Polynomials by Radical Expressions"](http://cg.cs.uni-bonn.de/personal-pages/weber/publications/pdf/WeberA/WeberKeckeisen99a.pdf) (PDF). Retrieved 22 June 2007.

[^15]: Inui, Teturo; Tanabe, Yukito; Onodera, Yoshitaka (1996). *Group Theory and Its Applications in Physics*. Springer.

[^16]: [Strang, Gilbert](https://en.wikipedia.org/wiki/Gilbert_Strang "Gilbert Strang") (1999). ["The discrete cosine transform"](http://epubs.siam.org/sam-bin/dbq/article/33674). *SIAM Review*. **41** (1): 135–147. [Bibcode](https://en.wikipedia.org/wiki/Bibcode_(identifier) "Bibcode (identifier)"):[1999SIAMR..41..135S](https://ui.adsabs.harvard.edu/abs/1999SIAMR..41..135S). [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1137/S0036144598336745](https://doi.org/10.1137%2FS0036144598336745).

[^17]: The *Disquisitiones* was published in 1801, [Galois](https://en.wikipedia.org/wiki/%C3%89variste_Galois "Évariste Galois") was born in 1811, died in 1832, but wasn't published until 1846.
