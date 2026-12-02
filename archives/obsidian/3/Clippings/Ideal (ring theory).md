---
title: "Ideal (ring theory)"
source: "https://en.wikipedia.org/wiki/Ideal_(ring_theory)"
author:
  - "[[Wikipedia]]"
published: 2001-09-25
created: 2026-08-27
description:
tags:
  - "clippings"
---
{% raw %}

In [mathematics](https://en.wikipedia.org/wiki/Mathematics "Mathematics"), and more specifically in [ring theory](https://en.wikipedia.org/wiki/Ring_theory "Ring theory"), [[ideal]] Addition and subtraction of even numbers preserves evenness, and multiplying an even number by any integer (even or odd) results in an even number; these [closure](https://en.wikipedia.org/wiki/Closure_(mathematics) "Closure (mathematics)") and [absorption](https://en.wikipedia.org/wiki/Absorbing_element "Absorbing element") properties are the defining properties of an ideal. An ideal can be used to construct a [quotient ring](https://en.wikipedia.org/wiki/Quotient_ring "Quotient ring") in a way similar to how, in [group theory](https://en.wikipedia.org/wiki/Group_theory "Group theory"), a [normal subgroup](https://en.wikipedia.org/wiki/Normal_subgroup "Normal subgroup") can be used to construct a [quotient group](https://en.wikipedia.org/wiki/Quotient_group "Quotient group").

Among the integers, the ideals correspond one-for-one with the [non-negative integers](https://en.wikipedia.org/wiki/Non-negative_integer "Non-negative integer"): in this ring, every ideal is a [principal ideal](https://en.wikipedia.org/wiki/Principal_ideal "Principal ideal") consisting of the multiples of a single non-negative number. However, in other rings, the ideals may not correspond directly to the ring elements, and certain properties of integers, when generalized to rings, attach more naturally to the ideals than to the elements of the ring. For instance, the [prime ideals](https://en.wikipedia.org/wiki/Prime_ideal "Prime ideal") of a ring are analogous to [prime numbers](https://en.wikipedia.org/wiki/Prime_number "Prime number"), and the [Chinese remainder theorem](https://en.wikipedia.org/wiki/Chinese_remainder_theorem "Chinese remainder theorem") can be generalized to ideals. There is a version of [unique prime factorization](https://en.wikipedia.org/wiki/Fundamental_theorem_of_arithmetic "Fundamental theorem of arithmetic") for the ideals of a [Dedekind domain](https://en.wikipedia.org/wiki/Dedekind_domain "Dedekind domain") (a type of ring important in [number theory](https://en.wikipedia.org/wiki/Number_theory "Number theory")).

The related, but distinct, concept of an [ideal](https://en.wikipedia.org/wiki/Ideal_(order_theory) "Ideal (order theory)") in [order theory](https://en.wikipedia.org/wiki/Order_theory "Order theory") is derived from the notion of an ideal in ring theory. A [fractional ideal](https://en.wikipedia.org/wiki/Fractional_ideal "Fractional ideal") is a generalization of an ideal, and the usual ideals are sometimes called **integral ideals** for clarity.

## History

[Ernst Kummer](https://en.wikipedia.org/wiki/Ernst_Kummer "Ernst Kummer") invented the concept of [ideal numbers](https://en.wikipedia.org/wiki/Ideal_number "Ideal number") to serve as the "missing" factors in number rings in which unique factorization fails; here the word "ideal" is in the sense of existing in imagination only, in analogy with "ideal" objects in geometry such as points at infinity.[^3] In 1876, [Richard Dedekind](https://en.wikipedia.org/wiki/Richard_Dedekind "Richard Dedekind") replaced Kummer's undefined concept by concrete sets of numbers, sets that he called ideals, in the third edition of [Dirichlet](https://en.wikipedia.org/wiki/Dirichlet "Dirichlet") 's book *[Vorlesungen über Zahlentheorie](https://en.wikipedia.org/wiki/Vorlesungen_%C3%BCber_Zahlentheorie "Vorlesungen über Zahlentheorie")*, to which Dedekind had added many supplements.[^3] [^4] [^5] Later the notion was extended beyond number rings to the setting of polynomial rings and other commutative rings by [David Hilbert](https://en.wikipedia.org/wiki/David_Hilbert "David Hilbert") and especially [Emmy Noether](https://en.wikipedia.org/wiki/Emmy_Noether "Emmy Noether").

## Definitions

Given a [ring](https://en.wikipedia.org/wiki/Ring_(mathematics) "Ring (mathematics)") ${\displaystyle R}$, a **left ideal** is a subset ${\displaystyle I}$ of ${\displaystyle R}$ that is a [subgroup](https://en.wikipedia.org/wiki/Subgroup "Subgroup") of the [additive group](https://en.wikipedia.org/wiki/Additive_group "Additive group") of ${\displaystyle R}$ that is [closed](https://en.wikipedia.org/wiki/Closure_(mathematics) "Closure (mathematics)") under left multiplication by elements of ⁠ ${\displaystyle R}$ ⁠; that is, ${\displaystyle 0\in I}$ and for every ${\displaystyle r\in R}$ and every ⁠ ${\displaystyle x,y\in I}$ ⁠, one has [^6]

- ⁠ ${\displaystyle x+y\in I}$ ⁠
- ⁠ ${\displaystyle -x\in I}$ ⁠
- ⁠ ${\displaystyle rx\in I}$ ⁠.

In other words, a left ideal is a left [submodule](https://en.wikipedia.org/wiki/Submodule "Submodule") of ${\displaystyle R}$, considered as a [left module](https://en.wikipedia.org/wiki/Left_module "Left module") over itself.[^7]

A **right ideal** is defined similarly, with the condition ${\displaystyle rx\in I}$ replaced by ⁠ ${\displaystyle xr\in I}$ ⁠. A **two-sided ideal** is a left ideal that is also a right ideal.

If the ring is [commutative](https://en.wikipedia.org/wiki/Commutative_ring "Commutative ring"), the definitions of left, right, and two-sided ideal coincide, and one talks simply of an **ideal**. In the non-commutative case, "ideal" is often used instead of "two-sided ideal".

Since an ideal ${\displaystyle I}$ is an [abelian subgroup](https://en.wikipedia.org/wiki/Abelian_subgroup "Abelian subgroup"), the relation between ⁠ ${\displaystyle x}$ ⁠ and ⁠ ${\displaystyle y}$ ⁠ defined by

${\displaystyle x-y\in I}$

is an [equivalence relation](https://en.wikipedia.org/wiki/Equivalence_relation "Equivalence relation") on ${\displaystyle R}$, and the set of [equivalence classes](https://en.wikipedia.org/wiki/Equivalence_class "Equivalence class") is an abelian group denoted ⁠ ${\displaystyle R/I}$ ⁠ and called the *[quotient](https://en.wikipedia.org/wiki/Quotient_module "Quotient module")* of ${\displaystyle R}$ by ${\displaystyle I}$.[^8] If ${\displaystyle I}$ is a left or a right ideal, the quotient ⁠ ${\displaystyle R/I}$ ⁠ is a left or right ⁠ ${\displaystyle R}$ ⁠-module, respectively.

If the ideal ${\displaystyle I}$ is two-sided, the quotient ${\displaystyle R/I}$ is a ring,[^9] and the function

${\displaystyle R\to R/I}$

that associates to each element of ${\displaystyle R}$ its equivalence class is a [surjective](https://en.wikipedia.org/wiki/Surjective "Surjective") [ring homomorphism](https://en.wikipedia.org/wiki/Ring_homomorphism "Ring homomorphism") that has the ideal as its [kernel](https://en.wikipedia.org/wiki/Kernel_(algebra) "Kernel (algebra)").[^10] Conversely, the kernel of a ring homomorphism is a two-sided ideal. Therefore, *the two-sided ideals are exactly the kernels of ring homomorphisms.*

### Notes on convention

Some authors do not require a ring to have the multiplicative identity; for these authors, the term "ring" refers to what others call a " [rng](https://en.wikipedia.org/wiki/Rng_(mathematics) "Rng (mathematics)") ". For a rng ${\displaystyle R}$, a **left ideal** ${\displaystyle I}$ is a subrng with the additional property that ${\displaystyle rx}$ is in ${\displaystyle I}$ for every ${\displaystyle r\in R}$ and every ${\displaystyle x\in I}$. (Right and two-sided ideals are defined similarly.) [[ideal]]

The notion of an ideal does not involve associativity; thus, an ideal is also defined for [non-associative rings](https://en.wikipedia.org/wiki/Non-associative_ring "Non-associative ring").

For algebras, we additionally assume that an ideal is a linear subspace. If a ${\displaystyle k}$ -algebra ${\displaystyle A}$ is unital, then any ring-ideal ${\displaystyle I\subseteq A}$ is an algebra-ideal, since ${\displaystyle ax+by=(a1)x+(b1)y\in I}$ when ${\displaystyle x,y\in I}$ and ${\displaystyle a,b\in k}$. For non-unital algebras, there can exist ring-ideals that are not algebra-ideals, for example if ${\displaystyle xy=0}$ for all ${\displaystyle x,y\in A}$, then ring-ideals of ${\displaystyle A}$ are subrings of ${\displaystyle A}$, while algebra-ideals of ${\displaystyle A}$ are linear subspaces of ${\displaystyle A}$.

Traditionally, ideals are denoted using [Fraktur](https://en.wikipedia.org/wiki/Fraktur "Fraktur") lower-case letters, generally the first few letters (${\displaystyle {\mathfrak {a}},{\mathfrak {b}},{\mathfrak {c}}}$, etc.) for generic ideals, ${\displaystyle {\mathfrak {m}}}$ for maximal ideals, and ${\displaystyle {\mathfrak {p}}}$ for prime ideals. In modern texts, capital letters, like ${\displaystyle I}$ or ${\displaystyle J}$ (or ${\displaystyle M}$ and ${\displaystyle P}$ for maximal and prime ideals, respectively) are also commonly used.

## Examples and properties

(For the sake of brevity, some results are stated only for left ideals but are usually also true for right ideals with appropriate notation changes.)

- In a ring *R*, the set *R* itself forms a two-sided ideal of *R* called the **unit ideal**. It is often also denoted by ${\displaystyle (1)}$ since it is precisely the two-sided ideal generated (see below) by the unity ⁠ ${\displaystyle 1_{R}}$ ⁠. Also, the set ${\displaystyle \{0_{R}\}}$ consisting of only the [additive identity](https://en.wikipedia.org/wiki/Additive_identity "Additive identity") 0 <sub><i>R</i></sub> forms a two-sided ideal called the **zero ideal** and is denoted by ⁠ ${\displaystyle (0)}$ ⁠.[^1] Every (left, right or two-sided) ideal contains the zero ideal and is contained in the unit ideal.[^11]
- An (left, right or two-sided) ideal that is not the unit ideal is called a **proper ideal** (as it is a [proper subset](https://en.wikipedia.org/wiki/Proper_subset "Proper subset")).[^12] Note: a left ideal ${\displaystyle {\mathfrak {a}}}$ is proper if and only if it does not contain a unit element, since if ${\displaystyle u\in {\mathfrak {a}}}$ is a unit element, then ${\displaystyle r=(ru^{-1})u\in {\mathfrak {a}}}$ for every ⁠ ${\displaystyle r\in R}$ ⁠. Typically there are plenty of proper ideals. In fact, if *R* is a [skew-field](https://en.wikipedia.org/wiki/Skew-field "Skew-field"), then ${\displaystyle (0),(1)}$ are its only ideals and conversely: that is, a nonzero ring *R* is a skew-field if ${\displaystyle (0),(1)}$ are the only left (or right) ideals. (Proof: if ${\displaystyle x}$ is a nonzero element, then the principal left ideal ${\displaystyle Rx}$ (see below) is nonzero and thus ${\displaystyle Rx=(1)}$; i.e., ${\displaystyle yx=1}$ for some nonzero ⁠ ${\displaystyle y}$ ⁠. Likewise, ${\displaystyle zy=1}$ for some nonzero ${\displaystyle z}$. Then ${\displaystyle z=z(yx)=(zy)x=x}$.)
- The even [integers](https://en.wikipedia.org/wiki/Integer "Integer") form an ideal in the ring ${\displaystyle \mathbb {Z} }$ of all integers, since the sum of any two even integers is even, and the product of any integer with an even integer is also even; this ideal is usually denoted by ⁠ ${\displaystyle 2\mathbb {Z} }$ ⁠. More generally, the set of all integers divisible by a fixed integer ${\displaystyle n}$ is an ideal denoted ⁠ ${\displaystyle n\mathbb {Z} }$ ⁠. In fact, every non-zero ideal of the ring ${\displaystyle \mathbb {Z} }$ is generated by its smallest positive element, as a consequence of [Euclidean division](https://en.wikipedia.org/wiki/Euclidean_division "Euclidean division"), so ${\displaystyle \mathbb {Z} }$ is a [principal ideal domain](https://en.wikipedia.org/wiki/Principal_ideal_domain "Principal ideal domain").[^11]
- The set of all [polynomials](https://en.wikipedia.org/wiki/Polynomial "Polynomial") with real coefficients that are divisible by the polynomial ${\displaystyle x^{2}+1}$ is an ideal in the ring of all real-coefficient polynomials ⁠ ${\displaystyle \mathbb {R} [x]}$ ⁠.
- Take a ring ${\displaystyle R}$ and positive integer ⁠ ${\displaystyle n}$ ⁠. For each ⁠ ${\displaystyle 1\leq i\leq n}$ ⁠, the set of all ${\displaystyle n\times n}$ [matrices](https://en.wikipedia.org/wiki/Matrix_(mathematics) "Matrix (mathematics)") with entries in ${\displaystyle R}$ whose ${\displaystyle i}$ -th row is zero is a right ideal in the ring ${\displaystyle M_{n}(R)}$ of all ${\displaystyle n\times n}$ matrices with entries in ⁠ ${\displaystyle R}$ ⁠. It is not a left ideal. Similarly, for each ⁠ ${\displaystyle 1\leq j\leq n}$ ⁠, the set of all ${\displaystyle n\times n}$ matrices whose ${\displaystyle j}$ -th *column* is zero is a left ideal but not a right ideal.
- The ring ${\displaystyle C(\mathbb {R} )}$ of all [continuous functions](https://en.wikipedia.org/wiki/Continuous_function "Continuous function") ${\displaystyle f}$ from ${\displaystyle \mathbb {R} }$ to ${\displaystyle \mathbb {R} }$ under [pointwise multiplication](https://en.wikipedia.org/wiki/Pointwise_multiplication "Pointwise multiplication") contains the ideal of all continuous functions ${\displaystyle f}$ such that ⁠ ${\displaystyle f(1)=0}$ ⁠.[^13] Another ideal in ${\displaystyle C(\mathbb {R} )}$ is given by those functions that vanish for large enough arguments, i.e. those continuous functions ${\displaystyle f}$ for which there exists a number ${\displaystyle L>0}$ such that ${\displaystyle f(x)=0}$ whenever ⁠ ${\displaystyle \vert x\vert >L}$ ⁠.
- A ring is called a [simple ring](https://en.wikipedia.org/wiki/Simple_ring "Simple ring") if it is nonzero and has no two-sided ideals other than ⁠ ${\displaystyle (0),(1)}$ ⁠. Thus, a skew-field is simple and a simple commutative ring is a field. The [matrix ring](https://en.wikipedia.org/wiki/Matrix_ring "Matrix ring") over a skew-field is a simple ring.
- If ${\displaystyle f:R\to S}$ is a [ring homomorphism](https://en.wikipedia.org/wiki/Ring_homomorphism "Ring homomorphism"), then the kernel ${\displaystyle \ker(f)=f^{-1}(0_{S})}$ is a two-sided ideal of ⁠ ${\displaystyle R}$ ⁠.[^11] By definition, ⁠ ${\displaystyle f(1_{R})=1_{S}}$ ⁠, and thus if ${\displaystyle S}$ is not the [zero ring](https://en.wikipedia.org/wiki/Zero_ring "Zero ring") (so ⁠ ${\displaystyle 1_{S}\neq 0_{S}}$ ⁠), then ${\displaystyle \ker(f)}$ is a proper ideal. More generally, for each left ideal *I* of *S*, the pre-image ${\displaystyle f^{-1}(I)}$ is a left ideal. If *I* is a left ideal of *R*, then ${\displaystyle f(I)}$ is a left ideal of the subring ${\displaystyle f(R)}$ of *S*: unless *f* is surjective, ${\displaystyle f(I)}$ need not be an ideal of *S*; see also [§ Extension and contraction of an ideal](#Extension_and_contraction_of_an_ideal).
- **Ideal correspondence**: Given a surjective ring homomorphism ⁠ ${\displaystyle f:R\to S}$ ⁠, there is a bijective order-preserving correspondence between the left (resp. right, two-sided) ideals of ${\displaystyle R}$ containing the kernel of ${\displaystyle f}$ and the left (resp. right, two-sided) ideals of ${\displaystyle S}$: the correspondence is given by ${\displaystyle I\mapsto f(I)}$ and the pre-image ⁠ ${\displaystyle J\mapsto f^{-1}(J)}$ ⁠. Moreover, for commutative rings, this bijective correspondence restricts to prime ideals, maximal ideals, and radical ideals (see the [Types of ideals](#Types_of_ideals) section for the definitions of these ideals).
- If *M* is a left *R* - [module](https://en.wikipedia.org/wiki/Module_(mathematics) "Module (mathematics)") and ${\displaystyle S\subset M}$ a subset, then the [annihilator](https://en.wikipedia.org/wiki/Annihilator_(ring_theory) "Annihilator (ring theory)") ${\displaystyle \operatorname {Ann} _{R}(S)=\{r\in R\mid rs=0,s\in S\}}$ of *S* is a left ideal. Given ideals ${\displaystyle {\mathfrak {a}},{\mathfrak {b}}}$ of a commutative ring *R*, the *R* -annihilator of ${\displaystyle ({\mathfrak {b}}+{\mathfrak {a}})/{\mathfrak {a}}}$ is an ideal of *R* called the [ideal quotient](https://en.wikipedia.org/wiki/Ideal_quotient "Ideal quotient") of ${\displaystyle {\mathfrak {a}}}$ by ${\displaystyle {\mathfrak {b}}}$ and is denoted by ⁠ ${\displaystyle ({\mathfrak {a}}:{\mathfrak {b}})}$ ⁠; it is an instance of [idealizer](https://en.wikipedia.org/wiki/Idealizer "Idealizer") in commutative algebra.
- Let ${\displaystyle {\mathfrak {a}}_{i},i\in S}$ be an **[ascending chain](https://en.wikipedia.org/wiki/Ascending_chain "Ascending chain") of left ideals** in a ring *R*; i.e., ${\displaystyle S}$ is a totally ordered set and ${\displaystyle {\mathfrak {a}}_{i}\subset {\mathfrak {a}}_{j}}$ for each ⁠ ${\displaystyle i<j}$ ⁠. Then the union ${\displaystyle \textstyle \bigcup _{i\in S}{\mathfrak {a}}_{i}}$ is a left ideal of *R*. (Note: this fact remains true even if *R* is without the unity 1.)
- The above fact together with [Zorn's lemma](https://en.wikipedia.org/wiki/Zorn's_lemma "Zorn's lemma") proves the following: if ${\displaystyle E\subset R}$ is a possibly empty subset and ${\displaystyle {\mathfrak {a}}_{0}\subset R}$ is a left ideal that is disjoint from *E*, then there is an ideal that is maximal among the ideals containing ${\displaystyle {\mathfrak {a}}_{0}}$ and disjoint from *E*. (Again this is still valid if the ring *R* lacks the unity 1.) When ${\displaystyle R\neq 0}$, taking ${\displaystyle {\mathfrak {a}}_{0}=(0)}$ and ⁠ ${\displaystyle E=\{1\}}$ ⁠, in particular, there exists a left ideal that is maximal among proper left ideals (often simply called a maximal left ideal); see [Krull's theorem](https://en.wikipedia.org/wiki/Krull's_theorem "Krull's theorem") for more.
- A left (resp. right, two-sided) ideal generated by a single element *x* is called the principal left (resp. right, two-sided) ideal generated by *x* and is denoted by ${\displaystyle Rx}$ (resp. ⁠ ${\displaystyle xR,RxR}$ ⁠). The principal two-sided ideal ${\displaystyle RxR}$ is often also denoted by ⁠ ${\displaystyle (x)}$ ⁠ or ${\displaystyle \langle x\rangle }$.
- An arbitrary union of ideals need not be an ideal, but the following is still true: given a possibly empty subset *X* of *R*, there is the smallest left ideal containing *X*, called the left ideal generated by *X* and is denoted by ⁠ ${\displaystyle RX}$ ⁠. Such an ideal exists since it is the intersection of all left ideals containing *X*. Equivalently, ${\displaystyle RX}$ is the set of all the [(finite) left *R* -linear combinations](https://en.wikipedia.org/wiki/Linear_combinations "Linear combinations") of elements of *X* over *R*:
	$$
	{\displaystyle RX=\{r_{1}x_{1}+\dots +r_{n}x_{n}\mid n\in \mathbb {N} ,r_{i}\in R,x_{i}\in X\}}
	$$

	 (since such a span is the smallest left ideal containing *X*.) [^2] A right (resp. two-sided) ideal generated by *X* is defined in the similar way. For "two-sided", one has to use linear combinations from both sides; i.e.,

	$$
	{\displaystyle RXR=\{r_{1}x_{1}s_{1}+\dots +r_{n}x_{n}s_{n}\mid n\in \mathbb {N} ,r_{i}\in R,s_{i}\in R,x_{i}\in X\}.}
	$$

	 If ${\displaystyle X=\{x_{1},\dots ,x_{n}\}}$ is a [finite set](https://en.wikipedia.org/wiki/Finite_set "Finite set"), then ${\displaystyle RXR}$ is also written as ⁠ ${\displaystyle (x_{1},\dots ,x_{n})}$ ⁠ or ${\displaystyle \langle x_{1},...,x_{n}\rangle }$. More generally, the two-sided ideal generated by a (finite or infinite) set of indexed ring elements ${\displaystyle X=\{x_{i}\}_{i\in I}}$ is denoted ${\displaystyle (X)=(x_{i})_{i\in I}}$ or ${\displaystyle \langle X\rangle =\langle x_{i}\rangle _{i\in I}}$.

- There is a bijective correspondence between ideals and [congruence relations](https://en.wikipedia.org/wiki/Congruence_relation "Congruence relation") (equivalence relations that respect the ring structure) on the ring: Given an ideal ${\displaystyle I}$ of a ring ⁠ ${\displaystyle R}$ ⁠, let ${\displaystyle x\sim y}$ if ⁠ ${\displaystyle x-y\in I}$ ⁠. Then ${\displaystyle \sim }$ is a congruence relation on ⁠ ${\displaystyle R}$ ⁠. Conversely, given a congruence relation ${\displaystyle \sim }$ on ⁠ ${\displaystyle R}$ ⁠, let ⁠ ${\displaystyle I=\{x\in R:x\sim 0\}}$ ⁠. Then ${\displaystyle I}$ is an ideal of ⁠ ${\displaystyle R}$ ⁠.

## Types of ideals

*To simplify the description all rings are assumed to be commutative. The non-commutative case is discussed in detail in the respective articles.*

Ideals are important because they appear as kernels of ring homomorphisms and allow one to define [factor rings](https://en.wikipedia.org/wiki/Factor_ring "Factor ring"). Different types of ideals are studied because they can be used to construct different types of factor rings.

- **[Maximal ideal](https://en.wikipedia.org/wiki/Maximal_ideal "Maximal ideal")**: A proper ideal I is called a **maximal ideal** if there exists no other proper ideal *J* with I a proper subset of *J*. The factor ring of a maximal ideal is a [simple ring](https://en.wikipedia.org/wiki/Simple_ring "Simple ring") in general and is a [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)") for commutative rings.[^14]
- **[Minimal ideal](https://en.wikipedia.org/wiki/Minimal_ideal "Minimal ideal")**: A nonzero ideal is called minimal if it contains no other nonzero ideal.
- **Zero ideal**: the ideal ${\displaystyle \{0\}}$.[^15]
- [[ideal]][^11]
- **[Prime ideal](https://en.wikipedia.org/wiki/Prime_ideal "Prime ideal")**: A proper ideal ${\displaystyle I}$ is called a **prime ideal** if for any ${\displaystyle a}$ and ${\displaystyle b}$ in ⁠ ${\displaystyle R}$ ⁠, if ${\displaystyle ab}$ is in ⁠ ${\displaystyle I}$ ⁠, then at least one of ${\displaystyle a}$ and ${\displaystyle b}$ is in ⁠ ${\displaystyle I}$ ⁠. The factor ring of a prime ideal is a [prime ring](https://en.wikipedia.org/wiki/Prime_ring "Prime ring") in general and is an [integral domain](https://en.wikipedia.org/wiki/Integral_domain "Integral domain") for commutative rings.[^16]
- **[Radical ideal](https://en.wikipedia.org/wiki/Radical_of_an_ideal "Radical of an ideal")** or [semiprime ideal](https://en.wikipedia.org/wiki/Semiprime_ideal "Semiprime ideal"): A proper ideal I is called **radical** or **semiprime** if for any *a* in ${\displaystyle R}$, if *a* <sup><i>n</i></sup> is in I for some *n*, then *a* is in I. The factor ring of a radical ideal is a [semiprime ring](https://en.wikipedia.org/wiki/Semiprime_ring "Semiprime ring") for general rings, and is a [reduced ring](https://en.wikipedia.org/wiki/Reduced_ring "Reduced ring") for commutative rings.
- **[Primary ideal](https://en.wikipedia.org/wiki/Primary_ideal "Primary ideal")**: An ideal I is called a **primary ideal** if for all *a* and *b* in *R*, if *ab* is in I, then at least one of *a* and *b* <sup><i>n</i></sup> is in I for some [natural number](https://en.wikipedia.org/wiki/Natural_number "Natural number") *n*. Every prime ideal is primary, but not conversely. A semiprime primary ideal is prime.
- **[Principal ideal](https://en.wikipedia.org/wiki/Principal_ideal "Principal ideal")**: An ideal generated by *one* element.[^17]
- **Finitely generated ideal**: This type of ideal is [finitely generated](https://en.wikipedia.org/wiki/Finitely_generated_module "Finitely generated module") as a module.
- **[Primitive ideal](https://en.wikipedia.org/wiki/Primitive_ideal "Primitive ideal")**: A left primitive ideal is the [annihilator](https://en.wikipedia.org/wiki/Annihilator_(ring_theory) "Annihilator (ring theory)") of a [simple](https://en.wikipedia.org/wiki/Simple_module "Simple module") left [module](https://en.wikipedia.org/wiki/Module_(mathematics) "Module (mathematics)").
- **[Irreducible ideal](https://en.wikipedia.org/wiki/Irreducible_ideal "Irreducible ideal")**: An ideal is said to be irreducible if it cannot be written as an intersection of ideals that properly contain it.
- **Comaximal ideals**: Two ideals I, J are said to be **comaximal** if ${\displaystyle x+y=1}$ for some ${\displaystyle x\in I}$ and ⁠ ${\displaystyle y\in J}$ ⁠.
- **[Regular ideal](https://en.wikipedia.org/wiki/Regular_ideal "Regular ideal")**: This term has multiple uses. See the article for a list.
- **[Nil ideal](https://en.wikipedia.org/wiki/Nil_ideal "Nil ideal")**: An ideal is a nil ideal if each of its elements is nilpotent.
- **[Nilpotent ideal](https://en.wikipedia.org/wiki/Nilpotent_ideal "Nilpotent ideal")**: Some power of it is zero.
- **[Parameter ideal](https://en.wikipedia.org/wiki/Parameter_ideal "Parameter ideal")**: an ideal generated by a [system of parameters](https://en.wikipedia.org/wiki/System_of_parameters "System of parameters").
- **[Perfect ideal](https://en.wikipedia.org/wiki/Perfect_ideal "Perfect ideal")**: A proper ideal I in a Noetherian ring ${\displaystyle R}$ is called a **perfect ideal** if its [grade](https://en.wikipedia.org/wiki/Grade_(ring_theory) "Grade (ring theory)") equals the [projective dimension](https://en.wikipedia.org/wiki/Projective_dimension "Projective dimension") of the associated quotient ring,[^18] ⁠ ${\displaystyle {\textrm {grade}}(I)={\textrm {proj}}\dim(R/I)}$ ⁠. A perfect ideal is [unmixed](https://en.wikipedia.org/wiki/Unmixed_ideal "Unmixed ideal").
- **[Unmixed ideal](https://en.wikipedia.org/wiki/Cohen%E2%80%93Macaulay_ring#unmixed "Cohen–Macaulay ring")**: A proper ideal I in a Noetherian ring ${\displaystyle R}$ is called an **unmixed ideal** (in height) if the height of I is equal to the height of every [associated prime](https://en.wikipedia.org/wiki/Associated_prime "Associated prime") *P* of ${\displaystyle R/I}$. (This is stronger than saying that ${\displaystyle R/I}$ is [equidimensional](https://en.wikipedia.org/wiki/Equidimensionality "Equidimensionality"). See also [equidimensional ring](https://en.wikipedia.org/wiki/Minimal_prime_ideal#Equidimensional_ring "Minimal prime ideal").

Two other important terms using "ideal" are not always ideals of their ring. See their respective articles for details:

- **[Fractional ideal](https://en.wikipedia.org/wiki/Fractional_ideal "Fractional ideal")**: This is usually defined when ${\displaystyle R}$ is a commutative domain with [quotient field](https://en.wikipedia.org/wiki/Quotient_field "Quotient field") ${\displaystyle K}$. Despite their names, fractional ideals are not necessarily ideals. A fractional ideal of ${\displaystyle R}$ is an ${\displaystyle R}$ -submodule ⁠ ${\displaystyle I}$ ⁠ of ${\displaystyle K}$ for which there exists a non-zero ${\displaystyle r\in R}$ such that ${\displaystyle rI\subseteq R}$. If the fractional ideal is contained entirely in ${\displaystyle R}$, then it is truly an ideal of ${\displaystyle R}$.
- **[Invertible ideal](https://en.wikipedia.org/wiki/Invertible_ideal "Invertible ideal")**: Usually an invertible ideal *A* is defined as a fractional ideal for which there is another fractional ideal *B* such that *AB* = *BA* = *R*. Some authors may also apply "invertible ideal" to ordinary ring ideals *A* and *B* with *AB* = *BA* = *R* in rings other than domains.

## Ideal operations

The sum and product of ideals are defined as follows. For ${\displaystyle {\mathfrak {a}}}$ and ⁠ ${\displaystyle {\mathfrak {b}}}$ ⁠, left (resp. right) ideals of a ring *R*, their sum is

${\displaystyle {\mathfrak {a}}+{\mathfrak {b}}:=\{a+b\mid a\in {\mathfrak {a}}{\mbox{ and }}b\in {\mathfrak {b}}\},}$

which is a left (resp. right) ideal, and, if ${\displaystyle {\mathfrak {a}},{\mathfrak {b}}}$ are two-sided,

${\displaystyle {\mathfrak {a}}{\mathfrak {b}}:=\{a_{1}b_{1}+\dots +a_{n}b_{n}\mid a_{i}\in {\mathfrak {a}}{\mbox{ and }}b_{i}\in {\mathfrak {b}},i=1,2,\dots ,n;{\mbox{ for }}n=1,2,\dots \},}$

i.e. the product is the ideal generated by all products of the form *ab* with *a* in ${\displaystyle {\mathfrak {a}}}$ and *b* in ⁠ ${\displaystyle {\mathfrak {b}}}$ ⁠.

Note ${\displaystyle {\mathfrak {a}}+{\mathfrak {b}}}$ is the smallest left (resp. right) ideal containing both ${\displaystyle {\mathfrak {a}}}$ and ${\displaystyle {\mathfrak {b}}}$ (or the union ⁠ ${\displaystyle {\mathfrak {a}}\cup {\mathfrak {b}}}$ ⁠), while the product ${\displaystyle {\mathfrak {a}}{\mathfrak {b}}}$ is contained in the intersection of ${\displaystyle {\mathfrak {a}}}$ and ⁠ ${\displaystyle {\mathfrak {b}}}$ ⁠.

The distributive law holds for two-sided ideals ⁠ ${\displaystyle {\mathfrak {a}},{\mathfrak {b}},{\mathfrak {c}}}$ ⁠,

- ⁠ ${\displaystyle {\mathfrak {a}}({\mathfrak {b}}+{\mathfrak {c}})={\mathfrak {a}}{\mathfrak {b}}+{\mathfrak {a}}{\mathfrak {c}}}$ ⁠,
- ⁠ ${\displaystyle ({\mathfrak {a}}+{\mathfrak {b}}){\mathfrak {c}}={\mathfrak {a}}{\mathfrak {c}}+{\mathfrak {b}}{\mathfrak {c}}}$ ⁠.

If a product is replaced by an intersection, a partial distributive law holds:

${\displaystyle {\mathfrak {a}}\cap ({\mathfrak {b}}+{\mathfrak {c}})\supset {\mathfrak {a}}\cap {\mathfrak {b}}+{\mathfrak {a}}\cap {\mathfrak {c}}}$

where the equality holds if ${\displaystyle {\mathfrak {a}}}$ contains ${\displaystyle {\mathfrak {b}}}$ or ${\displaystyle {\mathfrak {c}}}$.

**Remark**: The sum and the intersection of ideals is again an ideal; with these two operations as join and meet, the set of all ideals of a given ring forms a [complete](https://en.wikipedia.org/wiki/Complete_lattice "Complete lattice") [modular lattice](https://en.wikipedia.org/wiki/Modular_lattice "Modular lattice"). The lattice is not, in general, a [distributive lattice](https://en.wikipedia.org/wiki/Distributive_lattice "Distributive lattice"). The three operations of intersection, sum (or join), and product make the set of ideals of a commutative ring into a [quantale](https://en.wikipedia.org/wiki/Quantale "Quantale").

If ${\displaystyle {\mathfrak {a}},{\mathfrak {b}}}$ are ideals of a commutative ring *R*, then ${\displaystyle {\mathfrak {a}}\cap {\mathfrak {b}}={\mathfrak {a}}{\mathfrak {b}}}$ in the following two cases (at least)

- ${\displaystyle {\mathfrak {a}}+{\mathfrak {b}}=(1)}$
- ${\displaystyle {\mathfrak {a}}}$ is generated by elements that form a [regular sequence](https://en.wikipedia.org/wiki/Regular_sequence "Regular sequence") modulo ⁠ ${\displaystyle {\mathfrak {b}}}$ ⁠.

(More generally, the difference between a product and an intersection of ideals is measured by the [Tor functor](https://en.wikipedia.org/wiki/Tor_functor "Tor functor"): ⁠ ${\displaystyle \operatorname {Tor} _{1}^{R}(R/{\mathfrak {a}},R/{\mathfrak {b}})=({\mathfrak {a}}\cap {\mathfrak {b}})/{\mathfrak {a}}{\mathfrak {b}}}$ ⁠.[^19])

An integral domain is called a [Dedekind domain](https://en.wikipedia.org/wiki/Dedekind_domain "Dedekind domain") if for each pair of ideals ${\displaystyle {\mathfrak {a}}\subset {\mathfrak {b}}}$, there is an ideal ${\displaystyle {\mathfrak {c}}}$ such that ⁠ ${\displaystyle {\mathfrak {\mathfrak {a}}}={\mathfrak {b}}{\mathfrak {c}}}$ ⁠.[^20] It can then be shown that every nonzero ideal of a Dedekind domain can be uniquely written as a product of maximal ideals, a generalization of the [fundamental theorem of arithmetic](https://en.wikipedia.org/wiki/Fundamental_theorem_of_arithmetic "Fundamental theorem of arithmetic").

## Examples of ideal operations

In ${\displaystyle \mathbb {Z} }$ we have

${\displaystyle (n)\cap (m)=\operatorname {lcm} (n,m)\mathbb {Z} }$

since ${\displaystyle (n)\cap (m)}$ is the set of integers that are divisible by both ${\displaystyle n}$ and ⁠ ${\displaystyle m}$ ⁠.

Let ${\displaystyle R=\mathbb {C} [x,y,z,w]}$ and let ⁠ ${\displaystyle {\mathfrak {a}}=(z,w),{\mathfrak {b}}=(x+z,y+w),{\mathfrak {c}}=(x+z,w)}$ ⁠. Then,

- ${\displaystyle {\mathfrak {a}}+{\mathfrak {b}}=(z,w,x+z,y+w)=(x,y,z,w)}$ and ${\displaystyle {\mathfrak {a}}+{\mathfrak {c}}=(z,w,x)}$
- ${\displaystyle {\mathfrak {a}}{\mathfrak {b}}=(z(x+z),z(y+w),w(x+z),w(y+w))=(z^{2}+xz,zy+wz,wx+wz,wy+w^{2})}$
- ${\displaystyle {\mathfrak {a}}{\mathfrak {c}}=(xz+z^{2},zw,xw+zw,w^{2})}$
- ${\displaystyle {\mathfrak {a}}\cap {\mathfrak {b}}={\mathfrak {a}}{\mathfrak {b}}}$ while ${\displaystyle {\mathfrak {a}}\cap {\mathfrak {c}}=(w,xz+z^{2})\neq {\mathfrak {a}}{\mathfrak {c}}}$

In the first computation, we see the general pattern for taking the sum of two finitely generated ideals, it is the ideal generated by the union of their generators. In the last three we observe that products and intersections agree whenever the two ideals intersect in the zero ideal. These computations can be checked using [Macaulay2](https://en.wikipedia.org/wiki/Macaulay2 "Macaulay2").[^21] [^22] [^23]

## Radical of a ring

Ideals appear naturally in the study of modules, especially in the form of a radical.

*For simplicity, we work with commutative rings but, with some changes, the results are also true for non-commutative rings.*

Let *R* be a commutative ring. By definition, a [primitive ideal](https://en.wikipedia.org/wiki/Primitive_ideal "Primitive ideal") of *R* is the annihilator of a (nonzero) [simple *R* -module](https://en.wikipedia.org/wiki/Simple_module "Simple module"). The [Jacobson radical](https://en.wikipedia.org/wiki/Jacobson_radical "Jacobson radical") ${\displaystyle J=\operatorname {Jac} (R)}$ of *R* is the intersection of all primitive ideals. Equivalently,

${\displaystyle J=\bigcap _{{\mathfrak {m}}{\text{ maximal ideals}}}{\mathfrak {m}}.}$

Indeed, if ${\displaystyle M}$ is a simple module and *x* is a nonzero element in *M*, then ${\displaystyle Rx=M}$ and ${\displaystyle R/\operatorname {Ann} (M)=R/\operatorname {Ann} (x)\simeq M}$, meaning ${\displaystyle \operatorname {Ann} (M)}$ is a maximal ideal. Conversely, if ${\displaystyle {\mathfrak {m}}}$ is a maximal ideal, then ${\displaystyle {\mathfrak {m}}}$ is the annihilator of the simple *R* -module ⁠ ${\displaystyle R/{\mathfrak {m}}}$ ⁠. There is also another characterization (the proof is not hard):

${\displaystyle J=\{x\in R\mid 1-yx\,{\text{ is a unit element for every }}y\in R\}.}$

For a not-necessarily-commutative ring, it is a general fact that ${\displaystyle 1-yx}$ is a [unit element](https://en.wikipedia.org/wiki/Unit_element "Unit element") if and only if ${\displaystyle 1-xy}$ is (see the link) and so this last characterization shows that the radical can be defined both in terms of left and right primitive ideals.

The following simple but important fact ([Nakayama's lemma](https://en.wikipedia.org/wiki/Nakayama's_lemma "Nakayama's lemma")) is built-in to the definition of a Jacobson radical: if *M* is a module such that ⁠ ${\displaystyle JM=M}$ ⁠, then *M* does not admit a [maximal submodule](https://en.wikipedia.org/wiki/Maximal_submodule "Maximal submodule"), since if there is a maximal submodule ⁠ ${\displaystyle L\subsetneq M}$ ⁠, ${\displaystyle J\cdot (M/L)=0}$ and so ⁠ ${\displaystyle M=JM\subset L\subsetneq M}$ ⁠, a contradiction. Since a nonzero [finitely generated module](https://en.wikipedia.org/wiki/Finitely_generated_module "Finitely generated module") admits a maximal submodule, in particular, one has:

If ${\displaystyle JM=M}$ and *M* is finitely generated, then ⁠ ${\displaystyle M=0}$ ⁠.

A maximal ideal is a prime ideal and so one has

${\displaystyle \operatorname {nil} (R)=\bigcap _{{\mathfrak {p}}{\text{ prime ideals }}}{\mathfrak {p}}\subset \operatorname {Jac} (R)}$

where the intersection on the left is called the [nilradical](https://en.wikipedia.org/wiki/Nilradical_of_a_ring "Nilradical of a ring") of *R*. As it turns out, ${\displaystyle \operatorname {nil} (R)}$ is also the set of [nilpotent elements](https://en.wikipedia.org/wiki/Nilpotent_element "Nilpotent element") of *R*.

If *R* is an [Artinian ring](https://en.wikipedia.org/wiki/Artinian_ring "Artinian ring"), then ${\displaystyle \operatorname {Jac} (R)}$ is nilpotent and ⁠ ${\displaystyle \operatorname {nil} (R)=\operatorname {Jac} (R)}$ ⁠. (Proof: first note the DCC implies ${\displaystyle J^{n}=J^{n+1}}$ for some *n*. If (DCC) ${\displaystyle {\mathfrak {a}}\supsetneq \operatorname {Ann} (J^{n})}$ is an ideal properly minimal over the latter, then ${\displaystyle J\cdot ({\mathfrak {a}}/\operatorname {Ann} (J^{n}))=0}$. That is, ⁠ ${\displaystyle J^{n}{\mathfrak {a}}=J^{n+1}{\mathfrak {a}}=0}$ ⁠, a contradiction.)

## Extension and contraction of an ideal

Let ${\displaystyle A}$ and ${\displaystyle B}$ be two [commutative rings](https://en.wikipedia.org/wiki/Commutative_ring "Commutative ring"), and let ${\displaystyle f:A\to B}$ be a [ring homomorphism](https://en.wikipedia.org/wiki/Ring_homomorphism "Ring homomorphism"). If ${\displaystyle {\mathfrak {a}}}$ is an ideal in ${\displaystyle A}$, then ${\displaystyle f({\mathfrak {a}})}$ need not be an ideal in ${\displaystyle B}$ (e.g. take ${\displaystyle f}$ to be the [inclusion](https://en.wikipedia.org/wiki/Inclusion_map "Inclusion map") of the ring of integers ${\displaystyle \mathbb {Z} }$ into the field of rationals ${\displaystyle \mathbb {Q} }$). The **extension** ${\displaystyle {\mathfrak {a}}^{e}}$ of ${\displaystyle {\mathfrak {a}}}$ in ${\displaystyle B}$ is defined to be the ideal in ${\displaystyle B}$ generated by ⁠ ${\displaystyle f({\mathfrak {a}})}$ ⁠. Explicitly,

${\displaystyle {\mathfrak {a}}^{e}=f({\mathfrak {a}})B={\Big \{}\sum y_{i}f(x_{i}):x_{i}\in {\mathfrak {a}},y_{i}\in B{\Big \}}.}$

By abuse of notation, ${\displaystyle {\mathfrak {a}}B}$ is another common notation for this ideal extension.

If ${\displaystyle {\mathfrak {b}}}$ is an ideal of ${\displaystyle B}$, then ${\displaystyle f^{-1}({\mathfrak {b}})}$ is always an ideal of ${\displaystyle A}$, called the **contraction** ${\displaystyle {\mathfrak {b}}^{c}}$ of ${\displaystyle {\mathfrak {b}}}$ to ${\displaystyle A}$.

Assuming ${\displaystyle f:A\to B}$ is a ring homomorphism, ${\displaystyle {\mathfrak {a}}}$ is an ideal in ${\displaystyle A}$, ${\displaystyle {\mathfrak {b}}}$ is an ideal in ${\displaystyle B}$, then:

- ${\displaystyle {\mathfrak {b}}}$ is prime in ${\displaystyle B}$ ${\displaystyle \Rightarrow }$ ${\displaystyle {\mathfrak {b}}^{c}}$ is prime in ${\displaystyle A}$,
- ${\displaystyle {\mathfrak {a}}^{ec}\supseteq {\mathfrak {a}},}$
- ${\displaystyle {\mathfrak {b}}^{ce}\subseteq {\mathfrak {b}}.}$

It is false, in general, that ${\displaystyle {\mathfrak {a}}}$ being prime (or maximal) in ${\displaystyle A}$ implies that ${\displaystyle {\mathfrak {a}}^{e}}$ is prime (or maximal) in ${\displaystyle B}$. Many classic examples of this stem from algebraic number theory. For example, consider the [embedding](https://en.wikipedia.org/wiki/Embedding "Embedding") ${\displaystyle \mathbb {Z} \to \mathbb {Z} \left\lbrack i\right\rbrack .}$ In ${\displaystyle B=\mathbb {Z} \left\lbrack i\right\rbrack }$, the element 2 factors as ${\displaystyle 2=(1+i)(1-i)}$ where (one can show) neither of ${\displaystyle 1+i,1-i}$ are units in ${\displaystyle B}$. So ${\displaystyle (2)^{e}}$ is not prime in ${\displaystyle B}$ (and therefore not maximal, as well). Indeed, ${\displaystyle (1\pm i)^{2}=\pm 2i}$ shows that ⁠ ${\displaystyle (1+i)=((1-i)-(1-i)^{2})}$ ⁠, ⁠ ${\displaystyle (1-i)=((1+i)-(1+i)^{2})}$ ⁠, and therefore ⁠ ${\displaystyle (2)^{e}=(1+i)^{2}}$ ⁠.

On the other hand, if ${\displaystyle f}$ is [surjective](https://en.wikipedia.org/wiki/Surjective_function "Surjective function") and [${\displaystyle {\mathfrak {a}}\supseteq \ker f}$](https://en.wikipedia.org/wiki/Kernel_(algebra) "Kernel (algebra)") then:

- ${\displaystyle {\mathfrak {a}}^{ec}={\mathfrak {a}}}$ and ${\displaystyle {\mathfrak {b}}^{ce}={\mathfrak {b}},}$
- ${\displaystyle {\mathfrak {a}}}$ is a [prime ideal](https://en.wikipedia.org/wiki/Prime_ideal "Prime ideal") in ${\displaystyle A}$ ${\displaystyle \Leftrightarrow }$ ${\displaystyle {\mathfrak {a}}^{e}}$ is a prime ideal in ${\displaystyle B}$,
- ${\displaystyle {\mathfrak {a}}}$ is a [maximal ideal](https://en.wikipedia.org/wiki/Maximal_ideal "Maximal ideal") in ${\displaystyle A}$ ${\displaystyle \Leftrightarrow }$ ${\displaystyle {\mathfrak {a}}^{e}}$ is a maximal ideal in ${\displaystyle B}$.

**Remark**: Let ${\displaystyle K}$ be a [field extension](https://en.wikipedia.org/wiki/Field_extension "Field extension") of ${\displaystyle L}$, and let ${\displaystyle B}$ and ${\displaystyle A}$ be the [rings of integers](https://en.wikipedia.org/wiki/Ring_of_integers "Ring of integers") of ${\displaystyle K}$ and ${\displaystyle L}$, respectively. Then ${\displaystyle B}$ is an [integral extension](https://en.wikipedia.org/wiki/Integral_extension "Integral extension") of ${\displaystyle A}$, and we let ${\displaystyle f}$ be the [inclusion map](https://en.wikipedia.org/wiki/Inclusion_map "Inclusion map") from ${\displaystyle A}$ to ${\displaystyle B}$. The behaviour of a [prime ideal](https://en.wikipedia.org/wiki/Prime_ideal "Prime ideal") ${\displaystyle {\mathfrak {a}}={\mathfrak {p}}}$ of ${\displaystyle A}$ under extension is one of the central problems of [algebraic number theory](https://en.wikipedia.org/wiki/Algebraic_number_theory "Algebraic number theory").

The following is sometimes useful:[^24] a prime ideal ${\displaystyle {\mathfrak {p}}}$ is a contraction of a prime ideal if and only if ${\displaystyle {\mathfrak {p}}={\mathfrak {p}}^{ec}}$. (Proof: Assuming the latter, note ${\displaystyle {\mathfrak {p}}^{e}B_{\mathfrak {p}}=B_{\mathfrak {p}}\Rightarrow {\mathfrak {p}}^{e}}$ intersects ${\displaystyle A-{\mathfrak {p}}}$, a contradiction. Now, the prime ideals of ${\displaystyle B_{\mathfrak {p}}}$ correspond to those in ${\displaystyle B}$ that are disjoint from ${\displaystyle A-{\mathfrak {p}}}$. Hence, there is a prime ideal ${\displaystyle {\mathfrak {q}}}$ of ${\displaystyle B}$, disjoint from ${\displaystyle A-{\mathfrak {p}}}$, such that ${\displaystyle {\mathfrak {q}}B_{\mathfrak {p}}}$ is a maximal ideal containing ${\displaystyle {\mathfrak {p}}^{e}B_{\mathfrak {p}}}$. One then checks that ${\displaystyle {\mathfrak {q}}}$ lies over ${\displaystyle {\mathfrak {p}}}$. The converse is obvious.)

## Generalizations

Ideals can be generalized to any [monoid object](https://en.wikipedia.org/wiki/Monoid_object "Monoid object") ⁠ ${\displaystyle (R,\otimes )}$ ⁠, where ${\displaystyle R}$ is the object where the [monoid](https://en.wikipedia.org/wiki/Monoid "Monoid") structure has been [forgotten](https://en.wikipedia.org/wiki/Forgetful_functor "Forgetful functor"). A **left ideal** of ${\displaystyle R}$ is a [subobject](https://en.wikipedia.org/wiki/Subobject "Subobject") ${\displaystyle I}$ that "absorbs multiplication from the left by elements of ⁠ ${\displaystyle R}$ ⁠"; that is, ${\displaystyle I}$ is a **left ideal** if it satisfies the following two conditions:

1. ${\displaystyle I}$ is a [subobject](https://en.wikipedia.org/wiki/Subobject "Subobject") of ${\displaystyle R}$
2. For every ${\displaystyle r\in (R,\otimes )}$ and every ⁠ ${\displaystyle x\in (I,\otimes )}$ ⁠, the product ${\displaystyle r\otimes x}$ is in ⁠ ${\displaystyle (I,\otimes )}$ ⁠.

A **right ideal** is defined with the condition "⁠ ${\displaystyle r\otimes x\in (I,\otimes )}$ ⁠" replaced by "'⁠ ${\displaystyle x\otimes r\in (I,\otimes )}$ ⁠". A **two-sided ideal** is a left ideal that is also a right ideal, and is sometimes simply called an ideal. When ${\displaystyle R}$ is a commutative monoid object respectively, the definitions of left, right, and two-sided ideal coincide, and the term **ideal** is used alone.

[^1]: Some authors call the zero and unit ideals of a ring *R* the **trivial ideals** of *R*.

[^2]: If *R* does not have a unit, then the internal descriptions above must be modified slightly. In addition to the finite sums of products of things in *X* with things in *R*, we must allow the addition of *n* -fold sums of the form *x* + *x* +... + *x*, and *n* -fold sums of the form (− *x*) + (− *x*) +... + (− *x*) for every *x* in *X* and every *n* in the natural numbers. When *R* has a unit, this extra requirement becomes superfluous.

[^3]: John Stillwell (2010). *Mathematics and its history*. p. 439.

[^4]: Harold M. Edwards (1977). *Fermat's last theorem. A genetic introduction to algebraic number theory*. p. 76.

[^5]: Everest G., Ward T. (2005). *An introduction to number theory*. p. 83.

[^6]: [Dummit & Foote 2004](#CITEREFDummitFoote2004), p. 242

[^7]: [Dummit & Foote 2004](#CITEREFDummitFoote2004), § 10.1., Examples (1).

[^8]: [Dummit & Foote 2004](#CITEREFDummitFoote2004), § 10.1., Proposition 3.

[^9]: [Dummit & Foote 2004](#CITEREFDummitFoote2004), Ch. 7, Proposition 6.

[^10]: [Dummit & Foote 2004](#CITEREFDummitFoote2004), Ch. 7, Theorem 7.

[^11]: [Dummit & Foote (2004)](#CITEREFDummitFoote2004), p. 243.

[^12]: [Lang (2005)](#CITEREFLang2005), Section III.2.

[^13]: [Dummit & Foote (2004)](#CITEREFDummitFoote2004), p. 244.

[^14]: Because simple commutative rings are fields. See Lam (2001). [*A First Course in Noncommutative Rings*](https://books.google.com/books?id=f15FyZuZ3-4C&pg=PA39&dq=%22simple+commutative+rings%22). p. 39.

[^15]: ["Zero ideal"](https://mathworld.wolfram.com/ZeroIdeal.html). *Math World*. 22 Aug 2024.

[^16]: [Dummit & Foote (2004)](#CITEREFDummitFoote2004), p. 255.

[^17]: [Dummit & Foote (2004)](#CITEREFDummitFoote2004), p. 251.

[^18]: [Matsumura, Hideyuki](https://en.wikipedia.org/wiki/Hideyuki_Matsumura "Hideyuki Matsumura") (1987). [*Commutative Ring Theory*](https://www.cambridge.org/core/books/commutative-ring-theory/02819830750568B06C16E6199F3562C1). Cambridge: Cambridge University Press. p. 132. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [9781139171762](https://en.wikipedia.org/wiki/Special:BookSources/9781139171762 "Special:BookSources/9781139171762").

[^19]: [Eisenbud 1995](#CITEREFEisenbud1995), Exercise A 3.17

[^20]: [Milnor (1971)](#CITEREFMilnor1971), p. 9.

[^21]: ["ideals"](https://web.archive.org/web/20170116190119/http://www.math.uiuc.edu/Macaulay2/doc/Macaulay2-1.9.2/share/doc/Macaulay2/Macaulay2Doc/html/_ideals.html). *www.math.uiuc.edu*. Archived from [the original](http://www.math.uiuc.edu/Macaulay2/doc/Macaulay2-1.9.2/share/doc/Macaulay2/Macaulay2Doc/html/_ideals.html) on 2017-01-16. Retrieved 2017-01-14.

[^22]: ["sums, products, and powers of ideals"](https://web.archive.org/web/20170116185903/http://www.math.uiuc.edu/Macaulay2/doc/Macaulay2-1.9.2/share/doc/Macaulay2/Macaulay2Doc/html/_sums_cm_spproducts_cm_spand_sppowers_spof_spideals.html). *www.math.uiuc.edu*. Archived from [the original](http://www.math.uiuc.edu/Macaulay2/doc/Macaulay2-1.9.2/share/doc/Macaulay2/Macaulay2Doc/html/_sums_cm_spproducts_cm_spand_sppowers_spof_spideals.html) on 2017-01-16. Retrieved 2017-01-14.

[^23]: ["intersection of ideals"](https://web.archive.org/web/20170116185829/http://www.math.uiuc.edu/Macaulay2/doc/Macaulay2-1.9.2/share/doc/Macaulay2/Macaulay2Doc/html/_intersection_spof_spideals.html). *www.math.uiuc.edu*. Archived from [the original](http://www.math.uiuc.edu/Macaulay2/doc/Macaulay2-1.9.2/share/doc/Macaulay2/Macaulay2Doc/html/_intersection_spof_spideals.html) on 2017-01-16. Retrieved 2017-01-14.

[^24]: [Atiyah & Macdonald (1969)](#CITEREFAtiyahMacdonald1969), Proposition 3.16.
{% endraw %}
