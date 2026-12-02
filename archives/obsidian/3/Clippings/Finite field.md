---
title: "Finite field"
source: "https://en.wikipedia.org/wiki/Finite_field"
author:
  - "[[Wikipedia]]"
published: 2001-12-09
created: 2026-09-22
description:
tags:
  - "clippings"
---

In [mathematics](https://en.wikipedia.org/wiki/Mathematics "Mathematics"), [[finite field]] As with any field, a finite field is a [set](https://en.wikipedia.org/wiki/Set_(mathematics) "Set (mathematics)") on which the operations of multiplication, addition, subtraction and division are defined and satisfy certain basic rules. [[finite field]]

The *order* of a finite field is its number of elements, which is either a prime number or a [prime power](https://en.wikipedia.org/wiki/Prime_power "Prime power"). For every prime number ${\displaystyle p}$ and every positive integer ${\displaystyle k}$ there are fields of order ${\displaystyle p^{k}}.$ [[finite field]]

Finite fields are fundamental in a number of areas of mathematics and [computer science](https://en.wikipedia.org/wiki/Computer_science "Computer science"), including [number theory](https://en.wikipedia.org/wiki/Number_theory "Number theory"), [algebraic geometry](https://en.wikipedia.org/wiki/Algebraic_geometry "Algebraic geometry"), [Galois theory](https://en.wikipedia.org/wiki/Galois_theory "Galois theory"), [finite geometry](https://en.wikipedia.org/wiki/Finite_geometry "Finite geometry"), [cryptography](https://en.wikipedia.org/wiki/Cryptography "Cryptography") and [coding theory](https://en.wikipedia.org/wiki/Coding_theory "Coding theory").

## Properties

A finite field is a [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)") that is a [finite set](https://en.wikipedia.org/wiki/Finite_set "Finite set"); this means that it has a finite number of elements on which multiplication, addition, subtraction and division (excluding division by zero) are defined and satisfy the [field axioms](https://en.wikipedia.org/wiki/Field_axioms "Field axioms").[^1]

The number of elements of a finite field is called its *order* or, sometimes, its *size*. A finite field of order ${\displaystyle q}$ exists [if and only if](https://en.wikipedia.org/wiki/If_and_only_if "If and only if") ${\displaystyle q}$ is a [prime power](https://en.wikipedia.org/wiki/Prime_power "Prime power") ${\displaystyle p^{k}}$ (where ${\displaystyle p}$ is a prime number and ${\displaystyle k}$ is a positive integer). In a field of order ${\displaystyle p^{k}},$ summing ${\displaystyle p}$ copies of any element always results in zero; that is, the [characteristic](https://en.wikipedia.org/wiki/Characteristic_(algebra) "Characteristic (algebra)") of the field is ${\displaystyle p}.$[^1]

For ${\displaystyle q=p^{k}},$ all fields of order ${\displaystyle q}$ are [isomorphic](https://en.wikipedia.org/wiki/Isomorphic "Isomorphic") (see *[§ Existence and uniqueness](#Existence_and_uniqueness)* below).[^2] Moreover, a field cannot contain two different finite [subfields](https://en.wikipedia.org/wiki/Field_extension "Field extension") with the same order. One may therefore identify all finite fields with the same order, and they are unambiguously denoted ${\displaystyle \mathbb {F} _{q}},$ ${\displaystyle \mathbf {F} _{q}}$ or ${\displaystyle \mathrm {GF} (q)},$ where the letters GF stand for "Galois field".[^3]

In a finite field of order ${\displaystyle q},$ the [polynomial](https://en.wikipedia.org/wiki/Polynomial "Polynomial") ${\displaystyle X^{q}-X}$ has all ${\displaystyle q}$ elements of the finite field as [roots](https://en.wikipedia.org/wiki/Root_of_a_polynomial "Root of a polynomial"). The non-zero elements of a finite field form a [multiplicative group](https://en.wikipedia.org/wiki/Multiplicative_group "Multiplicative group"). This group is [cyclic](https://en.wikipedia.org/wiki/Cyclic_group "Cyclic group"), so all non-zero elements can be expressed as powers of a single element called a [primitive element](https://en.wikipedia.org/wiki/Primitive_element_(finite_field) "Primitive element (finite field)") of the field. (In general there will be several primitive elements for a given field.) [^1]

The simplest examples of finite fields are the fields of prime order: for each [prime number](https://en.wikipedia.org/wiki/Prime_number "Prime number") ${\displaystyle p},$ the [prime field](https://en.wikipedia.org/wiki/Prime_field "Prime field") of order ${\displaystyle p}$ may be constructed as the [integers modulo](https://en.wikipedia.org/wiki/Modular_arithmetic "Modular arithmetic") ${\displaystyle p},$ ${\displaystyle \mathbb {Z} /p\mathbb {Z} }.$[^1]

The elements of the prime field of order ${\displaystyle p}$ may be represented by integers in the range ${\displaystyle 0,\ldots ,p-1}.$ The sum, the difference and the product are the [remainder of the division](https://en.wikipedia.org/wiki/Euclidean_division "Euclidean division") by ${\displaystyle p}$ of the result of the corresponding integer operation. The multiplicative inverse of an element may be computed by using the [extended Euclidean algorithm](https://en.wikipedia.org/wiki/Extended_Euclidean_algorithm "Extended Euclidean algorithm") (see *[Modular multiplicative inverse § Extended Euclidean algorithm](https://en.wikipedia.org/wiki/Modular_multiplicative_inverse#Extended_Euclidean_algorithm "Modular multiplicative inverse")*).[^1]

Let ${\displaystyle F}$ be a finite field. For any element ${\displaystyle x}$ in ${\displaystyle F}$ and any [integer](https://en.wikipedia.org/wiki/Integer "Integer") ${\displaystyle n},$ denote by ${\displaystyle n\cdot x}$ the sum of ${\displaystyle n}$ copies of ${\displaystyle x}.$ The least positive ${\displaystyle n}$ such that ${\displaystyle n\cdot 1=0}$ is the characteristic ${\displaystyle p}$ of the field. This allows defining a multiplication ${\displaystyle (k,x)\mapsto k\cdot x}$ of an element ${\displaystyle k}$ of ${\displaystyle \mathrm {GF} (p)}$ by an element ${\displaystyle x}$ of ${\displaystyle F}$ by choosing an integer representative for ${\displaystyle k}.$ This multiplication makes ${\displaystyle F}$ into a ${\displaystyle \mathrm {GF} (p)}$ - [vector space](https://en.wikipedia.org/wiki/Vector_space "Vector space"). It follows that the number of elements of ${\displaystyle F}$ is ${\displaystyle p^{n}}$ for some integer ${\displaystyle n}.$[^1]

The [identity](https://en.wikipedia.org/wiki/Identity_(mathematics) "Identity (mathematics)")

$$
{\displaystyle (x+y)^{p}=x^{p}+y^{p}}
$$

 (sometimes called the [freshman's dream](https://en.wikipedia.org/wiki/Freshman's_dream "Freshman's dream") [^4]) is true in a field of characteristic ${\displaystyle p}.$ This follows from the [binomial theorem](https://en.wikipedia.org/wiki/Binomial_theorem "Binomial theorem"), as each [binomial coefficient](https://en.wikipedia.org/wiki/Binomial_coefficient "Binomial coefficient") of the expansion of ${\displaystyle (x+y)^{p}},$ except the first and the last, is a multiple of ${\displaystyle p}.$[^1]<sup><span title="Page / location: 548">: 548</span></sup>

By [Fermat's little theorem](https://en.wikipedia.org/wiki/Fermat's_little_theorem "Fermat's little theorem"), if ${\displaystyle p}$ is a prime number and ${\displaystyle x}$ is in the field ${\displaystyle \mathrm {GF} (p)}$ then ${\displaystyle x^{p}=x}.$ This implies the equality

$$
{\displaystyle X^{p}-X=\prod _{a\in \mathrm {GF} (p)}(X-a)}
$$

 for polynomials over ${\displaystyle \mathrm {GF} (p)}.$ More generally, every element in ${\displaystyle \mathrm {GF} (p^{n})}$ satisfies the polynomial equation ${\displaystyle x^{p^{n}}-x=0}.$[^5]

Any finite [field extension](https://en.wikipedia.org/wiki/Field_extension "Field extension") of a finite field is [separable](https://en.wikipedia.org/wiki/Separable_extension "Separable extension") and simple. That is, if ${\displaystyle E}$ is a finite field and ${\displaystyle F}$ is a subfield of ${\displaystyle E},$ then ${\displaystyle E}$ is obtained from ${\displaystyle F}$ by adjoining a single element whose [minimal polynomial](https://en.wikipedia.org/wiki/Minimal_polynomial_(field_theory) "Minimal polynomial (field theory)") is [separable](https://en.wikipedia.org/wiki/Separable_polynomial "Separable polynomial"). To use a piece of jargon, finite fields are [perfect](https://en.wikipedia.org/wiki/Perfect_field "Perfect field").[^1]

Finite fields are [quasi-algebraically closed](https://en.wikipedia.org/wiki/Quasi-algebraically_closed_field "Quasi-algebraically closed field"): every degree d [homogeneous polynomial](https://en.wikipedia.org/wiki/Homogeneous_polynomial "Homogeneous polynomial") in n variables over a finite field with ${\displaystyle n>d>0}$ has a nontrivial zero. This was a conjecture of [Artin](https://en.wikipedia.org/wiki/Emil_Artin "Emil Artin") and [Dickson](https://en.wikipedia.org/wiki/Leonard_Eugene_Dickson "Leonard Eugene Dickson"), and was proved by [Chevalley](https://en.wikipedia.org/wiki/Claude_Chevalley "Claude Chevalley"); see *[Chevalley–Warning theorem](https://en.wikipedia.org/wiki/Chevalley%E2%80%93Warning_theorem "Chevalley–Warning theorem")*.

## Existence and uniqueness

Let ${\displaystyle q=p^{n}}$ be a [prime power](https://en.wikipedia.org/wiki/Prime_power "Prime power"), and ${\displaystyle F}$ be the [splitting field](https://en.wikipedia.org/wiki/Splitting_field "Splitting field") of the polynomial

$$
{\displaystyle P=X^{q}-X}
$$

 over the prime field ${\displaystyle \mathrm {GF} (p)}.$ This means that ${\displaystyle F}$ is a finite field of lowest order, in which ${\displaystyle P}$ has ${\displaystyle q}$ distinct roots (the [formal derivative](https://en.wikipedia.org/wiki/Formal_derivative "Formal derivative") of ${\displaystyle P}$ is ${\displaystyle P'=-1},$ implying that ${\displaystyle \mathrm {gcd} (P,P')=1},$ which in general implies that the splitting field is a [separable extension](https://en.wikipedia.org/wiki/Separable_extension "Separable extension") of the original). The [above identity](#powersum) shows that the sum and the product of two roots of ${\displaystyle P}$ are roots of ${\displaystyle P},$ as well as the multiplicative inverse of a root of ${\displaystyle P}.$ In other words, the roots of ${\displaystyle P}$ form a field of order ${\displaystyle q},$ which is equal to ${\displaystyle F}$ by the minimality of the splitting field.

The uniqueness up to isomorphism of splitting fields implies thus that all fields of order ${\displaystyle q}$ are isomorphic. Also, if a field ${\displaystyle F}$ has a field of order ${\displaystyle q=p^{k}}$ as a subfield, its elements are the ${\displaystyle q}$ roots of ${\displaystyle X^{q}-X},$ and ${\displaystyle F}$ cannot contain another subfield of order ${\displaystyle q}.$

In summary, we have the following classification theorem first proved in 1893 by [E. H. Moore](https://en.wikipedia.org/wiki/E._H._Moore "E. H. Moore"):[^2]

> The order of a finite field is a prime power. For every prime power ${\displaystyle q}$ there are fields of order ${\displaystyle q},$ and they are all isomorphic. In these fields, every element satisfies
> $$
> {\displaystyle x^{q}=x,}
> $$
>  and the polynomial ${\displaystyle X^{q}-X}$ factors as
> $$
> {\displaystyle X^{q}-X=\prod _{a\in F}(X-a).}
> $$

It follows that ${\displaystyle \mathrm {GF} (p^{n})}$ contains a subfield isomorphic to ${\displaystyle \mathrm {GF} (p^{m})}$ if and only if ${\displaystyle m}$ is a divisor of ${\displaystyle n};$ in that case, this subfield is unique. In fact, the polynomial ${\displaystyle X^{p^{m}}-X}$ divides ${\displaystyle X^{p^{n}}-X}$ if and only if ${\displaystyle m}$ is a divisor of ${\displaystyle n}.$

## Explicit construction

### Non-prime fields

Given a prime power ${\displaystyle q=p^{n}}$ with ${\displaystyle p}$ prime and ${\displaystyle n>1},$ the field ${\displaystyle \mathrm {GF} (q)}$ may be explicitly constructed in the following way. One first chooses an [irreducible polynomial](https://en.wikipedia.org/wiki/Irreducible_polynomial "Irreducible polynomial") ${\displaystyle P}$ in ${\displaystyle \mathrm {GF} (p)[X]}$ of degree ${\displaystyle n}$ (such an irreducible polynomial always exists). Then the [quotient ring](https://en.wikipedia.org/wiki/Quotient_ring "Quotient ring")

$$
{\displaystyle \mathrm {GF} (q)=\mathrm {GF} (p)[X]/(P)}
$$

 of the polynomial ring ${\displaystyle \mathrm {GF} (p)[X]}$ by the [principal ideal](https://en.wikipedia.org/wiki/Principal_ideal "Principal ideal") generated by ${\displaystyle P}$ is a field of order ${\displaystyle q}.$

More explicitly, the elements of ${\displaystyle \mathrm {GF} (q)}$ are the polynomials over ${\displaystyle \mathrm {GF} (p)}$ whose degree is strictly less than ${\displaystyle n}.$ The addition and the subtraction are those of polynomials over ${\displaystyle \mathrm {GF} (p)}.$ The product of two elements is the remainder of the [Euclidean division](https://en.wikipedia.org/wiki/Euclidean_division_of_polynomials "Euclidean division of polynomials") by ${\displaystyle P}$ of the product in ${\displaystyle \mathrm {GF} (p)[X]}.$ The multiplicative inverse of a non-zero element may be computed with the extended Euclidean algorithm; see *[Extended Euclidean algorithm § Simple algebraic field extensions](https://en.wikipedia.org/wiki/Extended_Euclidean_algorithm#Simple_algebraic_field_extensions "Extended Euclidean algorithm")*.

However, with this representation, elements of ${\displaystyle \mathrm {GF} (q)}$ may be difficult to distinguish from the corresponding polynomials. Therefore, it is common to give a name, commonly ${\displaystyle \alpha }$ to the element of ${\displaystyle \mathrm {GF} (q)}$ that corresponds to the polynomial ${\displaystyle X}.$ So, the elements of ${\displaystyle \mathrm {GF} (q)}$ become polynomials in ${\displaystyle \alpha },$ where ${\displaystyle P(\alpha )=0},$ and, when one encounters a polynomial in ${\displaystyle \alpha }$ of degree greater or equal to ${\displaystyle n}$ (for example after a multiplication), one knows that one has to use the relation ${\displaystyle P(\alpha )=0}$ to reduce its degree (it is what Euclidean division is doing).

Except in the construction of ${\displaystyle \mathrm {GF} (4)},$ there are several possible choices for ${\displaystyle P},$ which produce isomorphic results. To simplify the Euclidean division, one commonly chooses for ${\displaystyle P}$ a polynomial of the form

$$
{\displaystyle X^{n}+aX+b,}
$$

 which make the needed Euclidean divisions very efficient. However, for some fields, typically in characteristic ${\displaystyle 2},$ irreducible polynomials of the form ${\displaystyle X^{n}+aX+b}$ may not exist. In characteristic ${\displaystyle 2},$ if the polynomial ${\displaystyle X^{n}+X+1}$ is reducible, it is recommended to choose ${\displaystyle X^{n}+X^{k}+1}$ with the lowest possible ${\displaystyle k}$ that makes the polynomial irreducible. If all these [trinomials](https://en.wikipedia.org/wiki/Trinomial "Trinomial") are reducible, one chooses "pentanomials" ${\displaystyle X^{n}+X^{a}+X^{b}+X^{c}+1},$ as polynomials of degree greater than ${\displaystyle 1},$ with an even number of terms, are never irreducible in characteristic ${\displaystyle 2},$ having ${\displaystyle 1}$ as a root.[^6]

A possible choice for such a polynomial is given by [Conway polynomials](https://en.wikipedia.org/wiki/Conway_polynomial_(finite_fields) "Conway polynomial (finite fields)"). They ensure a certain compatibility between the representation of a field and the representations of its subfields.

In the next sections, we will show how the general construction method outlined above works for small finite fields.

### Field with four elements

[[finite field of order 4]] It consists of the four elements ${\displaystyle 0,1,\alpha ,1+\alpha }$ such that ${\displaystyle \alpha ^{2}=1+\alpha },$ ${\displaystyle 1\cdot \alpha =\alpha \cdot 1=\alpha },$ ${\displaystyle x+x=0},$ and ${\displaystyle x\cdot 0=0\cdot x=0},$ for every ${\displaystyle x\in \mathrm {GF} (4)},$ the other operation results being easily deduced from the [distributive law](https://en.wikipedia.org/wiki/Distributive_law "Distributive law"). See below for the complete operation tables.

This may be deduced as follows from the results of the preceding section.

[[finite field of order 4]] The tables of the operations in ${\displaystyle \mathrm {GF} (4)}$ result from this, and are as follows:

| *y*  *x* | 0 | 1 | *α* | 1 + *α* |
| --- | --- | --- | --- | --- |
| 0 | 0 | 1 | *α* | 1 + *α* |
| 1 | 1 | 0 | 1 + *α* | *α* |
| *α* | *α* | 1 + *α* | 0 | 1 |
| 1 + *α* | 1 + *α* | *α* | 1 | 0 |

| *y*  *x* | 0 | 1 | *α* | 1 + *α* |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 1 | *α* | 1 + *α* |
| *α* | 0 | *α* | 1 + *α* | 1 |
| 1 + *α* | 0 | 1 + *α* | 1 | *α* |

| *x* | ⁠1 *x* ⁠ |
| --- | --- |
| 0 | — |
| 1 | 1 |
| *α* | 1 + *α* |
| 1 + *α* | *α* |

A table for subtraction is not given, because subtraction is identical to addition, as is the case for every field of characteristic 2. To divide, multiply by the reciprocal: ⁠ ${\displaystyle x/y=x\cdot (1/y)}$ ⁠. As in any field, [division by zero](https://en.wikipedia.org/wiki/Division_by_zero "Division by zero") is undefined. From the tables, it can be seen that the additive structure of ${\displaystyle \mathrm {GF} (4)}$ is isomorphic to the [Klein four-group](https://en.wikipedia.org/wiki/Klein_four-group "Klein four-group"), while the non-zero multiplicative structure is isomorphic to the group ${\displaystyle Z_{3}}.$

The map

$$
{\displaystyle \varphi :x\mapsto x^{2}}
$$

 is the non-trivial field automorphism, called the [Frobenius automorphism](#Frobenius_automorphism_and_Galois_theory), which sends ${\displaystyle \alpha }$ into the second root ${\displaystyle 1+\alpha }$ of the above-mentioned irreducible polynomial ${\displaystyle X^{2}+X+1}.$

### GF(p2) for an odd prime p

For applying the [above general construction](#Non-prime_fields) of finite fields in the case of ${\displaystyle \mathrm {GF} (p^{2})},$ one has to find an irreducible polynomial of degree 2. For ${\displaystyle p=2},$ this has been done in the preceding section. If ${\displaystyle p}$ is an odd prime, there are always irreducible polynomials of the form ${\displaystyle X^{2}-r},$ with ${\displaystyle r}$ in ${\displaystyle \mathrm {GF} (p)}.$

More precisely, the polynomial ${\displaystyle X^{2}-r}$ is irreducible over ${\displaystyle \mathrm {GF} (p)}$ if and only if ${\displaystyle r}$ is a [quadratic non-residue](https://en.wikipedia.org/wiki/Quadratic_non-residue "Quadratic non-residue") modulo ${\displaystyle p}$ (this is almost the definition of a quadratic non-residue). There are ${\displaystyle {\frac {p-1}{2}}}$ quadratic non-residues modulo ${\displaystyle p}.$ For example, ${\displaystyle 2}$ is a quadratic non-residue for ${\displaystyle p=3,5,11,13,\ldots },$ and ${\displaystyle 3}$ is a quadratic non-residue for ${\displaystyle p=5,7,17,\ldots }.$ If ${\displaystyle p\equiv 3\mod 4},$ that is ${\displaystyle p=3,7,11,19,\ldots },$ one may choose ${\displaystyle -1\equiv p-1}$ as a quadratic non-residue, which allows us to have a very simple irreducible polynomial ${\displaystyle X^{2}+1}.$

Having chosen a quadratic non-residue ${\displaystyle r},$ let ${\displaystyle \alpha }$ be a symbolic square root of ${\displaystyle r},$ that is, a symbol that has the property ${\displaystyle \alpha ^{2}=r},$ in the same way that the complex number ${\displaystyle i}$ is a symbolic square root of ${\displaystyle -1}.$ Then, the elements of ${\displaystyle \mathrm {GF} (p^{2})}$ are all the linear expressions

$$
{\displaystyle a+b\alpha ,}
$$

 with ${\displaystyle a}$ and ${\displaystyle b}$ in ${\displaystyle \mathrm {GF} (p)}.$ The operations on ${\displaystyle \mathrm {GF} (p^{2})}$ are defined as follows (the operations between elements of ${\displaystyle \mathrm {GF} (p)}$ represented by Latin letters are the operations in ${\displaystyle \mathrm {GF} (p)}$):

$$
{\displaystyle {\begin{aligned}-(a+b\alpha )&=-a+(-b)\alpha \\(a+b\alpha )+(c+d\alpha )&=(a+c)+(b+d)\alpha \\(a+b\alpha )(c+d\alpha )&=(ac+rbd)+(ad+bc)\alpha \\(a+b\alpha )^{-1}&=a(a^{2}-rb^{2})^{-1}+(-b)(a^{2}-rb^{2})^{-1}\alpha \end{aligned}}}
$$

### GF(8) and GF(27)

The polynomial

$$
{\displaystyle X^{3}-X-1}
$$

 is irreducible over ${\displaystyle \mathrm {GF} (2)}$ and ${\displaystyle \mathrm {GF} (3)},$ that is, it is irreducible [modulo](https://en.wikipedia.org/wiki/Modulo "Modulo") ${\displaystyle 2}$ and ${\displaystyle 3}$ (to show this, it suffices to show that it has no root in ${\displaystyle \mathrm {GF} (2)}$ nor in ${\displaystyle \mathrm {GF} (3)},$ as if a cubic factors then it must contain a linear factor). It follows that the elements of ${\displaystyle \mathrm {GF} (8)}$ and ${\displaystyle \mathrm {GF} (27)}$ may be represented by [expressions](https://en.wikipedia.org/wiki/Expression_(mathematics) "Expression (mathematics)")

$$
{\displaystyle a+b\alpha +c\alpha ^{2},}
$$

 where ${\displaystyle a,b,c}$ are elements of ${\displaystyle \mathrm {GF} (2)}$ or ${\displaystyle \mathrm {GF} (3)}$ (respectively), and ${\displaystyle \alpha }$ is a symbol such that

$$
{\displaystyle \alpha ^{3}=\alpha +1.}
$$

The addition, additive inverse and multiplication on ${\displaystyle \mathrm {GF} (8)}$ and ${\displaystyle \mathrm {GF} (27)}$ may thus be defined as follows; in following formulas, the operations between elements of ${\displaystyle \mathrm {GF} (2)}$ or ${\displaystyle \mathrm {GF} (3)},$ represented by Latin letters, are the operations in ${\displaystyle \mathrm {GF} (2)}$ or ${\displaystyle \mathrm {GF} (3)},$ respectively:

$$
{\displaystyle {\begin{aligned}-(a+b\alpha +c\alpha ^{2})&=-a+(-b)\alpha +(-c)\alpha ^{2}\qquad {\text{(for }}\mathrm {GF} (8),{\text{this operation is the identity)}}\\(a+b\alpha +c\alpha ^{2})+(d+e\alpha +f\alpha ^{2})&=(a+d)+(b+e)\alpha +(c+f)\alpha ^{2}\\(a+b\alpha +c\alpha ^{2})(d+e\alpha +f\alpha ^{2})&=(ad+bf+ce)+(ae+bd+bf+ce+cf)\alpha +(af+be+cd+cf)\alpha ^{2}\end{aligned}}}
$$

### GF(16)

The polynomial

$$
{\displaystyle X^{4}+X+1}
$$

 is irreducible over ${\displaystyle \mathrm {GF} (2)},$ that is, it is irreducible modulo ${\displaystyle 2}.$ It follows that the elements of ${\displaystyle \mathrm {GF} (16)}$ may be represented by [expressions](https://en.wikipedia.org/wiki/Expression_(mathematics) "Expression (mathematics)")

$$
{\displaystyle a+b\alpha +c\alpha ^{2}+d\alpha ^{3},}
$$

 where ${\displaystyle a,b,c,d}$ are either ${\displaystyle 0}$ or ${\displaystyle 1}$ (elements of ${\displaystyle \mathrm {GF} (2)}$), and ${\displaystyle \alpha }$ is a symbol such that

$$
{\displaystyle \alpha ^{4}=\alpha +1}
$$

 (that is, ${\displaystyle \alpha }$ is defined as a root of the given irreducible polynomial). As the characteristic of ${\displaystyle \mathrm {GF} (2)}$ is ${\displaystyle 2},$ each element is its additive inverse in ${\displaystyle \mathrm {GF} (16)}.$ The addition and multiplication on ${\displaystyle \mathrm {GF} (16)}$ may be defined as follows; in following formulas, the operations between elements of ${\displaystyle \mathrm {GF} (2)},$ represented by Latin letters are the operations in ${\displaystyle \mathrm {GF} (2)}.$

$$
{\displaystyle {\begin{aligned}(a+b\alpha +c\alpha ^{2}+d\alpha ^{3})+(e+f\alpha +g\alpha ^{2}+h\alpha ^{3})&=(a+e)+(b+f)\alpha +(c+g)\alpha ^{2}+(d+h)\alpha ^{3}\\(a+b\alpha +c\alpha ^{2}+d\alpha ^{3})(e+f\alpha +g\alpha ^{2}+h\alpha ^{3})&=(ae+bh+cg+df)+(af+be+bh+cg+df+ch+dg)\alpha \;+\\&\quad \;(ag+bf+ce+ch+dg+dh)\alpha ^{2}+(ah+bg+cf+de+dh)\alpha ^{3}\end{aligned}}}
$$

The field ${\displaystyle \mathrm {GF} (16)}$ has eight [primitive elements](https://en.wikipedia.org/wiki/Primitive_element_(finite_field) "Primitive element (finite field)") (the elements that have all nonzero elements of ${\displaystyle \mathrm {GF} (16)}$ as integer powers). These elements are the four roots of ${\displaystyle X^{4}+X+1}$ and their [multiplicative inverses](https://en.wikipedia.org/wiki/Multiplicative_inverse "Multiplicative inverse"). In particular, ${\displaystyle \alpha }$ is a primitive element, and the primitive elements are ${\displaystyle \alpha ^{m}}$ with ${\displaystyle m}$ less than and [coprime](https://en.wikipedia.org/wiki/Coprime "Coprime") with ${\displaystyle 15}$ (that is, 1, 2, 4, 7, 8, 11, 13, 14).

## Multiplicative structure

The set of non-zero elements in ${\displaystyle \mathrm {GF} (q)}$ is an [abelian group](https://en.wikipedia.org/wiki/Abelian_group "Abelian group") under the multiplication, of order ${\displaystyle q-1}.$ By [Lagrange's theorem](https://en.wikipedia.org/wiki/Lagrange's_theorem_(group_theory) "Lagrange's theorem (group theory)"), there exists a divisor ${\displaystyle k}$ of ${\displaystyle q-1}$ such that ${\displaystyle x^{k}=1}$ for every non-zero ${\displaystyle x}$ in ${\displaystyle \mathrm {GF} (q)}.$ As the equation ${\displaystyle x^{k}=1}$ has at most ${\displaystyle k}$ solutions in any field, ${\displaystyle q-1}$ is the lowest possible value for ${\displaystyle k}.$ The [structure theorem of finite abelian groups](https://en.wikipedia.org/wiki/Abelian_group#Classification "Abelian group") implies that this multiplicative group is [cyclic](https://en.wikipedia.org/wiki/Cyclic_group "Cyclic group"), that is, all non-zero elements are powers of a single element. In summary:

*The multiplicative group of the non-zero elements in* ${\displaystyle \mathrm {GF} (q)}$ *is cyclic, i.e., there exists an element* ${\displaystyle a},$ *such that the* ${\displaystyle q-1}$ *non-zero elements of* ${\displaystyle \mathrm {GF} (q)}$ *are* ${\displaystyle a,a^{2},\ldots ,a^{q-2},a^{q-1}=1}.$

Such an element ${\displaystyle a}$ is called a [primitive element](https://en.wikipedia.org/wiki/Primitive_element_(finite_field) "Primitive element (finite field)") of ${\displaystyle \mathrm {GF} (q)}.$ Unless ${\displaystyle q=2,3},$ the primitive element is not unique. The number of primitive elements is ${\displaystyle \phi (q-1)}$ where ${\displaystyle \phi }$ is [Euler's totient function](https://en.wikipedia.org/wiki/Euler's_totient_function "Euler's totient function").

The result above implies that ${\displaystyle x^{q}=x}$ for every ${\displaystyle x}$ in ${\displaystyle \mathrm {GF} (q)}.$ The particular case where ${\displaystyle q}$ is prime is [Fermat's little theorem](https://en.wikipedia.org/wiki/Fermat's_little_theorem "Fermat's little theorem").

### Discrete logarithm

If ${\displaystyle a}$ is a primitive element in ${\displaystyle \mathrm {GF} (q)},$ then for any non-zero element ${\displaystyle x}$ in ${\displaystyle F},$ there is a unique integer ${\displaystyle n}$ with ${\displaystyle 0\leq n\leq q-2}$ such that ${\displaystyle x=a^{n}}.$ This integer ${\displaystyle n}$ is called the [discrete logarithm](https://en.wikipedia.org/wiki/Discrete_logarithm "Discrete logarithm") of ${\displaystyle x}$ to the base ${\displaystyle a}.$

While ${\displaystyle a^{n}}$ can be computed very quickly, for example using [exponentiation by squaring](https://en.wikipedia.org/wiki/Exponentiation_by_squaring "Exponentiation by squaring"), there is no known efficient algorithm for computing the inverse operation, the discrete logarithm. This has been used in various [cryptographic protocols](https://en.wikipedia.org/wiki/Cryptographic_protocol "Cryptographic protocol"), see *[Discrete logarithm](https://en.wikipedia.org/wiki/Discrete_logarithm "Discrete logarithm")* for details.

When the nonzero elements of ${\displaystyle \mathrm {GF} (q)}$ are represented by their discrete logarithms, multiplication and division are easy, as they reduce to addition and subtraction modulo ${\displaystyle q-1}.$ However, addition amounts to computing the discrete logarithm of ${\displaystyle a^{m}+a^{n}}.$ The identity

$$
{\displaystyle a^{m}+a^{n}=a^{n}\left(a^{m-n}+1\right)}
$$

 allows one to solve this problem by constructing the table of the discrete logarithms of ${\displaystyle a^{n}+1},$ called [Zech's logarithms](https://en.wikipedia.org/wiki/Zech's_logarithm "Zech's logarithm"), for ${\displaystyle n=0,\ldots ,q-2}$ (it is convenient to define the discrete logarithm of zero as being ${\displaystyle -\infty }$).

Zech's logarithms are useful for large computations, such as [linear algebra](https://en.wikipedia.org/wiki/Linear_algebra "Linear algebra") over medium-sized fields, that is, fields that are sufficiently large for making natural algorithms inefficient, but not too large, as one has to pre-compute a table of the same size as the order of the field.

### Roots of unity

Every nonzero element of a finite field is a [root of unity](https://en.wikipedia.org/wiki/Root_of_unity "Root of unity"), as ${\displaystyle x^{q-1}=1}$ for every nonzero element of ${\displaystyle \mathrm {GF} (q)}.$

If ${\displaystyle n}$ is a positive integer, an ${\displaystyle n}$ th **primitive root of unity** is a solution of the equation ${\displaystyle x^{n}=1}$ that is not a solution of the equation ${\displaystyle x^{m}=1}$ for any positive integer ${\displaystyle m<n}.$ If ${\displaystyle a}$ is a ${\displaystyle n}$ th primitive root of unity in a field ${\displaystyle F},$ then ${\displaystyle F}$ contains all the ${\displaystyle n}$ roots of unity, which are ${\displaystyle 1,a,a^{2},\ldots ,a^{n-1}}.$

The field ${\displaystyle \mathrm {GF} (q)}$ contains a ${\displaystyle n}$ th primitive root of unity if and only if ${\displaystyle n}$ is a divisor of ${\displaystyle q-1};$ if ${\displaystyle n}$ is a divisor of ${\displaystyle q-1},$ then the number of primitive ${\displaystyle n}$ th roots of unity in ${\displaystyle \mathrm {GF} (q)}$ is ${\displaystyle \phi (n)}$ ([Euler's totient function](https://en.wikipedia.org/wiki/Euler's_totient_function "Euler's totient function")). The number of ${\displaystyle n}$ th roots of unity in ${\displaystyle \mathrm {GF} (q)}$ is ${\displaystyle \mathrm {gcd} (n,q-1)}.$

In a field of characteristic ${\displaystyle p},$ the [Frobenius endomorphism](https://en.wikipedia.org/wiki/Frobenius_endomorphism "Frobenius endomorphism") ${\displaystyle \varphi (x)=x^{p}}$ is injective. If ${\displaystyle x^{np}=1}$ then ${\displaystyle \varphi (x^{n})=x^{np}=1=\varphi (1)}$ so by injectivity ${\displaystyle x^{n}=1}.$ This show that every ${\displaystyle np}$ th root of unity is also a ${\displaystyle n}$ th root of unity. It follows that primitive ${\displaystyle np}$ th roots of unity never exist in a field of characteristic ${\displaystyle p}.$

On the other hand, if ${\displaystyle n}$ is [coprime](https://en.wikipedia.org/wiki/Coprime "Coprime") to ${\displaystyle p},$ the roots of the ${\displaystyle n}$ th [cyclotomic polynomial](https://en.wikipedia.org/wiki/Cyclotomic_polynomial "Cyclotomic polynomial") are distinct in every field of characteristic ${\displaystyle p},$ as this polynomial is a divisor of ${\displaystyle X^{n}-1},$ whose [discriminant](https://en.wikipedia.org/wiki/Discriminant "Discriminant") ${\displaystyle n^{n}}$ is nonzero modulo ${\displaystyle p}.$ It follows that the ${\displaystyle n}$ th [cyclotomic polynomial](https://en.wikipedia.org/wiki/Cyclotomic_polynomial "Cyclotomic polynomial") factors over ${\displaystyle \mathrm {GF} (q)}$ into distinct irreducible polynomials that have all the same degree, say ${\displaystyle d},$ and that ${\displaystyle \mathrm {GF} (p^{d})}$ is the smallest field of characteristic ${\displaystyle p}$ that contains the ${\displaystyle n}$ th primitive roots of unity.

When computing [Brauer characters](https://en.wikipedia.org/wiki/Modular_representation_theory "Modular representation theory"), one uses the map ${\displaystyle \alpha ^{k}\mapsto \exp(2\pi ik/(q-1))}$ to map eigenvalues of a representation matrix to the complex numbers. Under this mapping, the base subfield ${\displaystyle \mathrm {GF} (p)}$ consists of evenly spaced points around the [unit circle](https://en.wikipedia.org/wiki/Unit_circle "Unit circle") (omitting zero).

![](https://en.wikipedia.org/wiki/File:Finite_field_with_25_elements_and_base_subfield_of_five_elements.jpg)

Finite field GF(25) under map to complex roots of unity. Base subfield GF(5) in red.

### Example: GF(64)

The field GF(64) has several interesting properties that smaller fields do not share: it has two subfields such that neither is contained in the other; not all generators (elements with [minimal polynomial](https://en.wikipedia.org/wiki/Minimal_polynomial_(field_theory) "Minimal polynomial (field theory)") of degree 6 over GF(2)) are primitive elements; and the primitive elements are not all conjugate under the [Galois group](https://en.wikipedia.org/wiki/Galois_group "Galois group").

The order of this field being 2 <sup>6</sup>, and the divisors of 6 being 1, 2, 3, 6, the subfields of GF(64) are GF(2), GF(2 <sup>2</sup>) = GF(4), GF(2 <sup>3</sup>) = GF(8), and GF(64) itself. As 2 and 3 are [coprime](https://en.wikipedia.org/wiki/Coprime "Coprime"), the intersection of GF(4) and GF(8) in GF(64) is the prime field GF(2).

The union of GF(4) and GF(8) has thus 10 elements. The remaining 54 elements of GF(64) generate GF(64) in the sense that no other subfield contains any of them. It follows that they are roots of irreducible polynomials of degree 6 over GF(2). This implies that, over GF(2), there are exactly 9 = ⁠546⁠ irreducible [monic polynomials](https://en.wikipedia.org/wiki/Monic_polynomial "Monic polynomial") of degree 6. This may be verified by factoring *X* <sup>64</sup> − *X* over GF(2).

The elements of GF(64) are primitive *n* th roots of unity for some *n* dividing 63. As the 3rd and the 7th roots of unity belong to GF(4) and GF(8), respectively, the 54 generators are primitive *n* th roots of unity for some *n* in {9, 21, 63}. [Euler's totient function](https://en.wikipedia.org/wiki/Euler's_totient_function "Euler's totient function") shows that there are 6 primitive 9th roots of unity, 12 primitive 21st roots of unity, and 36 primitive 63rd roots of unity. Summing these numbers, one finds again 54 elements.

By factoring the [cyclotomic polynomials](https://en.wikipedia.org/wiki/Cyclotomic_polynomial "Cyclotomic polynomial") over ${\displaystyle \mathrm {GF} (2)},$ one finds that:

- The six primitive ${\displaystyle 9}$ th roots of unity are roots of
	$$
	{\displaystyle X^{6}+X^{3}+1,}
	$$

	 and are all conjugate under the action of the Galois group.

- The twelve primitive ${\displaystyle 21}$ st roots of unity are roots of
	$$
	{\displaystyle (X^{6}+X^{4}+X^{2}+X+1)(X^{6}+X^{5}+X^{4}+X^{2}+1).}
	$$

	 They form two orbits under the action of the Galois group. As the two factors are [reciprocal](https://en.wikipedia.org/wiki/Reciprocal_polynomial "Reciprocal polynomial") to each other, a root and its (multiplicative) inverse do not belong to the same orbit.

- The ${\displaystyle 36}$ primitive elements of ${\displaystyle \mathrm {GF} (64)}$ are the roots of
	$$
	{\displaystyle {\begin{aligned}&(X^{6}+X^{4}+X^{3}+X+1)(X^{6}+X+1)(X^{6}+X^{5}+1)\cdot {}\\&\qquad (X^{6}+X^{5}+X^{3}+X^{2}+1)(X^{6}+X^{5}+X^{2}+X+1)(X^{6}+X^{5}+X^{4}+X+1).\end{aligned}}}
	$$

	 They split into six orbits of six elements each under the action of the Galois group.

This shows that the best choice to construct ${\displaystyle \mathrm {GF} (64)}$ is to define it as GF(2)\[*X*\] / (*X* <sup>6</sup> + *X* + 1). In fact, this generator is a primitive element, and this polynomial is the irreducible polynomial that produces the easiest Euclidean division.

## Frobenius automorphism and Galois theory

In this section, ${\displaystyle p}$ is a prime number, and ${\displaystyle q=p^{n}}$ is a power of ${\displaystyle p}.$

In ${\displaystyle \mathrm {GF} (q)},$ the identity (*x* + *y*) <sup><i>p</i></sup> = *x <sup>p</sup>* + *y <sup>p</sup>* implies that the map

$$
{\displaystyle \varphi :x\mapsto x^{p}}
$$

 is a ${\displaystyle \mathrm {GF} (p)}$ - [linear endomorphism](https://en.wikipedia.org/wiki/Linear_map "Linear map") and a [field automorphism](https://en.wikipedia.org/wiki/Field_automorphism "Field automorphism") of ${\displaystyle \mathrm {GF} (q)},$ which fixes every element of the subfield ${\displaystyle \mathrm {GF} (p)}.$ It is called the [Frobenius automorphism](https://en.wikipedia.org/wiki/Frobenius_automorphism "Frobenius automorphism"), after [Ferdinand Georg Frobenius](https://en.wikipedia.org/wiki/Ferdinand_Georg_Frobenius "Ferdinand Georg Frobenius").

Denoting by *φ <sup>k</sup>* the [composition](https://en.wikipedia.org/wiki/Function_composition "Function composition") of *φ* with itself *k* times, we have

$$
{\displaystyle \varphi ^{k}:x\mapsto x^{p^{k}}.}
$$

 It has been shown in the preceding section that *φ* <sup><i>n</i></sup> is the identity. For 0 < *k* < *n*, the automorphism *φ* <sup><i>k</i></sup> is not the identity, as, otherwise, the polynomial

$$
{\displaystyle X^{p^{k}}-X}
$$

 would have more than *p <sup>k</sup>* roots.

There are no other GF(*p*)-automorphisms of GF(*q*). In other words, GF(*p <sup>n</sup>*) has exactly *n* GF(*p*)-automorphisms, which are

$$
{\displaystyle \mathrm {Id} =\varphi ^{0},\varphi ,\varphi ^{2},\ldots ,\varphi ^{n-1}.}
$$

In terms of [Galois theory](https://en.wikipedia.org/wiki/Galois_theory "Galois theory"), this means that GF(*p* <sup><i>n</i></sup>) is a [Galois extension](https://en.wikipedia.org/wiki/Galois_extension "Galois extension") of GF(*p*), which has a [cyclic](https://en.wikipedia.org/wiki/Cyclic_group "Cyclic group") Galois group.

The fact that the Frobenius map is surjective implies that every finite field is [perfect](https://en.wikipedia.org/wiki/Perfect_field "Perfect field").

## Polynomial factorization

If *F* is a finite field, a non-constant [monic polynomial](https://en.wikipedia.org/wiki/Monic_polynomial "Monic polynomial") with coefficients in *F* is [irreducible](https://en.wikipedia.org/wiki/Irreducible_polynomial "Irreducible polynomial") over *F*, if it is not the product of two non-constant monic polynomials, with coefficients in *F*.

As every [polynomial ring](https://en.wikipedia.org/wiki/Polynomial_ring "Polynomial ring") over a field is a [unique factorization domain](https://en.wikipedia.org/wiki/Unique_factorization_domain "Unique factorization domain"), every monic polynomial over a finite field may be factored in a unique way (up to the order of the factors) into a product of irreducible monic polynomials.

There are efficient algorithms for testing polynomial irreducibility and factoring polynomials over finite fields. They are a key step for factoring polynomials over the integers or the [rational numbers](https://en.wikipedia.org/wiki/Rational_numbers "Rational numbers"). At least for this reason, every [computer algebra system](https://en.wikipedia.org/wiki/Computer_algebra_system "Computer algebra system") has functions for factoring polynomials over finite fields, or, at least, over finite prime fields.

### Irreducible polynomials of a given degree

The polynomial

$$
{\displaystyle X^{q}-X}
$$

 factors into linear factors over a field of order *q*. More precisely, this polynomial is the product of all monic polynomials of degree one over a field of order *q*.

This implies that, if *q* = *p <sup>n</sup>* then *X <sup>q</sup>* − *X* is the product of all monic irreducible polynomials over GF(*p*), whose degree divides *n*. In fact, if *P* is an irreducible factor over GF(*p*) of *X <sup>q</sup>* − *X*, its degree divides *n*, as its [splitting field](https://en.wikipedia.org/wiki/Splitting_field "Splitting field") is contained in GF(*p* <sup><i>n</i></sup>). Conversely, if *P* is an irreducible monic polynomial over GF(*p*) of degree *d* dividing *n*, it defines a field extension of degree *d*, which is contained in GF(*p* <sup><i>n</i></sup>), and all roots of *P* belong to GF(*p* <sup><i>n</i></sup>), and are roots of *X <sup>q</sup>* − *X*; thus *P* divides *X <sup>q</sup>* − *X*. As *X <sup>q</sup>* − *X* does not have any multiple factor, it is thus the product of all the irreducible monic polynomials that divide it.

This property is used to compute the product of the irreducible factors of each degree of polynomials over GF(*p*); see *[Distinct degree factorization](https://en.wikipedia.org/wiki/Distinct_degree_factorization "Distinct degree factorization")*.

### Number of monic irreducible polynomials of a given degree over a finite field

The number *N* (*q*, *n*) of monic irreducible polynomials of degree *n* over GF(*q*) is given by [^7]

$$
{\displaystyle N(q,n)={\frac {1}{n}}\sum _{d\mid n}\mu (d)q^{n/d},}
$$

 where *μ* is the [Möbius function](https://en.wikipedia.org/wiki/M%C3%B6bius_function "Möbius function"). This formula is an immediate consequence of the property of *X* <sup><i>q</i></sup> − *X* above and the [Möbius inversion formula](https://en.wikipedia.org/wiki/M%C3%B6bius_inversion_formula "Möbius inversion formula").

By the above formula, the number of irreducible (not necessarily monic) polynomials of degree *n* over GF(*q*) is (*q* − 1) *N* (*q*, *n*).

The exact formula implies the inequality

$$
{\displaystyle N(q,n)\geq {\frac {1}{n}}{\biggl (}q^{n}-\sum _{\ell \mid n,\ \ell {\text{ prime}}}q^{n/\ell }{\biggr )};}
$$

 this is sharp if and only if *n* is a power of some prime. For every *q* and every *n*, the right hand side is positive, so there is at least one irreducible polynomial of degree *n* over GF(*q*).

## Algebraic closure

A finite field ${\displaystyle F}$ is not algebraically closed: the polynomial

$$
{\displaystyle f(T)=1+\prod _{\alpha \in F}(T-\alpha ),}
$$

 has no roots in ${\displaystyle F},$ since *f*  (*α*) = 1 for all ${\displaystyle \alpha }$ in ${\displaystyle F}.$

Given a prime number p, let ${\displaystyle {\overline {\mathbb {F} }}_{p}}$ be an [algebraic closure](https://en.wikipedia.org/wiki/Algebraic_closure "Algebraic closure") of ${\displaystyle \mathbb {F} _{p}}.$ It is unique [up to](https://en.wikipedia.org/wiki/Up_to "Up to") isomorphism, as holds for an algebraic closure of any given field. [Conway polynomials](https://en.wikipedia.org/wiki/Conway_polynomial_(finite_fields) "Conway polynomial (finite fields)") can be used to construct an explicit algebraic closure of ${\displaystyle \mathbb {F} _{p}}.$

For ${\displaystyle n\geq 1},$ let ${\displaystyle \mathbb {F} _{p^{n}}}$ be the set of roots of ${\displaystyle x^{p^{n}}-x}$ in ${\displaystyle {\overline {\mathbb {F} }}_{p}};$ it is the unique degree n extension of ${\displaystyle \mathbb {F} _{p}}$ contained in ${\displaystyle {\overline {\mathbb {F} }}_{p}}.$ Any finite field of characteristic p is isomorphic to ${\displaystyle \mathbb {F} _{p^{n}}}$ for some ${\displaystyle n\geq 1}.$

Any algebraic extension is the union of its finite subextensions, so

$$
{\displaystyle {\overline {\mathbb {F} }}_{p}=\bigcup _{n\geq 1}\mathbb {F} _{p^{n}}.}
$$

 One has ${\displaystyle \mathbb {F} _{p^{m}}\subseteq \mathbb {F} _{p^{n}}}$ if and only if ${\displaystyle m|n},$ so this union may also be viewed as a [direct limit](https://en.wikipedia.org/wiki/Direct_limit "Direct limit") of fields indexed by the set of positive integers [partially ordered](https://en.wikipedia.org/wiki/Partially_ordered_set "Partially ordered set") by divisibility.

An algebraic closure of a field serves also as an algebraic closure of any finite subextension, so ${\displaystyle {\overline {\mathbb {F} }}_{p}}$ is also an algebraic closure of ${\displaystyle \mathbb {F} _{p^{n}}}$ for each ${\displaystyle n\geq 1}.$ The extension ${\displaystyle \mathbb {F} _{p^{n}}/\mathbb {F} _{p}}$ is normal (even Galois, even cyclic), so it is preserved by any element of the Galois group ${\displaystyle \operatorname {Gal} ({\overline {\mathbb {F} }}_{p}/\mathbb {F} _{p})}.$

## Applications

In [cryptography](https://en.wikipedia.org/wiki/Cryptography "Cryptography"), the difficulty of the [discrete logarithm problem](https://en.wikipedia.org/wiki/Discrete_logarithm_problem "Discrete logarithm problem") in a finite field or in an [elliptic curve](https://en.wikipedia.org/wiki/Elliptic_curve "Elliptic curve") over a finite field is the basis of several widely used protocols, such as the [Diffie–Hellman](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman "Diffie–Hellman") protocol. For example, in 2014, a secure internet connection to Wikipedia involved the elliptic curve Diffie–Hellman protocol ([ECDHE](https://en.wikipedia.org/wiki/ECDHE "ECDHE")) over a large finite field.[^8] In [coding theory](https://en.wikipedia.org/wiki/Coding_theory "Coding theory"), many codes are constructed as [subspaces](https://en.wikipedia.org/wiki/Linear_subspace "Linear subspace") of [vector spaces](https://en.wikipedia.org/wiki/Vector_space "Vector space") over finite fields.

Finite fields are used by many [error correction codes](https://en.wikipedia.org/wiki/Error_correction_code "Error correction code"), such as [Reed–Solomon error correction code](https://en.wikipedia.org/wiki/Reed%E2%80%93Solomon_error_correction "Reed–Solomon error correction") or [BCH code](https://en.wikipedia.org/wiki/BCH_code "BCH code"). The finite field almost always has characteristic of 2, since computer data is stored in binary. For example, a byte of data can be interpreted as an element of GF(2 <sup>8</sup>). One exception is [PDF417](https://en.wikipedia.org/wiki/PDF417 "PDF417") bar code, which is GF(929). Some CPUs have special instructions that can be useful for finite fields of characteristic 2, generally variations of [carry-less product](https://en.wikipedia.org/wiki/Carry-less_product "Carry-less product").

Finite fields are widely used in [number theory](https://en.wikipedia.org/wiki/Number_theory "Number theory"), as many problems over the integers may be solved by reducing them [modulo](https://en.wikipedia.org/wiki/Modular_arithmetic "Modular arithmetic") one or several [prime numbers](https://en.wikipedia.org/wiki/Prime_number "Prime number"). For example, the fastest known algorithms for [polynomial factorization](https://en.wikipedia.org/wiki/Polynomial_factorization "Polynomial factorization") and [linear algebra](https://en.wikipedia.org/wiki/Linear_algebra "Linear algebra") over the field of [rational numbers](https://en.wikipedia.org/wiki/Rational_number "Rational number") proceed by reduction modulo one or several primes, and then reconstruction of the solution by using [Chinese remainder theorem](https://en.wikipedia.org/wiki/Chinese_remainder_theorem "Chinese remainder theorem"), [Hensel lifting](https://en.wikipedia.org/wiki/Hensel_lifting "Hensel lifting") or the [LLL algorithm](https://en.wikipedia.org/wiki/LLL_algorithm "LLL algorithm").

Similarly many theoretical problems in number theory can be solved by considering their reductions modulo some or all prime numbers. See, for example, *[Hasse principle](https://en.wikipedia.org/wiki/Hasse_principle "Hasse principle")*. Many recent developments of [algebraic geometry](https://en.wikipedia.org/wiki/Algebraic_geometry "Algebraic geometry") were motivated by the need to enlarge the power of these modular methods. [Wiles' proof of Fermat's Last Theorem](https://en.wikipedia.org/wiki/Wiles'_proof_of_Fermat's_Last_Theorem "Wiles' proof of Fermat's Last Theorem") is an example of a deep result involving many mathematical tools, including finite fields.

The [Weil conjectures](https://en.wikipedia.org/wiki/Weil_conjectures "Weil conjectures") concern the number of points on [algebraic varieties](https://en.wikipedia.org/wiki/Algebraic_variety "Algebraic variety") over finite fields and the theory has many applications including [exponential](https://en.wikipedia.org/wiki/Exponential_sum "Exponential sum") and [character sum](https://en.wikipedia.org/wiki/Character_sum "Character sum") estimates.

Finite fields have widespread application in [combinatorics](https://en.wikipedia.org/wiki/Combinatorics "Combinatorics"), two well known examples being the definition of [Paley Graphs](https://en.wikipedia.org/wiki/Paley_graph "Paley graph") and the related construction for [Hadamard Matrices](https://en.wikipedia.org/wiki/Paley_construction "Paley construction"). In [arithmetic combinatorics](https://en.wikipedia.org/wiki/Arithmetic_combinatorics "Arithmetic combinatorics") finite fields [^9] and finite field models [^10] [^11] are used extensively, such as in [Szemerédi's theorem](https://en.wikipedia.org/wiki/Szemer%C3%A9di's_theorem "Szemerédi's theorem") on arithmetic progressions.

## Generalizations

If one weakens the field axioms by dropping [commutativity](https://en.wikipedia.org/wiki/Commutative_property "Commutative property") of multiplication, and even relaxing [associativity](https://en.wikipedia.org/wiki/Associativity "Associativity") to [alternativity](https://en.wikipedia.org/wiki/Alternativity "Alternativity"), one gets no new finite structures:

- [Wedderburn's little theorem](https://en.wikipedia.org/wiki/Wedderburn's_little_theorem "Wedderburn's little theorem") states that all finite [division rings](https://en.wikipedia.org/wiki/Division_ring "Division ring") are commutative, and hence are finite fields.[^1]
- The [Artin–Zorn theorem](https://en.wikipedia.org/wiki/Artin%E2%80%93Zorn_theorem "Artin–Zorn theorem") states that all [alternative division rings](https://en.wikipedia.org/wiki/Alternative_division_ring "Alternative division ring") are finite fields.[^12]

[^1]: Dummit, David Steven; Foote, Richard M. (2004). *Abstract algebra* (3rd ed.). Hoboken, NJ: Wiley. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-471-43334-7](https://en.wikipedia.org/wiki/Special:BookSources/978-0-471-43334-7 "Special:BookSources/978-0-471-43334-7").

[^2]: [Moore, E. H.](https://en.wikipedia.org/wiki/E._H._Moore "E. H. Moore") (1896), "A doubly-infinite system of simple groups", in E. H. Moore; et al. (eds.), *Mathematical Papers Read at the International Mathematics Congress Held in Connection with the World's Columbian Exposition*, Macmillan & Co., pp. 208–242

[^3]: This latter notation was introduced by [E. H. Moore](https://en.wikipedia.org/wiki/E._H._Moore "E. H. Moore") in an address given in 1893 at the International Mathematical Congress held in Chicago [Mullen & Panario 2013](#CITEREFMullenPanario2013), p. 10.

[^4]: Aluffi, Paolo (2009). *Algebra: Chapter 0*. American Mathematical Society. p. 439. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-8218-4781-7](https://en.wikipedia.org/wiki/Special:BookSources/978-0-8218-4781-7 "Special:BookSources/978-0-8218-4781-7").

[^5]: Xiang-dong Hou (2018), *Lectures on Finite Fields*, Graduate Studies in Mathematics, Providence, Rhode Island: [American Mathematical Society](https://en.wikipedia.org/wiki/American_Mathematical_Society "American Mathematical Society"), p. 2

[^6]: [*Recommended Elliptic Curves for Government Use*](http://csrc.nist.gov/groups/ST/toolkit/documents/dss/NISTReCur.pdf) (PDF), [National Institute of Standards and Technology](https://en.wikipedia.org/wiki/National_Institute_of_Standards_and_Technology "National Institute of Standards and Technology"), July 1999, p. 3, [archived](https://web.archive.org/web/20080719074906/http://csrc.nist.gov/groups/ST/toolkit/documents/dss/NISTReCur.pdf) (PDF) from the original on 2008-07-19

[^7]: [Jacobson 2009](#CITEREFJacobson2009), §4.13

[^8]: On most browsers, this can be verified by looking at the security information available by clicking on the locker displayed near the URL. In 2025, the [digital certificate](https://en.wikipedia.org/wiki/Digital_certificate "Digital certificate") of Wikipedia still mention that "elliptic curves" are used for the cryptographic algorithm.

[^9]: Shparlinski, Igor E. (2013), "Additive Combinatorics over Finite Fields: New Results and Applications", *Finite Fields and Their Applications*, DE GRUYTER, pp. 233–272, [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1515/9783110283600.233](https://doi.org/10.1515%2F9783110283600.233), [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [9783110283600](https://en.wikipedia.org/wiki/Special:BookSources/9783110283600 "Special:BookSources/9783110283600")

[^10]: Green, Ben (2005), "Finite field models in additive combinatorics", *Surveys in Combinatorics 2005*, Cambridge University Press, pp. 1–28, [arXiv](https://en.wikipedia.org/wiki/ArXiv_(identifier) "ArXiv (identifier)"):[math/0409420](https://arxiv.org/abs/math/0409420), [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1017/cbo9780511734885.002](https://doi.org/10.1017%2Fcbo9780511734885.002), [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [9780511734885](https://en.wikipedia.org/wiki/Special:BookSources/9780511734885 "Special:BookSources/9780511734885"), [S2CID](https://en.wikipedia.org/wiki/S2CID_(identifier) "S2CID (identifier)") [28297089](https://api.semanticscholar.org/CorpusID:28297089)

[^11]: Wolf, J. (March 2015). ["Finite field models in arithmetic combinatorics – ten years on"](https://doi.org/10.1016%2Fj.ffa.2014.11.003). *Finite Fields and Their Applications*. **32**: 233–274. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1016/j.ffa.2014.11.003](https://doi.org/10.1016%2Fj.ffa.2014.11.003). [hdl](https://en.wikipedia.org/wiki/Hdl_(identifier) "Hdl (identifier)"):[1983/d340f853-0584-49c8-a463-ea16ee51ce0f](https://hdl.handle.net/1983%2Fd340f853-0584-49c8-a463-ea16ee51ce0f). [ISSN](https://en.wikipedia.org/wiki/ISSN_(identifier) "ISSN (identifier)") [1071-5797](https://search.worldcat.org/issn/1071-5797).

[^12]: Shult, Ernest E. (2011). *Points and lines. Characterizing the classical geometries*. Universitext. Berlin: [Springer-Verlag](https://en.wikipedia.org/wiki/Springer-Verlag "Springer-Verlag"). p. 123. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-3-642-15626-7](https://en.wikipedia.org/wiki/Special:BookSources/978-3-642-15626-7 "Special:BookSources/978-3-642-15626-7"). [Zbl](https://en.wikipedia.org/wiki/Zbl_(identifier) "Zbl (identifier)") [1213.51001](https://zbmath.org/?format=complete&q=an:1213.51001).
