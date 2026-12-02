---
title: "Magma (algebra)"
source: "https://en.wikipedia.org/wiki/Magma_(algebra)"
author:
  - "[[Wikipedia]]"
published: 2002-10-29
created: 2026-07-08
description:
tags:
  - "clippings"
---

In [abstract algebra](https://en.wikipedia.org/wiki/Abstract_algebra "Abstract algebra"), a **magma**, **binar**,[^1] or, rarely, **groupoid** is a basic kind of [algebraic structure](https://en.wikipedia.org/wiki/Algebraic_structure "Algebraic structure"). Specifically, a magma consists of a [set](https://en.wikipedia.org/wiki/Set_(mathematics) "Set (mathematics)") equipped with a single [binary operation](https://en.wikipedia.org/wiki/Binary_operation "Binary operation") that must be [closed](https://en.wikipedia.org/wiki/Closure_(binary_operation) "Closure (binary operation)") by definition. No other properties are imposed.

## History and terminology

The term *groupoid* was introduced in 1927 by [Heinrich Brandt](https://en.wikipedia.org/wiki/Heinrich_Brandt "Heinrich Brandt") describing his [Brandt groupoid](https://en.wikipedia.org/wiki/Brandt_groupoid "Brandt groupoid"). The term was then appropriated by B. A. Hausmann and [Øystein Ore](https://en.wikipedia.org/wiki/%C3%98ystein_Ore "Øystein Ore") (1937) [^2] in the sense (of a set with a binary operation) used in this article. In a couple of reviews of subsequent papers in [Zentralblatt](https://en.wikipedia.org/wiki/Zentralblatt "Zentralblatt"), Brandt strongly disagreed with this overloading of terminology. The Brandt groupoid is a [groupoid](https://en.wikipedia.org/wiki/Groupoid "Groupoid") in the sense used in category theory, but not in the sense used by Hausmann and Ore. Nevertheless, influential books in semigroup theory, including [Clifford](https://en.wikipedia.org/wiki/Alfred_Hoblitzelle_Clifford "Alfred Hoblitzelle Clifford") and [Preston](https://en.wikipedia.org/wiki/G._B._Preston "G. B. Preston") (1961) and [Howie](https://en.wikipedia.org/wiki/John_Mackintosh_Howie "John Mackintosh Howie") (1995) use groupoid in the sense of Hausmann and Ore. Hollings (2014) writes that the term *groupoid* is "perhaps most often used in modern mathematics" in the sense given to it in category theory.[^3]

According to Bergman and Hausknecht (1996): "There is no generally accepted word for a set with a not necessarily associative binary operation. The word *groupoid* is used by many universal algebraists, but workers in category theory and related areas object strongly to this usage because they use the same word to mean 'category in which all morphisms are invertible'. The term *magma* was used by [Serre](https://en.wikipedia.org/wiki/Jean-Pierre_Serre "Jean-Pierre Serre") \[Lie Algebras and Lie Groups, 1965\]." [^4] It also appears in [Bourbaki](https://en.wikipedia.org/wiki/Nicolas_Bourbaki "Nicolas Bourbaki") 's *[Éléments de mathématique](https://en.wikipedia.org/wiki/%C3%89l%C3%A9ments_de_math%C3%A9matique "Éléments de mathématique"), Algèbre, chapitres 1 à 3, 1970*.[^5]

## Definition

[[magma]]

If • is instead a [partial operation](https://en.wikipedia.org/wiki/Partial_operation "Partial operation"), then (*M*, •) is called a **partial magma** [^6] or, more often, a [partial groupoid](https://en.wikipedia.org/wiki/Partial_groupoid "Partial groupoid").[^6] [^7]

## Morphism of magmas

A [morphism](https://en.wikipedia.org/wiki/Morphism "Morphism") of magmas is a function *f*: *M* → *N* that maps a magma (*M*, •) to a magma (*N*, ∗) and preserves the binary operation:

*f* (*x* • *y*) = *f* (*x*) ∗ *f* (*y*).

For example, with *M* equal to the [positive real numbers](https://en.wikipedia.org/wiki/Positive_real_numbers "Positive real numbers") and • as the [geometric mean](https://en.wikipedia.org/wiki/Geometric_mean "Geometric mean"), *N* equal to the real number line, and ∗ as the [arithmetic mean](https://en.wikipedia.org/wiki/Arithmetic_mean "Arithmetic mean"), a [logarithm](https://en.wikipedia.org/wiki/Logarithm "Logarithm") *f* is a morphism of the magma (*M*, •) to (*N*, ∗).

proof: ${\displaystyle \log {\sqrt {xy}}\ =\ {\frac {\log x+\log y}{2}}.}$

Note that these commutative magmas are not associative; nor do they have an [identity element](https://en.wikipedia.org/wiki/Identity_element "Identity element"). This morphism of magmas has been used in [economics](https://en.wikipedia.org/wiki/Economics "Economics") since 1863 when [William Stanley Jevons](https://en.wikipedia.org/wiki/William_Stanley_Jevons "William Stanley Jevons") calculated the rate of [inflation](https://en.wikipedia.org/wiki/Inflation "Inflation") in 39 commodities in England in his *A Serious Fall in the Value of Gold Ascertained*.[^8]

## Notation and combinatorics

The magma operation may be applied repeatedly, and in the general, non-associative case, the order matters, which is notated with parentheses. Also, the operation • is often omitted and notated by juxtaposition:

(*a* • (*b* • *c*)) • *d* ≡ (*a* (*bc*)) *d*.

A shorthand is often used to reduce the number of parentheses, in which the innermost operations and pairs of parentheses are omitted, being replaced just with juxtaposition: *xy* • *z* ≡ (*x* • *y*) • *z*. For example, the above is abbreviated to the following expression, still containing parentheses:

(*a* • *bc*) *d*.

A way to avoid completely the use of parentheses is [prefix notation](https://en.wikipedia.org/wiki/Prefix_notation "Prefix notation"), in which the same expression would be written •• *a* • *bcd*. Another way, familiar to programmers, is [postfix notation](https://en.wikipedia.org/wiki/Postfix_notation "Postfix notation") ([reverse Polish notation](https://en.wikipedia.org/wiki/Reverse_Polish_notation "Reverse Polish notation")), in which the same expression would be written *abc* •• *d* •, in which the order of execution is simply left-to-right (no [currying](https://en.wikipedia.org/wiki/Currying "Currying")).

The set of all possible [strings](https://en.wikipedia.org/wiki/String_(computer_science) "String (computer science)") consisting of symbols denoting elements of the magma, and sets of balanced parentheses is called the [Dyck language](https://en.wikipedia.org/wiki/Dyck_language "Dyck language"). The total number of different ways of writing *n* applications of the magma operator is given by the [Catalan number](https://en.wikipedia.org/wiki/Catalan_number "Catalan number") *C <sub>n</sub>*. Thus, for example, *C* <sub>2</sub> = 2, which is just the statement that (*ab*) *c* and *a* (*bc*) are the only two ways of pairing three elements of a magma with two operations. Less trivially, *C* <sub>3</sub> = 5: ((*ab*) *c*) *d*, (*a* (*bc*)) *d*, (*ab*)(*cd*), *a* ((*bc*) *d*), and *a* (*b* (*cd*)).

For an *n* -element set, there are *n* <sup><i>n</i> <sup>2</sup></sup> magmas associated with that set, so for *n* = 0, 1, 2, 3, 4,..., there are 1, 1, 16, 19683, 4294967296,... (sequence [A002489](https://oeis.org/A002489 "oeis:A002489") in the [OEIS](https://en.wikipedia.org/wiki/On-Line_Encyclopedia_of_Integer_Sequences "On-Line Encyclopedia of Integer Sequences")) magmas. The corresponding numbers of magmas up to [isomorphism](https://en.wikipedia.org/wiki/Isomorphism "Isomorphism") are 1, 1, 10, 3330, 178981952,... (sequence [A001329](https://oeis.org/A001329 "oeis:A001329") in the [OEIS](https://en.wikipedia.org/wiki/On-Line_Encyclopedia_of_Integer_Sequences "On-Line Encyclopedia of Integer Sequences")) and the numbers of magmas up to isomorphism and [antiisomorphism](https://en.wikipedia.org/wiki/Antiisomorphism "Antiisomorphism") are 1, 1, 7, 1734, 89521056,... (sequence [A001424](https://oeis.org/A001424 "oeis:A001424") in the [OEIS](https://en.wikipedia.org/wiki/On-Line_Encyclopedia_of_Integer_Sequences "On-Line Encyclopedia of Integer Sequences")).[^9]

## Free magma

A **free magma** *M <sub>X</sub>* on a set *X* is the "most general possible" magma generated by *X* (i.e., there are no relations or axioms imposed on the generators; see [free object](https://en.wikipedia.org/wiki/Free_object "Free object")). The binary operation on *M <sub>X</sub>* is formed by wrapping each of the two operands in parentheses and juxtaposing them in the same order. For example:

*a* • *b* = (*a*)(*b*),

*a* • (*a* • *b*) = (*a*)((*a*)(*b*)),

(*a* • *a*) • *b* = ((*a*)(*a*))(*b*).

*M <sub>X</sub>* can be described as the set of non-associative words on *X* with parentheses retained.[^10]

It can also be viewed, in terms familiar in [computer science](https://en.wikipedia.org/wiki/Computer_science "Computer science"), as the magma of full [binary trees](https://en.wikipedia.org/wiki/Binary_tree "Binary tree") with leaves labelled by elements of *X*. The operation is that of joining trees at the root.

A free magma has the [universal property](https://en.wikipedia.org/wiki/Universal_property "Universal property") that if *f*: *X* → *N* is a function from *X* to any magma *N*, then there is a unique extension of *f* to a morphism of magmas *f* ′

*f* ′: *M <sub>X</sub>* → *N*.

[[types of magma]]

## Classification by properties

|  | [Total](https://en.wikipedia.org/wiki/Total_function "Total function") | [Associative](https://en.wikipedia.org/wiki/Associative_property "Associative property") | [Identity](https://en.wikipedia.org/wiki/Identity_element "Identity element") | [Divisible](https://en.wikipedia.org/wiki/Quasigroup "Quasigroup") |
| --- | --- | --- | --- | --- |
| [Partial magma](https://en.wikipedia.org/wiki/Partial_groupoid "Partial groupoid") | Unneeded | Unneeded | Unneeded | Unneeded |
| [Semigroupoid](https://en.wikipedia.org/wiki/Semigroupoid "Semigroupoid") | Unneeded | Required | Unneeded | Unneeded |
| [Small category](https://en.wikipedia.org/wiki/Category_(mathematics) "Category (mathematics)") | Unneeded | Required | Required | Unneeded |
| [Groupoid](https://en.wikipedia.org/wiki/Groupoid "Groupoid") | Unneeded | Required | Required | Required |
| [Magma](https://en.wikipedia.org/wiki/Magma_(algebra)) | Required | Unneeded | Unneeded | Unneeded |
| [Quasigroup](https://en.wikipedia.org/wiki/Quasigroup "Quasigroup") | Required | Unneeded | Unneeded | Required |
| [Unital magma](https://en.wikipedia.org/wiki/Unital_magma "Unital magma") | Required | Unneeded | Required | Unneeded |
| [Loop](https://en.wikipedia.org/wiki/Loop_(algebra) "Loop (algebra)") | Required | Unneeded | Required | Required |
| [Semigroup](https://en.wikipedia.org/wiki/Semigroup "Semigroup") | Required | Required | Unneeded | Unneeded |
| Associative [quasigroup](https://en.wikipedia.org/wiki/Quasigroup "Quasigroup") | Required | Required | Unneeded | Required |
| [Monoid](https://en.wikipedia.org/wiki/Monoid "Monoid") | Required | Required | Required | Unneeded |
| [Group](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)") | Required | Required | Required | Required |

A magma (*S*, •), with *x*, *y*, *u*, *z* ∈ *S*, is called

[Medial](https://en.wikipedia.org/wiki/Medial_magma "Medial magma")

If it satisfies the identity *xy* • *uz* ≡ *xu* • *yz*

Left semimedial

If it satisfies the identity *xx* • *yz* ≡ *xy* • *xz*

Right semimedial

If it satisfies the identity *yz* • *xx* ≡ *yx* • *zx*

Semimedial

If it is both left and right semimedial

Left distributive

If it satisfies the identity *x* • *yz* ≡ *xy* • *xz*

Right distributive

If it satisfies the identity *yz* • *x* ≡ *yx* • *zx*

Autodistributive

If it is both left and right distributive

[Commutative](https://en.wikipedia.org/wiki/Commutative_magma "Commutative magma")

If it satisfies the identity *xy* ≡ *yx*

[Idempotent](https://en.wikipedia.org/wiki/Idempotent "Idempotent")

If it satisfies the identity *xx* ≡ *x*

Unipotent

If it satisfies the identity *xx* ≡ *yy*

Zeropotent

If it satisfies the identities *xx* • *y* ≡ *xx* ≡ *y* • *xx* [^11]

[Alternative](https://en.wikipedia.org/wiki/Alternativity "Alternativity")

If it satisfies the identities *xx* • *y* ≡ *x* • *xy* and *x* • *yy* ≡ *xy* • *y*

[Power-associative](https://en.wikipedia.org/wiki/Power-associative "Power-associative")

If the submagma generated by any element is associative

[Flexible](https://en.wikipedia.org/wiki/Flexible_algebra "Flexible algebra")

if *xy* • *x* ≡ *x* • *yx*

[Associative](https://en.wikipedia.org/wiki/Associative "Associative")

If it satisfies the identity *x* • *yz* ≡ *xy* • *z*, called a [semigroup](https://en.wikipedia.org/wiki/Semigroup "Semigroup")

A left unar

If it satisfies the identity *xy* ≡ *xz*

A right unar

If it satisfies the identity *yx* ≡ *zx*

Semigroup with zero multiplication, or [null semigroup](https://en.wikipedia.org/wiki/Null_semigroup "Null semigroup")

If it satisfies the identity *xy* ≡ *uv*

Unital

If it has an identity element

Left- [cancellative](https://en.wikipedia.org/wiki/Cancellative "Cancellative")

If, for all *x*, *y*, *z*, relation *xy* = *xz* implies *y* = *z*

Right-cancellative

If, for all *x*, *y*, *z*, relation *yx* = *zx* implies *y* = *z*

Cancellative

If it is both right-cancellative and left-cancellative

A [semigroup with left zeros](https://en.wikipedia.org/wiki/Null_semigroup#Left_zero_semigroup "Null semigroup")

If it is a semigroup and it satisfies the identity *xy* ≡ *x*

A [semigroup with right zeros](https://en.wikipedia.org/wiki/Null_semigroup#Right_zero_semigroup "Null semigroup")

If it is a semigroup and it satisfies the identity *yx* ≡ *x*

Trimedial

If any triple of (not necessarily distinct) elements generates a medial submagma

Entropic

If it is a [homomorphic image](https://en.wikipedia.org/wiki/Universal_algebra "Universal algebra") of a medial [cancellation](https://en.wikipedia.org/wiki/Cancellative "Cancellative") magma.[^12]

[Central](https://en.wikipedia.org/wiki/Central_groupoid "Central groupoid")

If it satisfies the identity *xy* • *yz* ≡ *y*

## Number of magmas satisfying given properties

| [Idempotence](https://en.wikipedia.org/wiki/Idempotence "Idempotence") | [Commutative property](https://en.wikipedia.org/wiki/Commutative_property "Commutative property") | [Associative property](https://en.wikipedia.org/wiki/Associative_property "Associative property") | [Cancellation property](https://en.wikipedia.org/wiki/Cancellation_property "Cancellation property") | OEIS sequence (labeled) | OEIS sequence (isomorphism classes) |
| --- | --- | --- | --- | --- | --- |
| Unneeded | Unneeded | Unneeded | Unneeded | [A002489](https://oeis.org/A002489 "oeis:A002489") | [A001329](https://oeis.org/A001329 "oeis:A001329") |
| Required | Unneeded | Unneeded | Unneeded | [A090588](https://oeis.org/A090588 "oeis:A090588") | [A030247](https://oeis.org/A030247 "oeis:A030247") |
| Unneeded | Required | Unneeded | Unneeded | [A023813](https://oeis.org/A023813 "oeis:A023813") | [A001425](https://oeis.org/A001425 "oeis:A001425") |
| Unneeded | Unneeded | Required | Unneeded | [A023814](https://oeis.org/A023814 "oeis:A023814") | [A001423](https://oeis.org/A001423 "oeis:A001423") |
| Unneeded | Unneeded | Unneeded | Required | [A002860](https://oeis.org/A002860 "oeis:A002860") add a(0)=1 | [A057991](https://oeis.org/A057991 "oeis:A057991") |
| Required | Required | Unneeded | Unneeded | [A076113](https://oeis.org/A076113 "oeis:A076113") | [A030257](https://oeis.org/A030257 "oeis:A030257") |
| Required | Unneeded | Required | Unneeded |  |  |
| Required | Unneeded | Unneeded | Required |  |  |
| Unneeded | Required | Required | Unneeded | [A023815](https://oeis.org/A023815 "oeis:A023815") | [A001426](https://oeis.org/A001426 "oeis:A001426") |
| Unneeded | Required | Unneeded | Required |  | [A057992](https://oeis.org/A057992 "oeis:A057992") |
| Unneeded | Unneeded | Required | Required | [A034383](https://oeis.org/A034383 "oeis:A034383") add a(0)=1 | [A000001](https://oeis.org/A000001 "oeis:A000001") with a(0)=1 instead of 0 |
| Required | Required | Required | Unneeded |  |  |
| Required | Required | Unneeded | Required |  | a(n)=1 for n=0 and all odd n, a(n)=0 for all even n≥2 |
| Required | Unneeded | Required | Required | a(0)=a(1)=1, a(n)=0 for all n≥2 | a(0)=a(1)=1, a(n)=0 for all n≥2 |
| Unneeded | Required | Required | Required | [A034382](https://oeis.org/A034382 "oeis:A034382") add a(0)=1 | [A000688](https://oeis.org/A000688 "oeis:A000688") add a(0)=1 |
| Required | Required | Required | Required | a(0)=a(1)=1, a(n)=0 for all n≥2 | a(0)=a(1)=1, a(n)=0 for all n≥2 |

## Category of magmas

The category of magmas, denoted **Mag**, is the [category](https://en.wikipedia.org/wiki/Category_(mathematics) "Category (mathematics)") whose objects are magmas and whose [morphisms](https://en.wikipedia.org/wiki/Morphism "Morphism") are [magma homomorphisms](#Morphism_of_magmas). The category **Mag** has [direct products](https://en.wikipedia.org/wiki/Product_(category_theory) "Product (category theory)"), and there is an [inclusion functor](https://en.wikipedia.org/wiki/Inclusion_functor "Inclusion functor"): **[Set](https://en.wikipedia.org/wiki/Category_of_sets "Category of sets") ↪ Mag** as trivial magmas, with [operations](https://en.wikipedia.org/wiki/Binary_operation "Binary operation") given by [projection](https://en.wikipedia.org/wiki/Projection_(mathematics) "Projection (mathematics)") *x*  T  *y* = *y*. More generally, because **Mag** is [algebraic](https://en.wikipedia.org/wiki/Algebraic_category "Algebraic category"), it is a [complete category](https://en.wikipedia.org/wiki/Complete_category "Complete category").[^13]

An important property is that an [injective](https://en.wikipedia.org/wiki/Injective "Injective") [endomorphism](https://en.wikipedia.org/wiki/Endomorphism "Endomorphism") can be extended to an [automorphism](https://en.wikipedia.org/wiki/Automorphism "Automorphism") of a magma [extension](https://en.wikipedia.org/wiki/Algebraic_extension "Algebraic extension"), just the [colimit](https://en.wikipedia.org/wiki/Colimit "Colimit") of the ([constant](https://en.wikipedia.org/wiki/Constant_function "Constant function") sequence of the) [endomorphism](https://en.wikipedia.org/wiki/Endomorphism "Endomorphism").

[^1]: Bergman, Clifford (2011), [*Universal Algebra: Fundamentals and Selected Topics*](https://books.google.com/books?id=snvRBQAAQBAJ&pg=PR7), CRC Press, [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-1-4398-5130-2](https://en.wikipedia.org/wiki/Special:BookSources/978-1-4398-5130-2 "Special:BookSources/978-1-4398-5130-2")

[^2]: Hausmann, B. A.; Ore, Øystein (October 1937), "Theory of quasi-groups", *American Journal of Mathematics*, **59** (4): 983–1004, [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.2307/2371362](https://doi.org/10.2307%2F2371362), [JSTOR](https://en.wikipedia.org/wiki/JSTOR_(identifier) "JSTOR (identifier)") [2371362](https://www.jstor.org/stable/2371362).

[^3]: Hollings, Christopher (2014), [*Mathematics across the Iron Curtain: A History of the Algebraic Theory of Semigroups*](https://books.google.com/books?id=O9wJBAAAQBAJ&pg=PA142), American Mathematical Society, pp. 142–143, [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-1-4704-1493-1](https://en.wikipedia.org/wiki/Special:BookSources/978-1-4704-1493-1 "Special:BookSources/978-1-4704-1493-1").

[^4]: Bergman, George M.; Hausknecht, Adam O. (1996), [*Cogroups and Co-rings in Categories of Associative Rings*](https://books.google.com/books?id=s6NnkQs3JBMC&pg=PA61), American Mathematical Society, p. 61, [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-8218-0495-7](https://en.wikipedia.org/wiki/Special:BookSources/978-0-8218-0495-7 "Special:BookSources/978-0-8218-0495-7").

[^5]: Bourbaki, N. (1998) \[1970\], ["Algebraic Structures: §1.1 Laws of Composition: Definition 1"](https://books.google.com/books?id=STS9aZ6F204C&pg=PA1), *Algebra I: Chapters 1–3*, Springer, p. 1, [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-3-540-64243-5](https://en.wikipedia.org/wiki/Special:BookSources/978-3-540-64243-5 "Special:BookSources/978-3-540-64243-5").

[^6]: Müller-Hoissen, Folkert; Pallo, Jean Marcel; Stasheff, Jim, eds. (2012), [*Associahedra, Tamari Lattices and Related Structures: Tamari Memorial Festschrift*](https://books.google.com/books?id=Y01d6g5UemQC&pg=PA11), Springer, p. 11, [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-3-0348-0405-9](https://en.wikipedia.org/wiki/Special:BookSources/978-3-0348-0405-9 "Special:BookSources/978-3-0348-0405-9").

[^7]: Evseev, A. E. (1988), "A survey of partial groupoids", in Silver, Ben (ed.), *Nineteen Papers on Algebraic Semigroups*, American Mathematical Society, [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [0-8218-3115-1](https://en.wikipedia.org/wiki/Special:BookSources/0-8218-3115-1 "Special:BookSources/0-8218-3115-1").

[^8]: Jevons, William Stanley (1863). [*A serious fall in the value of gold ascertained, and its social effects set fort*](https://archive.org/details/aseriousfallinv00jevogoog). London: [Edward Stanford](https://en.wikipedia.org/wiki/Edward_Stanford "Edward Stanford"). p. 7. Archived from [the original](https://commons.wikimedia.org/w/index.php?title=File:A_serious_fall_in_the_value_of_gold_ascertained,_and_its_social_effects_set_forth_.._(IA_aseriousfallinv01jevogoog).pdf&page=20) on 2008-10-10.

[^9]: [Weisstein, Eric W.](https://en.wikipedia.org/wiki/Eric_W._Weisstein "Eric W. Weisstein") ["Groupoid"](https://mathworld.wolfram.com/Groupoid.html). *[MathWorld](https://en.wikipedia.org/wiki/MathWorld "MathWorld")*.

[^10]: Rowen, Louis Halle (2008), ["Definition 21B.1."](https://books.google.com/books?id=8svFC09gGeMC&pg=PA321), *Graduate Algebra: Noncommutative View*, [Graduate Studies in Mathematics](https://en.wikipedia.org/wiki/Graduate_Studies_in_Mathematics "Graduate Studies in Mathematics"), [American Mathematical Society](https://en.wikipedia.org/wiki/American_Mathematical_Society "American Mathematical Society"), p. 321, [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-8218-8408-9](https://en.wikipedia.org/wiki/Special:BookSources/978-0-8218-8408-9 "Special:BookSources/978-0-8218-8408-9").

[^11]: Kepka, T.; Němec, P. (1996), ["Simple balanced groupoids"](http://dml.cz/bitstream/handle/10338.dmlcz/120353/ActaOlom_35-1996-1_7.pdf) (PDF), *Acta Universitatis Palackianae Olomucensis. Facultas Rerum Naturalium. Mathematica*, **35** (1): 53–60.

[^12]: Ježek, Jaroslav; Kepka, Tomáš (1981), ["Free entropic groupoids"](http://dml.cz/bitstream/handle/10338.dmlcz/106070/CommentatMathUnivCarol_022-1981-2_2.pdf) (PDF), *Commentationes Mathematicae Universitatis Carolinae*, **22** (2): 223–233, [MR](https://en.wikipedia.org/wiki/MR_(identifier) "MR (identifier)") [0620359](https://mathscinet.ams.org/mathscinet-getitem?mr=0620359).

[^13]: Borceux, Francis; Bourn, Dominique (2004). [*Mal'cev, protomodular, homological and semi-abelian categories*](https://books.google.com/books?id=olmeksCI22cC&pg=PA19). Springer. pp. 7, 19. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [1-4020-1961-0](https://en.wikipedia.org/wiki/Special:BookSources/1-4020-1961-0 "Special:BookSources/1-4020-1961-0").
