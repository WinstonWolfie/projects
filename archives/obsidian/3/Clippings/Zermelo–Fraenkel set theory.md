---
title: "Zermelo–Fraenkel set theory"
source: "https://en.wikipedia.org/wiki/Zermelo%E2%80%93Fraenkel_set_theory#Axioms"
author:
  - "[[Wikipedia]]"
published: 2002-11-27
created: 2026-10-04
description:
tags:
  - "clippings"
---

![Ernst Zermelo (1871-1953)](https://en.wikipedia.org/wiki/File:Ernst_Zermelo.jpeg)

Ernst Zermelo (1871–1953)

In [set theory](https://en.wikipedia.org/wiki/Set_theory "Set theory"), [[Zermelo–Fraenkel set theory]]

Informally,[^3] Zermelo–Fraenkel set theory is intended to formalize a single primitive notion, that of a [hereditary](https://en.wikipedia.org/wiki/Hereditary_set "Hereditary set") [well-founded](https://en.wikipedia.org/wiki/Well-founded "Well-founded") [set](https://en.wikipedia.org/wiki/Set_(mathematics) "Set (mathematics)"), so that all [entities](https://en.wiktionary.org/wiki/entity "wikt:entity") in the [universe of discourse](https://en.wikipedia.org/wiki/Universe_of_discourse "Universe of discourse") are such sets. Thus the [axioms](https://en.wikipedia.org/wiki/Axiom "Axiom") of Zermelo–Fraenkel set theory refer only to [pure sets](https://en.wikipedia.org/wiki/Pure_set "Pure set") and prevent its [models](https://en.wikipedia.org/wiki/Model_theory "Model theory") from containing [urelements](https://en.wikipedia.org/wiki/Urelement "Urelement") (elements that are not themselves sets). Furthermore, [proper classes](https://en.wikipedia.org/wiki/Proper_class "Proper class") (collections of [mathematical objects](https://en.wikipedia.org/wiki/Mathematical_object "Mathematical object") defined by a property shared by their members where the collections are too big to be sets) can only be treated indirectly. Specifically, Zermelo–Fraenkel set theory does not allow for the existence of a [universal set](https://en.wikipedia.org/wiki/Universal_set "Universal set") (a set containing all sets) nor for [unrestricted comprehension](https://en.wikipedia.org/wiki/Unrestricted_comprehension "Unrestricted comprehension"), thereby avoiding Russell's paradox. [Von Neumann–Bernays–Gödel set theory](https://en.wikipedia.org/wiki/Von_Neumann%E2%80%93Bernays%E2%80%93G%C3%B6del_set_theory "Von Neumann–Bernays–Gödel set theory") (NBG) is a commonly used [conservative extension](https://en.wikipedia.org/wiki/Conservative_extension "Conservative extension") of Zermelo–Fraenkel set theory that does allow explicit treatment of proper classes.

There are many equivalent formulations of the axioms of Zermelo–Fraenkel set theory. Most of the axioms state the existence of particular sets defined from other sets. For example, the [axiom of pairing](https://en.wikipedia.org/wiki/Axiom_of_pairing "Axiom of pairing") implies that given any two sets ${\displaystyle a}$ and ${\displaystyle b}$ there is a new set ${\displaystyle \{a,b\}}$ containing exactly ${\displaystyle a}$ and ${\displaystyle b}.$^1] Other axioms describe properties of set membership. A goal of the axioms is that each axiom should be true if interpreted as a statement about the collection of all sets in the [von Neumann universe](https://en.wikipedia.org/wiki/Von_Neumann_universe "Von Neumann universe") (also known as the cumulative hierarchy).

The [metamathematics](https://en.wikipedia.org/wiki/Metamathematics "Metamathematics") of Zermelo–Fraenkel set theory has been extensively studied. Landmark results in this area established the [logical independence](https://en.wikipedia.org/wiki/Independence_(mathematical_logic) "Independence (mathematical logic)") of the axiom of choice from the remaining Zermelo-Fraenkel axioms and of the [continuum hypothesis](https://en.wikipedia.org/wiki/Continuum_hypothesis "Continuum hypothesis") from ZFC. The [consistency](https://en.wikipedia.org/wiki/Consistency "Consistency") of a theory such as ZFC cannot be proved within the theory itself, as shown by [Gödel's second incompleteness theorem](https://en.wikipedia.org/wiki/G%C3%B6del's_second_incompleteness_theorem "Gödel's second incompleteness theorem").

## History

The modern study of [set theory](https://en.wikipedia.org/wiki/Set_theory "Set theory") was initiated by [Georg Cantor](https://en.wikipedia.org/wiki/Georg_Cantor "Georg Cantor") and [Richard Dedekind](https://en.wikipedia.org/wiki/Richard_Dedekind "Richard Dedekind") in the 1870s. However, the discovery of [paradoxes](https://en.wikipedia.org/wiki/Paradoxes_of_set_theory "Paradoxes of set theory") in [naive set theory](https://en.wikipedia.org/wiki/Naive_set_theory "Naive set theory"), such as [Russell's paradox](https://en.wikipedia.org/wiki/Russell's_paradox "Russell's paradox"), led to the desire for a more rigorous form of set theory that was free of these paradoxes.

In 1908, [Ernst Zermelo](https://en.wikipedia.org/wiki/Ernst_Zermelo "Ernst Zermelo") proposed the first [axiomatic set theory](https://en.wikipedia.org/wiki/Axiomatic_set_theory "Axiomatic set theory"), [Zermelo set theory](https://en.wikipedia.org/wiki/Zermelo_set_theory "Zermelo set theory").[^4] However, as first pointed out by [Abraham Fraenkel](https://en.wikipedia.org/wiki/Abraham_Fraenkel "Abraham Fraenkel") in a 1921 letter to Zermelo, this theory was incapable of proving the existence of certain sets and [cardinal numbers](https://en.wikipedia.org/wiki/Cardinal_number "Cardinal number") whose existence was taken for granted by most set theorists of the time, notably the cardinal number [aleph-omega (${\displaystyle \aleph _{\omega }}$)](https://en.wikipedia.org/wiki/Aleph_number#Aleph-omega "Aleph number") and the set ${\displaystyle \{Z_{0},{\mathcal {P}}(Z_{0}),{\mathcal {P}}({\mathcal {P}}(Z_{0})),{\mathcal {P}}({\mathcal {P}}({\mathcal {P}}(Z_{0}))),...\},}$ where ${\displaystyle Z_{0}}$ is any infinite set and ${\displaystyle {\mathcal {P}}}$ is the [power set](https://en.wikipedia.org/wiki/Power_set "Power set") operation.[^5] Moreover, one of Zermelo's axioms invoked a concept, that of a "definite" property, whose operational meaning was not clear. In 1922, Fraenkel and [Thoralf Skolem](https://en.wikipedia.org/wiki/Thoralf_Skolem "Thoralf Skolem") independently proposed operationalizing a "definite" property as one that could be formulated as a well-formed formula in a [first-order logic](https://en.wikipedia.org/wiki/First-order_logic "First-order logic") whose [atomic formulas](https://en.wikipedia.org/wiki/Atomic_formula "Atomic formula") were limited to set membership and identity. They also independently proposed replacing the [axiom schema of specification](https://en.wikipedia.org/wiki/Axiom_schema_of_specification "Axiom schema of specification") with the [axiom schema of replacement](https://en.wikipedia.org/wiki/Axiom_schema_of_replacement "Axiom schema of replacement"). Appending this schema, as well as the [axiom of regularity](https://en.wikipedia.org/wiki/Axiom_of_regularity "Axiom of regularity") (first proposed by [John von Neumann](https://en.wikipedia.org/wiki/John_von_Neumann "John von Neumann")),[^6] to Zermelo set theory yields the theory ZFC.

## Formal language

Formally, ZFC is a [one-sorted theory](https://en.wikipedia.org/wiki/Many-sorted_first-order_logic "Many-sorted first-order logic") in [first-order logic](https://en.wikipedia.org/wiki/First-order_logic "First-order logic"). The equality symbol can be treated as either a primitive logical symbol or a high-level abbreviation for having exactly the same elements. The former approach is the most common. The [signature](https://en.wikipedia.org/wiki/Signature_(mathematical_logic) "Signature (mathematical logic)") has a single predicate symbol, usually denoted ${\displaystyle \in },$which is a predicate symbol of arity 2 (a binary relation symbol). This symbol symbolizes a [set membership](https://en.wikipedia.org/wiki/Set_membership "Set membership") relation. For example, the [formula](https://en.wikipedia.org/wiki/Well-formed_formula "Well-formed formula") ${\displaystyle a\in b}$ means that *${\displaystyle a}$ is an element of the set ${\displaystyle b}$* (also read as *${\displaystyle a}$ is a member of ${\displaystyle b}$*).

There are different ways to formulate the formal language. Some authors may choose a different set of connectives or quantifiers. For example, the logical connective NAND alone can encode the other connectives, a property known as [functional completeness](https://en.wikipedia.org/wiki/Functional_completeness "Functional completeness"). This section attempts to strike a balance between simplicity and intuitiveness.

The language's alphabet consists of:

- A countably infinite number of variables used for representing sets
- The logical connectives ${\displaystyle \lnot },$${\displaystyle \land },$${\displaystyle \lor }$
- The quantifier symbols ${\displaystyle \forall },$${\displaystyle \exists }$
- The equality symbol ${\displaystyle =}$
- The set membership symbol ${\displaystyle \in }$
- Brackets ( )

With this alphabet, the recursive rules for forming [well-formed formulae](https://en.wikipedia.org/wiki/Well-formed_formulae "Well-formed formulae") (wff) are as follows:

- Let ${\displaystyle x}$ and ${\displaystyle y}$ be [metavariables](https://en.wikipedia.org/wiki/Metavariable "Metavariable") for any variables. These are the two ways to build [atomic formulae](https://en.wikipedia.org/wiki/Atomic_formula "Atomic formula") (the simplest wffs):
	- ${\displaystyle x=y}$
		- ${\displaystyle x\in y}$
- Let ${\displaystyle \phi }$ and ${\displaystyle \psi }$ be metavariables for any wff, and ${\displaystyle x}$ be a metavariable for any variable. These are valid wff constructions:
	- ${\displaystyle \lnot \phi }$
		- ${\displaystyle (\phi \land \psi )}$
		- ${\displaystyle (\phi \lor \psi )}$
		- ${\displaystyle \forall x\phi }$
		- ${\displaystyle \exists x\phi }$

A well-formed formula can be thought as a syntax tree. The leaf nodes are always atomic formulae. Nodes ${\displaystyle \land }$ and ${\displaystyle \lor }$ have exactly two child nodes, while nodes ${\displaystyle \lnot },$${\displaystyle \forall x}$ and ${\displaystyle \exists x}$ have exactly one. There are countably infinitely many wffs; however, each wff has a finite number of nodes.

## Axioms

There are many equivalent formulations of the ZFC axioms.[^7] The following particular axiom set is from [Kunen (1980)](#CITEREFKunen1980). The axioms in order below are expressed in a mixture of [first-order logic](https://en.wikipedia.org/wiki/First-order_logic "First-order logic") and high-level abbreviations.

Axioms 1–8 form ZF, while the axiom 9 turns ZF into ZFC. Following [Kunen (1980)](#CITEREFKunen1980), we use the equivalent [well-ordering theorem](https://en.wikipedia.org/wiki/Well-ordering_theorem "Well-ordering theorem") in place of the [axiom of choice](https://en.wikipedia.org/wiki/Axiom_of_choice "Axiom of choice") for axiom 9.

All formulations of ZFC imply that at least one set exists. Kunen includes an axiom that directly asserts the existence of a set, although he notes that he does so only "for emphasis".[^8] Its omission here can be justified in two ways. First, in the standard semantics of first-order logic in which ZFC is typically formalized, the [domain of discourse](https://en.wikipedia.org/wiki/Domain_of_discourse "Domain of discourse") must be nonempty. Hence, it is a logical theorem of first-order logic that something exists – usually expressed as the assertion that something is identical to itself, ${\displaystyle \exists x(x=x)}.$Consequently, it is a theorem of every first-order theory that something exists. However, as noted above, because in the intended semantics of ZFC, there are only sets, the interpretation of this logical theorem in the context of ZFC is that some *set* exists. Hence, there is no need for a separate axiom asserting that a set exists. Second, however, even if ZFC is formulated in so-called [free logic](https://en.wikipedia.org/wiki/Free_logic "Free logic"), in which it is not provable from logic alone that something exists, the axiom of infinity asserts that an *infinite* set exists. This implies that *a* set exists, and so, once again, it is superfluous to include an axiom asserting as much.

### Axiom of extensionality - 1

Two sets are equal (are the same set) if they have the same elements.

 ${\displaystyle \forall x\forall y[\forall z(z\in x\Leftrightarrow z\in y)\Rightarrow x=y].}$

The converse of this axiom follows from the substitution property of [equality](https://en.wikipedia.org/wiki/Equality_(mathematics) "Equality (mathematics)"). ZFC is constructed in first-order logic. Some formulations of first-order logic include identity; others do not. If the variety of first-order logic in which one is constructing set theory does not include equality " ${\displaystyle =}$ ", ${\displaystyle x=y}$ may be defined as an abbreviation for the following formula:[^9] ${\displaystyle \forall z[z\in x\Leftrightarrow z\in y]\land \forall w[x\in w\Leftrightarrow y\in w].}$

In this case, the axiom of extensionality can be reformulated as

 ${\displaystyle \forall x\forall y[\forall z(z\in x\Leftrightarrow z\in y)\Rightarrow \forall w(x\in w\Leftrightarrow y\in w)],}$

which says that if ${\displaystyle x}$ and ${\displaystyle y}$ have the same elements, then they belong to the same sets.[^10]

### Axiom of regularity (also called the axiom of foundation) - 2

Every non-empty set ${\displaystyle x}$ contains a member ${\displaystyle y}$ such that ${\displaystyle x}$ and ${\displaystyle y}$ are [disjoint sets](https://en.wikipedia.org/wiki/Disjoint_sets "Disjoint sets").

${\displaystyle \forall x[(\exists a(a\in x))\Rightarrow \exists y(y\in x\land \lnot \exists z(z\in y\land z\in x))].}$ [^11]

or in modern notation: ${\displaystyle \forall x\,(x\neq \varnothing \Rightarrow \exists y(y\in x\land y\cap x=\varnothing )).}$

With the axioms of pairing and union, this implies that no set is an element of itself. With the axioms of infinity, replacement, and union, this implies that every set has an [ordinal](https://en.wikipedia.org/wiki/Ordinal_number "Ordinal number") [rank](https://en.wikipedia.org/wiki/Rank_(set_theory) "Rank (set theory)").

### Axiom schema of specification (or of separation, or of restricted comprehension) - 3

Subsets are commonly constructed using [set builder notation](https://en.wikipedia.org/wiki/Set_builder_notation "Set builder notation"). For example, the even integers can be constructed as the subset of the integers ${\displaystyle \mathbb {Z} }$ satisfying the [congruence modulo](https://en.wikipedia.org/wiki/Congruence_modulo_n "Congruence modulo n") predicate ${\displaystyle x\equiv 0{\pmod {2}}}:$

 ${\displaystyle \{x\in \mathbb {Z} :x\equiv 0{\pmod {2}}\}.}$

In general, the subset of a set ${\displaystyle z}$ obeying a formula ${\displaystyle \varphi (x)}$ with one free variable ${\displaystyle x}$ may be written as:

 ${\displaystyle \{x\in z:\varphi (x)\}.}$

The axiom schema of specification states that this subset always exists (it is an [axiom *schema*](https://en.wikipedia.org/wiki/Axiom_schema "Axiom schema") because there is one axiom for each ${\displaystyle \varphi }$). Formally, let ${\displaystyle \varphi }$ be any formula in the language of ZFC with all free variables among ${\displaystyle x,z,w_{1},\ldots ,w_{n}}$ (${\displaystyle y}$ is not free in ${\displaystyle \varphi }$). Then:

 ${\displaystyle \forall z\forall w_{1}\forall w_{2}\ldots \forall w_{n}\exists y\forall x[x\in y\Leftrightarrow ((x\in z)\land \varphi (x,w_{1},w_{2},...,w_{n},z))].}$

Note that the axiom schema of specification can only construct subsets and does not allow the construction of entities of the more general form:

 ${\displaystyle \{x:\varphi (x)\}.}$

This restriction is necessary to avoid [Russell's paradox](https://en.wikipedia.org/wiki/Russell's_paradox "Russell's paradox") (let ${\displaystyle y=\{x:x\notin x\}}$ then ${\displaystyle y\in y\Leftrightarrow y\notin y}$) and its variants that accompany naive set theory with [unrestricted comprehension](https://en.wikipedia.org/wiki/Unrestricted_comprehension "Unrestricted comprehension") (since under this restriction ${\displaystyle y}$ only refers to sets ***within* ${\displaystyle z}$** that don't belong to themselves, and ${\displaystyle y\in z}$ has ***not*** been established, even though ${\displaystyle y\subseteq z}$ is the case, so ${\displaystyle y}$ stands in a separate position from which it can't refer to or comprehend itself; therefore, in a certain sense, this axiom schema is saying that in order to build a ${\displaystyle y}$ on the basis of a formula ${\displaystyle \varphi (x)},$we need to previously restrict the sets ${\displaystyle y}$ will regard within a set ${\displaystyle z}$ that leaves ${\displaystyle y}$ outside so ${\displaystyle y}$ can't refer to itself; or, in other words, sets shouldn't refer to themselves).

In some other axiomatizations of ZF, this axiom is redundant in that it follows from the [axiom schema of replacement](https://en.wikipedia.org/wiki/Axiom_schema_of_replacement "Axiom schema of replacement") and the [axiom of the empty set](https://en.wikipedia.org/wiki/Axiom_of_the_empty_set "Axiom of the empty set").

On the other hand, the axiom schema of specification can be used to prove the existence of the [empty set](https://en.wikipedia.org/wiki/Empty_set "Empty set"), denoted ${\displaystyle \varnothing },$once at least one set is known to exist. One way to do this is to use a property ${\displaystyle \varphi }$ which no set has. For example, if ${\displaystyle w}$ is any existing set, the empty set can be constructed as

 ${\displaystyle \varnothing =\{u\in w\mid (u\notin w)\}.}$

Thus, the [axiom of the empty set](https://en.wikipedia.org/wiki/Axiom_of_the_empty_set "Axiom of the empty set") is implied by the nine axioms presented here. The axiom of extensionality implies the empty set is unique (does not depend on ${\displaystyle w}$). It is common to make a [definitional extension](https://en.wikipedia.org/wiki/Definitional_extension "Definitional extension") that adds the symbol " ${\displaystyle \varnothing }$ " to the language of ZFC.

### Axiom of pairing - 4

If ${\displaystyle x}$ and ${\displaystyle y}$ are sets, then there exists a set which contains ${\displaystyle x}$ and ${\displaystyle y}$ as elements; for example, if ${\displaystyle x=\{1,2\}}$ and ${\displaystyle y=\{2,3\}},$then ${\displaystyle z}$ might be ${\displaystyle \{\{1,2\},\{2,3\}\}}.$

 ${\displaystyle \forall x\forall y\exists z((x\in z)\land (y\in z)).}$

The axiom schema of specification must be used to reduce this to a set with exactly these two elements.

### Axiom of union - 5

The [union](https://en.wikipedia.org/wiki/Union_(set_theory) "Union (set theory)") over the elements of a set exists. For example, the union over the elements of the set ${\displaystyle \{\{1,2\},\{2,3\}\}}$ is ${\displaystyle \{1,2,3\}.}$

The axiom of union states that for any set of sets ${\displaystyle {\mathcal {F}}},$there is a set ${\displaystyle A}$ containing every element that is a member of some member of ${\displaystyle {\mathcal {F}}}:$

 ${\displaystyle \forall {\mathcal {F}}\,\exists A\,\forall Y\,\forall x[(x\in Y\land Y\in {\mathcal {F}})\Rightarrow x\in A].}$

Although this formula doesn't directly assert the existence of ${\displaystyle \cup {\mathcal {F}}},$the set ${\displaystyle \cup {\mathcal {F}}}$ can be constructed from ${\displaystyle A}$ in the above using the axiom schema of specification:

 ${\displaystyle \cup {\mathcal {F}}=\{x\in A:\exists Y(x\in Y\land Y\in {\mathcal {F}})\}.}$

### Axiom schema of replacement - 6

The axiom schema of replacement asserts that the [image](https://en.wikipedia.org/wiki/Image_(mathematics) "Image (mathematics)") of a set under any definable [function](https://en.wikipedia.org/wiki/Function_(mathematics) "Function (mathematics)") will also fall inside a set.

Formally, let ${\displaystyle \varphi }$ be any [formula](https://en.wikipedia.org/wiki/Well-formed_formula "Well-formed formula") in the language of ZFC whose [free variables](https://en.wikipedia.org/wiki/Free_variable "Free variable") are among ${\displaystyle x,y,A,w_{1},\dotsc ,w_{n},}$ so that in particular ${\displaystyle B}$ is not free in ${\displaystyle \varphi }.$Then:

 ${\displaystyle \forall A\forall w_{1}\forall w_{2}\ldots \forall w_{n}{\bigl [}\forall x(x\in A\Rightarrow \exists !y\,\varphi )\Rightarrow \exists B\ \forall x{\bigl (}x\in A\Rightarrow \exists y(y\in B\land \varphi ){\bigr )}{\bigr ]}.}$

(The [unique existential quantifier](https://en.wikipedia.org/wiki/Uniqueness_quantification "Uniqueness quantification") ${\displaystyle \exists$ denotes the existence of exactly one element such that it follows a given statement.)

In other words, if the relation ${\displaystyle \varphi }$ represents a definable function ${\displaystyle f},$${\displaystyle A}$ represents its [domain](https://en.wikipedia.org/wiki/Domain_of_a_function "Domain of a function"), and ${\displaystyle f(x)}$ is a set for every ${\displaystyle x\in A,}$ then the [range](https://en.wikipedia.org/wiki/Range_of_a_function "Range of a function") of ${\displaystyle f}$ is a subset of some set ${\displaystyle B}.$The form stated here, in which ${\displaystyle B}$ may be larger than strictly necessary, is sometimes called the [axiom schema of collection](https://en.wikipedia.org/wiki/Axiom_schema_of_replacement#Collection "Axiom schema of replacement").

### Axiom of infinity - 7

| 0 | \= | {} | \= | ∅ |
| --- | --- | --- | --- | --- |
| 1 | \= | {0} | \= | {∅} |
| 2 | \= | {0,1} | \= | {∅,{∅}} |
| 3 | \= | {0,1,2} | \= | {∅,{∅},{∅,{∅}}} |
| 4 | \= | {0,1,2,3} | \= | {∅,{∅},{∅,{∅}},{∅,{∅},{∅,{∅}}}} |

Let ${\displaystyle S(w)}$ abbreviate ${\displaystyle w\cup \{w\},}$ where ${\displaystyle w}$ is some set. (We can see that ${\displaystyle \{w\}}$ is a valid set by applying the axiom of pairing with ${\displaystyle x=y=w}$ so that the set z is ${\displaystyle \{w\}}$). Then there exists a set X such that the empty set ${\displaystyle \varnothing },$defined axiomatically, is a member of X and, whenever a set y is a member of X then ${\displaystyle S(y)}$ is also a member of X.

 ${\displaystyle \exists X\left[\exists e(\forall z\,\neg (z\in e)\land e\in X)\land \forall y(y\in X\Rightarrow S(y)\in X)\right].}$

or in modern notation: ${\displaystyle \exists X\left[\varnothing \in X\land \forall y(y\in X\Rightarrow S(y)\in X)\right].}$

More colloquially, there exists a set X having infinitely many members. These members are built by repeatedly applying the operation ${\displaystyle S}$ starting from the empty set. Each result of this construction is distinct from the previous ones, so the process does not loop or repeat. The minimal set X satisfying the axiom of infinity is the [von Neumann ordinal](https://en.wikipedia.org/wiki/Von_Neumann_ordinal "Von Neumann ordinal") ω, which can also be thought of as the set of [natural numbers](https://en.wikipedia.org/wiki/Natural_numbers "Natural numbers") ${\displaystyle \mathbb {N} }.$(Note that the well-foundedness of ${\displaystyle \mathbb {N} }$ does not require the axiom of regularity; it follows naturally from the structure of the construction.)

### Axiom of power set - 8

By definition, a set ${\displaystyle z}$ is a [subset](https://en.wikipedia.org/wiki/Subset "Subset") of a set ${\displaystyle x}$ if and only if every element of ${\displaystyle z}$ is also an element of ${\displaystyle x}:$

 ${\displaystyle (z\subseteq x)\Leftrightarrow (\forall q(q\in z\Rightarrow q\in x)).}$

The Axiom of power set states that for any set ${\displaystyle x},$there is a set ${\displaystyle y}$ that contains every subset of ${\displaystyle x}:$

 ${\displaystyle \forall x\exists y\forall z(z\subseteq x\Rightarrow z\in y).}$

The axiom schema of specification is then used to define the [power set](https://en.wikipedia.org/wiki/Power_set "Power set") ${\displaystyle {\mathcal {P}}(x)}$ as the subset of such a ${\displaystyle y}$ containing the subsets of ${\displaystyle x}$ exactly:

 ${\displaystyle {\mathcal {P}}(x)=\{z\in y:z\subseteq x\}.}$

Axioms *1–8* define ZF. Alternative forms of these axioms are often encountered, some of which are listed in [Jech (2003)](#CITEREFJech2003). Some ZF axiomatizations include an axiom asserting that the [empty set exists](https://en.wikipedia.org/wiki/Axiom_of_empty_set "Axiom of empty set"). The axioms of pairing, union, replacement, and power set are often stated so that the members of the set ${\displaystyle x}$ whose existence is being asserted are just those sets which the axiom asserts ${\displaystyle x}$ must contain.

The following axiom is added to turn ZF into ZFC:

### Axiom of well-ordering (choice) - 9

The last axiom, commonly known as the [axiom of choice](https://en.wikipedia.org/wiki/Axiom_of_choice "Axiom of choice"), is presented here as a property about [well-orders](https://en.wikipedia.org/wiki/Well-order "Well-order"), as in [Kunen (1980)](#CITEREFKunen1980). For any set ${\displaystyle X},$there exists a [binary relation](https://en.wikipedia.org/wiki/Binary_relation "Binary relation") ${\displaystyle R}$ which [well-orders](https://en.wikipedia.org/wiki/Well-order "Well-order") ${\displaystyle X}.$This means ${\displaystyle R}$ is a [linear order](https://en.wikipedia.org/wiki/Linear_order "Linear order") on ${\displaystyle X}$ such that every nonempty [subset](https://en.wikipedia.org/wiki/Subset "Subset") of ${\displaystyle X}$ has a [least element](https://en.wikipedia.org/wiki/Least_element "Least element") under the order ${\displaystyle R}.$

 ${\displaystyle \forall X\exists R(R\;{\mbox{well-orders}}\;X).}$

Given axioms 1–8, many statements are provably equivalent to axiom 9. The most common of these goes as follows. Let ${\displaystyle X}$ be a set whose members are all nonempty. Then there exists a function ${\displaystyle f}$ from ${\displaystyle X}$ to the union of the members of ${\displaystyle X},$called a " [choice function](https://en.wikipedia.org/wiki/Choice_function "Choice function") ", such that for all ${\displaystyle Y\in X}$ one has ${\displaystyle f(Y)\in Y}.$

Formally, this may be expressed as follows:

 ${\displaystyle \forall X\left[\varnothing \notin X\Rightarrow \exists f\left[f\colon X\to \bigcup X\land \forall Y\in X\,(f(Y)\in Y)\right]\right].}$

A third version of the axiom, also equivalent, is [Zorn's lemma](https://en.wikipedia.org/wiki/Zorn's_lemma "Zorn's lemma").

Since the existence of a choice function when ${\displaystyle X}$ is a [finite set](https://en.wikipedia.org/wiki/Finite_set "Finite set") is easily proved from axioms *1–8*, AC only matters for certain [infinite sets](https://en.wikipedia.org/wiki/Infinite_set "Infinite set"). AC is characterized as [nonconstructive](https://en.wikipedia.org/wiki/Constructive_mathematics "Constructive mathematics") because it asserts the existence of a choice function but says nothing about how this choice function is to be "constructed".

## Motivation via the cumulative hierarchy

One motivation for the ZFC axioms is [the cumulative hierarchy](https://en.wikipedia.org/wiki/The_cumulative_hierarchy "The cumulative hierarchy") of sets introduced by [John von Neumann](https://en.wikipedia.org/wiki/John_von_Neumann "John von Neumann").[^12] In this viewpoint, the universe of set theory is built up in stages, with one stage for each [ordinal number](https://en.wikipedia.org/wiki/Ordinal_number "Ordinal number"). At stage 0, there are no sets yet. At each following stage, a set is added to the universe if all of its elements have been added at previous stages. Thus the empty set is added at stage 1, and the set containing the empty set is added at stage 2.[^13] The collection of all sets that are obtained in this way, over all the stages, is known as *V*. The sets in *V* can be arranged into a hierarchy by assigning to each set the first stage at which that set was added to *V*.

It is provable that a set is in *V* if and only if the set is [pure](https://en.wikipedia.org/wiki/Pure_set "Pure set") and [well-founded](https://en.wikipedia.org/wiki/Well-founded_set "Well-founded set"). And *V* satisfies all the axioms of ZFC if the class of ordinals has appropriate reflection properties. For example, suppose that a set *x* is added at stage α, which means that every element of *x* was added at a stage earlier than α. Then, every subset of *x* is also added at (or before) stage α, because all elements of any subset of *x* were also added before stage α. This means that any subset of *x* which the axiom of separation can construct is added at (or before) stage α, and that the powerset of *x* will be added at the next stage after α.[^14]

The picture of the universe of sets stratified into the cumulative hierarchy is characteristic of ZFC and related axiomatic set theories such as [Von Neumann–Bernays–Gödel set theory](https://en.wikipedia.org/wiki/Von_Neumann%E2%80%93Bernays%E2%80%93G%C3%B6del_set_theory "Von Neumann–Bernays–Gödel set theory") (often called NBG) and [Morse–Kelley set theory](https://en.wikipedia.org/wiki/Morse%E2%80%93Kelley_set_theory "Morse–Kelley set theory"). The cumulative hierarchy is not compatible with other set theories such as [New Foundations](https://en.wikipedia.org/wiki/New_Foundations "New Foundations").

It is possible to change the definition of *V* so that at each stage, instead of adding all the subsets of the union of the previous stages, subsets are only added if they are definable in a certain sense. This results in a more "narrow" hierarchy, which gives the [constructible universe](https://en.wikipedia.org/wiki/Constructible_universe "Constructible universe") *L*, which also satisfies all the axioms of ZFC, including the axiom of choice. It is independent from the ZFC axioms whether *V* = *L*. Although the structure of *L* is more regular and well behaved than that of *V*, few mathematicians argue that *V* = *L* should be added to ZFC as an additional " [axiom of constructibility](https://en.wikipedia.org/wiki/Axiom_of_constructibility "Axiom of constructibility") ".

## Metamathematics

### Virtual classes

Proper classes (collections of mathematical objects defined by a property shared by their members which are too big to be sets) can only be treated indirectly in ZF (and thus ZFC). An alternative to proper classes while staying within ZF and ZFC is the *virtual class* notational construct introduced by [Quine (1969)](#CITEREFQuine1969), where the entire construct *y* ∈ { *x* | F *x* } is simply defined as F *y*.[^15] This provides a simple notation for classes that can contain sets but need not themselves be sets, while not committing to the ontology of classes (because the notation can be syntactically converted to one that only uses sets). Quine's approach built on the earlier approach of [Bernays & Fraenkel (1958)](#CITEREFBernaysFraenkel1958). Virtual classes are also used in [Levy (2002)](#CITEREFLevy2002), [Takeuti & Zaring (1982)](#CITEREFTakeutiZaring1982), and in the [Metamath](https://en.wikipedia.org/wiki/Metamath "Metamath") implementation of ZFC.

### Finite axiomatization

The axiom schemata of replacement and separation each contain infinitely many instances. [Montague (1961)](#CITEREFMontague1961) included a result first proved in his 1957 Ph.D. thesis: if ZFC is consistent, it is impossible to axiomatize ZFC using only finitely many axioms. On the other hand, [von Neumann–Bernays–Gödel set theory](https://en.wikipedia.org/wiki/Von_Neumann%E2%80%93Bernays%E2%80%93G%C3%B6del_set_theory "Von Neumann–Bernays–Gödel set theory") (NBG) can be finitely axiomatized. The ontology of NBG includes [proper classes](https://en.wikipedia.org/wiki/Class_(set_theory) "Class (set theory)") as well as sets; a set is any class that can be a member of another class. NBG and ZFC are equivalent set theories in the sense that any [theorem](https://en.wikipedia.org/wiki/Theorem "Theorem") not mentioning classes and provable in one theory can be proved in the other.

### Consistency

[Gödel's second incompleteness theorem](https://en.wikipedia.org/wiki/G%C3%B6del's_second_incompleteness_theorem "Gödel's second incompleteness theorem") says that a recursively axiomatizable system that can interpret [Robinson arithmetic](https://en.wikipedia.org/wiki/Robinson_arithmetic "Robinson arithmetic") can prove its own consistency only if it is inconsistent. Moreover, Robinson arithmetic can be interpreted in [general set theory](https://en.wikipedia.org/wiki/General_set_theory "General set theory"), a small fragment of ZFC. Hence the [consistency](https://en.wikipedia.org/wiki/Consistency_proof "Consistency proof") of ZFC cannot be proved within ZFC itself (unless it is actually inconsistent). Thus, to the extent that ZFC is identified with ordinary mathematics, the consistency of ZFC cannot be demonstrated in ordinary mathematics. The consistency of ZFC does follow from the existence of a weakly [inaccessible cardinal](https://en.wikipedia.org/wiki/Inaccessible_cardinal "Inaccessible cardinal"), which is unprovable in ZFC if ZFC is consistent. Nevertheless, it is deemed unlikely that ZFC harbors an unsuspected contradiction; it is widely believed that if ZFC were inconsistent, that fact would have been uncovered by now. ZFC does not contain the classic paradoxes of [naive set theory](https://en.wikipedia.org/wiki/Naive_set_theory "Naive set theory"): [Russell's paradox](https://en.wikipedia.org/wiki/Russell's_paradox "Russell's paradox"), the [Burali-Forti paradox](https://en.wikipedia.org/wiki/Burali-Forti_paradox "Burali-Forti paradox"), and [Cantor's paradox](https://en.wikipedia.org/wiki/Cantor's_paradox "Cantor's paradox").

[Abian & LaMacchia (1978)](#CITEREFAbianLaMacchia1978) studied a [subtheory](https://en.wikipedia.org/wiki/Subtheory "Subtheory") of ZFC consisting of the axioms of extensionality, union, powerset, replacement, and choice. Using [models](https://en.wikipedia.org/wiki/Model_theory "Model theory"), they proved this subtheory consistent, and proved that each of the axioms of extensionality, replacement, and power set is independent of the four remaining axioms of this subtheory. If this subtheory is augmented with the axiom of infinity, each of the axioms of union, choice, and infinity is independent of the five remaining axioms. Because there are non-well-founded models that satisfy each axiom of ZFC except the axiom of regularity, that axiom is independent of the other ZFC axioms.

If consistent, ZFC cannot prove the existence of the [inaccessible cardinals](https://en.wikipedia.org/wiki/Inaccessible_cardinal "Inaccessible cardinal") that [category theory](https://en.wikipedia.org/wiki/Category_theory "Category theory") requires. Huge sets of this nature are possible if ZF is augmented with [Tarski's axiom](https://en.wikipedia.org/wiki/Tarski%E2%80%93Grothendieck_set_theory "Tarski–Grothendieck set theory").[^16] Assuming that axiom turns the axioms of [infinity](https://en.wikipedia.org/wiki/Axiom_of_infinity "Axiom of infinity"), [power set](https://en.wikipedia.org/wiki/Axiom_of_power_set "Axiom of power set"), and [choice](https://en.wikipedia.org/wiki/Axiom_of_choice "Axiom of choice") (7–9 above) into theorems.

### Independence

Many important statements are [independent](https://en.wikipedia.org/wiki/Logical_independence "Logical independence") [of ZFC](https://en.wikipedia.org/wiki/List_of_statements_independent_of_ZFC "List of statements independent of ZFC"). The independence is usually proved by [forcing](https://en.wikipedia.org/wiki/Forcing_(mathematics) "Forcing (mathematics)"), whereby it is shown that every countable transitive [model](https://en.wikipedia.org/wiki/Model_theory "Model theory") of ZFC (sometimes augmented with [large cardinal axioms](https://en.wikipedia.org/wiki/Large_cardinal_axiom "Large cardinal axiom")) can be expanded to satisfy the statement in question. A different expansion is then shown to satisfy the negation of the statement. An independence proof by forcing automatically proves independence from arithmetical statements, other concrete statements, and large cardinal axioms. Some statements independent of ZFC can be proven to hold in particular [inner models](https://en.wikipedia.org/wiki/Inner_model "Inner model"), such as in the [constructible universe](https://en.wikipedia.org/wiki/Constructible_universe "Constructible universe"). However, some statements that are true about constructible sets are not consistent with hypothesized large cardinal axioms.

Forcing proves that the following statements are independent of ZFC:

- [Axiom of constructibility (V=L)](https://en.wikipedia.org/wiki/Axiom_of_constructibility "Axiom of constructibility") (which is also not a ZFC axiom)
- [Continuum hypothesis](https://en.wikipedia.org/wiki/Continuum_hypothesis "Continuum hypothesis")
- [Diamond principle](https://en.wikipedia.org/wiki/Diamondsuit "Diamondsuit")
- [Martin's axiom](https://en.wikipedia.org/wiki/Martin's_axiom "Martin's axiom") (which is not a ZFC axiom)
- [Suslin hypothesis](https://en.wikipedia.org/wiki/Suslin's_problem "Suslin's problem")

Remarks:

- The consistency of V=L is provable by [inner models](https://en.wikipedia.org/wiki/Inner_model "Inner model") but not forcing: every model of ZF can be trimmed to become a model of ZFC + V=L.
- The diamond principle implies the continuum hypothesis and the negation of the Suslin hypothesis.
- Martin's axiom plus the negation of the continuum hypothesis implies the Suslin hypothesis.
- The [constructible universe](https://en.wikipedia.org/wiki/Constructible_universe "Constructible universe") satisfies the [generalized continuum hypothesis](https://en.wikipedia.org/wiki/Generalized_Continuum_Hypothesis "Generalized Continuum Hypothesis"), the diamond principle, Martin's axiom and the Kurepa hypothesis.
- The failure of the [Kurepa hypothesis](https://en.wikipedia.org/wiki/Kurepa_tree "Kurepa tree") is equiconsistent with the existence of a [strongly inaccessible cardinal](https://en.wikipedia.org/wiki/Strongly_inaccessible_cardinal "Strongly inaccessible cardinal").

A variation on the method of [forcing](https://en.wikipedia.org/wiki/Forcing_(mathematics) "Forcing (mathematics)") can also be used to demonstrate the consistency and unprovability of the [axiom of choice](https://en.wikipedia.org/wiki/Axiom_of_choice "Axiom of choice"), i.e., that the axiom of choice is independent of ZF. The consistency of choice can be (relatively) easily verified by proving that the inner model L satisfies choice. (Thus every model of ZF contains a submodel of ZFC, so that Con(ZF) implies Con(ZFC).) Since forcing preserves choice, we cannot directly produce a model contradicting choice from a model satisfying choice. However, we can use forcing to create a model which contains a suitable submodel, namely one satisfying ZF but not C.

Another method of proving independence results, one owing nothing to forcing, is based on Gödel's second incompleteness theorem. This approach employs the statement whose independence is being examined, to prove the existence of a set model of ZFC, in which case Con(ZFC) is true. Since ZFC satisfies the conditions of Gödel's second theorem, the consistency of ZFC is unprovable in ZFC (provided that ZFC is, in fact, consistent). Hence no statement allowing such a proof can be proved in ZFC. This method can prove that the existence of [large cardinals](https://en.wikipedia.org/wiki/Large_cardinals "Large cardinals") is not provable in ZFC, but cannot prove that assuming such cardinals, given ZFC, is free of contradiction.

### Proposed additions

The project to unify set theorists behind additional axioms to resolve the continuum hypothesis or other meta-mathematical ambiguities is sometimes known as "Gödel's program".[^17] Mathematicians currently debate which axioms are the most plausible or "self-evident", which axioms are the most useful in various domains, and about to what degree usefulness should be traded off with plausibility; some " [multiverse](https://en.wikipedia.org/wiki/Multiverse_(set_theory) "Multiverse (set theory)") " set theorists argue that usefulness should be the sole ultimate criterion in which axioms to customarily adopt. One school of thought leans on expanding the "iterative" concept of a set to produce a set-theoretic universe with an interesting and complex but reasonably tractable structure by adopting forcing axioms; another school advocates for a tidier, less cluttered universe, perhaps focused on a "core" inner model.[^18]

## Criticisms

ZFC has been criticized both for being excessively strong and for being excessively weak, as well as for its failure to capture objects such as [proper classes](https://en.wikipedia.org/wiki/Proper_classes "Proper classes").

Many mathematical theorems can be proven in much weaker systems than ZFC, such as [Peano arithmetic](https://en.wikipedia.org/wiki/Peano_arithmetic "Peano arithmetic") and [second-order arithmetic](https://en.wikipedia.org/wiki/Second-order_arithmetic "Second-order arithmetic") (as explored by the program of [reverse mathematics](https://en.wikipedia.org/wiki/Reverse_mathematics "Reverse mathematics")). [Saunders Mac Lane](https://en.wikipedia.org/wiki/Saunders_Mac_Lane "Saunders Mac Lane") and [Solomon Feferman](https://en.wikipedia.org/wiki/Solomon_Feferman "Solomon Feferman") have both made this point. Some of "mainstream mathematics" (mathematics not directly connected with axiomatic set theory) is beyond Peano arithmetic and second-order arithmetic, but still, all such mathematics can be carried out in ZC ([Zermelo set theory](https://en.wikipedia.org/wiki/Zermelo_set_theory "Zermelo set theory") with choice), another theory weaker than ZFC. Much of the power of ZFC, including the axiom of regularity and the axiom schema of replacement, is included primarily to facilitate the study of the set theory itself.

On the other hand, among [axiomatic set theories](https://en.wikipedia.org/wiki/Axiomatic_set_theories "Axiomatic set theories"), ZFC is comparatively weak. Unlike [New Foundations](https://en.wikipedia.org/wiki/New_Foundations "New Foundations"), ZFC does not admit the existence of a [universal set](https://en.wikipedia.org/wiki/Universal_set "Universal set"). Hence the [universe](https://en.wikipedia.org/wiki/Universe_(mathematics) "Universe (mathematics)") of sets under ZFC is not closed under the elementary operations of the [algebra of sets](https://en.wikipedia.org/wiki/Algebra_of_sets "Algebra of sets"). Unlike [von Neumann–Bernays–Gödel set theory](https://en.wikipedia.org/wiki/Von_Neumann%E2%80%93Bernays%E2%80%93G%C3%B6del_set_theory "Von Neumann–Bernays–Gödel set theory") (NBG) and [Morse–Kelley set theory](https://en.wikipedia.org/wiki/Morse%E2%80%93Kelley_set_theory "Morse–Kelley set theory") (MK), ZFC does not admit the existence of [proper classes](https://en.wikipedia.org/wiki/Proper_class "Proper class"). A further comparative weakness of ZFC is that the [axiom of choice](https://en.wikipedia.org/wiki/Axiom_of_choice "Axiom of choice") included in ZFC is weaker than the [axiom of global choice](https://en.wikipedia.org/wiki/Axiom_of_global_choice "Axiom of global choice") included in NBG and MK.

There are numerous [mathematical statements independent of ZFC](https://en.wikipedia.org/wiki/List_of_statements_undecidable_in_ZFC "List of statements undecidable in ZFC"). These include the [continuum hypothesis](https://en.wikipedia.org/wiki/Continuum_hypothesis "Continuum hypothesis"), the [Whitehead problem](https://en.wikipedia.org/wiki/Whitehead_problem "Whitehead problem"), and the [normal Moore space conjecture](https://en.wikipedia.org/wiki/Moore_space_(topology) "Moore space (topology)"). Some of these conjectures are provable with the addition of axioms such as [Martin's axiom](https://en.wikipedia.org/wiki/Martin's_axiom "Martin's axiom") or [large cardinal axioms](https://en.wikipedia.org/wiki/Large_cardinal_axiom "Large cardinal axiom") to ZFC. Some others are decided in ZF+AD where AD is the [axiom of determinacy](https://en.wikipedia.org/wiki/Axiom_of_determinacy "Axiom of determinacy"), a strong supposition incompatible with choice. One attraction of large cardinal axioms is that they enable many results from ZF+AD to be established in ZFC adjoined by some large cardinal axiom. The [Mizar system](https://en.wikipedia.org/wiki/Mizar_system "Mizar system") and [metamath](https://en.wikipedia.org/wiki/Metamath "Metamath") have adopted [Tarski–Grothendieck set theory](https://en.wikipedia.org/wiki/Tarski%E2%80%93Grothendieck_set_theory "Tarski–Grothendieck set theory"), an extension of ZFC, so that proofs involving [Grothendieck universes](https://en.wikipedia.org/wiki/Grothendieck_universe "Grothendieck universe") (encountered in category theory and algebraic geometry) can be formalized.

[^1]: At least in Kunen's formulation, the exact statement of the axiom is that there is a set containing both ${\displaystyle a}$ and ${\displaystyle b}.$To conclude that a set containing *exactly* ${\displaystyle a}$ and ${\displaystyle b}$ exists requires an application of the [axiom schema of separation](https://en.wikipedia.org/wiki/Axiom_schema_of_separation "Axiom schema of separation").

[^2]: [Ciesielski 1997](#CITEREFCiesielski1997), p. 4: "Zermelo-Fraenkel axioms (abbreviated as ZFC where C stands for the axiom of Choice)"

[^3]: [Kunen 2007](#CITEREFKunen2007), p. 10

[^4]: Zermelo, E. (June 1908). ["Untersuchungen über die Grundlagen der Mengenlehre. I"](http://link.springer.com/10.1007/BF01449999). *Mathematische Annalen* (in German). **65** (2): 261–281. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1007/BF01449999](https://doi.org/10.1007%2FBF01449999). [ISSN](https://en.wikipedia.org/wiki/ISSN_(identifier) "ISSN (identifier)") [0025-5831](https://search.worldcat.org/issn/0025-5831).

[^5]: [Ebbinghaus 2007](#CITEREFEbbinghaus2007), p. 136.

[^6]: [Halbeisen 2011](#CITEREFHalbeisen2011), pp. 62–63.

[^7]: [Fraenkel, Bar-Hillel & Lévy 1973](#CITEREFFraenkelBar-HillelLévy1973)

[^8]: [Kunen 1980](#CITEREFKunen1980), p. 10.

[^9]: [Hatcher 1982](#CITEREFHatcher1982), p. 138, def. 1.

[^10]: [Fraenkel, Bar-Hillel & Lévy 1973](#CITEREFFraenkelBar-HillelLévy1973).

[^11]: [Shoenfield 2001](#CITEREFShoenfield2001), p. 239.

[^12]: [Shoenfield 1977](#CITEREFShoenfield1977), section 2.

[^13]: [Hinman 2005](#CITEREFHinman2005), p. 467.

[^14]: For a complete argument that *V* satisfies ZFC see [Shoenfield (1977)](#CITEREFShoenfield1977).

[^15]: [Link 2014](#CITEREFLink2014)

[^16]: [Tarski 1939](#CITEREFTarski1939).

[^17]: [Feferman 1996](#CITEREFFeferman1996).

[^18]: [Wolchover 2013](#CITEREFWolchover2013).
