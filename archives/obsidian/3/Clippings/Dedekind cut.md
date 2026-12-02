---
title: "Dedekind cut"
source: "https://en.wikipedia.org/wiki/Dedekind_cut"
author:
  - "[[Wikipedia]]"
published: 2002-03-23
created: 2026-08-10
description:
tags:
  - "clippings"
---

[[Dedekind cut]]

In [mathematics](https://en.wikipedia.org/wiki/Mathematics "Mathematics"), [[Dedekind cut]] A Dedekind cut is a [partition](https://en.wikipedia.org/wiki/Partition_of_a_set "Partition of a set") of the rational numbers into two nonempty [sets](https://en.wikipedia.org/wiki/Set_(mathematics) "Set (mathematics)") *A* and *B*, such that each element of *A* is less than every element of *B*, and *A* contains no [greatest element](https://en.wikipedia.org/wiki/Greatest_element "Greatest element"). The set *B* may or may not have a smallest element among the rationals. If *B* has a smallest element among the rationals, the cut corresponds to that rational. Otherwise, that cut defines a unique [irrational number](https://en.wikipedia.org/wiki/Irrational_number "Irrational number") which, loosely speaking, fills the "gap" between *A* and *B*.[^3] In other words, *A* contains every rational number less than the cut, and *B* contains every rational number greater than or equal to the cut. An irrational cut is equated to an irrational number which is in neither set. Every real number, rational or not, is equated to one and only one cut of rationals.[^3]

Dedekind cuts can be generalized from the rational numbers to any [totally ordered set](https://en.wikipedia.org/wiki/Totally_ordered_set "Totally ordered set") by defining a Dedekind cut as a partition of a totally ordered set into two non-empty parts *A* and *B*, such that *A* is closed downwards (meaning that for all *a* in *A*, *x* ≤ *a* implies that *x* is in *A* as well) and *B* is closed upwards, and *A* contains no greatest element. See also [completeness (order theory)](https://en.wikipedia.org/wiki/Completeness_(order_theory) "Completeness (order theory)").

It is straightforward to show that a Dedekind cut among the real numbers is uniquely defined by the corresponding cut among the rational numbers. Similarly, every cut of reals is identical to the cut produced by a specific real number (which can be identified as the smallest element of the *B* set). In other words, the [number line](https://en.wikipedia.org/wiki/Number_line "Number line") where every [real number](https://en.wikipedia.org/wiki/Real_number "Real number") is defined as a Dedekind cut of rationals is a [complete](https://en.wikipedia.org/wiki/Complete_metric_space "Complete metric space") [continuum](https://en.wikipedia.org/wiki/Linear_continuum "Linear continuum") without any further gaps.

## Definition

[[Dedekind cut]]

## Representations

It is more symmetrical to use the (*A*, *B*) notation for Dedekind cuts, but each of *A* and *B* does determine the other. It can be a simplification, in terms of notation if nothing more, to concentrate on one "half" — say, the lower one — and call any downward-closed set *A* without greatest element a "Dedekind cut".

If the ordered set *S* is complete, then, for every Dedekind cut (*A*, *B*) of *S*, the set *B* must have a minimal element *b*, so that *A* is the [interval](https://en.wikipedia.org/wiki/Interval_(mathematics) "Interval (mathematics)") (−∞, *b*), and *B* the interval \[*b*, +∞). In this case, we say that *b* *is represented by* the cut (*A*, *B*).

The main purpose of the Dedekind cut is to allow us to work with number sets that are *not* complete. The cut itself can represent a number not in the original collection of numbers (most often [rational numbers](https://en.wikipedia.org/wiki/Rational_number "Rational number")). The cut can represent a number *b*, even though the numbers contained in the two sets *A* and *B* do not actually include the number *b* that their cut represents.

For example if *A* and *B* only contain [rational numbers](https://en.wikipedia.org/wiki/Rational_numbers "Rational numbers"), they can still be cut at ${\displaystyle {\sqrt {2}}}$ by putting every negative rational number in *A*, along with every non-negative rational number whose square is less than 2; similarly *B* would contain every positive rational number whose square is greater than or equal to 2. Even though there is no rational value for ${\displaystyle {\sqrt {2}}},$ if the rational numbers are partitioned into *A* and *B* this way, the partition itself represents an [irrational number](https://en.wikipedia.org/wiki/Irrational_number "Irrational number").

## Ordering of cuts

Regard one Dedekind cut (*A*, *B*) as *less than* another Dedekind cut (*C*, *D*) (of the same superset) if *A* is a [proper subset](https://en.wikipedia.org/wiki/Subset "Subset") of *C*. Equivalently, if *D* is a proper subset of *B*, the cut (*A*, *B*) is again *less than* (*C*, *D*). In this way, set inclusion can be used to represent the ordering of numbers, and all other relations (*greater than*, *less than or equal to*, *equal to*, and so on) can be similarly created from set relations.

The set of all Dedekind cuts is itself a linearly ordered set (of sets). Moreover, the set of Dedekind cuts has the [least-upper-bound property](https://en.wikipedia.org/wiki/Least-upper-bound_property "Least-upper-bound property"), i.e., every nonempty subset of it that has any upper bound has a *least* upper bound. Thus, constructing the set of Dedekind cuts serves the purpose of embedding the original ordered set *S*, which might not have had the least-upper-bound property, within a (usually larger) linearly ordered set that does have this useful property.

## Construction of the real numbers

A typical Dedekind cut of the [rational numbers](https://en.wikipedia.org/wiki/Rational_number "Rational number") ${\displaystyle \mathbb {Q} }$ is given by the partition ${\displaystyle (A,B)}$ with

${\displaystyle A=\{a\in \mathbb {Q} :a^{2}<2{\text{ or }}a<0\},}$

${\displaystyle B=\{b\in \mathbb {Q} :b^{2}\geq 2{\text{ and }}b\geq 0\}.}$ [^4]

This cut represents the [irrational number](https://en.wikipedia.org/wiki/Irrational_number "Irrational number") ${\displaystyle {\sqrt {2}}}$ in Dedekind's construction. The essential idea is that we use a set ${\displaystyle A},$ which is the set of all rational numbers whose squares are less than 2, to "represent" the number ${\displaystyle {\sqrt {2}}},$ and further, by defining properly arithmetic operators over these sets (addition, [subtraction](https://en.wikipedia.org/wiki/Subtraction "Subtraction"), multiplication, and division), these sets (together with these arithmetic operations) form the familiar field of real numbers.

To establish this, one must show that ${\displaystyle A}$ really is a cut (according to the definition) and the square of ${\displaystyle A},$ that is ${\displaystyle A\times A}$ (please refer to the link above for the precise definition of how the multiplication of cuts is defined), is ${\displaystyle 2}$ (note that rigorously speaking this number 2 is represented by a cut ${\displaystyle \{x\ |\ x\in \mathbb {Q} ,x<2\}}$). To show the first part, we show that for any positive rational ${\displaystyle x}$ with ${\displaystyle x^{2}<2},$ there is a rational ${\displaystyle y}$ with ${\displaystyle x<y}$ and ${\displaystyle y^{2}<2}.$ The choice ${\displaystyle y={\frac {2x+2}{x+2}}}$ works, thus ${\displaystyle A}$ is indeed a cut. Now armed with the multiplication between cuts, it is easy to check that ${\displaystyle A\times A\leq 2}$ (essentially, this is because ${\displaystyle x\times y\leq 2,\forall x,y\in A,x,y\geq 0}$). Therefore, to show that ${\displaystyle A\times A=2},$ we show that ${\displaystyle A\times A\geq 2},$ and it suffices to show that for any ${\displaystyle r<2},$ there exists ${\displaystyle x\in A},$ ${\displaystyle x^{2}>r}.$ For this we notice that if ${\displaystyle x>0,2-x^{2}=\epsilon >0},$ then ${\displaystyle 2-y^{2}\leq {\frac {\epsilon }{2}}}$ for the ${\displaystyle y}$ constructed above, this means that we have a sequence in ${\displaystyle A}$ whose square can become arbitrarily close to ${\displaystyle 2},$ which finishes the proof.

Note that the equality *b* <sup>2</sup> = 2 cannot hold since [${\displaystyle {\sqrt {2}}}$ is not rational](https://en.wikipedia.org/wiki/Square_root_of_2#Proofs_of_irrationality "Square root of 2").

## Relation to interval arithmetic

Given a Dedekind cut representing the real number ${\displaystyle r}$ by splitting the rationals into ${\displaystyle (A,B)}$ where rationals in ${\displaystyle A}$ are less than ${\displaystyle r}$ and rationals in ${\displaystyle B}$ are greater than ${\displaystyle r},$ it can be equivalently represented as the set of pairs ${\displaystyle (a,b)}$ with ${\displaystyle a\in A}$ and ${\displaystyle b\in B},$ with the lower cut and the upper cut being given by projections. This corresponds exactly to the set of intervals approximating ${\displaystyle r}.$

This allows the basic arithmetic operations on the real numbers to be defined in terms of [interval arithmetic](https://en.wikipedia.org/wiki/Interval_arithmetic "Interval arithmetic"). This property and its relation with real numbers given only in terms of ${\displaystyle A}$ and ${\displaystyle B}$ is particularly important in weaker foundations such as [constructive analysis](https://en.wikipedia.org/wiki/Constructive_analysis "Constructive analysis").

## Generalizations

### Arbitrary linearly ordered sets

In the general case of an arbitrary linearly ordered set *X*, a **cut** is a pair ${\displaystyle (A,B)}$ such that ${\displaystyle A\cup B=X}$ and ${\displaystyle a\in A},$ ${\displaystyle b\in B}$ imply ${\displaystyle a<b}.$ Some authors add the requirement that both *A* and *B* are nonempty.[^5]

If neither *A* has a maximum, nor *B* has a minimum, the cut is called a **gap**. A linearly ordered set endowed with the [order topology](https://en.wikipedia.org/wiki/Order_topology "Order topology") is compact [if and only if](https://en.wikipedia.org/wiki/If_and_only_if "If and only if") it has no gap.[^6]

### Surreal numbers

A construction resembling Dedekind cuts is used for (one among many possible) constructions of [surreal numbers](https://en.wikipedia.org/wiki/Surreal_number "Surreal number"). The relevant notion in this case is a Cuesta-Dutari cut,[^7] named after the Spanish mathematician [Norberto Cuesta Dutari](https://en.wikipedia.org/wiki/Norberto_Cuesta_Dutari?action=edit&redlink=1 "Norberto Cuesta Dutari (page does not exist)").

### Partially ordered sets

More generally, if *S* is a [partially ordered set](https://en.wikipedia.org/wiki/Partially_ordered_set "Partially ordered set"), a *completion* of *S* means a [complete lattice](https://en.wikipedia.org/wiki/Complete_lattice "Complete lattice") *L* with an order-embedding of *S* into *L*. The notion of *complete lattice* generalizes the least-upper-bound property of the reals.

One completion of *S* is the set of its *downwardly closed* subsets, ordered by [inclusion](https://en.wikipedia.org/wiki/Subset "Subset"). A related completion that preserves all existing sups and infs of *S* is obtained by the following construction: For each subset *A* of *S*, let *A* <sup>u</sup> denote the set of upper bounds of *A*, and let *A* <sup>l</sup> denote the set of lower bounds of *A*. (These operators form a [Galois connection](https://en.wikipedia.org/wiki/Galois_connection "Galois connection").) Then the [Dedekind–MacNeille completion](https://en.wikipedia.org/wiki/Dedekind%E2%80%93MacNeille_completion "Dedekind–MacNeille completion") of *S* consists of all subsets *A* for which (*A* <sup>u</sup>) <sup>l</sup> = *A*; it is ordered by inclusion. The Dedekind-MacNeille completion is the smallest complete lattice with *S* embedded in it.

## Notes

## References

- Dedekind, Richard, *Essays on the Theory of Numbers*, "Continuity and Irrational Numbers," Dover Publications: New York, [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [0-486-21010-3](https://en.wikipedia.org/wiki/Special:BookSources/0-486-21010-3 "Special:BookSources/0-486-21010-3"). Also [available](https://www.gutenberg.org/ebooks/21016) at Project Gutenberg.

## External links

- ["Dedekind cut"](https://www.encyclopediaofmath.org/index.php?title=Dedekind_cut), *[Encyclopedia of Mathematics](https://en.wikipedia.org/wiki/Encyclopedia_of_Mathematics "Encyclopedia of Mathematics")*, EMS Press, 2001 \[1994\]

[^1]: Bertrand, Joseph (1849). [*Traité d'Arithmétique*](https://gallica.bnf.fr/ark:/12148/bpt6k77735p/f209.image.r=%22joseph%20bertrand%22). page 203. An incommensurable number can be defined only by indicating how the magnitude it expresses can be formed by means of unity. In what follows, we suppose that this definition consists of indicating which are the commensurable numbers smaller or larger than it....

[^2]: Spalt, Detlef (2019). *Eine kurze Geschichte der Analysis*. Springer. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1007/978-3-662-57816-2](https://doi.org/10.1007%2F978-3-662-57816-2). [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-3-662-57815-5](https://en.wikipedia.org/wiki/Special:BookSources/978-3-662-57815-5 "Special:BookSources/978-3-662-57815-5").

[^3]: Dedekind, Richard (1872). [*Continuity and Irrational Numbers*](http://www.math.ubc.ca/~cass/courses/m446-05b/dedekind-book.pdf#page=15) (PDF). Section IV. Whenever, then, we have to do with a cut produced by no rational number, we create a new *irrational* number, which we regard as completely defined by this cut.... From now on, therefore, to every definite cut there corresponds a definite rational or irrational number....

[^4]: In the second line, ${\displaystyle \geq }$ may be replaced by ${\displaystyle >}$ without any difference as there is no solution for ${\displaystyle x^{2}=2}$ in ${\displaystyle \mathbb {Q} }$ and ${\displaystyle b=0}$ is already forbidden by the first condition. This results in the equivalent expression

${\displaystyle B=\{b\in \mathbb {Q} :b^{2}>2{\text{ and }}b>0\}.}$

[^5]: R. Engelking, General Topology, I.3

[^6]: Jun-Iti Nagata, Modern General Topology, Second revised edition, Theorem VIII.2, p. 461. Actually, the theorem holds in the setting of generalized ordered spaces, but in this more general setting pseudo-gaps should be taken into account.

[^7]: Alling, Norman L. (1987). *Foundations of Analysis over Surreal Number Fields*. Mathematics Studies 141. North-Holland. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [0-444-70226-1](https://en.wikipedia.org/wiki/Special:BookSources/0-444-70226-1 "Special:BookSources/0-444-70226-1").
