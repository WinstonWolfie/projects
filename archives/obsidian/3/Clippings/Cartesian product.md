---
title: "Cartesian product"
source: "https://en.wikipedia.org/wiki/Cartesian_product"
author:
  - "[[Wikipedia]]"
published: 2001-02-21
created: 2026-09-28
description:
tags:
  - "clippings"
---

![](https://thumb.wikimedia.org/wikipedia/commons/thumb/4/4e/Cartesian_Product_qtl1.svg/250px-Cartesian_Product_qtl1.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

[[Cartesian product]]

In [mathematics](https://en.wikipedia.org/wiki/Mathematics "Mathematics"), specifically [set theory](https://en.wikipedia.org/wiki/Set_theory "Set theory"), the **Cartesian product** of two [sets](https://en.wikipedia.org/wiki/Set_(mathematics) "Set (mathematics)") A and B, denoted *A* × *B*, is the set of all [ordered pairs](https://en.wikipedia.org/wiki/Ordered_pair "Ordered pair") (*a*, *b*) where a is an element of A and b is an element of B.[^1] In terms of [set-builder notation](https://en.wikipedia.org/wiki/Set-builder_notation "Set-builder notation"), that is

$$
{\displaystyle A\times B=\{(a,b)\mid a\in A\ {\mbox{ and }}\ b\in B\}.}
$$

 [^2] [^3]

A table can be created by taking the Cartesian product of a set of rows and a set of columns. If the Cartesian product *rows* × *columns* is taken, the cells of the table contain ordered pairs of the form (row value, column value).[^4]

One can similarly define the Cartesian product of n sets, also known as an n **\-fold Cartesian product**, which can be represented by an n-dimensional array, where each element is an n- [tuple](https://en.wikipedia.org/wiki/Tuple "Tuple"). An ordered pair is a [2-tuple or couple](https://en.wikipedia.org/wiki/Tuple#Etymology "Tuple"). More generally still, one can define the Cartesian product of an [indexed family](https://en.wikipedia.org/wiki/Indexed_family "Indexed family") of sets.

The Cartesian product is named after [René Descartes](https://en.wikipedia.org/wiki/Ren%C3%A9_Descartes "René Descartes"),[^5] whose formulation of [analytic geometry](https://en.wikipedia.org/wiki/Analytic_geometry "Analytic geometry") gave rise to the concept, which is further generalized in terms of [direct product](https://en.wikipedia.org/wiki/Direct_product "Direct product").

## Set-theoretic definition

A rigorous definition of the Cartesian product requires a domain to be specified in the [set-builder notation](https://en.wikipedia.org/wiki/Set-builder_notation "Set-builder notation"). In this case the domain would have to contain the Cartesian product itself. For defining the Cartesian product of the sets ${\displaystyle A}$ and ${\displaystyle B},$ with the typical [Kuratowski's definition](https://en.wikipedia.org/wiki/Ordered_pair#Kuratowski's_definition "Ordered pair") of a pair ${\displaystyle (a,b)}$ as ${\displaystyle \{\{a\},\{a,b\}\}},$ an appropriate domain is the set ${\displaystyle {\mathcal {P}}({\mathcal {P}}(A\cup B))}$ where ${\displaystyle {\mathcal {P}}}$ denotes the [power set](https://en.wikipedia.org/wiki/Power_set "Power set"). Then the Cartesian product of the sets ${\displaystyle A}$ and ${\displaystyle B}$ would be defined as [^6]

$$
{\displaystyle A\times B=\{x\in {\mathcal {P}}({\mathcal {P}}(A\cup B))\mid \exists a\in A\ \exists b\in B:x=(a,b)\}.}
$$

## Examples

### A deck of cards

![](https://en.wikipedia.org/wiki/File:Piatnikcards.jpg)

Standard 52-card deck

An illustrative example is the [standard 52-card deck](https://en.wikipedia.org/wiki/Standard_52-card_deck "Standard 52-card deck"). The [standard playing card](https://en.wikipedia.org/wiki/Playing_cards#Anglo-American "Playing cards") ranks {A, K, Q, J, 10, 9, 8, 7, 6, 5, 4, 3, 2} form a 13-element set. The card suits {♠, ♥, ♦, ♣} form a four-element set. The Cartesian product of these sets returns a 52-element set consisting of 52 [ordered pairs](https://en.wikipedia.org/wiki/Ordered_pair "Ordered pair"), which correspond to all 52 possible playing cards.

*Ranks* × *Suits* returns a set of the form {(A, ♠), (A, ♥), (A, ♦), (A, ♣), (K, ♠),..., (3, ♣), (2, ♠), (2, ♥), (2, ♦), (2, ♣)}.

*Suits* × *Ranks* returns a set of the form {(♠, A), (♠, K), (♠, Q), (♠, J), (♠, 10),..., (♣, 6), (♣, 5), (♣, 4), (♣, 3), (♣, 2)}.

These two sets are distinct, even [disjoint](https://en.wikipedia.org/wiki/Disjoint_sets "Disjoint sets"), but there is a natural [bijection](https://en.wikipedia.org/wiki/Bijection "Bijection") between them, under which (3, ♣) corresponds to (♣, 3) and so on.

### A two-dimensional coordinate system

![](https://thumb.wikimedia.org/wikipedia/commons/thumb/0/0e/Cartesian-coordinate-system.svg/250px-Cartesian-coordinate-system.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Cartesian coordinates of example points

The main historical example is the [Cartesian plane](https://en.wikipedia.org/wiki/Cartesian_plane "Cartesian plane") in [analytic geometry](https://en.wikipedia.org/wiki/Analytic_geometry "Analytic geometry"). In order to represent geometrical shapes in a numerical way, and extract numerical information from shapes' numerical representations, [René Descartes](https://en.wikipedia.org/wiki/Ren%C3%A9_Descartes "René Descartes") assigned to each point in the plane a pair of [real numbers](https://en.wikipedia.org/wiki/Real_number "Real number"), called its [coordinates](https://en.wikipedia.org/wiki/Coordinates "Coordinates"). Usually, such a pair's first and second components are called its x and y coordinates, respectively (see picture). The set of all such pairs (i.e., the Cartesian product ${\displaystyle \mathbb {R} \times \mathbb {R} },$ with ${\displaystyle \mathbb {R} }$ denoting the real numbers) is thus assigned to the set of all points in the plane.[^7]

## Most common implementation (set theory)

A formal definition of the Cartesian product from [set-theoretical](https://en.wikipedia.org/wiki/Set_theory "Set theory") principles follows from a definition of [ordered pair](https://en.wikipedia.org/wiki/Ordered_pair "Ordered pair"). The most common definition of ordered pairs, [Kuratowski's definition](https://en.wikipedia.org/wiki/Ordered_pair#Kuratowski's_definition "Ordered pair"), is ${\displaystyle (x,y)=\{\{x\},\{x,y\}\}}.$ Under this definition, ${\displaystyle (x,y)}$ is an element of ${\displaystyle {\mathcal {P}}({\mathcal {P}}(X\cup Y))},$ and ${\displaystyle X\times Y}$ is a subset of that set, where ${\displaystyle {\mathcal {P}}}$ represents the [power set](https://en.wikipedia.org/wiki/Power_set "Power set") operator. Therefore, the existence of the Cartesian product of any two sets in [ZFC](https://en.wikipedia.org/wiki/ZFC "ZFC") follows from the axioms of [pairing](https://en.wikipedia.org/wiki/Axiom_of_pairing "Axiom of pairing"), [union](https://en.wikipedia.org/wiki/Axiom_of_union "Axiom of union"), [power set](https://en.wikipedia.org/wiki/Axiom_of_power_set "Axiom of power set"), and [specification](https://en.wikipedia.org/wiki/Axiom_schema_of_specification "Axiom schema of specification"). Since [functions](https://en.wikipedia.org/wiki/Function_(mathematics) "Function (mathematics)") are usually defined as a special case of [relations](https://en.wikipedia.org/wiki/Relation_(mathematics) "Relation (mathematics)"), and relations are usually defined as subsets of the Cartesian product, the definition of the two-set Cartesian product is necessarily prior to most other definitions.

### Non-commutativity and non-associativity

Let A, B, and C be sets.

The Cartesian product *A* × *B* is not [commutative](https://en.wikipedia.org/wiki/Commutative "Commutative"),

$$
{\displaystyle A\times B\neq B\times A,}
$$

 [^4] because the [ordered pairs](https://en.wikipedia.org/wiki/Ordered_pair "Ordered pair") are reversed unless at least one of the following conditions is satisfied:[^8]

- A is equal to B, or
- A or B is the [empty set](https://en.wikipedia.org/wiki/Empty_set "Empty set").

For example:

*A* = {1,2}; *B* = {3,4}

*A* × *B* = {1,2} × {3,4} = {(1,3), (1,4), (2,3), (2,4)}

*B* × *A* = {3,4} × {1,2} = {(3,1), (3,2), (4,1), (4,2)}

*A* = *B* = {1,2}

*A* × *B* = *B* × *A* = {1,2} × {1,2} = {(1,1), (1,2), (2,1), (2,2)}

*A* = {1,2}; *B* = ∅

*A* × *B* = {1,2} × ∅ = ∅

*B* × *A* = ∅ × {1,2} = ∅

Strictly speaking, the Cartesian product is not [associative](https://en.wikipedia.org/wiki/Associative "Associative") (unless one of the involved sets is empty).

$$
{\displaystyle (A\times B)\times C\neq A\times (B\times C)}
$$

 If for example *A* = {1}, then (*A* × *A*) × *A* = {((1, 1), 1)} ≠ {(1, (1, 1))} = *A* × (*A* × *A*).

### Intersections, unions, and subsets

![](https://thumb.wikimedia.org/wikipedia/commons/thumb/3/3e/CartDistr_svg.svg/250px-CartDistr_svg.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Example sets

*A* = \[1,4\], *B* = \[2,5\], and

*C* = \[4,7\], demonstrating

==*A* × (*B* ∩ *C*)== = (==*A* × *B*==) ∩ (==*A* × *C*==),

*A* × (*B* ∪ *C*) = (==*A* × *B*==) ∪ (==*A* × *C*==), and

*A* × (*B*  \\  *C*) = (==*A* × *B*==) \\ (==*A* × *C*==)

![](https://thumb.wikimedia.org/wikipedia/commons/thumb/1/1f/CartInts_svg.svg/250px-CartInts_svg.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Example sets

*A* = \[2,5\], *B* = \[3,7\], *C* = \[1,3\],

*D* = \[2,4\], demonstrating

==(*A* ∩ *B*) × (*C* ∩ *D*)== = (==*A* × *C*==) ∩ (==*B* × *D*==).

![](https://thumb.wikimedia.org/wikipedia/commons/thumb/8/87/CartUnion_svg.svg/250px-CartUnion_svg.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

==(*A* ∪ *B*) × (*C* ∪ *D*)== ≠ (==*A* × *C*==) ∪ (==*B* × *D*==) can be seen from the same example.

The Cartesian product satisfies the following property with respect to [intersections](https://en.wikipedia.org/wiki/Intersection_(set_theory) "Intersection (set theory)") (see middle picture).

$$
{\displaystyle (A\cap B)\times (C\cap D)=(A\times C)\cap (B\times D)}
$$

In most cases, the above statement is not true if we replace intersection with [union](https://en.wikipedia.org/wiki/Union_(set_theory) "Union (set theory)") (see rightmost picture).

$$
{\displaystyle (A\cup B)\times (C\cup D)\neq (A\times C)\cup (B\times D)}
$$

In fact, we have that:

$$
{\displaystyle (A\times C)\cup (B\times D)=[(A\smallsetminus B)\times C]\cup [(A\cap B)\times (C\cup D)]\cup [(B\smallsetminus A)\times D]}
$$

For the set difference, we also have the following identity:

$$
{\displaystyle (A\times C)\smallsetminus (B\times D)=[A\times (C\smallsetminus D)]\cup [(A\smallsetminus B)\times C]}
$$

Here are some rules demonstrating distributivity with other operators (see leftmost picture):[^8]

$$
{\displaystyle {\begin{aligned}A\times (B\cap C)&=(A\times B)\cap (A\times C),\\A\times (B\cup C)&=(A\times B)\cup (A\times C),\\A\times (B\smallsetminus C)&=(A\times B)\smallsetminus (A\times C),\end{aligned}}}
$$

$$
{\displaystyle (A\times B)^{\complement }=\left(A^{\complement }\times B^{\complement }\right)\cup \left(A^{\complement }\times B\right)\cup \left(A\times B^{\complement }\right)\!,}
$$

 where ${\displaystyle A^{\complement }}$ denotes the [absolute complement](https://en.wikipedia.org/wiki/Complement_(set_theory)#Absolute_complement "Complement (set theory)") of A.

Other properties related with [subsets](https://en.wikipedia.org/wiki/Subset "Subset") are:

$$
{\displaystyle {\text{if }}A\subseteq B{\text{, then }}A\times C\subseteq B\times C;}
$$

$$
{\displaystyle {\text{if both }}A,B\neq \emptyset {\text{, then }}A\times B\subseteq C\times D\!\iff \!A\subseteq C{\text{ and }}B\subseteq D.}
$$

 [^9]

### Cardinality

The [cardinality](https://en.wikipedia.org/wiki/Cardinality "Cardinality") of a set is the number of elements of the set. For example, defining two sets: *A* = {a, b} and *B* = {5, 6}. Both set A and set B consist of two elements each. Their Cartesian product, written as *A* × *B*, results in a new set which has the following elements:

*A* × *B* = {(a,5), (a,6), (b,5), (b,6)}.

where each element of A is paired with each element of B, and where each pair makes up one element of the output set. The number of values in each element of the resulting set is equal to the number of sets whose Cartesian product is being taken; 2 in this case. The cardinality of the output set is equal to the product of the cardinalities of all the input sets. That is,

| *A* × *B* | = | *A* | · | *B* |.[^4]

In this case, | *A* × *B* | = 4

Similarly,

| *A* × *B* × *C* | = | *A* | · | *B* | · | *C* |

and so on.

The set *A* × *B* is [infinite](https://en.wikipedia.org/wiki/Infinite_set "Infinite set") if either A or B is infinite, and the other set is not the empty set.[^10]

## Cartesian products of several sets

### n-ary Cartesian product

The Cartesian product can be generalized to the n **\-ary Cartesian product** over n sets *X* <sub>1</sub>,..., *X* <sub><i>n</i></sub> as the set

$$
{\displaystyle X_{1}\times \cdots \times X_{n}=\{(x_{1},\ldots ,x_{n})\mid x_{i}\in X_{i}{\text{ for every }}i\in \{1,\ldots ,n\}\}}
$$

of [n-tuples](https://en.wikipedia.org/wiki/Tuple "Tuple"). If tuples are defined as [nested ordered pairs](https://en.wikipedia.org/wiki/Tuple#Tuples_as_nested_ordered_pairs "Tuple"), it can be identified with (*X* <sub>1</sub> ×... × *X* <sub><i>n</i> −1</sub>) × *X <sub>n</sub>*. If a tuple is defined as a function on {1, 2,..., *n* } that takes its value at i to be the i-th element of the tuple, then the Cartesian product *X* <sub>1</sub> ×... × *X* <sub><i>n</i></sub> is the set of functions

$$
{\displaystyle \{x:\{1,\ldots ,n\}\to X_{1}\cup \cdots \cup X_{n}\mid x(i)\in X_{i}{\text{ for every }}i\in \{1,\ldots ,n\}\}.}
$$

### Cartesian nth power

The **Cartesian square** of a set X is the Cartesian product *X* <sup>2</sup> = *X* × *X*. An example is the 2-dimensional [plane](https://en.wikipedia.org/wiki/Plane_(mathematics) "Plane (mathematics)") **R** <sup>2</sup> = **R** × **R** where **R** is the set of [real numbers](https://en.wikipedia.org/wiki/Real_number "Real number"):[^1] **R** <sup>2</sup> is the set of all points (*x*,*y*) where x and y are real numbers (see the [Cartesian coordinate system](https://en.wikipedia.org/wiki/Cartesian_coordinate_system "Cartesian coordinate system")).

The **Cartesian nth power** of a set X, denoted ${\displaystyle X^{n}},$ can be defined as

$$
{\displaystyle X^{n}=\underbrace {X\times X\times \cdots \times X} _{n}=\{(x_{1},\ldots ,x_{n})\mid x_{i}\in X{\text{ for every }}i\in \{1,\ldots ,n\}\}.}
$$

An example of this is **R** <sup>3</sup> = **R** × **R** × **R**, with **R** again the set of real numbers,[^1] and more generally **R** <sup><i>n</i></sup>.

The Cartesian nth power of a set X may be identified with the set of the functions mapping to X the [n-tuples](https://en.wikipedia.org/wiki/Tuple "Tuple") of elements of X. As a special case, the Cartesian 0th power of X is the [singleton set](https://en.wikipedia.org/wiki/Singleton_set "Singleton set"), that has the [empty function](https://en.wikipedia.org/wiki/Empty_function "Empty function") with [codomain](https://en.wikipedia.org/wiki/Codomain "Codomain") X as its unique element.

### Intersections, unions, complements and subsets

Let Cartesian products be given ${\displaystyle A=A_{1}\times \dots \times A_{n}}$ and ${\displaystyle B=B_{1}\times \dots \times B_{n}}.$ Then

1. ${\displaystyle A\subseteq B},$ if and only if ${\displaystyle A_{i}\subseteq B_{i}}$ for all ${\displaystyle i=1,2,\ldots ,n};$[^11]
2. ${\displaystyle A\cap B=(A_{1}\cap B_{1})\times \dots \times (A_{n}\cap B_{n})},$ at the same time, if there exists at least one ${\displaystyle i}$ such that ${\displaystyle A_{i}\cap B_{i}=\varnothing },$ then ${\displaystyle A\cap B=\varnothing };$[^11]
3. ${\displaystyle A\cup B\subseteq (A_{1}\cup B_{1})\times \dots \times (A_{n}\cup B_{n})},$ moreover, equality is possible only in the following cases:[^12]
	1. ${\displaystyle A\subseteq B}$ or ${\displaystyle B\subseteq A};$
		2. for all ${\displaystyle i=1,2,\ldots ,n\quad A_{i}=B_{i}\quad }$ except for one from ${\displaystyle i}.$
4. The complement of a Cartesian product ${\displaystyle A=A_{1}\times \dots \times A_{n}}$ can be calculated,[^12] if a *universe* is defined ${\displaystyle U=X_{1}\times \dots \times X_{n}}.$ To simplify the expressions, we introduce the following notation. Let us denote the Cartesian product as a tuple bounded by square brackets; this tuple includes the sets from which the Cartesian product is formed, e.g.:

$$
{\displaystyle A=A_{1}\times A_{2}\times \dots \times A_{n}=[A_{1}\quad A_{2}\quad \dots \quad A_{n}]}
$$

.

In *n-tuple algebra* (NTA),[^12] such a matrix-like representation of Cartesian products is called a *C-n-tuple*.

With this in mind, the union of some Cartesian products given in the same universe can be expressed as a matrix bounded by square brackets, in which the rows represent the Cartesian products involved in the union:

$$
{\displaystyle A\cup B=(A_{1}\times A_{2}\times \dots \times A_{n})\cup (B_{1}\times B_{2}\times \dots \times B_{n})=\left[{\begin{array}{cccc}A_{1}&A_{2}&\dots &A_{n}\\B_{1}&B_{2}&\dots &B_{n}\end{array}}\right].}
$$

Such a structure is called a *C-system* in NTA.

Then the complement of the Cartesian product ${\displaystyle A}$ will look like the following *C* -system expressed as a matrix of the dimension ${\displaystyle n\times n}:$

$$
{\displaystyle A^{\complement }=\left[{\begin{array}{ccccc}A_{1}^{\complement }&X_{2}&\cdots &X_{n-1}&X_{n}\\X_{1}&A_{2}^{\complement }&\cdots &X_{n-1}&X_{n}\\\vdots &\vdots &&\vdots &\vdots \\X_{1}&X_{2}&\cdots &A_{n-1}^{\complement }&X_{n}\\X_{1}&X_{2}&\cdots &X_{n-1}&A_{n}^{\complement }\end{array}}\right].}
$$

The diagonal components of this matrix ${\displaystyle A_{i}^{\complement }}$ are equal correspondingly to ${\displaystyle X_{i}\smallsetminus A_{i}}.$

In NTA, a diagonal *C* -system ${\displaystyle A^{\complement }},$ that represents the complement of a *C-n* -tuple ${\displaystyle A},$ can be written concisely as a tuple of diagonal components bounded by inverted square brackets:

$$
{\displaystyle A^{\complement }=\left]A_{1}^{\complement }\quad A_{2}^{\complement }\quad \dots \quad A_{n}^{\complement }\right[.}
$$

This structure is called a *D-n-tuple*. Then the complement of the *C* -system ${\displaystyle R}$ is a structure ${\displaystyle R^{\complement }},$ represented by a matrix of the same dimension and bounded by inverted square brackets, in which all components are equal to the complements of the components of the initial matrix ${\displaystyle R}.$ Such a structure is called a *D* -system and is calculated, if necessary, as the intersection of the *D-n* -tuples contained in it. For instance, if the following *C* -system is given:

$$
{\displaystyle R_{1}=\left[{\begin{array}{cccc}A_{1}&A_{2}&\dots &A_{n}\\B_{1}&B_{2}&\dots &B_{n}\end{array}}\right],}
$$

then its complement will be the *D* -system

$$
{\displaystyle R_{1}^{\complement }=\left]{\begin{array}{cccc}A_{1}^{\complement }&A_{2}^{\complement }&\dots &A_{n}^{\complement }\\B_{1}^{\complement }&B_{2}^{\complement }&\dots &B_{n}^{\complement }\end{array}}\right[.}
$$

Let us consider some new relations for structures with Cartesian products obtained in the process of studying the properties of NTA.[^12] The structures defined in the same universe are called *homotypic* ones.

1. *The intersection of C-systems*. Assume the homotypic *C* -systems are given ${\displaystyle P}$ and ${\displaystyle Q}.$ Their intersection will yield a *C* -system containing all non-empty intersections of each *C-n* -tuple from ${\displaystyle P}$ with each *C-n* -tuple from ${\displaystyle Q}.$
2. *Checking the inclusion of a C-n-tuple into a D-n-tuple*. For the *C-n* -tuple ${\displaystyle P=[P_{1}\quad P_{2}\quad \cdots \quad P_{N}]}$ and the *D-n* -tuple ${\displaystyle Q=\left]Q_{1}\quad Q_{2}\quad \cdots \quad Q_{N}\right[}$ holds ${\displaystyle P\subseteq Q},$ if and only if, at least for one ${\displaystyle i}$ holds ${\displaystyle P_{i}\subseteq Q_{i}}.$
3. *Checking the inclusion of a C-n-tuple into a D-system*. For the *C-n* -tuple ${\displaystyle P}$ and the *D* -system ${\displaystyle Q}$ is true ${\displaystyle P\subseteq Q},$ if and only if, for every *D-n* -tuple ${\displaystyle Q_{i}}$ from ${\displaystyle Q}$ holds ${\displaystyle P\subseteq Q_{i}}.$

### Infinite Cartesian products

It is possible to define the Cartesian product of an arbitrary (possibly [infinite](https://en.wikipedia.org/wiki/Infinity "Infinity")) [indexed family](https://en.wikipedia.org/wiki/Indexed_family "Indexed family") of sets. If I is any [index set](https://en.wikipedia.org/wiki/Index_set "Index set"), and ${\displaystyle \{X_{i}\}_{i\in I}}$ is a family of sets indexed by I, then the Cartesian product of the sets in ${\displaystyle \{X_{i}\}_{i\in I}}$ is defined to be

$$
{\displaystyle \prod _{i\in I}X_{i}=\left\{\left.f:I\to \bigcup _{i\in I}X_{i}\ \right|\ \forall i\in I.\ f(i)\in X_{i}\right\},}
$$

 that is, the set of all functions defined on the [index set](https://en.wikipedia.org/wiki/Index_set "Index set") I such that the value of the function at a particular index i is an element of *X <sub>i</sub>*. Even if each of the *X <sub>i</sub>* is nonempty, the Cartesian product may be empty if the [axiom of choice](https://en.wikipedia.org/wiki/Axiom_of_choice "Axiom of choice"), which is equivalent to the statement that every such product is nonempty, is not assumed. ${\displaystyle \prod _{i\in I}X_{i}}$ may also be denoted ${\displaystyle {\underset {i\in I}{\operatorname {\mathsf {X}} }}X_{i}}.$[^13]

For each j in I, the function

$$
{\displaystyle \pi _{j}:\prod _{i\in I}X_{i}\to X_{j},}
$$

 defined by ${\displaystyle \pi _{j}(f)=f(j)}$ is called the j **\-th [projection map](https://en.wikipedia.org/wiki/Projection_(mathematics) "Projection (mathematics)")**.

**Cartesian power** is a Cartesian product where all the factors *X <sub>i</sub>* are the same set X. In this case,

$$
{\displaystyle \prod _{i\in I}X_{i}=\prod _{i\in I}X}
$$

 is the set of all functions from I to X, and is frequently denoted *X <sup>I</sup>*. This case is important in the study of [cardinal exponentiation](https://en.wikipedia.org/wiki/Cardinal_exponentiation "Cardinal exponentiation"). An important special case is when the index set is ${\displaystyle \mathbb {N} },$ the [natural numbers](https://en.wikipedia.org/wiki/Natural_number "Natural number"): this Cartesian product is the set of all infinite sequences with the i-th term in its corresponding set *X <sub>i</sub>*. For example, each element of

$$
{\displaystyle \prod _{n=1}^{\infty }\mathbb {R} =\mathbb {R} \times \mathbb {R} \times \cdots }
$$

 can be visualized as a [vector](https://en.wikipedia.org/wiki/Euclidean_vector "Euclidean vector") with countably infinite real number components. This set is frequently denoted ${\displaystyle \mathbb {R} ^{\omega }},$ or ${\displaystyle \mathbb {R} ^{\mathbb {N} }}.$

## Other forms

### Abbreviated form

If several sets are being multiplied together (e.g., *X* <sub>1</sub>, *X* <sub>2</sub>, *X* <sub>3</sub>,...), then some authors [^14] choose to abbreviate the Cartesian product as simply × *X* <sub><i>i</i></sub>.

### Cartesian product of functions

If f is a function from X to A and g is a function from Y to B, then their Cartesian product *f* × *g* is a function from *X* × *Y* to *A* × *B* with

$$
{\displaystyle (f\times g)(x,y)=(f(x),g(y)).}
$$

This can be extended to [tuples](https://en.wikipedia.org/wiki/Tuple "Tuple") and infinite collections of functions. This is different from the standard Cartesian product of functions considered as sets.

### Cylinder

Let ${\displaystyle A}$ be a set and ${\displaystyle B\subseteq A}.$ Then the *cylinder* of ${\displaystyle B}$ with respect to ${\displaystyle A}$ is the Cartesian product ${\displaystyle B\times A}$ of ${\displaystyle B}$ and ${\displaystyle A}.$

Normally, ${\displaystyle A}$ is considered to be the [universe](https://en.wikipedia.org/wiki/Universe_(mathematics) "Universe (mathematics)") of the context and is left away. For example, if ${\displaystyle B}$ is a subset of the natural numbers ${\displaystyle \mathbb {N} },$ then the cylinder of ${\displaystyle B}$ is ${\displaystyle B\times \mathbb {N} }.$

## Definitions outside set theory

### Category theory

Although the Cartesian product is traditionally applied to sets, [category theory](https://en.wikipedia.org/wiki/Category_theory "Category theory") provides a more general interpretation of the [product](https://en.wikipedia.org/wiki/Product_(category_theory) "Product (category theory)") of mathematical structures. Product is the simplest example of categorical limit, where the indexing category is discrete. As category of sets can be identified with discrete categories and embedded this way as full subcategory of ${\displaystyle \operatorname {Cat} }$ the diagrams indexing products can be reduced to indexing sets matching the set-theoretic definition.

### Graph theory

In [graph theory](https://en.wikipedia.org/wiki/Graph_theory "Graph theory"), the [Cartesian product of two graphs](https://en.wikipedia.org/wiki/Cartesian_product_of_graphs "Cartesian product of graphs") G and H is the graph denoted by *G* × *H*, whose [vertex](https://en.wikipedia.org/wiki/Vertex_(graph_theory) "Vertex (graph theory)") set is the (ordinary) Cartesian product *V* (*G*) × *V* (*H*) and such that two vertices (*u*,*v*) and (*u* ′,*v* ′) are adjacent in *G* × *H*, if and only if *u* = *u* ′ and v is adjacent with v′ in H, *or* *v* = *v* ′ and u is adjacent with u′ in G. The Cartesian product of graphs is not a [product](https://en.wikipedia.org/wiki/Product_(category_theory) "Product (category theory)") in the sense of category theory. Instead, the categorical product is known as the [tensor product of graphs](https://en.wikipedia.org/wiki/Tensor_product_of_graphs "Tensor product of graphs").

[^1]: [Weisstein, Eric W.](https://en.wikipedia.org/wiki/Eric_W._Weisstein "Eric W. Weisstein") ["Cartesian Product"](https://mathworld.wolfram.com/CartesianProduct.html). *[MathWorld](https://en.wikipedia.org/wiki/MathWorld "MathWorld")*. Retrieved September 5, 2020.

[^2]: Warner, S. (1990). *Modern Algebra*. [Dover Publications](https://en.wikipedia.org/wiki/Dover_Publications "Dover Publications"). p. 6.

[^3]: Nykamp, Duane. ["Cartesian product definition"](https://mathinsight.org/definition/cartesian_product). *Math Insight*. Retrieved September 5, 2020.

[^4]: ["Cartesian Product"](https://web.archive.org/web/20200718035119/http://web.mnstate.edu/peil/MDEV102/U1/S7/Cartesian4.htm). *web.mnstate.edu*. Archived from [the original](http://web.mnstate.edu/peil/MDEV102/U1/S7/Cartesian4.htm) on July 18, 2020. Retrieved September 5, 2020.

[^5]: ["Cartesian"](https://www.merriam-webster.com/dictionary/Cartesian). *Merriam-Webster.com*. 2009. Retrieved December 1, 2009.

[^6]: Corry, S. ["A Sketch of the Rudiments of Set Theory"](https://www2.lawrence.edu/fast/corrys/Math300/SetTheory.pdf) (PDF). Retrieved May 5, 2023.

[^7]: Goldberg, Samuel (1986). [*Probability: An Introduction*](https://books.google.com/books?id=CmzFx9rB_FcC&pg=PA41). Dover Books on Mathematics. Courier Corporation. p. 41. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [9780486652528](https://en.wikipedia.org/wiki/Special:BookSources/9780486652528 "Special:BookSources/9780486652528").

[^8]: Singh, S. (August 27, 2009). *Cartesian product*. Retrieved from the Connexions Web site: [http://cnx.org/content/m15207/1.5/](http://cnx.org/content/m15207/1.5/)

[^9]: Cartesian Product of Subsets. (February 15, 2011). *ProofWiki*. Retrieved 05:06, August 1, 2011 from [https://proofwiki.org/w/index.php?title=Cartesian\_Product\_of\_Subsets&oldid=45868](https://proofwiki.org/w/index.php?title=Cartesian_Product_of_Subsets&oldid=45868) [Archived](https://web.archive.org/web/20231011035531/https://proofwiki.org/w/index.php?title=Cartesian_Product_of_Subsets&oldid=45868) October 11, 2023, at the [Wayback Machine](https://en.wikipedia.org/wiki/Wayback_Machine "Wayback Machine")

[^10]: Peter S. (1998). A Crash Course in the Mathematics of Infinite Sets. *St. John's Review, 44* (2), 35–59. Retrieved August 1, 2011, from [http://www.mathpath.org/concepts/infinity.htm](http://www.mathpath.org/concepts/infinity.htm)

[^11]: [Bourbaki, N.](https://en.wikipedia.org/wiki/Nicolas_Bourbaki "Nicolas Bourbaki") (2006). [*Théorie des ensembles*](https://thelib.net/1442498-theorie-des-ensembles.html?ysclid=m7h7w9w1ck807082965). Springer. pp. E II.34– E II.38.

[^12]: Kulik, B.; Fridman, A. (2022). [*Complicated Methods of Logical Analysis Based on Simple Mathematics*](https://www.cambridgescholars.com/product/978-1-5275-8014-5). Cambridge Scholars Publishing. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-1-5275-8014-5](https://en.wikipedia.org/wiki/Special:BookSources/978-1-5275-8014-5 "Special:BookSources/978-1-5275-8014-5").

[^13]: F. R. Drake, *Set Theory: An Introduction to Large Cardinals*, p. 24. Studies in Logic and the Foundations of Mathematics, vol. 76 (1978). ISBN 0-7204-2200-0.

[^14]: Osborne, M., and Rubinstein, A., 1994. *A Course in Game Theory*. MIT Press.
