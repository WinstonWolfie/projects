---
title: "Fermat's little theorem"
source: "https://en.wikipedia.org/wiki/Fermat's_little_theorem"
author:
  - "[[Wikipedia]]"
published: 2001-10-06
created: 2026-07-29
description:
tags:
  - "clippings"
---

[[Fermat's little theorem]]

Fermat's little theorem is the basis for the [Fermat primality test](https://en.wikipedia.org/wiki/Fermat_primality_test "Fermat primality test") and is one of the fundamental results of [elementary number theory](https://en.wikipedia.org/wiki/Elementary_number_theory "Elementary number theory"). The theorem is named after [Pierre de Fermat](https://en.wikipedia.org/wiki/Pierre_de_Fermat "Pierre de Fermat"), who stated it in 1640. It is called the "little theorem" to distinguish it from [Fermat's Last Theorem](https://en.wikipedia.org/wiki/Fermat's_Last_Theorem "Fermat's Last Theorem").[^3]

## History

![](https://upload.wikimedia.org/wikipedia/commons/thumb/f/f3/Pierre_de_Fermat.jpg/250px-Pierre_de_Fermat.jpg)

Pierre de Fermat

Pierre de Fermat first stated the theorem in a letter dated October 18, 1640, to his friend and confidant [Frénicle de Bessy](https://en.wikipedia.org/wiki/Fr%C3%A9nicle_de_Bessy "Frénicle de Bessy"). His formulation is equivalent to the following:[^3]

> If p is a prime and a is any integer not divisible by p, then *a* <sup><i>p</i> − 1</sup> − 1 is divisible by p.

Fermat's original statement was

> *Tout nombre premier mesure infailliblement une des puissances ${\displaystyle -1}$ de quelque progression que ce soit, et l'exposant de la dite puissance est sous-multiple du nombre premier donné ${\displaystyle -1}$; et, après qu'on a trouvé la première puissance qui satisfait à la question, toutes celles dont les exposants sont multiples de l'exposant de la première satisfont tout de même à la question.*

This may be translated, with explanations and formulas added in brackets for easier understanding, as:

> Every prime number \[p\] divides necessarily one of the powers minus one of any \[geometric\] [progression](https://en.wikipedia.org/wiki/Geometric_progression "Geometric progression") \[*a*, *a* <sup>2</sup>, *a* <sup>3</sup>, …\] \[that is, there exists t such that p divides *a <sup>t</sup>* − 1\], and the exponent of this power \[t\] divides the given prime minus one \[divides *p* − 1\]. After one has found the first power \[t\] that satisfies the question, all those whose exponents are multiples of the exponent of the first one satisfy similarly the question \[that is, all multiples of the first t have the same property\].

Fermat did not consider the case where a is a multiple of p nor prove his assertion, only stating:[^4]

> *Et cette proposition est généralement vraie en toutes progressions et en tous nombres premiers; de quoi je vous envoierois la démonstration, si je n'appréhendois d'être trop long.*

> (And this proposition is generally true for all series \[*sic*\] and for all prime numbers; I would send you a demonstration of it, if I did not fear going on for too long.) [^5]

[Euler](https://en.wikipedia.org/wiki/Euler "Euler") provided the first published proof in 1736, in a paper titled "Theorematum Quorundam ad Numeros Primos Spectantium Demonstratio" (in English: "Demonstration of Certain Theorems Concerning Prime Numbers") in the *Proceedings* of the St. Petersburg Academy,[^6] [^7] but [Leibniz](https://en.wikipedia.org/wiki/Gottfried_Leibniz "Gottfried Leibniz") had given virtually the same proof in an unpublished manuscript from sometime before 1683.[^3]

The term "Fermat's little theorem" was probably first used in print in 1913 in *Zahlentheorie* by [Kurt Hensel](https://en.wikipedia.org/wiki/Kurt_Hensel "Kurt Hensel"):[^8]

> *Für jede endliche Gruppe besteht nun ein Fundamentalsatz, welcher der kleine Fermatsche Satz genannt zu werden pflegt, weil ein ganz spezieller Teil desselben zuerst von Fermat bewiesen worden ist.*

> (There is a fundamental theorem holding in every finite group, usually called Fermat's little theorem because Fermat was the first to have proved a very special part of it.)

An early use in English occurs in [A.A. Albert](https://en.wikipedia.org/wiki/Abraham_Adrian_Albert "Abraham Adrian Albert") 's *Modern Higher Algebra* (1937), which refers to "the so-called 'little' Fermat theorem" on page 206.[^9]

### Further history

Some mathematicians independently made the related hypothesis (sometimes incorrectly called the Chinese hypothesis) that 2 <sup><i>p</i></sup> ≡ 2 (mod *p*) if and only if p is prime. Indeed, the "if" part is true, and it is a special case of Fermat's little theorem. However, the "only if" part is false: For example, 2 <sup>341</sup> ≡ 2 (mod 341), but 341 = 11 × 31 is a [pseudoprime](https://en.wikipedia.org/wiki/Pseudoprime "Pseudoprime") to base 2. See [below](#Pseudoprimes).

## Proofs

Several proofs of Fermat's little theorem are known. It is frequently proved as a [corollary](https://en.wikipedia.org/wiki/Corollary "Corollary") of [Euler's theorem](https://en.wikipedia.org/wiki/Euler's_theorem "Euler's theorem").

[[Fermat's little theorem]]

## Converse

The [converse](https://en.wikipedia.org/wiki/Logical_converse "Logical converse") of Fermat's little theorem fails for [Carmichael numbers](https://en.wikipedia.org/wiki/Carmichael_number "Carmichael number"). However, a slightly weaker variant of the converse is **Lehmer's theorem**:

If there exists an integer a such that

$$
{\displaystyle a^{p-1}\equiv 1{\pmod {p}}}
$$

 and for all primes q dividing *p* − 1 one has

$$
{\displaystyle a^{(p-1)/q}\not \equiv 1{\pmod {p}},}
$$

 then p is prime.

This theorem forms the basis for the [Lucas primality test](https://en.wikipedia.org/wiki/Lucas_primality_test "Lucas primality test"), an important [primality test](https://en.wikipedia.org/wiki/Primality_test "Primality test"), and Pratt's [primality certificate](https://en.wikipedia.org/wiki/Primality_certificate "Primality certificate").

## Pseudoprimes

If a and p are coprime numbers such that *a* <sup><i>p</i> −1</sup> − 1 is divisible by p, then p need not be prime. If it is not, then p is called a *(Fermat) pseudoprime* to base a. The first pseudoprime to base 2 was found in 1820 by [Pierre Frédéric Sarrus](https://en.wikipedia.org/wiki/Pierre_Fr%C3%A9d%C3%A9ric_Sarrus "Pierre Frédéric Sarrus"): 341 = 11 × 31.[^12] [^13]

A number p that is a Fermat pseudoprime to base a for every number a coprime to p is called a [Carmichael number](https://en.wikipedia.org/wiki/Carmichael_number "Carmichael number"). Alternately, any number p satisfying the equality

$$
{\displaystyle \gcd \left(p,\sum _{a=1}^{p-1}a^{p-1}\right)=1}
$$

 is either a prime or a Carmichael number.

## Miller–Rabin primality test

The [Miller–Rabin primality test](https://en.wikipedia.org/wiki/Miller%E2%80%93Rabin_primality_test "Miller–Rabin primality test") uses the following extension of Fermat's little theorem:[^14]

> If p is an [odd](https://en.wikipedia.org/wiki/Parity_(mathematics) "Parity (mathematics)") prime and *p* − 1 = 2 <sup><i>s</i></sup> *d* with s > 0 and d odd > 0, then for every a coprime to p, either *a* <sup><i>d</i></sup> ≡ 1 (mod *p*) or there exists r such that 0 ≤ *r* < *s* and *a* <sup>2 <sup><i>r</i></sup> <i>d</i></sup> ≡ −1 (mod *p*).

This result may be deduced from Fermat's little theorem by the fact that, if p is an odd prime, then the integers modulo p form a [finite field](https://en.wikipedia.org/wiki/Finite_field "Finite field"), in which 1 modulo p has exactly two square roots, 1 and −1 modulo p.

Note that *a* <sup><i>d</i></sup> ≡ 1 (mod *p*) holds trivially for *a* ≡ 1 (mod *p*), because the congruence relation is [compatible with exponentiation](https://en.wikipedia.org/wiki/Modular_arithmetic#Properties "Modular arithmetic"). And *a* <sup><i>d</i></sup> = *a* <sup>2 <sup>0</sup> <i>d</i></sup> ≡ −1 (mod *p*) holds trivially for *a* ≡ −1 (mod *p*) since d is odd, for the same reason. That is why one usually chooses a random a in the interval 1 < *a* < *p* − 1.

The Miller–Rabin test uses this property in the following way: given an odd integer p for which primality has to be tested, write *p* − 1 = 2 <sup><i>s</i></sup> *d* with s > 0 and d odd > 0, and choose a random a such that 1 < *a* < *p* − 1; then compute *b* = *a* <sup><i>d</i></sup> mod *p*; if b is not 1 nor −1, then square it repeatedly modulo p until you get −1 or have squared *s* − 1 times. If *b* ≠ 1 and −1 has not been obtained by squaring, then p is a [*composite*](https://en.wikipedia.org/wiki/Composite_number "Composite number") and a is a [witness](https://en.wikipedia.org/wiki/Witness_(mathematics) "Witness (mathematics)") for the compositeness of p. Otherwise, p is a *strong [probable prime](https://en.wikipedia.org/wiki/Probable_prime "Probable prime") to base a*; that is, it may be prime or not. If p is composite, the probability that the test declares it a strong probable prime anyway is at most 1⁄4, in which case p is a *[strong pseudoprime](https://en.wikipedia.org/wiki/Strong_pseudoprime "Strong pseudoprime")*, and a is a *strong liar*. Therefore after k non-conclusive random tests, the probability that p is composite is at most 4 <sup>− <i>k</i></sup>, and may thus be made as low as desired by increasing k.

In summary, the test either proves that a number is composite or asserts that it is prime with a probability of error that may be chosen as low as desired. The test is very simple to implement and computationally more efficient than all known deterministic tests. Therefore, it is generally used before starting a proof of primality.

[^1]: [Long 1972](#CITEREFLong1972), pp. 87–88.

[^2]: [Pettofrezzo & Byrkit 1970](#CITEREFPettofrezzoByrkit1970), pp. 110–111.

[^3]: [Burton 2011](#CITEREFBurton2011), p. 514.

[^4]: Fermat, Pierre (1894), Tannery, P.; Henry, C. (eds.), [*Oeuvres de Fermat. Tome 2: Correspondance*](https://archive.org/stream/oeuvresdefermat02ferm#page/206/mode/2up), Paris: Gauthier-Villars, pp. 206–212 (in French)

[^5]: [Mahoney 1994](#CITEREFMahoney1994), p. 295 for the English translation

[^6]: Euler, Leonhard (1736). ["Theorematum quorundam ad numeros primos spectantium demonstratio"](https://www.biodiversitylibrary.org/item/38573#page/167/mode/1up) \[Proof of certain theorems relating to prime numbers\]. *Commentarii Academiae Scientiarum Imperialis Petropolitanae (Memoirs of the Imperial Academy of Sciences in St. Petersburg)* (in Latin). **8**: 141–146.

[^7]: [Ore 1988](#CITEREFOre1988), p. 273

[^8]: Hensel, Kurt (1913). [*Zahlentheorie*](https://books.google.com/books?id=SbhUAAAAYAAJ&pg=PA103) \[*Number Theory*\] (in German). Berlin and Leipzig, Germany: G. J. Göschen. p. 103.

[^9]: [Albert 2015](#CITEREFAlbert2015), p. 206

[^10]: Trappe, Wade; Washington, Lawrence C. (2002), *Introduction to Cryptography with Coding Theory*, Prentice-Hall, p. 78, [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-13-061814-6](https://en.wikipedia.org/wiki/Special:BookSources/978-0-13-061814-6 "Special:BookSources/978-0-13-061814-6")

[^11]: If y is not coprime with n, Euler's theorem does not work, but this case is sufficiently rare for not being considered. In fact, if it occurred by chance, this would provide an easy factorization of n, and thus break the considered instance of RSA.

[^12]: [Sloane, N. J. A.](https://en.wikipedia.org/wiki/Neil_Sloane "Neil Sloane") (ed.). ["Sequence A128311 (Remainder upon division of 2 <sup><i>n</i> −1</sup> −1 by *n*.)"](https://oeis.org/A128311). *The [On-Line Encyclopedia of Integer Sequences](https://en.wikipedia.org/wiki/On-Line_Encyclopedia_of_Integer_Sequences "On-Line Encyclopedia of Integer Sequences")*. OEIS Foundation.

[^13]: [Sarrus, Frédéric](https://en.wikipedia.org/wiki/Pierre_Fr%C3%A9d%C3%A9ric_Sarrus "Pierre Frédéric Sarrus") (1819–1820). ["Démonstration de la fausseté du théorème énoncé á la page 320 du IXe volume de ce recueil"](https://www.numdam.org/item?id=AMPA_1819-1820__10__184_0) \[Demonstration of the falsity of the theorem stated on page 320 of the 9th volume of this collection\]. *Annales de Mathématiques Pures et Appliquées* (in French). **10**: 184–187.

[^14]: Rempe-Gillen, Lasse; [Waldecker, Rebecca](https://en.wikipedia.org/wiki/Rebecca_Waldecker "Rebecca Waldecker") (2013-12-11). ["4.5.1. Lemma (Roots of unity modulo a prime)"](https://books.google.com/books?id=nQVZAgAAQBAJ&q=The+Miller%E2%80%93Rabin+primality+test+uses+the+following+extension+of+Fermat%27s+little+theorem&pg=PA144). [*Primality Testing for Beginners*](https://en.wikipedia.org/wiki/Primality_Testing_for_Beginners "Primality Testing for Beginners"). American Mathematical Soc. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [9780821898833](https://en.wikipedia.org/wiki/Special:BookSources/9780821898833 "Special:BookSources/9780821898833").
