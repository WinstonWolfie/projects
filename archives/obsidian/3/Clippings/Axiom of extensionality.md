---
title: Axiom of extensionality
source: https://en.wikipedia.org/wiki/Axiom_of_extensionality
author:
  - "[[Wikipedia]]"
published: 2002-05-19
created: 2026-10-04
description:
tags:
  - clippings
---

The **axiom of extensionality**,[^4] [^5] also called the **axiom of extent**,[^6] [^7] is an [axiom](https://en.wikipedia.org/wiki/Axiom "Axiom") used in many forms of [axiomatic set theory](https://en.wikipedia.org/wiki/Axiomatic_set_theory "Axiomatic set theory"), such as the [Zermelo–Fraenkel set theory](https://en.wikipedia.org/wiki/Zermelo%E2%80%93Fraenkel_set_theory "Zermelo–Fraenkel set theory").[^8] [^9] Informally, the axiom means that the two [sets](https://en.wikipedia.org/wiki/Set_(mathematics) "Set (mathematics)") *A* and *B* are equal [if and only if](https://en.wikipedia.org/wiki/If_and_only_if "If and only if") *A* and *B* have the same members.

## Etymology

The term *[extensionality](https://en.wikipedia.org/wiki/Extensionality "Extensionality")*, as used in *'axiom of extensionality'* has its roots in [logic](https://en.wikipedia.org/wiki/Logic "Logic"). An [intensional definition](https://en.wikipedia.org/wiki/Intensional_definition "Intensional definition") describes the [necessary and sufficient](https://en.wikipedia.org/wiki/Necessary_and_sufficient "Necessary and sufficient") conditions for a term to apply to an object. For example: "An [even number](https://en.wikipedia.org/wiki/Even_number "Even number") is an [integer](https://en.wikipedia.org/wiki/Integer "Integer") that is [divisible](https://en.wikipedia.org/wiki/Divisible "Divisible") by 2." An extensional definition instead lists all objects where the term applies. For example: "An even number is any one of the following integers: 0, 2, 4, 6, 8..., -2, -4, -6, -8..." In logic, the [extension](https://en.wikipedia.org/wiki/Extension_(logic) "Extension (logic)") of a [predicate](https://en.wikipedia.org/wiki/Predicate_(mathematical_logic) "Predicate (mathematical logic)") is the set of all things for which the predicate is true.[^10]

The logical term was introduced to set theory in 1893, [Gottlob Frege](https://en.wikipedia.org/wiki/Gottlob_Frege "Gottlob Frege") attempted to use this idea of an extension formally in his *[Basic Laws of Arithmetic](https://en.wikipedia.org/wiki/Basic_Laws_of_Arithmetic?action=edit&redlink=1 "Basic Laws of Arithmetic (page does not exist)")* (German: *Grundgesetze der Arithmetik*),[^11] [^12] where, if ${\displaystyle F}$ is a predicate, its extension (German: *Umfang*) ${\displaystyle \varepsilon F},$ is the set of all objects satisfying ${\displaystyle F}.$[^13] For example if ${\displaystyle F(x)}$ is "x is even" then ${\displaystyle \varepsilon F}$ is the set ${\displaystyle \{\cdots ,-4,-2,0,2,4,\cdots \}}.$ In his work, he defined his infamous *[Basic Law V](https://en.wikipedia.org/wiki/Basic_Law_V "Basic Law V")* as:[^14]

$$
{\displaystyle \varepsilon F=\varepsilon G\equiv \forall x(F(x)\equiv G(x))}
$$

 Stating that if two predicates have the same extensions (they are satisfied by the same set of objects) then they are logically equivalent, however, it was determined later that this axiom led to [Russell's paradox](https://en.wikipedia.org/wiki/Russell's_paradox "Russell's paradox"). The first explicit statement of the modern axiom of extensionality was in 1908 by [Ernst Zermelo](https://en.wikipedia.org/wiki/Ernst_Zermelo "Ernst Zermelo") in a paper on the [well-ordering theorem](https://en.wikipedia.org/wiki/Well-ordering_theorem "Well-ordering theorem"), where he presented the first axiomatic set theory, now called [Zermelo set theory](https://en.wikipedia.org/wiki/Zermelo_set_theory "Zermelo set theory"), which became the basis of modern set theories.[^15] The specific term for "Extensionality" used by Zermelo was "Bestimmtheit". The specific English term "extensionality" only became common in mathematical and logical texts in the 1920s and 1930s,[^16] particularly with the formalization of logic and set theory by figures like [Alfred Tarski](https://en.wikipedia.org/wiki/Alfred_Tarski "Alfred Tarski") and [John von Neumann](https://en.wikipedia.org/wiki/John_von_Neumann "John von Neumann").

## In ZF set theory

In the [formal language](https://en.wikipedia.org/wiki/Formal_language "Formal language") of the Zermelo–Fraenkel axioms, the axiom reads:

[[axiom of extensionality]] [^17] [^18] [^19]

or in words:

[[axiom of extensionality]][^17] [^4]

In [pure set theory](https://en.wikipedia.org/wiki/Glossary_of_set_theory#pure_set_theory "Glossary of set theory"), all members of sets are themselves sets, but not in set theory with [urelements](https://en.wikipedia.org/wiki/Urelement "Urelement"). The axiom's usefulness can be seen from the fact that, if one accepts that ${\displaystyle \exists A\,\forall x\,(x\in A\iff \Phi (x))},$ where ${\displaystyle A}$ is a set and *${\displaystyle \Phi (x)}$* is a formula that ${\displaystyle x}$ [occurs free](https://en.wikipedia.org/wiki/Free_variables_and_bound_variables "Free variables and bound variables") in but ${\displaystyle A}$ doesn't, then the axiom assures that there is a unique set ${\displaystyle A}$ whose members are precisely whatever objects (urelements or sets, as the case may be) satisfy the formula *${\displaystyle \Phi (x)}.$*

The converse of the axiom, ${\displaystyle \forall x\forall y\,[x=y\rightarrow \forall z\,(\left.z\in x\right.\leftrightarrow \left.z\in y\right.)]},$ follows from the [substitution property](https://en.wikipedia.org/wiki/First-order_logic#Equality_and_its_axioms "First-order logic") of [equality](https://en.wikipedia.org/wiki/Equality_(mathematics) "Equality (mathematics)"). Despite this, the axiom is sometimes given directly as a [biconditional](https://en.wikipedia.org/wiki/Logical_biconditional "Logical biconditional"), i.e., as ${\displaystyle \forall x\forall y\,[\forall z\,(\left.z\in x\right.\leftrightarrow \left.z\in y\right.)\leftrightarrow x=y]}.$[^4]

## In NF set theory

[Quine](https://en.wikipedia.org/wiki/Willard_Van_Orman_Quine "Willard Van Orman Quine") 's [New Foundations](https://en.wikipedia.org/wiki/New_Foundations "New Foundations") (NF) set theory, in Quine's original presentations of it, treats the symbol ${\displaystyle =}$ for equality or identity as a shorthand with a definition in terms of ⁠ ${\displaystyle \in }$ ⁠, instead of a primitive symbol of the formal language like in the usual presentation of the ZF set theory. There are two variants of such a definition, one needing a separate axiom of extensionality and the other already representing the principle of extensionality in itself.

In Quine's *New Foundations for Mathematical Logic* (1937),[^20] the original paper of NF, the definition D8 defines ⁠ ${\displaystyle x=y}$ ⁠ as shorthand for ⁠ ${\displaystyle \forall z\,(x\in z\rightarrow y\in z)}$ ⁠.[^1] This definition is based more on [intension](https://en.wikipedia.org/wiki/Intension "Intension") rather than extension, as it can be read as "two objects are equal if one belongs to all sets that the other belongs to (i.e., has all the properties that the other has)". This definition, as well as a variant that replaces the [conditional](https://en.wikipedia.org/wiki/Logical_conditional "Logical conditional") by the [biconditional](https://en.wikipedia.org/wiki/Biconditional "Biconditional"), was common in Quine's time.[^21]<sup><span title="Page: 136">: 136</span> </sup> The name " *principle of extensionality* " is then given to the postulate P1, ${\displaystyle x\subset y\rightarrow (y\subset x\rightarrow x=y)},$[^2] which is logically equivalent to the ZF axiom of extensionality.

In his *Mathematical Logic* (1951),[^21] Quine defines ⁠ ${\displaystyle x=y}$ ⁠ as ⁠ ${\displaystyle \forall z\,(z\in x\leftrightarrow z\in y)}$ ⁠ (definition D10).[^3], exactly equivalent to the [antecedent](https://en.wikipedia.org/wiki/Antecedent_(logic) "Antecedent (logic)") of the ZF axiom of extensionality. This is based on the principle that "classes are the same when their members are the same", although Quine seems to have taken this principle for granted at this point and does not explicitly discuss "extensionality". This definition change was motivated by a desire to be compatible with [proper classes](https://en.wikipedia.org/wiki/Proper_class "Proper class").[^21]<sup><span title="Page: 130–131,136,175">: 130–131,136,175</span> </sup> Quine also has to introduce a [substitutivity](https://en.wikipedia.org/wiki/Substitution_(logic) "Substitution (logic)") axiom [^21]<sup><span title="Page: 162">: 162</span></sup>

If ⁠ ${\displaystyle \phi }$ ⁠ is atomic, and ⁠ ${\displaystyle \phi '}$ ⁠ is formed from ⁠ ${\displaystyle \phi }$ ⁠ by putting ⁠ ${\displaystyle \alpha '}$ ⁠ for an occurrence of ⁠ ${\displaystyle \alpha }$ ⁠, then ⁠ ${\displaystyle \vdash \ulcorner \alpha =\alpha '\;.\supset \,.\,\phi \supset \phi '\urcorner }$ ⁠

to compensate for this definition change.

Modern accounts of NF usually are based on [first-order logic with equality](https://en.wikipedia.org/wiki/First-order_logic#Equality_and_its_axioms "First-order logic") (where the ⁠ ${\displaystyle =}$ ⁠ symbol is automatically primitive) and thus admit the axiom of extensionality in its ZF form.[^22] [^23]

## In ZU set theory

In the [Scott–Potter](https://en.wikipedia.org/wiki/Scott%E2%80%93Potter_set_theory "Scott–Potter set theory") (ZU) set theory, the "extensionality principle" ${\displaystyle (\forall x)(\left.x\in a\right.\Leftrightarrow \left.x\in b\right.)\Rightarrow a=b}$ is given as a theorem rather than an axiom, which is proved from the definition of a "collection".[^24]

## In set theory with ur-elements

An [ur-element](https://en.wikipedia.org/wiki/Ur-element "Ur-element") is a member of a set that is not itself a set. In the Zermelo–Fraenkel axioms, there are no ur-elements, but they are included in some alternative axiomatisations of set theory.[^25] Ur-elements can be treated as a different [logical type](https://en.wikipedia.org/wiki/Logical_type "Logical type") from sets; in this case, ${\displaystyle B\in A}$ makes no sense if ${\displaystyle A}$ is an ur-element, so the axiom of extensionality simply applies only to sets.[^26]

Alternatively, in untyped logic, we can require ${\displaystyle B\in A}$ to be false whenever ${\displaystyle A}$ is an ur-element. In this case, the usual axiom of extensionality would then imply that every ur-element is equal to the [empty set](https://en.wikipedia.org/wiki/Empty_set "Empty set"). To avoid this consequence, we can modify the axiom of extensionality to apply only to nonempty sets, so that it reads:

${\displaystyle \forall A\,\forall B\,(\exists X\,(X\in A)\implies [\forall Y\,(Y\in A\iff Y\in B)\implies A=B]\,).}$

That is:

Given any set *A* and any set *B*, *if* A *is a nonempty set* (that is, if there exists a member *X* of *A*), *then* if *A* and *B* have precisely the same members, then they are equal.

Yet another alternative in untyped logic is to define ${\displaystyle A}$ itself to be the only element of ${\displaystyle A}$ whenever ${\displaystyle A}$ is an ur-element. Such a set ${\displaystyle A}$ is known as a [Quine atom](https://en.wikipedia.org/wiki/Quine_atom "Quine atom"). While this approach can serve to preserve the axiom of extensionality, the [axiom of regularity](https://en.wikipedia.org/wiki/Axiom_of_regularity "Axiom of regularity") will need an adjustment instead.

[^1]: In the original notation, ${\displaystyle (\alpha =\beta )}$ for ⁠ ${\displaystyle (\gamma )\,((\alpha \in \gamma )\supset (\beta \in \gamma ))}$ ⁠.

[^2]: In the original notation, ⁠ ${\displaystyle ((x\subset y)\supset ((y\subset x)\supset (x=y)))}$ ⁠.

[^3]: In the original notation involving [quasi-quotation](https://en.wikipedia.org/wiki/Quasi-quotation "Quasi-quotation"), ⁠ ${\displaystyle \ulcorner \zeta =\eta \urcorner }$ ⁠ for ⁠ ${\displaystyle \ulcorner (\alpha )\,(\alpha \in \zeta \;.\equiv \,.\,\alpha \in \eta )\urcorner }$ ⁠.

[^4]: ["AxiomaticSetTheory"](https://www.cs.yale.edu/homes/aspnes/pinewiki/AxiomaticSetTheory.html). *www.cs.yale.edu*. Retrieved 2024-08-20.

[^5]: ["Naive Set Theory"](https://sites.pitt.edu/~jdnorton/teaching/paradox/chapters/sets/sets.html). *sites.pitt.edu*. Retrieved 2024-08-20.

[^6]: [Bourbaki, N.](https://en.wikipedia.org/wiki/Nicolas_Bourbaki "Nicolas Bourbaki") (2013-12-01). [*Theory of Sets*](https://books.google.com/books?id=7eclBQAAQBAJ). Springer Science & Business Media. p. 67. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-3-642-59309-3](https://en.wikipedia.org/wiki/Special:BookSources/978-3-642-59309-3 "Special:BookSources/978-3-642-59309-3").

[^7]: Deskins, W. E. (2012-05-24). [*Abstract Algebra*](https://books.google.com/books?id=2KrDAgAAQBAJ). Courier Corporation. p. 2. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-486-15846-4](https://en.wikipedia.org/wiki/Special:BookSources/978-0-486-15846-4 "Special:BookSources/978-0-486-15846-4").

[^8]: ["Zermelo-Fraenkel Set Theory"](https://www.cs.odu.edu/~toida/nerzic/content/set/ZFC.html). *www.cs.odu.edu*. Retrieved 2024-08-20.

[^9]: ["Intro to Axiomatic (ZF) Set Theory"](https://www.andrew.cmu.edu/user/kk3n/complearn/sets.html). *www.andrew.cmu.edu*. Retrieved 2024-08-20.

[^10]: Cook, Roy T. (2010). [*A Dictionary Of Philosophical Logic*](https://archive.org/details/roy-t.-cook-a-dictionary-of-philosophical-logic/page/113/mode/2up). p. 114. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-7486-2559-8](https://en.wikipedia.org/wiki/Special:BookSources/978-0-7486-2559-8 "Special:BookSources/978-0-7486-2559-8").

[^11]: [Levy, Azriel](https://en.wikipedia.org/wiki/Azriel_L%C3%A9vy "Azriel Lévy") (1979). [*Basic Set Theory*](https://archive.org/details/basicsettheory00levy_0/mode/2up?q=Frege). Perspectives in Mathematical Logic. Berlin, Heidelberg, New York: Springer-Verlag. p. 5. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [0-387-08417-7](https://en.wikipedia.org/wiki/Special:BookSources/0-387-08417-7 "Special:BookSources/0-387-08417-7").

[^12]: [Frege, Gottlob](https://en.wikipedia.org/wiki/Gottlob_Frege "Gottlob Frege") (1893). [*Grundgesetze der arithmetik*](https://archive.org/details/bub_gb_LZ5tAAAAMAAJ/page/n105/) (in German). Jena, H. Pohle. p. 69.

[^13]: Zalta, Edward N. (2024), ["Frege's Theorem and Foundations for Arithmetic"](https://plato.stanford.edu/entries/frege-theorem/), in Zalta, Edward N.; Nodelman, Uri (eds.), *The Stanford Encyclopedia of Philosophy* (Spring 2024 ed.), Metaphysics Research Lab, Stanford University, retrieved 2025-01-16

[^14]: [Ferreirós 2007](#CITEREFFerreirós2007), p. 304.

[^15]: Hallett, Michael (2024), ["Zermelo's Axiomatization of Set Theory"](https://plato.stanford.edu/entries/zermelo-set-theory/), in Zalta, Edward N.; Nodelman, Uri (eds.), *The Stanford Encyclopedia of Philosophy* (Fall 2024 ed.), Metaphysics Research Lab, Stanford University, retrieved 2025-01-16

[^16]: [Oxford English Dictionary](https://en.wikipedia.org/wiki/Oxford_English_Dictionary "Oxford English Dictionary"), s.v. “ [Extensionality (n.)](https://doi.org/10.1093/OED/1191853349 "doi:10.1093/OED/1191853349") ” December 2024

[^17]: ["Set Theory > Zermelo-Fraenkel Set Theory (ZF) (Stanford Encyclopedia of Philosophy)"](https://plato.stanford.edu/entries/set-theory/ZF.html). *plato.stanford.edu*. Retrieved 2024-11-24.

[^18]: ["Zermelo-Fraenkel Set Theory"](https://www.cs.odu.edu/~toida/nerzic/content/set/ZFC.html). *www.cs.odu.edu*. Retrieved 2024-11-24.

[^19]: ["Naive Set Theory"](https://sites.pitt.edu/~jdnorton/teaching/paradox/chapters/sets/sets.html). *sites.pitt.edu*. Retrieved 2024-11-24.

[^20]: Quine, W. V. (1937). ["New Foundations for Mathematical Logic"](https://www.jstor.org/stable/2300564). *[The American Mathematical Monthly](https://en.wikipedia.org/wiki/The_American_Mathematical_Monthly "The American Mathematical Monthly")*. **44** (2): 74, 77. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.2307/2300564](https://doi.org/10.2307%2F2300564). [ISSN](https://en.wikipedia.org/wiki/ISSN_(identifier) "ISSN (identifier)") [0002-9890](https://search.worldcat.org/issn/0002-9890). [JSTOR](https://en.wikipedia.org/wiki/JSTOR_(identifier) "JSTOR (identifier)") [2300564](https://www.jstor.org/stable/2300564).

[^21]: [Quine, W. V.](https://en.wikipedia.org/wiki/Willard_Van_Orman_Quine "Willard Van Orman Quine") (2009) \[1951\]. [*Mathematical Logic*](https://dx.doi.org/10.4159/9780674042469) (Revised ed.). Cambridge, MA and London, England: Harvard University Press. pp. 134–136. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.4159/9780674042469](https://doi.org/10.4159%2F9780674042469). [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-674-04246-9](https://en.wikipedia.org/wiki/Special:BookSources/978-0-674-04246-9 "Special:BookSources/978-0-674-04246-9").

[^22]: [Forster, Thomas](https://en.wikipedia.org/wiki/Thomas_Forster_(mathematician) "Thomas Forster (mathematician)") (2019), ["Quine's New Foundations"](https://plato.stanford.edu/entries/quine-nf/), in Zalta, Edward N. (ed.), *The Stanford Encyclopedia of Philosophy* (Summer 2019 ed.), Metaphysics Research Lab, Stanford University, retrieved 2024-11-24

[^23]: Holmes, M. Randall (1998), [*Elementary set theory with a universal set*](https://randall-holmes.github.io/head.pdf) (PDF), Cahiers du Centre de Logique, vol. 10, Louvain-la-Neuve: Université Catholique de Louvain, Département de Philosophie, [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [2-87209-488-1](https://en.wikipedia.org/wiki/Special:BookSources/2-87209-488-1 "Special:BookSources/2-87209-488-1"), [MR](https://en.wikipedia.org/wiki/MR_(identifier) "MR (identifier)") [1759289](https://mathscinet.ams.org/mathscinet-getitem?mr=1759289)

[^24]: Potter, Michael D. (2004). [*Set Theory and Its Philosophy: A Critical Introduction*](https://www.worldcat.org/title/ocm53392572). Oxford; New York: Oxford University Press. p. 31. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-19-926973-0](https://en.wikipedia.org/wiki/Special:BookSources/978-0-19-926973-0 "Special:BookSources/978-0-19-926973-0"). [OCLC](https://en.wikipedia.org/wiki/OCLC_(identifier) "OCLC (identifier)") [53392572](https://search.worldcat.org/oclc/53392572).

[^25]: Bartels, Toby; Chua, Dexter; Corfield, David; Roberts, David (2020-10-18). ["ZFA"](https://ncatlab.org/nlab/show/ZFA). *ncatlab.org* (9th ed.). Retrieved 2025-12-28.

[^26]: Halbeisen, Lorenz J. (2017). "Models of Set Theory with Atoms". [*Combinatorial Set Theory: With a Gentle Introduction to Forcing*](https://link.springer.com/10.1007/978-3-319-60231-8). Springer Monographs in Mathematics (Second ed.). Cham: Springer International Publishing. p. 168. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1007/978-3-319-60231-8](https://doi.org/10.1007%2F978-3-319-60231-8). [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-3-319-60230-1](https://en.wikipedia.org/wiki/Special:BookSources/978-3-319-60230-1 "Special:BookSources/978-3-319-60230-1").
