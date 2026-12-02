---
title: "Euler's theorem"
source: "https://en.wikipedia.org/wiki/Euler's_theorem"
author:
  - "[[Wikipedia]]"
published: 2002-08-09
created: 2026-07-30
description:
tags:
  - "clippings"
---

[[Euler's theorem]]

In 1736, [Leonhard Euler](https://en.wikipedia.org/wiki/Leonhard_Euler "Leonhard Euler") published a proof of [Fermat's little theorem](https://en.wikipedia.org/wiki/Fermat's_little_theorem "Fermat's little theorem") [^1] (stated by [Fermat](https://en.wikipedia.org/wiki/Pierre_de_Fermat "Pierre de Fermat") without proof), which is the restriction of Euler's theorem to the case where n is a prime number. Subsequently, Euler presented other proofs of the theorem, culminating with his paper of 1763, in which he proved a generalization to the case where n is not prime.[^2]

The converse of Euler's theorem is also true: if the above congruence is true, then ${\displaystyle a}$ and ${\displaystyle n}$ must be coprime.

The theorem is further generalized by some of [Carmichael's theorems](https://en.wikipedia.org/wiki/Carmichael_function#Carmichael's_theorems "Carmichael function").

[[Euler's theorem]]

## Proofs

1\. Euler's theorem can be proven using concepts from the [theory of groups](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)"):[^3] The residue classes modulo n that are coprime to n form a group under multiplication (see the article [Multiplicative group of integers modulo *n*](https://en.wikipedia.org/wiki/Multiplicative_group_of_integers_modulo_n "Multiplicative group of integers modulo n") for details). The [order](https://en.wikipedia.org/wiki/Order_(group_theory) "Order (group theory)") of that group is *φ* (*n*). [Lagrange's theorem](https://en.wikipedia.org/wiki/Lagrange's_theorem_(group_theory) "Lagrange's theorem (group theory)") states that the order of any subgroup of a [finite group](https://en.wikipedia.org/wiki/Finite_group "Finite group") divides the order of the entire group, in this case *φ* (*n*). If a is any number [coprime](https://en.wikipedia.org/wiki/Coprime "Coprime") to n then a is in one of these residue classes, and its powers *a*, *a* <sup>2</sup>,..., *a* <sup><i>k</i></sup> modulo n form a subgroup of the group of residue classes, with *a* <sup><i>k</i></sup> ≡ 1 (mod *n*). Lagrange's theorem says k must divide *φ* (*n*), i.e. there is an integer M such that *kM* = *φ* (*n*). This then implies,

${\displaystyle a^{\varphi (n)}=a^{kM}=(a^{k})^{M}\equiv 1^{M}=1{\pmod {n}}.}$

2\. There is also a direct proof:[^9] [^5] Let *R* = { *x* <sub>1</sub>, *x* <sub>2</sub>,..., *x* <sub><i>φ</i> (<i>n</i>)</sub> } be a [reduced residue system](https://en.wikipedia.org/wiki/Reduced_residue_system "Reduced residue system") (mod *n*) and let a be any integer coprime to n. The proof hinges on the fundamental fact that multiplication by a permutes the x <sub>i</sub>: in other words if *ax <sub>j</sub>* ≡ *ax <sub>k</sub>* (mod *n*) then *j* = *k*. (This law of cancellation is proved in the article [Multiplicative group of integers modulo *n*](https://en.wikipedia.org/wiki/Multiplicative_group_of_integers_modulo_n#Group_axioms "Multiplicative group of integers modulo n").[^6]) That is, the sets R and *aR* = { *ax* <sub>1</sub>, *ax* <sub>2</sub>,..., *ax* <sub><i>φ</i> (<i>n</i>)</sub> }, considered as sets of congruence classes (mod *n*), are identical (as sets—they may be listed in different orders), so the product of all the numbers in R is congruent (mod *n*) to the product of all the numbers in aR:

${\displaystyle \prod _{i=1}^{\varphi (n)}x_{i}\equiv \prod _{i=1}^{\varphi (n)}ax_{i}=a^{\varphi (n)}\prod _{i=1}^{\varphi (n)}x_{i}{\pmod {n}},}$ and using the cancellation law to cancel each x <sub>i</sub> gives Euler's theorem:

${\displaystyle a^{\varphi (n)}\equiv 1{\pmod {n}}.}$

[^1]: See:

[^2]: Leonhard Euler (presented: August 2, 1736; published: 1741) ["Theorematum quorundam ad numeros primos spectantium demonstratio"](https://books.google.com/books?id=-ssVAAAAYAAJ&pg=RA1-PA141) (A proof of certain theorems regarding prime numbers), *Commentarii academiae scientiarum Petropolitanae*, **8**: 141–146.

[^3]: For further details on this paper, including an English translation, see: [The Euler Archive](https://scholarlycommons.pacific.edu/euler-works/54/)

[^4]: See:

[^5]: L. Euler (published: 1763) ["Theoremata arithmetica nova methodo demonstrata"](https://books.google.com/books?id=5uEAAAAAYAAJ&pg=PA74) (Proof of a new method in the theory of arithmetic), *Novi Commentarii academiae scientiarum Petropolitanae*, **8**: 74–104. Euler's theorem appears as "Theorema 11" on page 102. This paper was first presented to the Berlin Academy on June 8, 1758 and to the St. Petersburg Academy on October 15, 1759. In this paper, Euler's totient function, ${\displaystyle \varphi (n)}$, is not named but referred to as "numerus partium ad *N* primarum" (the number of parts prime to *N*; that is, the number of natural numbers that are smaller than *N* and relatively prime to *N*).

[^6]: For further details on this paper, see: [The Euler Archive](http://www.math.dartmouth.edu/~euler/pages/E271.html)

[^7]: For a review of Euler's work over the years leading to Euler's theorem, see: [Ed Sandifer (2005) "Euler's proof of Fermat's little theorem"](http://people.wcsu.edu/sandifere/History/Preprints/Talks/Rowan%202005%20Euler's%20three%20proofs.pdf) [Archived](https://web.archive.org/web/20060828195053/http://people.wcsu.edu/sandifere/History/Preprints/Talks/Rowan%202005%20Euler%27s%20three%20proofs.pdf) 2006-08-28 at the [Wayback Machine](https://en.wikipedia.org/wiki/Wayback_Machine "Wayback Machine")

[^8]: Ireland & Rosen, corr. 1 to prop 3.3.2

[^9]: Hardy & Wright, thm. 72

[^10]: Landau, thm. 75

[^11]: See [Bézout's lemma](https://en.wikipedia.org/wiki/B%C3%A9zout's_lemma "Bézout's lemma")
