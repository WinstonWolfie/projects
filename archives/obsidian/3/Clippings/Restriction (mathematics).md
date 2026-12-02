---
title: "Restriction (mathematics)"
source: "https://en.wikipedia.org/wiki/Restriction_(mathematics)"
author:
  - "[[Wikipedia]]"
published: 2005-03-10
created: 2026-09-22
description:
tags:
  - "clippings"
---

[[restriction]]

In [mathematics](https://en.wikipedia.org/wiki/Mathematics "Mathematics"), [[restriction]]

## Formal definition

Let ${\displaystyle f:E\to F}$ be a function from a [set](https://en.wikipedia.org/wiki/Set_(mathematics) "Set (mathematics)") ${\displaystyle E}$ to a set ${\displaystyle F.}$ If a set ${\displaystyle A}$ is a [subset](https://en.wikipedia.org/wiki/Subset "Subset") of ${\displaystyle E,}$ then the **restriction of** ${\displaystyle f}$ **to** ${\displaystyle A}$ is the function [^1]

$$
{\displaystyle {f|}_{A}:A\to F}
$$

 given by ${\displaystyle {f|}_{A}(x)=f(x)}$ for ${\displaystyle x\in A.}$ Informally, the restriction of ${\displaystyle f}$ to ${\displaystyle A}$ is the same function as ${\displaystyle f,}$ but is only defined on ${\displaystyle A}$.

If the function ${\displaystyle f}$ is thought of as a [relation](https://en.wikipedia.org/wiki/Relation_(mathematics) "Relation (mathematics)") ${\displaystyle (x,f(x))}$ on the [Cartesian product](https://en.wikipedia.org/wiki/Cartesian_product "Cartesian product") ${\displaystyle E\times F,}$ then the restriction of ${\displaystyle f}$ to ${\displaystyle A}$ can be represented by its [graph](https://en.wikipedia.org/wiki/Graph_of_a_function "Graph of a function"),

${\displaystyle G({f|}_{A})=\{(x,f(x))\in G(f):x\in A\}=G(f)\cap (A\times F),}$

where the pairs ${\displaystyle (x,f(x))}$ represent [ordered pairs](https://en.wikipedia.org/wiki/Ordered_pair "Ordered pair") in the graph ${\displaystyle G.}$

### Extensions

A function ${\displaystyle F}$ is said to be an *extension* of another function ${\displaystyle f}$ if whenever ${\displaystyle x}$ is in the domain of ${\displaystyle f}$ then ${\displaystyle x}$ is also in the domain of ${\displaystyle F}$ and ${\displaystyle f(x)=F(x).}$ That is, if ${\displaystyle \operatorname {domain} f\subseteq \operatorname {domain} F}$ and ${\displaystyle F{\big \vert }_{\operatorname {domain} f}=f.}$

A *[linear extension](https://en.wikipedia.org/wiki/Linear_extension_of_a_function "Linear extension of a function")* (respectively, *[continuous extension](https://en.wikipedia.org/wiki/Continuous_extension "Continuous extension")*, etc.) of a function ${\displaystyle f}$ is an extension of ${\displaystyle f}$ that is also a [linear map](https://en.wikipedia.org/wiki/Linear_map "Linear map") (respectively, a [continuous map](https://en.wikipedia.org/wiki/Continuous_function "Continuous function"), etc.).

## Examples

1. The restriction of the [non-injective](https://en.wikipedia.org/wiki/Injective_function "Injective function") function ${\displaystyle f:\mathbb {R} \to \mathbb {R} ,\ x\mapsto x^{2}}$ to the domain ${\displaystyle \mathbb {R} _{+}=[0,\infty )}$ is the injection ${\displaystyle f:\mathbb {R} _{+}\to \mathbb {R} ,\ x\mapsto x^{2}.}$
2. The [factorial](https://en.wikipedia.org/wiki/Factorial "Factorial") function is the restriction of the [gamma function](https://en.wikipedia.org/wiki/Gamma_function "Gamma function") to the positive integers, with the argument shifted by one: ${\displaystyle {\Gamma |}_{\mathbb {Z} ^{+}}\!(n)=(n-1)!}$

## Properties of restrictions

- Restricting a function ${\displaystyle f:X\rightarrow Y}$ to its entire domain ${\displaystyle X}$ gives back the original function, that is, ${\displaystyle f|_{X}=f.}$
- Restricting a function twice is the same as restricting it once, that is, if ${\displaystyle A\subseteq B\subseteq \operatorname {dom} f,}$ then ${\displaystyle \left(f|_{B}\right)|_{A}=f|_{A}.}$
- The restriction of the [identity function](https://en.wikipedia.org/wiki/Identity_function "Identity function") on a set ${\displaystyle X}$ to a subset ${\displaystyle A}$ of ${\displaystyle X}$ is just the [inclusion map](https://en.wikipedia.org/wiki/Inclusion_map "Inclusion map") from ${\displaystyle A}$ into ${\displaystyle X.}$ [^2]
- The restriction of a [continuous function](https://en.wikipedia.org/wiki/Continuous_function "Continuous function") is continuous.[^3] [^4]

## Applications

### Inverse functions

For a function to have an inverse, it must be [one-to-one](https://en.wikipedia.org/wiki/Injective_function "Injective function"). If a function ${\displaystyle f}$ is not one-to-one, it may be possible to define a **partial inverse** of ${\displaystyle f}$ by restricting the domain. For example, the function

$$
{\displaystyle f(x)=x^{2}}
$$

 defined on the whole of ${\displaystyle \mathbb {R} }$ is not one-to-one since ${\displaystyle x^{2}=(-x)^{2}}$ for any ${\displaystyle x\in \mathbb {R} .}$ However, the function becomes one-to-one if we restrict to the domain ${\displaystyle \mathbb {R} _{\geq 0}=[0,\infty ),}$ in which case

$$
{\displaystyle f^{-1}(y)={\sqrt {y}}.}
$$

(If we instead restrict to the domain ${\displaystyle (-\infty ,0],}$ then the inverse is the negative of the square root of ${\displaystyle y.}$) Alternatively, there is no need to restrict the domain if we allow the inverse to be a [multivalued function](https://en.wikipedia.org/wiki/Multivalued_function "Multivalued function").

### Selection operators

In [relational algebra](https://en.wikipedia.org/wiki/Relational_algebra "Relational algebra"), a [selection](https://en.wikipedia.org/wiki/Selection_(relational_algebra) "Selection (relational algebra)") (sometimes called a restriction to avoid confusion with [SQL](https://en.wikipedia.org/wiki/SQL "SQL") 's use of SELECT) is a [unary operation](https://en.wikipedia.org/wiki/Unary_operation "Unary operation") written as ${\displaystyle \sigma _{a\theta b}(R)}$ or ${\displaystyle \sigma _{a\theta v}(R)}$ where:

- ${\displaystyle a}$ and ${\displaystyle b}$ are attribute names,
- ${\displaystyle \theta }$ is a [binary operation](https://en.wikipedia.org/wiki/Binary_operation "Binary operation") in the set ${\displaystyle \{<,\leq ,=,\neq ,\geq ,>\},}$
- ${\displaystyle v}$ is a value constant,
- ${\displaystyle R}$ is a [relation](https://en.wikipedia.org/wiki/Relation_(database) "Relation (database)").

The selection ${\displaystyle \sigma _{a\theta b}(R)}$ selects all those [tuples](https://en.wikipedia.org/wiki/Tuple "Tuple") in ${\displaystyle R}$ for which ${\displaystyle \theta }$ holds between the ${\displaystyle a}$ and the ${\displaystyle b}$ attribute.

The selection ${\displaystyle \sigma _{a\theta v}(R)}$ selects all those tuples in ${\displaystyle R}$ for which ${\displaystyle \theta }$ holds between the ${\displaystyle a}$ attribute and the value ${\displaystyle v.}$

Thus, the selection operator restricts to a subset of the entire database.

### The pasting lemma

The pasting lemma is a result in [topology](https://en.wikipedia.org/wiki/Topology "Topology") that relates the continuity of a function with the continuity of its restrictions to subsets.

Let ${\displaystyle X,Y}$ be two closed subsets (or two open subsets) of a topological space ${\displaystyle A}$ such that ${\displaystyle A=X\cup Y,}$ and let ${\displaystyle B}$ also be a topological space. If ${\displaystyle f:A\to B}$ is continuous when restricted to both ${\displaystyle X}$ and ${\displaystyle Y,}$ then ${\displaystyle f}$ is continuous.

This result allows one to take two continuous functions defined on closed (or open) subsets of a topological space and create a new one.

### Sheaves

[Sheaves](https://en.wikipedia.org/wiki/Sheaf_theory "Sheaf theory") provide a way of generalizing restrictions to objects besides functions.

In [sheaf theory](https://en.wikipedia.org/wiki/Sheaf_theory "Sheaf theory"), one assigns an object ${\displaystyle F(U)}$ in a [category](https://en.wikipedia.org/wiki/Category_(category_theory) "Category (category theory)") to each [open set](https://en.wikipedia.org/wiki/Open_set "Open set") ${\displaystyle U}$ of a [topological space](https://en.wikipedia.org/wiki/Topological_space "Topological space"), and requires that the objects satisfy certain conditions. The most important condition is that there are *restriction [morphisms](https://en.wikipedia.org/wiki/Morphism "Morphism")* between every pair of objects associated to nested open sets; that is, if ${\displaystyle V\subseteq U,}$ then there is a morphism ${\displaystyle \operatorname {res} _{V,U}:F(U)\to F(V)}$ satisfying the following properties, which are designed to mimic the restriction of a function:

- For every open set ${\displaystyle U}$ of ${\displaystyle X,}$ the restriction morphism ${\displaystyle \operatorname {res} _{U,U}:F(U)\to F(U)}$ is the identity morphism on ${\displaystyle F(U).}$
- If we have three open sets ${\displaystyle W\subseteq V\subseteq U,}$ then the [composite](https://en.wikipedia.org/wiki/Function_composition "Function composition") ${\displaystyle \operatorname {res} _{W,V}\circ \operatorname {res} _{V,U}=\operatorname {res} _{W,U}.}$
- (Locality) If ${\displaystyle \left(U_{i}\right)}$ is an open [covering](https://en.wikipedia.org/wiki/Cover_(topology) "Cover (topology)") of an open set ${\displaystyle U,}$ and if ${\displaystyle s,t\in F(U)}$ are such that ${\displaystyle s{\big \vert }_{U_{i}}=t{\big \vert }_{U_{i}}}$ for each set ${\displaystyle U_{i}}$ of the covering, then ${\displaystyle s=t}$; and
- (Gluing) If ${\displaystyle \left(U_{i}\right)}$ is an open covering of an open set ${\displaystyle U,}$ and if for each ${\displaystyle i}$ a section ${\displaystyle x_{i}\in F\left(U_{i}\right)}$ is given such that for each pair ${\displaystyle U_{i},U_{j}}$ of the covering sets the restrictions of ${\displaystyle s_{i}}$ and ${\displaystyle s_{j}}$ agree on the overlaps: ${\displaystyle s_{i}{\big \vert }_{U_{i}\cap U_{j}}=s_{j}{\big \vert }_{U_{i}\cap U_{j}},}$ then there is a section ${\displaystyle s\in F(U)}$ such that ${\displaystyle s{\big \vert }_{U_{i}}=s_{i}}$ for each ${\displaystyle i.}$

The collection of all such objects is called a **sheaf**. If only the first two properties are satisfied, it is a **pre-sheaf**.

## Left- and right-restriction

More generally, the restriction (or **domain restriction** or **left-restriction**) ${\displaystyle A\triangleleft R}$ of a [binary relation](https://en.wikipedia.org/wiki/Binary_relation "Binary relation") ${\displaystyle R}$ between ${\displaystyle E}$ and ${\displaystyle F}$ may be defined as a relation having domain ${\displaystyle A,}$ codomain ${\displaystyle F}$ and graph ${\displaystyle G(A\triangleleft R)=\{(x,y)\in F(R):x\in A\}.}$ Similarly, one can define a **right-restriction** or **range restriction** ${\displaystyle R\triangleright B.}$ Indeed, one could define a restriction to [${\displaystyle n}$ -ary](https://en.wikipedia.org/wiki/Arity "Arity") relations, as well as to [subsets](https://en.wikipedia.org/wiki/Subset "Subset") understood as relations, such as ones of the [Cartesian product](https://en.wikipedia.org/wiki/Cartesian_product "Cartesian product") ${\displaystyle E\times F}$ for binary relations. These cases do not fit into the scheme of [sheaves](https://en.wikipedia.org/wiki/Sheaf_(mathematics) "Sheaf (mathematics)").

## Anti-restriction

The **domain anti-restriction** (or **domain subtraction**) of a function or binary relation ${\displaystyle R}$ (with domain ${\displaystyle E}$ and codomain ${\displaystyle F}$) by a set ${\displaystyle A}$ may be defined as ${\displaystyle (E\setminus A)\triangleleft R}$; it removes all elements of ${\displaystyle A}$ from the domain ${\displaystyle E.}$ It is sometimes denoted ${\displaystyle A}$ ⩤ ${\displaystyle R.}$ [^5] Similarly, the **range anti-restriction** (or **range subtraction**) of a function or binary relation ${\displaystyle R}$ by a set ${\displaystyle B}$ is defined as ${\displaystyle R\triangleright (F\setminus B)}$; it removes all elements of ${\displaystyle B}$ from the codomain ${\displaystyle F.}$ It is sometimes denoted ${\displaystyle R}$ ⩥ ${\displaystyle B.}$

[^1]: Stoll, Robert (1974). [*Sets, Logic and Axiomatic Theories*](https://archive.org/details/setslogicaxiomat0000stol/page/5) (2nd ed.). San Francisco: W. H. Freeman and Company. pp. \[36\]. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [0-7167-0457-9](https://en.wikipedia.org/wiki/Special:BookSources/0-7167-0457-9 "Special:BookSources/0-7167-0457-9").

[^2]: [Halmos, Paul](https://en.wikipedia.org/wiki/Paul_Halmos "Paul Halmos") (1960). *[Naive Set Theory](https://en.wikipedia.org/wiki/Naive_Set_Theory_(book) "Naive Set Theory (book)")*. Princeton, NJ: D. Van Nostrand. Reprinted by Springer-Verlag, New York, 1974. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [0-387-90092-6](https://en.wikipedia.org/wiki/Special:BookSources/0-387-90092-6 "Special:BookSources/0-387-90092-6") (Springer-Verlag edition). Reprinted by Martino Fine Books, 2011. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-1-61427-131-4](https://en.wikipedia.org/wiki/Special:BookSources/978-1-61427-131-4 "Special:BookSources/978-1-61427-131-4") (Paperback edition).

[^3]: [Munkres, James R.](https://en.wikipedia.org/wiki/James_Munkres "James Munkres") (2000). *Topology* (2nd ed.). Upper Saddle River: Prentice Hall. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [0-13-181629-2](https://en.wikipedia.org/wiki/Special:BookSources/0-13-181629-2 "Special:BookSources/0-13-181629-2").

[^4]: Adams, Colin Conrad; Franzosa, Robert David (2008). *Introduction to Topology: Pure and Applied*. Pearson Prentice Hall. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-13-184869-6](https://en.wikipedia.org/wiki/Special:BookSources/978-0-13-184869-6 "Special:BookSources/978-0-13-184869-6").

[^5]: Dunne, S. and Stoddart, Bill *Unifying Theories of Programming: First International Symposium, UTP 2006, Walworth Castle, County Durham, UK, February 5–7, 2006, Revised Selected... Computer Science and General Issues)*. Springer (2006)
