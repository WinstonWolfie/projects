---
title: "Euler's totient function"
source: "https://en.wikipedia.org/wiki/Euler's_totient_function"
author:
  - "[[Wikipedia]]"
published: 2001-11-08
created: 2026-09-02
description:
tags:
  - "clippings"
---
{% raw %}

![](https://upload.wikimedia.org/wikipedia/commons/thumb/9/9b/EulerPhi.svg/250px-EulerPhi.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

The first thousand values of φ ( n ). The points on the top line represent p when is a prime number, which is − 1. 1

In [number theory](https://en.wikipedia.org/wiki/Number_theory "Number theory"), [[Euler's totient function]] It is written using the Greek letter [phi](https://en.wikipedia.org/wiki/Phi "Phi") as ${\displaystyle \varphi (n)}$ or ${\displaystyle \phi (n)}$, and may also be called **Euler's phi function**. In other words, it is the number of integers ${\displaystyle k}$ in the range ${\displaystyle 1\leq k\leq n}$ for which the [greatest common divisor](https://en.wikipedia.org/wiki/Greatest_common_divisor "Greatest common divisor") ${\displaystyle \gcd(n,k)}$ is equal to 1.[^2] [^3] The integers ${\displaystyle k}$ of this form are sometimes referred to as [totatives](https://en.wikipedia.org/wiki/Totative "Totative") of ${\displaystyle n}$.

[[Euler's totient function]]

[^6] It is also used for defining the [RSA encryption system](https://en.wikipedia.org/wiki/RSA_cryptosystem "RSA cryptosystem").

## History, terminology, and notation

[Leonhard Euler](https://en.wikipedia.org/wiki/Leonhard_Euler "Leonhard Euler") introduced the function in 1763.[^7] [^8] [^9] However, he did not at that time choose any specific symbol to denote it. In a 1784 publication, Euler studied the function further, choosing the Greek letter ${\displaystyle \pi }$ to denote it: he wrote ${\displaystyle \pi D}$ for "the multitude of numbers less than ${\displaystyle D}$, and which have no common divisor with it".[^10] This definition varies from the current definition for the totient function at ${\displaystyle D=1}$ but is otherwise the same. The now-standard notation [^8] [^11] ${\displaystyle \varphi (A)}$ comes from [Gauss](https://en.wikipedia.org/wiki/Gauss "Gauss") 's 1801 treatise *[Disquisitiones Arithmeticae](https://en.wikipedia.org/wiki/Disquisitiones_Arithmeticae "Disquisitiones Arithmeticae")*,[^12] [^13] although Gauss did not use parentheses around the argument and wrote ${\displaystyle \varphi A}$. Thus, it is often called **Euler's phi function** or simply the **phi function**.

In 1879, [J. J. Sylvester](https://en.wikipedia.org/wiki/James_Joseph_Sylvester "James Joseph Sylvester") coined the term **totient** for this function,[^14] [^15] so it is also referred to as **Euler's totient function**, the **Euler totient**, or **Euler's totient**.[^16] [Jordan's totient](https://en.wikipedia.org/wiki/Jordan's_totient_function "Jordan's totient function") is a generalization of Euler's.

The **cototient** of ${\displaystyle n}$ is defined as ${\displaystyle n-\varphi (n)}$. It counts the number of positive integers less than or equal to ${\displaystyle n}$ that have at least one [prime factor](https://en.wikipedia.org/wiki/Prime_number "Prime number") in common with ${\displaystyle n}$.

## Computing Euler's totient function

There are several formulae for computing ${\displaystyle \varphi (n)}$.

### Euler's product formula

It states

${\displaystyle \varphi (n)=n\prod _{p\mid n}\left(1-{\frac {1}{p}}\right),}$

where the product is over the distinct [prime numbers](https://en.wikipedia.org/wiki/Prime_number "Prime number") dividing n.

An equivalent formulation is

${\displaystyle \varphi (n)=p_{1}^{k_{1}-1}(p_{1}{-}1)\,p_{2}^{k_{2}-1}(p_{2}{-}1)\cdots p_{r}^{k_{r}-1}(p_{r}{-}1),}$

where ${\displaystyle n=p_{1}^{k_{1}}p_{2}^{k_{2}}\cdots p_{r}^{k_{r}}}$ is the [prime factorization](https://en.wikipedia.org/wiki/Prime_factorization "Prime factorization") of ${\displaystyle n}$ (that is, ${\displaystyle p_{1},p_{2},\ldots ,p_{r}}$ are distinct prime numbers).

The proof of these formulae depends on two important facts.

#### Phi is a multiplicative function

This means that if ${\displaystyle \gcd(m,n)=1}$, then ${\displaystyle \varphi (m)\varphi (n)=\varphi (mn)}$. *Proof outline:* Let ${\displaystyle A,B,C}$ be the sets of positive integers which are [coprime](https://en.wikipedia.org/wiki/Coprime "Coprime") to and less than m, n, mn, respectively, so that ${\displaystyle |A|=\varphi (m)}$, etc. Then there is a [bijection](https://en.wikipedia.org/wiki/Bijection "Bijection") between ${\displaystyle A\times B}$ and C by the [Chinese remainder theorem](https://en.wikipedia.org/wiki/Chinese_remainder_theorem "Chinese remainder theorem").

#### Value of phi for a prime power argument

If p is prime and ${\displaystyle k\geq 1}$, then

${\displaystyle \varphi \left(p^{k}\right)=p^{k}-p^{k-1}=p^{k-1}(p-1)=p^{k}\left(1-{\tfrac {1}{p}}\right).}$

*Proof*: Since p is a prime number, the only possible values of ${\displaystyle \gcd(p^{k},m)}$ are ${\displaystyle 1,p,p^{2},\dots ,p^{k}}$, and the only way to have ${\displaystyle \gcd(p^{k},m)>1}$ is if m is a multiple of p, that is, ${\displaystyle m\in \{p,2p,3p,\ldots ,p^{k-1}p=p^{k}\}}$, and there are ${\displaystyle p^{k-1}}$ such multiples not greater than ${\displaystyle p^{k}}$. Therefore, the other ${\displaystyle p^{k}-p^{k-1}}$ numbers are all relatively prime to ${\displaystyle p^{k}}$.

#### Proof of Euler's product formula

The [fundamental theorem of arithmetic](https://en.wikipedia.org/wiki/Fundamental_theorem_of_arithmetic "Fundamental theorem of arithmetic") states that if *n* > 1 there is a unique expression ${\displaystyle n=p_{1}^{k_{1}}p_{2}^{k_{2}}\cdots p_{r}^{k_{r}},}$ where *p* <sub>1</sub> < *p* <sub>2</sub> <... < *p* <sub><i>r</i></sub> are [prime numbers](https://en.wikipedia.org/wiki/Prime_number "Prime number") and each *k* <sub><i>i</i></sub> ≥ 1. (The case *n* = 1 corresponds to the [empty product](https://en.wikipedia.org/wiki/Empty_product "Empty product").) Repeatedly using the multiplicative property of φ and the formula for *φ* (*p* <sup><i>k</i></sup>) gives

${\displaystyle {\begin{array}{rcl}\varphi (n)&=&\varphi (p_{1}^{k_{1}})\,\varphi (p_{2}^{k_{2}})\cdots \varphi (p_{r}^{k_{r}})\\[.1em]&=&p_{1}^{k_{1}}\left(1-{\frac {1}{p_{1}}}\right)p_{2}^{k_{2}}\left(1-{\frac {1}{p_{2}}}\right)\cdots p_{r}^{k_{r}}\left(1-{\frac {1}{p_{r}}}\right)\\[.1em]&=&p_{1}^{k_{1}}p_{2}^{k_{2}}\cdots p_{r}^{k_{r}}\left(1-{\frac {1}{p_{1}}}\right)\left(1-{\frac {1}{p_{2}}}\right)\cdots \left(1-{\frac {1}{p_{r}}}\right)\\[.1em]&=&n\left(1-{\frac {1}{p_{1}}}\right)\left(1-{\frac {1}{p_{2}}}\right)\cdots \left(1-{\frac {1}{p_{r}}}\right).\end{array}}}$

This gives both versions of Euler's product formula.

An alternative proof that does not require the multiplicative property instead uses the [inclusion-exclusion principle](https://en.wikipedia.org/wiki/Inclusion-exclusion_principle "Inclusion-exclusion principle") applied to the set ${\displaystyle \{1,2,\ldots ,n\}}$, excluding the sets of integers divisible by the prime divisors.

#### Example

${\displaystyle \varphi (20)=\varphi (2^{2}5)=20\,(1-{\tfrac {1}{2}})\,(1-{\tfrac {1}{5}})=20\cdot {\tfrac {1}{2}}\cdot {\tfrac {4}{5}}=8.}$

In words: the distinct prime factors of 20 are 2 and 5; half of the twenty integers from 1 to 20 are divisible by 2, leaving ten; a fifth of those are divisible by 5, leaving eight numbers coprime to 20; these are: 1, 3, 7, 9, 11, 13, 17, 19.

The alternative formula uses only integers:

$$
{\displaystyle \varphi (20)=\varphi (2^{2}5^{1})=2^{2-1}(2{-}1)\,5^{1-1}(5{-}1)=2\cdot 1\cdot 1\cdot 4=8.}
$$

### Fourier transform

The totient is the [discrete Fourier transform](https://en.wikipedia.org/wiki/Discrete_Fourier_transform "Discrete Fourier transform") of the [gcd](https://en.wikipedia.org/wiki/Greatest_common_divisor "Greatest common divisor"), evaluated at 1.[^17] Let

${\displaystyle {\mathcal {F}}\{\mathbf {x} \}[m]=\sum \limits _{k=1}^{n}x_{k}\cdot e^{{-2\pi i}{\frac {mk}{n}}}}$

where *x <sub>k</sub>* = gcd(*k*,*n*) for *k* ∈ {1,..., *n* }. Then

${\displaystyle \varphi (n)={\mathcal {F}}\{\mathbf {x} \}[1]=\sum \limits _{k=1}^{n}\gcd(k,n)e^{-2\pi i{\frac {k}{n}}}.}$

The real part of this formula is

${\displaystyle \varphi (n)=\sum \limits _{k=1}^{n}\gcd(k,n)\cos {\tfrac {2\pi k}{n}}.}$

For example, using ${\displaystyle \cos {\tfrac {\pi }{5}}={\tfrac {{\sqrt {5}}+1}{4}}}$ and ${\displaystyle \cos {\tfrac {2\pi }{5}}={\tfrac {{\sqrt {5}}-1}{4}}}$:

$$
{\displaystyle {\begin{array}{rcl}\varphi (10)&=&\gcd(1,10)\cos {\tfrac {2\pi }{10}}+\gcd(2,10)\cos {\tfrac {4\pi }{10}}+\gcd(3,10)\cos {\tfrac {6\pi }{10}}+\cdots +\gcd(10,10)\cos {\tfrac {20\pi }{10}}\\&=&1\cdot ({\tfrac {{\sqrt {5}}+1}{4}})+2\cdot ({\tfrac {{\sqrt {5}}-1}{4}})+1\cdot (-{\tfrac {{\sqrt {5}}-1}{4}})+2\cdot (-{\tfrac {{\sqrt {5}}+1}{4}})+5\cdot (-1)\\&&+\ 2\cdot (-{\tfrac {{\sqrt {5}}+1}{4}})+1\cdot (-{\tfrac {{\sqrt {5}}-1}{4}})+2\cdot ({\tfrac {{\sqrt {5}}-1}{4}})+1\cdot ({\tfrac {{\sqrt {5}}+1}{4}})+10\cdot (1)\\&=&4.\end{array}}}
$$

 Unlike the [Euler product](https://en.wikipedia.org/wiki/Euler_product "Euler product") and the divisor sum formula, this one does not require knowing the factors of n. However, it does involve the calculation of the greatest common divisor of n and every positive integer less than n, which suffices to provide the factorization anyway.

### Divisor sum

The property established by Gauss,[^18] that

${\displaystyle \sum _{d\mid n}\varphi (d)=n,}$

where the sum is over all positive divisors d of n, can be proven in several ways. (See [Arithmetical function](https://en.wikipedia.org/wiki/Arithmetical_function#Notation "Arithmetical function") for notational conventions.)

One proof is to note that *φ* (*d*) is also equal to the number of possible generators of the [cyclic group](https://en.wikipedia.org/wiki/Cyclic_group "Cyclic group") *C* <sub><i>d</i></sub>; specifically, if *C* <sub><i>d</i></sub> = ⟨ *g* ⟩ with *g* <sup><i>d</i></sup> = 1, then *g* <sup><i>k</i></sup> is a generator for every k coprime to d. Since every element of *C* <sub><i>n</i></sub> generates a cyclic [subgroup](https://en.wikipedia.org/wiki/Subgroup "Subgroup"), and each subgroup *C* <sub><i>d</i></sub> ⊆ *C* <sub><i>n</i></sub> is generated by precisely *φ* (*d*) elements of *C* <sub><i>n</i></sub>, the formula follows.[^19] Equivalently, the formula can be derived by the same argument applied to the [multiplicative group of the nth roots of unity](https://en.wikipedia.org/wiki/Root_of_unity#Group_of_nth_roots_of_unity "Root of unity") and the [primitive dth roots of unity](https://en.wikipedia.org/wiki/Primitive_root_of_unity "Primitive root of unity").

The formula can also be derived from [elementary arithmetic](https://en.wikipedia.org/wiki/Elementary_arithmetic "Elementary arithmetic").[^20] For example, let *n* = 20 and consider the positive fractions up to 1 with denominator 20:

${\displaystyle {\tfrac {1}{20}},\,{\tfrac {2}{20}},\,{\tfrac {3}{20}},\,{\tfrac {4}{20}},\,{\tfrac {5}{20}},\,{\tfrac {6}{20}},\,{\tfrac {7}{20}},\,{\tfrac {8}{20}},\,{\tfrac {9}{20}},\,{\tfrac {10}{20}},\,{\tfrac {11}{20}},\,{\tfrac {12}{20}},\,{\tfrac {13}{20}},\,{\tfrac {14}{20}},\,{\tfrac {15}{20}},\,{\tfrac {16}{20}},\,{\tfrac {17}{20}},\,{\tfrac {18}{20}},\,{\tfrac {19}{20}},\,{\tfrac {20}{20}}.}$

Put them into lowest terms:

${\displaystyle {\tfrac {1}{20}},\,{\tfrac {1}{10}},\,{\tfrac {3}{20}},\,{\tfrac {1}{5}},\,{\tfrac {1}{4}},\,{\tfrac {3}{10}},\,{\tfrac {7}{20}},\,{\tfrac {2}{5}},\,{\tfrac {9}{20}},\,{\tfrac {1}{2}},\,{\tfrac {11}{20}},\,{\tfrac {3}{5}},\,{\tfrac {13}{20}},\,{\tfrac {7}{10}},\,{\tfrac {3}{4}},\,{\tfrac {4}{5}},\,{\tfrac {17}{20}},\,{\tfrac {9}{10}},\,{\tfrac {19}{20}},\,{\tfrac {1}{1}}}$

These twenty fractions are all the positive ⁠ *k* *d* ⁠ ≤ 1 whose denominators are the divisors *d* = 1, 2, 4, 5, 10, 20. The fractions with 20 as denominator are those with numerators relatively prime to 20, namely ⁠120⁠, ⁠320⁠, ⁠720⁠, ⁠920⁠, ⁠1120⁠, ⁠1320⁠, ⁠1720⁠, ⁠1920⁠; by definition this is *φ* (20) fractions. Similarly, there are *φ* (10) fractions with denominator 10, and *φ* (5) fractions with denominator 5, etc. Thus the set of twenty fractions is split into subsets of size *φ* (*d*) for each *d* dividing 20. A similar argument applies for any *n.*

[Möbius inversion](https://en.wikipedia.org/wiki/M%C3%B6bius_inversion "Möbius inversion") applied to the divisor sum formula gives

${\displaystyle \varphi (n)=\sum _{d\mid n}\mu \left(d\right)\cdot {\frac {n}{d}}=n\sum _{d\mid n}{\frac {\mu (d)}{d}},}$

where μ is the [Möbius function](https://en.wikipedia.org/wiki/M%C3%B6bius_function "Möbius function"), the [multiplicative function](https://en.wikipedia.org/wiki/Multiplicative_function "Multiplicative function") defined by ${\displaystyle \mu (p)=-1}$ and ${\displaystyle \mu (p^{k})=0}$ for each prime *p* and *k* ≥ 2. This formula may also be derived from the product formula by multiplying out ${\textstyle \prod _{p\mid n}(1-{\frac {1}{p}})}$ to get ${\textstyle \sum _{d\mid n}{\frac {\mu (d)}{d}}.}$

An example:

$$
{\displaystyle {\begin{aligned}\varphi (20)&=\mu (1)\cdot 20+\mu (2)\cdot 10+\mu (4)\cdot 5+\mu (5)\cdot 4+\mu (10)\cdot 2+\mu (20)\cdot 1\\[.5em]&=1\cdot 20-1\cdot 10+0\cdot 5-1\cdot 4+1\cdot 2+0\cdot 1=8.\end{aligned}}}
$$

## Some values

The first 100 values (sequence [A000010](https://oeis.org/A000010 "oeis:A000010") in the [OEIS](https://en.wikipedia.org/wiki/On-Line_Encyclopedia_of_Integer_Sequences "On-Line Encyclopedia of Integer Sequences")) are shown in the table and graph below:

![](https://upload.wikimedia.org/wikipedia/commons/thumb/f/f3/EulerPhi100.svg/250px-EulerPhi100.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Graph of the first 100 values

| + | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1 | 2 | 2 | 4 | 2 | 6 | 4 | 6 | 4 |
| 10 | 10 | 4 | 12 | 6 | 8 | 8 | 16 | 6 | 18 | 8 |
| 20 | 12 | 10 | 22 | 8 | 20 | 12 | 18 | 12 | 28 | 8 |
| 30 | 30 | 16 | 20 | 16 | 24 | 12 | 36 | 18 | 24 | 16 |
| 40 | 40 | 12 | 42 | 20 | 24 | 22 | 46 | 16 | 42 | 20 |
| 50 | 32 | 24 | 52 | 18 | 40 | 24 | 36 | 28 | 58 | 16 |
| 60 | 60 | 30 | 36 | 32 | 48 | 20 | 66 | 32 | 44 | 24 |
| 70 | 70 | 24 | 72 | 36 | 40 | 36 | 60 | 24 | 78 | 32 |
| 80 | 54 | 40 | 82 | 24 | 64 | 42 | 56 | 40 | 88 | 24 |
| 90 | 72 | 44 | 60 | 46 | 72 | 32 | 96 | 42 | 60 | 40 |

In the graph at right the top line *y* = *n* − 1 is an [upper bound](https://en.wikipedia.org/wiki/Upper_bound "Upper bound") valid for all n other than one, and attained if and only if n is a prime number. A simple lower bound is ${\displaystyle \varphi (n)\geq {\sqrt {n/2}}}$, which is rather loose: in fact, the [lower limit](https://en.wikipedia.org/wiki/Limit_superior_and_limit_inferior "Limit superior and limit inferior") of the graph is proportional to ⁠ *n* log log *n* ⁠.[^21]

## Euler's theorem

This states that if a and n are [relatively prime](https://en.wikipedia.org/wiki/Relatively_prime "Relatively prime") then

${\displaystyle a^{\varphi (n)}\equiv 1\mod n.}$

The special case where n is prime is known as [Fermat's little theorem](https://en.wikipedia.org/wiki/Fermat's_little_theorem "Fermat's little theorem").

This follows from [Lagrange's theorem](https://en.wikipedia.org/wiki/Lagrange's_theorem_(group_theory) "Lagrange's theorem (group theory)") and the fact that *φ* (*n*) is the [order](https://en.wikipedia.org/wiki/Order_(group_theory) "Order (group theory)") of the [multiplicative group of integers modulo n](https://en.wikipedia.org/wiki/Multiplicative_group_of_integers_modulo_n "Multiplicative group of integers modulo n").

The [RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem "RSA cryptosystem") is based on this theorem: it implies that the [inverse](https://en.wikipedia.org/wiki/Inverse_function "Inverse function") of the function *a* ↦ *a <sup>e</sup>* mod *n*, where e is the (public) encryption exponent, is the function *b* ↦ *b <sup>d</sup>* mod *n*, where d, the (private) decryption exponent, is the [multiplicative inverse](https://en.wikipedia.org/wiki/Multiplicative_inverse "Multiplicative inverse") of e modulo *φ* (*n*). The difficulty of computing *φ* (*n*) without knowing the factorization of n is thus the difficulty of computing d: this is known as the [RSA problem](https://en.wikipedia.org/wiki/RSA_problem "RSA problem") which can be solved by factoring n. The owner of the private key knows the factorization, since an RSA private key is constructed by choosing n as the product of two (randomly chosen) large primes p and q. Only n is publicly disclosed, and given the [difficulty to factor large numbers](https://en.wikipedia.org/wiki/Integer_factorization "Integer factorization") we have the guarantee that no one else knows the factorization.

## Other formulae

- ${\displaystyle a\mid b\implies \varphi (a)\mid \varphi (b)}$
- ${\displaystyle m\mid \varphi (a^{m}-1)}$
- ${\displaystyle \varphi (mn)=\varphi (m)\varphi (n)\cdot {\frac {d}{\varphi (d)}}\quad {\text{where }}d=\operatorname {gcd} (m,n)}$
	- In particular:
- ${\displaystyle \varphi (2m)={\begin{cases}2\varphi (m)&{\text{ if }}m{\text{ is even}}\\\varphi (m)&{\text{ if }}m{\text{ is odd}}\end{cases}}}$
- ${\displaystyle \varphi \left(n^{m}\right)=n^{m-1}\varphi (n)}$
- ${\displaystyle \varphi (\operatorname {lcm} (m,n))\cdot \varphi (\operatorname {gcd} (m,n))=\varphi (m)\cdot \varphi (n)}$

Compare this to the formula ${\textstyle \operatorname {lcm} (m,n)\cdot \operatorname {gcd} (m,n)=m\cdot n}$ (see [least common multiple](https://en.wikipedia.org/wiki/Least_common_multiple "Least common multiple")).

- *φ* (*n*) is even for *n* ≥ 3.
	Moreover, if n has r distinct odd prime factors, 2 <sup><i>r</i></sup> | *φ* (*n*)
- For any *a* > 1 and *n* > 6 such that 4 ∤ *n* there exists an *l* ≥ 2 *n* such that *l* | *φ* (*a <sup>n</sup>* − 1).
- ${\displaystyle {\frac {\varphi (n)}{n}}={\frac {\varphi (\operatorname {rad} (n))}{\operatorname {rad} (n)}}}$

where rad(*n*) is the [radical of n](https://en.wikipedia.org/wiki/Radical_of_an_integer "Radical of an integer") (the product of all distinct primes dividing [n](https://en.wikipedia.org/wiki/Radical_of_an_integer "Radical of an integer")).

- ${\displaystyle \sum _{d\mid n}{\frac {\mu ^{2}(d)}{\varphi (d)}}={\frac {n}{\varphi (n)}}}$ [^22]
- ${\displaystyle \sum _{1\leq k\leq n-1 \atop gcd(k,n)=1}\!\!k={\tfrac {1}{2}}n\varphi (n)\quad {\text{for }}n>1}$
- ${\displaystyle \sum _{k=1}^{n}\varphi (k)={\tfrac {1}{2}}\left(1+\sum _{k=1}^{n}\mu (k)\left\lfloor {\frac {n}{k}}\right\rfloor ^{2}\right)={\frac {3}{\pi ^{2}}}n^{2}+O\left(n(\log n)^{\frac {2}{3}}(\log \log n)^{\frac {4}{3}}\right)}$ ([^23] cited in [^24])
- ${\displaystyle \sum _{k=1}^{n}\varphi (k)={\frac {3}{\pi ^{2}}}n^{2}+O\left(n(\log n)^{\frac {2}{3}}(\log \log n)^{\frac {1}{3}}\right)}$ \[Liu (2016)\]
- ${\displaystyle \sum _{k=1}^{n}{\frac {\varphi (k)}{k}}=\sum _{k=1}^{n}{\frac {\mu (k)}{k}}\left\lfloor {\frac {n}{k}}\right\rfloor ={\frac {6}{\pi ^{2}}}n+O\left((\log n)^{\frac {2}{3}}(\log \log n)^{\frac {4}{3}}\right)}$ [^23]
- ${\displaystyle \sum _{k=1}^{n}{\frac {\varphi (k)}{k^{2}}}={\frac {6}{\pi ^{2}}}\log n+{\frac {6\gamma }{\pi ^{2}}}-{\frac {\zeta '(2)}{\zeta (2)^{2}}}+O\left({\frac {\log n}{n}}\right)}$ [^25]
- ${\displaystyle \sum _{k=1}^{n}{\frac {k}{\varphi (k)}}={\frac {315\,\zeta (3)}{2\pi ^{4}}}n-{\frac {\log n}{2}}+O\left((\log n)^{\frac {2}{3}}\right)}$ [^26]
- ${\displaystyle \sum _{k=1}^{n}{\frac {1}{\varphi (k)}}={\frac {315\,\zeta (3)}{2\pi ^{4}}}\left(\log n+\gamma -\sum _{p{\text{ prime}}}{\frac {\log p}{p^{2}-p+1}}\right)+O\left({\frac {(\log n)^{\frac {2}{3}}}{n}}\right)}$ [^26]
	(where γ is the [Euler–Mascheroni constant](https://en.wikipedia.org/wiki/Euler%E2%80%93Mascheroni_constant "Euler–Mascheroni constant")).

### Menon's identity

In 1965 P. Kesava Menon proved

${\displaystyle \sum _{\stackrel {1\leq k\leq n}{\gcd(k,n)=1}}\!\!\!\!\gcd(k-1,n)=\varphi (n)d(n),}$

where [*d* (*n*) = *σ* <sub>0</sub> (*n*)](https://en.wikipedia.org/wiki/Divisor_function "Divisor function") is the number of divisors of n.

### Divisibility by any fixed positive integer

The following property, which is unpublished as a specific result but has long been known,[^27] has important consequences. For instance it rules out uniform distribution of the values of ${\displaystyle \varphi (n)}$ in the arithmetic progressions modulo ${\displaystyle q}$ for any integer ${\displaystyle q>1}$.

- For every fixed positive integer ${\displaystyle q}$, the relation ${\displaystyle q|\varphi (n)}$ holds for almost all ${\displaystyle n}$, meaning for all but ${\displaystyle o(x)}$ values of ${\displaystyle n\leq x}$ as ${\displaystyle x\rightarrow \infty }$.

This is an elementary consequence of the fact that the sum of the reciprocals of the primes congruent to 1 modulo ${\displaystyle q}$ diverges, which itself is a corollary of the proof of [Dirichlet's theorem on arithmetic progressions](https://en.wikipedia.org/wiki/Dirichlet's_theorem_on_arithmetic_progressions "Dirichlet's theorem on arithmetic progressions").

## Generating functions

The [Dirichlet series](https://en.wikipedia.org/wiki/Dirichlet_series "Dirichlet series") for *φ* (*n*) may be written in terms of the [Riemann zeta function](https://en.wikipedia.org/wiki/Riemann_zeta_function "Riemann zeta function") as:[^28]

${\displaystyle \sum _{n=1}^{\infty }{\frac {\varphi (n)}{n^{s}}}={\frac {\zeta (s-1)}{\zeta (s)}}}$

where the left-hand side converges for ${\displaystyle \Re (s)>2}$.

The [Lambert series](https://en.wikipedia.org/wiki/Lambert_series "Lambert series") [generating function](https://en.wikipedia.org/wiki/Generating_function "Generating function") is [^29]

${\displaystyle \sum _{n=1}^{\infty }{\frac {\varphi (n)q^{n}}{1-q^{n}}}={\frac {q}{(1-q)^{2}}}}$

which converges for | *q* | < 1.

Both of these are proved by elementary series manipulations and the formulae for *φ* (*n*).

## Growth rate

In the words of Hardy & Wright, the order of *φ* (*n*) is "always 'nearly n'." [^30]

First [^31]

${\displaystyle \lim \sup {\frac {\varphi (n)}{n}}=1,}$

but as *n* goes to infinity,[^32] for all *δ* > 0

${\displaystyle {\frac {\varphi (n)}{n^{1-\delta }}}\rightarrow \infty .}$

These two formulae can be proved by using little more than the formulae for *φ* (*n*) and the [divisor sum function](https://en.wikipedia.org/wiki/Divisor_function "Divisor function") *σ* (*n*).

In fact, during the proof of the second formula, the inequality

${\displaystyle {\frac {6}{\pi ^{2}}}<{\frac {\varphi (n)\sigma (n)}{n^{2}}}<1,}$

true for *n* > 1, is proved.

We also have [^21]

${\displaystyle \lim \inf {\frac {\varphi (n)}{n}}\log \log n=e^{-\gamma }.}$

Here γ is [Euler's constant](https://en.wikipedia.org/wiki/Euler%E2%80%93Mascheroni_constant "Euler–Mascheroni constant"), *γ* = 0.577215665..., so *e <sup>γ</sup>* = 1.7810724... and *e* <sup>− <i>γ</i></sup> = 0.56145948....

Proving this does not quite require the [prime number theorem](https://en.wikipedia.org/wiki/Prime_number_theorem "Prime number theorem").[^33] [^34] Since log log *n* goes to infinity, this formula shows that

${\displaystyle \lim \inf {\frac {\varphi (n)}{n}}=0.}$

In fact, more is true.[^35] [^36] [^37]

${\displaystyle \varphi (n)>{\frac {n}{e^{\gamma }\;\log \log n+{\frac {3}{\log \log n}}}}\quad {\text{for }}n>2}$

and

${\displaystyle \varphi (n)<{\frac {n}{e^{\gamma }\log \log n}}\quad {\text{for infinitely many }}n.}$

The second inequality was shown by [Jean-Louis Nicolas](https://en.wikipedia.org/wiki/Jean-Louis_Nicolas "Jean-Louis Nicolas"). [Ribenboim](https://en.wikipedia.org/wiki/Paulo_Ribenboim "Paulo Ribenboim") says "The method of proof is interesting, in that the inequality is shown first under the assumption that the [Riemann hypothesis](https://en.wikipedia.org/wiki/Riemann_hypothesis "Riemann hypothesis") is true, secondly under the contrary assumption." [^37]<sup><span title="Page / location: 173">: 173</span></sup>

For the average order, we have [^23] [^38]

${\displaystyle \varphi (1)+\varphi (2)+\cdots +\varphi (n)={\frac {3n^{2}}{\pi ^{2}}}+O\left(n(\log n)^{\frac {2}{3}}(\log \log n)^{\frac {4}{3}}\right)\quad {\text{as }}n\rightarrow \infty ,}$

due to [Arnold Walfisz](https://en.wikipedia.org/wiki/Arnold_Walfisz "Arnold Walfisz"), its proof exploiting estimates on exponential sums due to [I. M. Vinogradov](https://en.wikipedia.org/wiki/Ivan_Matveevich_Vinogradov "Ivan Matveevich Vinogradov") and [N. M. Korobov](https://en.wikipedia.org/wiki/N._M._Korobov "N. M. Korobov"). By a combination of van der Corput's and Vinogradov's methods, H.-Q. Liu (On Euler's function.Proc. Roy. Soc. Edinburgh Sect. A 146 (2016), no. 4, 769–775) improved the error term to

${\displaystyle O\left(n(\log n)^{\frac {2}{3}}(\log \log n)^{\frac {1}{3}}\right)}$

(this is currently the best known estimate of this type). The ["Big O"](https://en.wikipedia.org/wiki/Big_O_notation "Big O notation") stands for a quantity that is bounded by a constant times the function of n inside the parentheses (which is small compared to *n* <sup>2</sup>).

This result can be used to prove [^39] that [the probability of two randomly chosen numbers being relatively prime](https://en.wikipedia.org/wiki/Coprime_integers#Probability_of_coprimality "Coprime integers") is ⁠6π <sup>2</sup> ⁠.

## Ratio of consecutive values

In 1950 Somayajulu proved [^40] [^41]

${\displaystyle {\begin{aligned}\lim \inf {\frac {\varphi (n+1)}{\varphi (n)}}&=0\quad {\text{and}}\\[5px]\lim \sup {\frac {\varphi (n+1)}{\varphi (n)}}&=\infty .\end{aligned}}}$

In 1954 [Schinzel](https://en.wikipedia.org/wiki/Andrzej_Schinzel "Andrzej Schinzel") and [Sierpiński](https://en.wikipedia.org/wiki/Wac%C5%82aw_Sierpi%C5%84ski "Wacław Sierpiński") strengthened this, proving [^40] [^41] that the set

${\displaystyle \left\{{\frac {\varphi (n+1)}{\varphi (n)}},\;\;n=1,2,\ldots \right\}}$

is [dense](https://en.wikipedia.org/wiki/Dense_set "Dense set") in the positive real numbers. They also proved [^40] that the set

${\displaystyle \left\{{\frac {\varphi (n)}{n}},\;\;n=1,2,\ldots \right\}}$

is dense in the interval (0,1).

## Totient number

A **totient number** is a value of Euler's totient function: that is, an m for which there is at least one n for which *φ* (*n*) = *m*. The *valency* or *multiplicity* of a totient number m is the number of solutions to this equation.[^42] A *[nontotient](https://en.wikipedia.org/wiki/Nontotient "Nontotient")* is a natural number which is not a totient number. Every odd integer exceeding 1 is trivially a nontotient. There are also infinitely many even nontotients,[^43] and indeed every positive integer has a multiple which is an even nontotient.[^44]

The first few totient numbers are ${\displaystyle 1,2,4,6,8,10,12,16,18,20}$, see sequence [A002202](https://oeis.org/A002202 "oeis:A002202").

The number of totient numbers up to a given limit x is

${\displaystyle {\frac {x}{\log x}}e^{{\big (}C+o(1){\big )}(\log \log \log x)^{2}}}$

for a constant *C* = 0.8178146....[^45]

If counted accordingly to multiplicity, the number of totient numbers up to a given limit x is

${\displaystyle {\Big \vert }\{n:\varphi (n)\leq x\}{\Big \vert }={\frac {\zeta (2)\zeta (3)}{\zeta (6)}}\cdot x+R(x)}$

where the error term R is of order at most ⁠ *x* (log *x*) <sup><i>k</i></sup> ⁠ for any positive k.[^46]

It is known that the multiplicity of m exceeds *m* <sup><i>δ</i></sup> infinitely often for any *δ* < 0.55655.[^47] [^48]

### Ford's theorem

[Ford (1999)](#CITEREFFord1999) proved that for every integer *k* ≥ 2 there is a totient number m of multiplicity k: that is, for which the equation *φ* (*n*) = *m* has exactly k solutions; this result had previously been conjectured by [Wacław Sierpiński](https://en.wikipedia.org/wiki/Wac%C5%82aw_Sierpi%C5%84ski "Wacław Sierpiński"),[^49] and it had been obtained as a consequence of [Schinzel's hypothesis H](https://en.wikipedia.org/wiki/Schinzel's_hypothesis_H "Schinzel's hypothesis H").[^45] Indeed, each multiplicity that occurs, does so infinitely often.[^45] [^48]

However, no number m is known with multiplicity *k* = 1. [Carmichael's totient function conjecture](https://en.wikipedia.org/wiki/Carmichael's_totient_function_conjecture "Carmichael's totient function conjecture") is the statement that there is no such m.[^50]

### Perfect totient numbers

A perfect totient number is an integer that is equal to the sum of its iterated totients. That is, we apply the totient function to a number *n*, apply it again to the resulting totient, and so on, until the number 1 is reached, and add together the resulting sequence of numbers; if the sum equals *n*, then *n* is a perfect totient number.

## Applications

### Cyclotomy

In the last section of the [*Disquisitiones*](https://en.wikipedia.org/wiki/Disquisitiones_Arithmeticae "Disquisitiones Arithmeticae") [^51] [^52] Gauss proves [^53] that a regular n-gon can be constructed with straightedge and compass if *φ* (*n*) is a power of 2. If n is a power of an odd prime number the formula for the totient says its totient can be a power of two only if n is a first power and *n* − 1 is a power of 2. The primes that are one more than a power of 2 are called [Fermat primes](https://en.wikipedia.org/wiki/Fermat_prime "Fermat prime"), and only five are known: 3, 5, 17, 257, and 65537. Fermat and Gauss knew of these. Nobody has been able to prove whether there are any more.

Thus, a regular n-gon has a straightedge-and-compass construction if *n* is a product of distinct Fermat primes and any power of 2. The first few such n are [^54]

2, 3, 4, 5, 6, 8, 10, 12, 15, 16, 17, 20, 24, 30, 32, 34, 40,... (sequence [A003401](https://oeis.org/A003401 "oeis:A003401") in the [OEIS](https://en.wikipedia.org/wiki/On-Line_Encyclopedia_of_Integer_Sequences "On-Line Encyclopedia of Integer Sequences")).

### Prime number theorem for arithmetic progressions

### The RSA cryptosystem

Setting up an RSA cryptosystem involves choosing large prime numbers p and q, computing *n* = *pq* and *k* = *φ* (*n*), and finding two numbers e and d such that *ed* ≡ 1 (mod *k*). The numbers n and e (the "encryption key") are released to the public, and d (the "decryption key") is kept private.

A message, represented by an integer m, where 0 < *m* < *n*, is encrypted by computing *S* = *m* <sup><i>e</i></sup> (mod *n*).

It is decrypted by computing *t* = *S* <sup><i>d</i></sup> (mod *n*). Euler's Theorem can be used to show that if 0 < *t* < *n*, then *t* = *m*.

The security of an RSA system would be compromised if the number n could be efficiently factored or if *φ* (*n*) could be efficiently computed without factoring n.

## Unsolved problems

### Lehmer's conjecture

If p is prime, then *φ* (*p*) = *p* − 1. In 1932 [D. H. Lehmer](https://en.wikipedia.org/wiki/D._H._Lehmer "D. H. Lehmer") asked if there are any composite numbers n such that *φ* (*n*) divides *n* − 1. None are known.[^55]

In 1933 he proved that if any such n exists, it must be odd, square-free, and divisible by at least seven primes (i.e. *ω* (*n*) ≥ 7). In 1980 Cohen and Hagis proved that *n* > 10 <sup>20</sup> and that *ω* (*n*) ≥ 14.[^56] Further, Hagis showed that if 3 divides n then *n* > 10 <sup>1937042</sup> and *ω* (*n*) ≥ 298848.[^57] [^58]

### Carmichael's conjecture

This states that there is no number ${\displaystyle n}$ with the property that for all other numbers ${\displaystyle m}$, ${\displaystyle m\neq n}$, ${\displaystyle \varphi (m)\neq \varphi (n)}$. See [Ford's theorem](#Ford's_theorem) above.

If there is a single [counterexample](https://en.wikipedia.org/wiki/Counterexample "Counterexample") to this conjecture, there must be infinitely many counterexamples, and the smallest one has at least ten billion digits in base 10.[^42]

### Riemann hypothesis

The [Riemann hypothesis](https://en.wikipedia.org/wiki/Riemann_hypothesis "Riemann hypothesis") is true [if and only if](https://en.wikipedia.org/wiki/If_and_only_if "If and only if") the inequality

${\displaystyle {\frac {n}{\varphi (n)}}<e^{\gamma }\log \log n+{\frac {e^{\gamma }(4+\gamma -\log 4\pi )}{\sqrt {\log n}}}}$

is true for all ${\displaystyle n\geq p_{120569}\#}$ where ${\displaystyle \gamma }$ is [Euler's constant](https://en.wikipedia.org/wiki/Euler's_constant "Euler's constant") and ${\displaystyle p_{120569}\#}$ is the [product of the first](https://en.wikipedia.org/wiki/Primorial "Primorial") 120569 primes.[^59]

[^1]: ["Euler's totient function"](https://www.khanacademy.org/computing/computer-science/cryptography/modern-crypt/v/euler-s-totient-function-phi-function). *Khan Academy*. Retrieved 2016-02-26.

[^2]: [Long (1972](#CITEREFLong1972), p. 85)

[^3]: [Pettofrezzo & Byrkit (1970](#CITEREFPettofrezzoByrkit1970), p. 72)

[^4]: [Long (1972](#CITEREFLong1972), p. 162)

[^5]: [Pettofrezzo & Byrkit (1970](#CITEREFPettofrezzoByrkit1970), p. 80)

[^6]: See [Euler's theorem](#Euler's_theorem).

[^7]: L. Euler " [Theoremata arithmetica nova methodo demonstrata](http://eulerarchive.maa.org/pages/E271.html) " (An arithmetic theorem proved by a new method), *Novi commentarii academiae scientiarum imperialis Petropolitanae* (New Memoirs of the Saint-Petersburg Imperial Academy of Sciences), **8** (1763), 74–104. (The work was presented at the Saint-Petersburg Academy on October 15, 1759. A work with the same title was presented at the Berlin Academy on June 8, 1758). Available on-line in: [Ferdinand Rudio](https://en.wikipedia.org/wiki/Ferdinand_Rudio "Ferdinand Rudio"), ed., *Leonhardi Euleri Commentationes Arithmeticae*, volume 1, in: *Leonhardi Euleri Opera Omnia*, series 1, volume 2 (Leipzig, Germany, B. G. Teubner, 1915), [pages 531–555](http://gallica.bnf.fr/ark:/12148/bpt6k6952c/f571.image). On page 531, Euler defines ${\displaystyle n}$ as the number of integers that are smaller than ${\displaystyle N}$ and relatively prime to ${\displaystyle N}$ (... aequalis sit multitudini numerorum ipso N minorum, qui simul ad eum sint primi,...), which is the phi function, φ(N).

[^8]: Sandifer, p. 203

[^9]: Graham et al. p. 133 note 111

[^10]: L. Euler, *[Speculationes circa quasdam insignes proprietates numerorum](http://math.dartmouth.edu/~euler/docs/originals/E564.pdf)*, Acta Academiae Scientarum Imperialis Petropolitinae, vol. 4, (1784), pp. 18–30, or Opera Omnia, Series 1, volume 4, pp. 105–115. (The work was presented at the Saint-Petersburg Academy on October 9, 1775).

[^11]: Both *φ* (*n*) and *ϕ* (*n*) are seen in the literature. These are two forms of the lower-case Greek letter [phi](https://en.wikipedia.org/wiki/Phi "Phi").

[^12]: Gauss, *Disquisitiones Arithmeticae* article 38

[^13]: [Cajori, Florian](https://en.wikipedia.org/wiki/Florian_Cajori "Florian Cajori") (1929). *A History Of Mathematical Notations Volume II*. Open Court Publishing Company. §409.

[^14]: J. J. Sylvester (1879) "On certain ternary cubic-form equations", *American Journal of Mathematics*, **2**: 357-393; Sylvester coins the term "totient" on [page 361](https://books.google.com/books?id=-AcPAAAAIAAJ&pg=PA361).

[^15]: "totient". *[Oxford English Dictionary](https://en.wikipedia.org/wiki/Oxford_English_Dictionary "Oxford English Dictionary")* (2nd ed.). [Oxford University Press](https://en.wikipedia.org/wiki/Oxford_University_Press "Oxford University Press"). 1989.

[^16]: Weisstein, Eric W. ["Totient Function"](https://mathworld.wolfram.com/TotientFunction.html). *mathworld.wolfram.com*. Retrieved 2025-02-09.

[^17]: [Schramm (2008)](#CITEREFSchramm2008)

[^18]: Gauss, DA, art 39

[^19]: Gauss, DA art. 39, arts. 52-54

[^20]: Graham et al. pp. 134-135

[^21]: [Hardy & Wright 1979](#CITEREFHardyWright1979), thm. 328

[^22]: Dineva (in external refs), prop. 1

[^23]: [Walfisz, Arnold](https://en.wikipedia.org/wiki/Arnold_Walfisz "Arnold Walfisz") (1963). *Weylsche Exponentialsummen in der neueren Zahlentheorie*. Mathematische Forschungsberichte (in German). Vol. 16. Berlin: [VEB Deutscher Verlag der Wissenschaften](https://en.wikipedia.org/wiki/VEB_Deutscher_Verlag_der_Wissenschaften "VEB Deutscher Verlag der Wissenschaften"). [Zbl](https://en.wikipedia.org/wiki/Zbl_(identifier) "Zbl (identifier)") [0146.06003](https://zbmath.org/?format=complete&q=an:0146.06003).

[^24]: Lomadse, G. (1964), ["The scientific work of Arnold Walfisz"](http://matwbn.icm.edu.pl/ksiazki/aa/aa10/aa10111.pdf) (PDF), *Acta Arithmetica*, **10** (3): 227–237, [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.4064/aa-10-3-227-237](https://doi.org/10.4064%2Faa-10-3-227-237)

[^25]: Tomas Garcia, Rogelio (2026). ["A General Lower Bound for Average Local Discrepancy and an Application to the Farey Sequence"](https://www.mdpi.com/2227-7390/14/14/2543). *Mathematics*. **14** (14).

[^26]: Sitaramachandrarao, R. (1985). ["On an error term of Landau II"](https://doi.org/10.1216%2FRMJ-1985-15-2-579). *Rocky Mountain J. Math*. **15** (2): 579–588. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1216/RMJ-1985-15-2-579](https://doi.org/10.1216%2FRMJ-1985-15-2-579).

[^27]: Pollack, P. (2023), "Two problems on the distribution of Carmichael's lambda function", *Mathematika*, **69** (4): 1195–1220, [arXiv](https://en.wikipedia.org/wiki/ArXiv_(identifier) "ArXiv (identifier)"):[2303.14043](https://arxiv.org/abs/2303.14043), [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1112/mtk.12222](https://doi.org/10.1112%2Fmtk.12222)

[^28]: [Hardy & Wright 1979](#CITEREFHardyWright1979), thm. 288

[^29]: [Hardy & Wright 1979](#CITEREFHardyWright1979), thm. 309

[^30]: [Hardy & Wright 1979](#CITEREFHardyWright1979), intro to § 18.4

[^31]: [Hardy & Wright 1979](#CITEREFHardyWright1979), thm. 326

[^32]: [Hardy & Wright 1979](#CITEREFHardyWright1979), thm. 327

[^33]: In fact Chebyshev's theorem ([Hardy & Wright 1979](#CITEREFHardyWright1979), thm.7) and Mertens' third theorem is all that is needed.

[^34]: [Hardy & Wright 1979](#CITEREFHardyWright1979), thm. 436

[^35]: Theorem 15 of Rosser, J. Barkley; Schoenfeld, Lowell (1962). ["Approximate formulas for some functions of prime numbers"](http://projecteuclid.org/euclid.ijm/1255631807). *Illinois J. Math*. **6** (1): 64–94. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1215/ijm/1255631807](https://doi.org/10.1215%2Fijm%2F1255631807).

[^36]: Bach & Shallit, thm. 8.8.7

[^37]: Ribenboim (1989). "How are the Prime Numbers Distributed? §I.C The Distribution of Values of Euler's Function". *The Book of Prime Number Records* (2nd ed.). New York: Springer-Verlag. pp. 172–175. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1007/978-1-4684-0507-1\_5](https://doi.org/10.1007%2F978-1-4684-0507-1_5). [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-1-4684-0509-5](https://en.wikipedia.org/wiki/Special:BookSources/978-1-4684-0509-5 "Special:BookSources/978-1-4684-0509-5").

[^38]: Sándor, Mitrinović & Crstici (2006) pp.24–25

[^39]: [Hardy & Wright 1979](#CITEREFHardyWright1979), thm. 332

[^40]: Ribenboim, p.38

[^41]: Sándor, Mitrinović & Crstici (2006) p.16

[^42]: Guy (2004) p.144

[^43]: Sándor & Crstici (2004) p.230

[^44]: Zhang, Mingzhi (1993). ["On nontotients"](https://doi.org/10.1006%2Fjnth.1993.1014). *[Journal of Number Theory](https://en.wikipedia.org/wiki/Journal_of_Number_Theory "Journal of Number Theory")*. **43** (2): 168–172. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1006/jnth.1993.1014](https://doi.org/10.1006%2Fjnth.1993.1014). [ISSN](https://en.wikipedia.org/wiki/ISSN_(identifier) "ISSN (identifier)") [0022-314X](https://search.worldcat.org/issn/0022-314X). [Zbl](https://en.wikipedia.org/wiki/Zbl_(identifier) "Zbl (identifier)") [0772.11001](https://zbmath.org/?format=complete&q=an:0772.11001).

[^45]: Ford, Kevin (1998). "The distribution of totients". *Ramanujan J*. **2** (1–2): 67–151. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1023/A:1009761909132](https://doi.org/10.1023%2FA%3A1009761909132). [ISSN](https://en.wikipedia.org/wiki/ISSN_(identifier) "ISSN (identifier)") [1382-4090](https://search.worldcat.org/issn/1382-4090). [Zbl](https://en.wikipedia.org/wiki/Zbl_(identifier) "Zbl (identifier)") [0914.11053](https://zbmath.org/?format=complete&q=an:0914.11053). Reprinted in *Analytic and Elementary Number Theory: A Tribute to Mathematical Legend Paul Erdos*, Developments in Mathematics, vol. 1, 1998, [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1007/978-1-4757-4507-8\_8](https://doi.org/10.1007%2F978-1-4757-4507-8_8), [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-1-4419-5058-1](https://en.wikipedia.org/wiki/Special:BookSources/978-1-4419-5058-1 "Special:BookSources/978-1-4419-5058-1"). Updated and corrected in [arXiv](https://en.wikipedia.org/wiki/ArXiv_(identifier) "ArXiv (identifier)"):[1104.3264](https://arxiv.org/abs/1104.3264), 2011.

[^46]: Sándor et al (2006) p.22

[^47]: Sándor et al (2006) p.21

[^48]: Guy (2004) p.145

[^49]: Sándor & Crstici (2004) p.229

[^50]: Sándor & Crstici (2004) p.228

[^51]: Gauss, DA. The 7th § is arts. 336–366

[^52]: Gauss proved if n satisfies certain conditions then the n-gon can be constructed. In 1837 [Pierre Wantzel](https://en.wikipedia.org/wiki/Pierre_Wantzel "Pierre Wantzel") proved the converse, if the n-gon is constructible, then n must satisfy Gauss's conditions

[^53]: Gauss, DA, art 366

[^54]: Gauss, DA, art. 366. This list is the last sentence in the *Disquisitiones*

[^55]: Ribenboim, pp. 36–37.

[^56]: Cohen, Graeme L.; Hagis, Peter Jr. (1980). "On the number of prime factors of n if *φ* (*n*) divides *n* − 1". *Nieuw Arch. Wiskd*. III Series. **28**: 177–185. [ISSN](https://en.wikipedia.org/wiki/ISSN_(identifier) "ISSN (identifier)") [0028-9825](https://search.worldcat.org/issn/0028-9825). [Zbl](https://en.wikipedia.org/wiki/Zbl_(identifier) "Zbl (identifier)") [0436.10002](https://zbmath.org/?format=complete&q=an:0436.10002).

[^57]: Hagis, Peter Jr. (1988). "On the equation *M* ·φ(*n*) = *n* − 1". *Nieuw Arch. Wiskd*. IV Series. **6** (3): 255–261. [ISSN](https://en.wikipedia.org/wiki/ISSN_(identifier) "ISSN (identifier)") [0028-9825](https://search.worldcat.org/issn/0028-9825). [Zbl](https://en.wikipedia.org/wiki/Zbl_(identifier) "Zbl (identifier)") [0668.10006](https://zbmath.org/?format=complete&q=an:0668.10006).

[^58]: Guy (2004) p.142

[^59]: Broughan, Kevin (2017). *Equivalents of the Riemann Hypothesis, Volume One: Arithmetic Equivalents* (First ed.). Cambridge University Press. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-1-107-19704-6](https://en.wikipedia.org/wiki/Special:BookSources/978-1-107-19704-6 "Special:BookSources/978-1-107-19704-6"). Corollary 5.35
{% endraw %}
