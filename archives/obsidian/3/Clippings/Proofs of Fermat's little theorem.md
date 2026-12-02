---
title: "Proofs of Fermat's little theorem"
source: "https://en.wikipedia.org/wiki/Proofs_of_Fermat%27s_little_theorem"
author:
  - "[[Wikipedia]]"
published: 2002-10-01
created: 2026-07-29
description:
tags:
  - "clippings"
---

This article collects together a variety of [proofs](https://en.wikipedia.org/wiki/Mathematical_proof "Mathematical proof") of [Fermat's little theorem](https://en.wikipedia.org/wiki/Fermat's_little_theorem "Fermat's little theorem"), which states that

${\displaystyle a^{p}\equiv a{\pmod {p}}}$

for every [prime number](https://en.wikipedia.org/wiki/Prime_number "Prime number") *p* and every [integer](https://en.wikipedia.org/wiki/Integer "Integer") *a* (see [modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic "Modular arithmetic")).

## Simplifications

Some of the **proofs of Fermat's little theorem** given below depend on two simplifications.

The first is that we may assume that a is in the range 0 ≤ *a* ≤ *p* − 1. This is a simple consequence of the laws of [modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic "Modular arithmetic"); we are simply saying that we may first reduce a modulo p. This is consistent with reducing ${\displaystyle a^{p}}$ modulo p, as one can check.

Secondly, it suffices to prove that

${\displaystyle a^{p-1}\equiv 1{\pmod {p}}}$

for a in the range 1 ≤ *a* ≤ *p* − 1. Indeed, if the previous assertion holds for such a, multiplying both sides by *a* yields the original form of the theorem,

${\displaystyle a^{p}\equiv a{\pmod {p}}}$

On the other hand, if *a* = 0, the theorem holds trivially.

## Combinatorial proofs

[[proof of Fermat's little theorem by counting necklaces]]

### Proof using dynamical systems

This proof uses some basic concepts from [dynamical systems](https://en.wikipedia.org/wiki/Dynamical_system "Dynamical system").[^2]

We start by considering a family of [functions](https://en.wikipedia.org/wiki/Function_(mathematics) "Function (mathematics)") *T* <sub><i>n</i></sub> (*x*), where *n* ≥ 2 is an [integer](https://en.wikipedia.org/wiki/Integer "Integer"), mapping the [interval](https://en.wikipedia.org/wiki/Interval_(mathematics) "Interval (mathematics)") \[0, 1\] to itself by the formula

${\displaystyle T_{n}(x)={\begin{cases}\{nx\}&0\leq x<1,\\1&x=1,\end{cases}}}$

where { *y* } denotes the [fractional part](https://en.wikipedia.org/wiki/Fractional_part "Fractional part") of *y*. For example, the function *T* <sub>3</sub> (*x*) is illustrated below:

![An example of a Tn function](https://upload.wikimedia.org/wikipedia/commons/thumb/8/82/Proofs-of-Fermats-Little-Theorem-dynamic1.png/250px-Proofs-of-Fermats-Little-Theorem-dynamic1.png)

An example of a T n function

A number *x* <sub>0</sub> is said to be a *[fixed point](https://en.wikipedia.org/wiki/Fixed_point_(mathematics) "Fixed point (mathematics)")* of a function *f* (*x*) if *f* (*x* <sub>0</sub>) = *x* <sub>0</sub>; in other words, if *f* leaves *x* <sub>0</sub> fixed. The fixed points of a function can be easily found graphically: they are simply the *x* coordinates of the points where the [graph](https://en.wikipedia.org/wiki/Graph_of_a_function "Graph of a function") of *f* (*x*) intersects the graph of the line *y* = *x*. For example, the fixed points of the function *T* <sub>3</sub> (*x*) are 0, 1/2, and 1; they are marked by black circles on the following diagram:

![Fixed points of a Tn function](https://upload.wikimedia.org/wikipedia/commons/thumb/1/1d/Proofs-of-Fermats-Little-Theorem-dynamic2.png/250px-Proofs-of-Fermats-Little-Theorem-dynamic2.png)

Fixed points of a T n function

We will require the following two lemmas.

**Lemma 1.** For any *n* ≥ 2, the function *T* <sub><i>n</i></sub> (*x*) has exactly *n* fixed points.

**Proof.** There are 3 fixed points in the illustration above, corresponding to the intervals ${\displaystyle [0,{\tfrac {1}{3}}),[{\tfrac {1}{3}}.{\tfrac {2}{3}}),[{\tfrac {2}{3}},1]}$ of x, and the same geometrical argument applies for all ${\displaystyle n\geq 2}$.

**Lemma 2.** For any positive integers *n* and *m*, and any 0 ≤ x ≤ 1,

${\displaystyle T_{m}(T_{n}(x))=T_{mn}(x).}$

In other words, *T* <sub><i>mn</i></sub> (*x*) is the [composition](https://en.wikipedia.org/wiki/Function_composition "Function composition") of *T* <sub><i>n</i></sub> (*x*) and *T* <sub><i>m</i></sub> (*x*).

**Proof.** The proof of this lemma is not difficult, but we need to be slightly careful with the endpoint *x* = 1. For this point the lemma is clearly true, since

${\displaystyle T_{m}(T_{n}(1))=T_{m}(1)=1=T_{mn}(1).}$

So let us assume that 0 ≤ *x* < 1. In this case,

${\displaystyle T_{n}(x)=\{nx\}<1,}$

so *T* <sub><i>m</i></sub> (*T* <sub><i>n</i></sub> (*x*)) is given by

${\displaystyle T_{m}(T_{n}(x))=\{m\{nx\}\}.}$

Therefore, what we really need to show is that

${\displaystyle \{m\{nx\}\}=\{mnx\}.}$

To do this we observe that { *nx* } = *nx* − *k*, where *k* is the [integer part](https://en.wikipedia.org/wiki/Integer_part "Integer part") of *nx*; then

${\displaystyle \{m\{nx\}\}=\{mnx-mk\}=\{mnx\},}$

since *mk* is an integer.

Now let us properly begin the proof of Fermat's little theorem, by studying the function *T* <sub><i>a</i> <sup><i>p</i></sup></sub> (*x*). We will assume that *a* ≥ 2. From Lemma 1, we know that it has *a* <sup><i>p</i></sup> fixed points. By Lemma 2 we know that

${\displaystyle T_{a^{p}}(x)=\underbrace {T_{a}(T_{a}(\cdots T_{a}(x)\cdots ))} _{p{\text{ times}}},}$

so any fixed point of *T* <sub><i>a</i></sub> (*x*) is automatically a fixed point of *T* <sub><i>a</i> <sup><i>p</i></sup></sub> (*x*).

We are interested in the fixed points of *T* <sub><i>a</i> <sup><i>p</i></sup></sub> (*x*) that are *not* fixed points of *T* <sub><i>a</i></sub> (*x*). Let us call the set of such points *S*. There are *a* <sup><i>p</i></sup> − *a* points in *S*, because by Lemma 1 again, *T* <sub><i>a</i></sub> (*x*) has exactly *a* fixed points. The following diagram illustrates the situation for *a* = 3 and *p* = 2. The black circles are the points of *S*, of which there are 3 <sup>2</sup> − 3 = 6.

![Fixed points in the set S](https://upload.wikimedia.org/wikipedia/commons/thumb/f/f6/Proofs-of-Fermats-Little-Theorem-dynamic3.png/250px-Proofs-of-Fermats-Little-Theorem-dynamic3.png)

Fixed points in the set S

The main idea of the proof is now to split the set *S* up into its [orbits](https://en.wikipedia.org/wiki/Orbit_(dynamics) "Orbit (dynamics)") under *T* <sub><i>a</i></sub>. What this means is that we pick a point *x* <sub>0</sub> in *S*, and repeatedly apply *T* <sub><i>a</i></sub> (x) to it, to obtain the sequence of points

${\displaystyle x_{0},T_{a}(x_{0}),T_{a}(T_{a}(x_{0})),T_{a}(T_{a}(T_{a}(x_{0}))),\ldots .}$

This sequence is called the orbit of *x* <sub>0</sub> under *T* <sub><i>a</i></sub>. By Lemma 2, this sequence can be rewritten as

${\displaystyle x_{0},T_{a}(x_{0}),T_{a^{2}}(x_{0}),T_{a^{3}}(x_{0}),\ldots .}$

Since we are assuming that *x* <sub>0</sub> is a fixed point of *T* <sub><i>a</i> <sup><i>p</i></sup></sub> (*x*), after *p* steps we hit *T* <sub><i>a</i> <sup><i>p</i></sup></sub> (*x* <sub>0</sub>) = *x* <sub>0</sub>, and from that point onwards the sequence repeats itself.

However, the sequence *cannot* begin repeating itself any earlier than that. If it did, the length of the repeating section would have to be a divisor of *p*, so it would have to be 1 (since *p* is prime). But this contradicts our assumption that *x* <sub>0</sub> is not a fixed point of *T* <sub><i>a</i></sub>.

In other words, the orbit contains exactly *p* distinct points. This holds for every orbit of *S*. Therefore, the set *S*, which contains *a* <sup><i>p</i></sup> − *a* points, can be broken up into orbits, each containing *p* points, so *a* <sup><i>p</i></sup> − *a* is divisible by *p*.

(This proof is essentially the same as the [necklace-counting proof](#Proof_by_counting_necklaces) given above, simply viewed through a different lens: one may think of the interval \[0, 1\] as given by sequences of digits in base *a* (our distinction between 0 and 1 corresponding to the familiar distinction between representing integers as ending in ".0000..." and ".9999..."). *T* <sub><i>a</i> <sup><i>n</i></sup></sub> amounts to shifting such a sequence by *n* many digits. The fixed points of this will be sequences that are cyclic with period dividing *n*. In particular, the fixed points of *T* <sub><i>a</i> <sup><i>p</i></sup></sub> can be thought of as the necklaces of length *p*, with *T* <sub><i>a</i> <sup><i>n</i></sup></sub> corresponding to rotation of such necklaces by *n* spots.

This proof could also be presented without distinguishing between 0 and 1, simply using the half-open interval \[0, 1); then *T* <sub><i>n</i></sub> would only have *n* − 1 fixed points, but *T* <sub><i>a</i> <sup><i>p</i></sup></sub> − *T* <sub><i>a</i></sub> would still work out to *a* <sup><i>p</i></sup> − *a*, as needed.)

### Multinomial proofs

#### Proofs using the binomial theorem

#### Proof 1

This proof, due to [Euler](https://en.wikipedia.org/wiki/Leonhard_Euler "Leonhard Euler"),[^3] uses [induction](https://en.wikipedia.org/wiki/Mathematical_induction "Mathematical induction") to prove the theorem for all integers *a* ≥ 0.

The base step, that 0 <sup><i>p</i></sup> ≡ 0 (mod *p*), is trivial. Next, we must show that if the theorem is true for *a* = *k*, then it is also true for *a* = *k* + 1. For this inductive step, we need the following lemma.

**Lemma**. For any integers *x* and *y* and for any prime *p*, (*x* + *y*) <sup><i>p</i></sup> ≡ *x <sup>p</sup>* + *y <sup>p</sup>* (mod *p*).

The lemma is a case of the [freshman's dream](https://en.wikipedia.org/wiki/Freshman's_dream "Freshman's dream"). Leaving the proof for later on, we proceed with the induction.

**Proof**. Assume *k* <sup><i>p</i></sup> ≡ *k* (mod *p*), and consider (*k* +1) <sup><i>p</i></sup>. By the lemma we have

${\displaystyle (k+1)^{p}\equiv k^{p}+1^{p}{\pmod {p}}.}$

Using the induction hypothesis, we have that *k* <sup><i>p</i></sup> ≡ *k* (mod *p*); and, trivially, 1 <sup><i>p</i></sup> = 1. Thus

${\displaystyle (k+1)^{p}\equiv k+1{\pmod {p}},}$

which is the statement of the theorem for *a* = *k* +1. ∎

In order to prove the lemma, we must introduce the [binomial theorem](https://en.wikipedia.org/wiki/Binomial_theorem "Binomial theorem"), which states that for any positive integer *n*,

${\displaystyle (x+y)^{n}=\sum _{i=0}^{n}{n \choose i}x^{n-i}y^{i},}$

where the coefficients are the [binomial coefficients](https://en.wikipedia.org/wiki/Binomial_coefficients "Binomial coefficients"),

${\displaystyle {n \choose i}={\frac {n!}{i!(n-i)!}},}$

described in terms of the [factorial](https://en.wikipedia.org/wiki/Factorial "Factorial") function, *n*! = 1×2×3×⋯× *n*.

**Proof of Lemma.** We consider the binomial coefficient when the exponent is a prime *p*:

${\displaystyle {p \choose i}={\frac {p!}{i!(p-i)!}}}$

The binomial coefficients are all integers. The numerator contains a factor *p* by the definition of factorial. When 0 < *i* < *p*, neither of the terms in the denominator includes a factor of *p* (relying on the primality of *p*), leaving the coefficient itself to possess a prime factor of *p* from the numerator, implying that

${\displaystyle {p \choose i}\equiv 0{\pmod {p}},\qquad 0<i<p.}$

Modulo *p*, this eliminates all but the first and last terms of the sum on the right-hand side of the binomial theorem for prime *p*. ∎

The primality of *p* is essential to the lemma; otherwise, we have examples like

${\displaystyle {4 \choose 2}=6,}$

which is not divisible by 4.

#### Proof 2

Using the Lemma, we have:

${\displaystyle k^{p}\equiv ((k-1)+1)^{p}\equiv (k-1)^{p}+1\equiv ((k-2)+1)^{p}+1\equiv (k-2)^{p}+2\equiv \dots \equiv k{\pmod {p}}}$.

#### Proof using the multinomial expansion

The proof, which was first discovered by [Leibniz](https://en.wikipedia.org/wiki/Gottfried_Wilhelm_Leibniz "Gottfried Wilhelm Leibniz") (who did not publish it) [^4] and later rediscovered by [Euler](https://en.wikipedia.org/wiki/Leonhard_Euler "Leonhard Euler"),[^3] is a very simple application of the [multinomial theorem](https://en.wikipedia.org/wiki/Multinomial_theorem "Multinomial theorem"), which states

${\displaystyle (x_{1}+x_{2}+\cdots +x_{m})^{n}=\sum _{k_{1},k_{2},\dots ,k_{m} \atop k_{1}+k_{2}+\dots +k_{m}=n}{n \choose k_{1},k_{2},\ldots ,k_{m}}x_{1}^{k_{1}}x_{2}^{k_{2}}\cdots x_{m}^{k_{m}}}$

where

${\displaystyle {n \choose k_{1},k_{2},\ldots ,k_{m}}={\frac {n!}{k_{1}!k_{2}!\dots k_{m}!}}}$

and the summation is taken over all sequences of nonnegative integer indices *k* <sub>1</sub>, *k* <sub>2</sub>,..., *k <sub>m</sub>* such the sum of all *k <sub>i</sub>* is *n*.

Thus if we express *a* as a sum of 1s (ones), we obtain

${\displaystyle a^{p}=(1+1+...+1)^{p}=\sum _{k_{1},k_{2},\dots ,k_{a} \atop k_{1}+k_{2}+\dots +k_{a}=p}{p \choose k_{1},k_{2},\ldots ,k_{a}}}$

Clearly, if *p* is prime, and if *k <sub>j</sub>* is not equal to *p* for any *j*, we have

${\displaystyle {p \choose k_{1},k_{2},\ldots ,k_{a}}\equiv 0{\pmod {p}},}$

and if *k <sub>j</sub>* is equal to *p* for some *j* then

${\displaystyle {p \choose k_{1},k_{2},\ldots ,k_{a}}=1.}$

Since there are exactly *a* elements such that *k <sub>j</sub>* = *p* for some *j*, the theorem follows.

(This proof is essentially a coarser-grained variant of the [necklace-counting proof](#Proof_by_counting_necklaces) given earlier; the multinomial coefficients count the number of ways a string can be permuted into arbitrary anagrams, while the necklace argument counts the number of ways a string can be rotated into cyclic anagrams. That is to say, that the nontrivial multinomial coefficients here are divisible by *p* can be seen as a consequence of the fact that each nontrivial necklace of length *p* can be unwrapped into a string in *p* many ways.

This multinomial expansion is also, of course, what essentially underlies the [binomial theorem-based proof](#Proofs_using_the_binomial_theorem) above)

### Proof using power product expansions

An additive-combinatorial proof based on formal power product expansions was given by Giedrius Alkauskas.[^5] This proof uses neither the [Euclidean algorithm](https://en.wikipedia.org/wiki/Euclidean_algorithm "Euclidean algorithm") nor the [binomial theorem](https://en.wikipedia.org/wiki/Binomial_theorem "Binomial theorem"), but rather it employs [formal power series](https://en.wikipedia.org/wiki/Formal_power_series "Formal power series") with [rational](https://en.wikipedia.org/wiki/Rational_number "Rational number") coefficients.

## Proof as a particular case of Euler's theorem

This proof,[^3] [^6] discovered by [James Ivory](https://en.wikipedia.org/wiki/James_Ivory_(mathematician) "James Ivory (mathematician)") [^7] and rediscovered by [Dirichlet](https://en.wikipedia.org/wiki/Peter_Gustav_Lejeune_Dirichlet "Peter Gustav Lejeune Dirichlet"),[^8] requires some background in [modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic "Modular arithmetic").

Let us assume that *a* is positive and not divisible by *p*.

The idea is that if we write down the sequence of numbers

| ${\displaystyle a,2a,3a,\ldots ,(p-1)a}$ |  | A |
| --- | --- | --- |

and reduce each one modulo *p*, the resulting sequence turns out to be a rearrangement of

| ${\displaystyle 1,2,3,\ldots ,p-1.}$ |  | B |
| --- | --- | --- |

Therefore, if we multiply together the numbers in each sequence, the results must be identical modulo *p*:

${\displaystyle a\times 2a\times 3a\times \cdots \times (p-1)a\equiv 1\times 2\times 3\times \cdots \times (p-1){\pmod {p}}.}$

Collecting together the *a* terms yields

${\displaystyle a^{p-1}(p-1)!\equiv (p-1)!{\pmod {p}}.}$

Finally, we may “cancel out” the numbers 1, 2,..., *p* − 1 from both sides of this equation, obtaining

${\displaystyle a^{p-1}\equiv 1{\pmod {p}}.}$

There are two steps in the above proof that we need to justify:

- Why the elements of the sequence (**[A](#math_A)**), reduced modulo p, are a rearrangement of (**[B](#math_B)**), and
- Why it is valid to “cancel” in the setting of modular arithmetic.

We will prove these things below; let us first see an example of this proof in action.

### An example

If *a* = 3 and *p* = 7, then the sequence in question is

${\displaystyle 3,6,9,12,15,18;}$

reducing modulo 7 gives

${\displaystyle 3,6,2,5,1,4,}$

which is just a rearrangement of

${\displaystyle 1,2,3,4,5,6.}$

Multiplying them together gives

${\displaystyle 3\times 6\times 9\times 12\times 15\times 18\equiv 3\times 6\times 2\times 5\times 1\times 4\equiv 1\times 2\times 3\times 4\times 5\times 6{\pmod {7}};}$

that is,

${\displaystyle 3^{6}(1\times 2\times 3\times 4\times 5\times 6)\equiv (1\times 2\times 3\times 4\times 5\times 6){\pmod {7}}.}$

Canceling out 1 × 2 × 3 × 4 × 5 × 6 yields

${\displaystyle 3^{6}\equiv 1{\pmod {7}},}$

which is Fermat's little theorem for the case *a* = 3 and *p* = 7.

### The cancellation law

Let us first explain why it is valid, in certain situations, to “cancel”. The exact statement is as follows. If *u*, *x*, and *y* are integers, and *u* is not divisible by a prime number *p*, and if

| ${\displaystyle ux\equiv uy{\pmod {p}},}$ |  | C |
| --- | --- | --- |

then we may “cancel” *u* to obtain

| ${\displaystyle x\equiv y{\pmod {p}}.}$ |  | D |
| --- | --- | --- |

Our use of this **cancellation law** in the above proof of Fermat's little theorem was valid because the numbers 1, 2,..., *p* − 1 are certainly not divisible by *p* (indeed they are *smaller* than *p*).

We can prove the cancellation law easily using [Euclid's lemma](https://en.wikipedia.org/wiki/Euclid's_lemma "Euclid's lemma"), which generally states that if a prime *p* divides a product *ab* (where *a* and *b* are integers), then *p* must divide *a* or *b*. Indeed, the assertion (**[C](#math_C)**) simply means that *p* divides *ux* − *uy* = *u* (*x* − *y*). Since *p* is a prime which does not divide *u*, Euclid's lemma tells us that it must divide *x* − *y* instead; that is, (**[D](#math_D)**) holds.

Note that the conditions under which the cancellation law holds are quite strict, and this explains why Fermat's little theorem demands that p is a prime. For example, 2×2 ≡ 2×5 (mod 6), but it is not true that 2 ≡ 5 (mod 6). However, the following generalization of the cancellation law holds: if u, x, y, and z are integers, if u and z are [relatively prime](https://en.wikipedia.org/wiki/Coprime_integers "Coprime integers"), and if

${\displaystyle ux\equiv uy{\pmod {z}},}$

then we may “cancel” *u* to obtain

${\displaystyle x\equiv y{\pmod {z}}.}$

This follows from a [generalization of Euclid's lemma](https://en.wikipedia.org/wiki/Euclid's_lemma#Proof "Euclid's lemma").

### The rearrangement property

Finally, we must explain why the sequence

${\displaystyle a,2a,3a,\ldots ,(p-1)a,}$

when reduced modulo *p*, becomes a rearrangement of the sequence

${\displaystyle 1,2,3,\ldots ,p-1.}$

To start with, none of the terms *a*, 2 *a*,..., (*p* − 1) *a* can be congruent to zero modulo *p*, since if *k* is one of the numbers 1, 2,..., *p* − 1, then *k* is relatively prime with *p*, and so is *a*, so [Euclid's lemma](https://en.wikipedia.org/wiki/Euclid's_lemma "Euclid's lemma") tells us that *ka* shares no factor with *p*. Therefore, at least we know that the numbers *a*, 2 *a*,..., (*p* − 1) *a*, when reduced modulo *p*, must be found among the numbers 1, 2, 3,..., *p* − 1.

Furthermore, the numbers *a*, 2 *a*,..., (*p* − 1) *a* must all be *distinct* after reducing them modulo *p*, because if

${\displaystyle ka\equiv ma{\pmod {p}},}$

where *k* and *m* are one of 1, 2,..., *p* − 1, then the cancellation law tells us that

${\displaystyle k\equiv m{\pmod {p}}.}$

Since both *k* and *m* are between 1 and *p* − 1, they must be equal. Therefore, the terms *a*, 2 *a*,..., (*p* − 1) *a* when reduced modulo *p* must be distinct. To summarise: when we reduce the *p* − 1 numbers *a*, 2 *a*,..., (*p* − 1) *a* modulo *p*, we obtain distinct members of the sequence 1, 2,..., *p* − 1. Since there are exactly *p* − 1 of these, the only possibility is that the former are a rearrangement of the latter.

### Applications to Euler's theorem

This method can also be used to prove [Euler's theorem](https://en.wikipedia.org/wiki/Euler's_theorem "Euler's theorem"), with a slight alteration in that the numbers from 1 to *p* − 1 are substituted by the numbers less than and coprime with some number m (not necessarily prime). Both the rearrangement property and the cancellation law (under the generalized form mentioned [above](#The_cancellation_law)) are still satisfied and can be utilized.

For example, if *m* = 10, then the numbers less than *m* and coprime with *m* are 1, 3, 7, and 9. Thus we have:

${\displaystyle a\times 3a\times 7a\times 9a\equiv 1\times 3\times 7\times 9{\pmod {10}}.}$

Therefore,

${\displaystyle {a^{\varphi (10)}}\equiv 1{\pmod {10}}.}$

## Proof as a corollary of Euler's criterion

## Proofs using group theory

### Standard proof

This proof [^9] requires the most basic elements of [group theory](https://en.wikipedia.org/wiki/Group_theory "Group theory").

The idea is to recognise that the set *G* = {1, 2,..., *p* − 1}, with the operation of multiplication (taken modulo *p*), forms a [group](https://en.wikipedia.org/wiki/Group_(mathematics) "Group (mathematics)"). The only group axiom that requires some effort to verify is that each element of *G* is invertible. Taking this on faith for the moment, let us assume that *a* is in the range 1 ≤ *a* ≤ *p* − 1, that is, *a* is an element of *G*. Let *k* be the [order](https://en.wikipedia.org/wiki/Order_(group_theory) "Order (group theory)") of *a*, that is, *k* is the smallest positive integer such that *a <sup>k</sup>* ≡ 1 (mod *p*). Then the numbers 1, *a*, *a* <sup>2</sup>,..., *a* <sup><i>k</i> −1</sup> reduced modulo *p* form a [subgroup](https://en.wikipedia.org/wiki/Subgroup "Subgroup") of *G* whose [order](https://en.wikipedia.org/wiki/Order_(group_theory) "Order (group theory)") is *k* and therefore, by [Lagrange's theorem](https://en.wikipedia.org/wiki/Lagrange's_theorem_(group_theory) "Lagrange's theorem (group theory)"), *k* divides the order of *G*, which is *p* − 1. So *p* − 1 = *km* for some positive integer *m* and then

${\displaystyle a^{p-1}\equiv a^{km}\equiv (a^{k})^{m}\equiv 1^{m}\equiv 1{\pmod {p}}.}$

To prove that every element *b* of *G* is invertible, we may proceed as follows. First, *b* is [coprime](https://en.wikipedia.org/wiki/Coprime_integers "Coprime integers") to *p*. Thus [Bézout's identity](https://en.wikipedia.org/wiki/B%C3%A9zout's_identity "Bézout's identity") assures us that there are integers *x* and *y* such that *bx* + *py* = 1. Reading this equality modulo *p*, we see that *x* is an inverse for *b*, since *bx* ≡ 1 (mod *p*). Therefore, every element of *G* is invertible. So, as remarked earlier, *G* is a group.

For example, when *p* = 11, the inverses of each element are given as follows:

| *a* | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| *a* <sup>−1</sup> | 1 | 6 | 4 | 3 | 9 | 2 | 8 | 7 | 5 | 10 |

### Euler's proof

If we take the previous proof and, instead of using Lagrange's theorem, we try to prove it in this specific situation, then we get Euler's third proof, which is the one that he found more natural.[^10] [^11] Let *A* be the set whose elements are the numbers 1, *a*, *a* <sup>2</sup>,..., *a* <sup><i>k</i> − 1</sup> reduced modulo *p*. If *A* = *G*, then *k* = *p* − 1 and therefore *k* divides *p* −1. Otherwise, there is some *b* <sub>1</sub> ∈ *G* \\ *A*.

Let *A* <sub>1</sub> be the set whose elements are the numbers *b* <sub>1</sub>, *ab* <sub>1</sub>, *a* <sup>2</sup> *b* <sub>1</sub>,..., *a* <sup><i>k</i> − 1</sup> *b* <sub>1</sub> reduced modulo *p*. Then *A* <sub>1</sub> has *k* distinct elements because otherwise there would be two distinct numbers *m*, *n* ∈ {0, 1,..., *k* − 1} such that *a <sup>m</sup> b* <sub>1</sub> ≡ *a <sup>n</sup> b* <sub>1</sub> (mod *p*), which is impossible, since it would follow that *a <sup>m</sup>* ≡ *a <sup>n</sup>* (mod *p*). On the other hand, no element of *A* <sub>1</sub> can be an element of *A*, because otherwise there would be numbers *m*, *n* ∈ {0, 1,..., *k* − 1} such that *a <sup>m</sup> b* <sub>1</sub> ≡ *a <sup>n</sup>* (mod *p*), and then *b* <sub>1</sub> ≡ *a <sup>n</sup> a* <sup><i>k</i> − <i>m</i></sup> ≡ *a* <sup><i>n</i> + <i>k</i> − <i>m</i></sup> (mod *p*), which is impossible, since *b* <sub>1</sub> ∉ *A*.

So, the set *A* ∪ *A* <sub>1</sub> has 2 *k* elements. If it turns out to be equal to *G*, then 2 *k* = *p* −1 and therefore *k* divides *p* −1. Otherwise, there is some *b* <sub>2</sub> ∈ *G* \\(*A* ∪ *A* <sub>1</sub>) and we can start all over again, defining *A* <sub>2</sub> as the set whose elements are the numbers *b* <sub>2</sub>, *ab* <sub>2</sub>, *a* <sup>2</sup> *b* <sub>2</sub>,..., *a* <sup><i>k</i> − 1</sup> *b* <sub>2</sub> reduced modulo *p*. Since *G* is finite, this process must stop at some point and this proves that *k* divides *p* − 1.

For instance, if *a* = 5 and *p* = 13, then, since

- 5 <sup>2</sup> = 25 ≡ 12 (mod 13),
- 5 <sup>3</sup> = 125 ≡ 8 (mod 13),
- 5 <sup>4</sup> = 625 ≡ 1 (mod 13),

we have *k* = 4 and *A* = {1, 5, 8, 12}. Clearly, *A* ≠ *G* = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12}. Let *b* <sub>1</sub> be an element of *G* \\ *A*; for instance, take *b* <sub>1</sub> = 2. Then, since

- 2×1 = 2,
- 2×5 = 10,
- 2×8 = 16 ≡ 3 (mod 13),
- 2×12 = 24 ≡ 11 (mod 13),

we have *A* <sub>1</sub> = {2, 3, 10, 11}. Clearly, *A* ∪ *A* <sub>1</sub> ≠ *G*. Let *b* <sub>2</sub> be an element of *G* \\(*A* ∪ *A* <sub>1</sub>); for instance, take *b* <sub>2</sub> = 4. Then, since

- 4×1 = 4,
- 4×5 = 20 ≡ 7 (mod 13),
- 4×8 = 32 ≡ 6 (mod 13),
- 4×12 = 48 ≡ 9 (mod 13),

we have *A* <sub>2</sub> = {4, 6, 7, 9}. And now *G* = *A* ∪ *A* <sub>1</sub> ∪ *A* <sub>2</sub>.

Note that the sets *A*, *A* <sub>1</sub>, and so on are in fact the [cosets](https://en.wikipedia.org/wiki/Coset "Coset") of *A* in *G*.

## Notes

[^1]: [Golomb, Solomon W.](https://en.wikipedia.org/wiki/Solomon_W._Golomb "Solomon W. Golomb") (1956), ["Combinatorial proof of Fermat's "Little" Theorem"](http://www.cimat.mx/~mmoreno/teaching/spring08/Fermats_Little_Thm.pdf) (PDF), *[American Mathematical Monthly](https://en.wikipedia.org/wiki/American_Mathematical_Monthly "American Mathematical Monthly")*, **63** (10): 718, [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.2307/2309563](https://doi.org/10.2307%2F2309563), [JSTOR](https://en.wikipedia.org/wiki/JSTOR_(identifier) "JSTOR (identifier)") [2309563](https://www.jstor.org/stable/2309563)

[^2]: Iga, Kevin (2003), "A Dynamical Systems Proof of Fermat's Little Theorem", *[Mathematics Magazine](https://en.wikipedia.org/wiki/Mathematics_Magazine "Mathematics Magazine")*, **76** (1): 48–51, [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.2307/3219132](https://doi.org/10.2307%2F3219132), [JSTOR](https://en.wikipedia.org/wiki/JSTOR_(identifier) "JSTOR (identifier)") [3219132](https://www.jstor.org/stable/3219132)

[^3]: [Dickson, Leonard Eugene](https://en.wikipedia.org/wiki/Leonard_Eugene_Dickson "Leonard Eugene Dickson") (2005) \[1919\], "Fermat's and Wilson's theorems, generalizations, and converses; symmetric functions of 1, 2,..., *p* − 1 modulo *p* ", [*History of the Theory of Numbers*](https://en.wikipedia.org/wiki/History_of_the_Theory_of_Numbers "History of the Theory of Numbers"), vol. I, [Dover](https://en.wikipedia.org/wiki/Dover_Publications "Dover Publications"), [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-486-44232-7](https://en.wikipedia.org/wiki/Special:BookSources/978-0-486-44232-7 "Special:BookSources/978-0-486-44232-7"), [Zbl](https://en.wikipedia.org/wiki/Zbl_(identifier) "Zbl (identifier)") [1214.11001](https://zbmath.org/?format=complete&q=an:1214.11001)

[^4]: [Vacca, Giovanni](https://en.wikipedia.org/wiki/Giovanni_Vacca_(mathematician) "Giovanni Vacca (mathematician)") (1894), "Intorno alla prima dimostrazione di un teorema di Fermat", *Bibliotheca Mathematica*, 2nd series (in Italian), **8** (2): 46–48

[^5]: Alkauskas, Giedrius (2009), "A Curious Proof of Fermat's Little Theorem", *[American Mathematical Monthly](https://en.wikipedia.org/wiki/American_Mathematical_Monthly "American Mathematical Monthly")*, **116** (4): 362–364, [arXiv](https://en.wikipedia.org/wiki/ArXiv_(identifier) "ArXiv (identifier)"):[0801.0805](https://arxiv.org/abs/0801.0805), [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.4169/193009709x470236](https://doi.org/10.4169%2F193009709x470236), [JSTOR](https://en.wikipedia.org/wiki/JSTOR_(identifier) "JSTOR (identifier)") [40391097](https://www.jstor.org/stable/40391097)

[^6]: [Hardy, G. H.](https://en.wikipedia.org/wiki/G._H._Hardy "G. H. Hardy"); [Wright, E. M.](https://en.wikipedia.org/wiki/E._M._Wright "E. M. Wright") (2008), "Fermat's Theorem and its Consequences", [*An Introduction to the Theory of Numbers*](https://en.wikipedia.org/wiki/An_Introduction_to_the_Theory_of_Numbers "An Introduction to the Theory of Numbers") (6th ed.), [Oxford University Press](https://en.wikipedia.org/wiki/Oxford_University_Press "Oxford University Press"), [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-19-921986-5](https://en.wikipedia.org/wiki/Special:BookSources/978-0-19-921986-5 "Special:BookSources/978-0-19-921986-5")

[^7]: [Ivory, James](https://en.wikipedia.org/wiki/James_Ivory_(mathematician) "James Ivory (mathematician)") (1806), "Demonstration of a theorem respecting prime numbers", *The Mathematical Repository*, New Series, **1** (II): 6–8

[^8]: [Lejeune Dirichlet, Peter Gustav](https://en.wikipedia.org/wiki/Peter_Gustav_Lejeune_Dirichlet "Peter Gustav Lejeune Dirichlet") (1828), "Démonstrations nouvelles de quelques théorèmes relatifs aux nombres", *[Journal für die reine und angewandte Mathematik](https://en.wikipedia.org/wiki/Crelle's_Journal "Crelle's Journal")* (in French), **3**: 390–393

[^9]: [Weil, André](https://en.wikipedia.org/wiki/Andr%C3%A9_Weil "André Weil"); [Rosenlicht, Maxwell](https://en.wikipedia.org/wiki/Maxwell_Rosenlicht "Maxwell Rosenlicht") (1979), "§ VIII", [*Number Theory for beginners*](https://archive.org/details/numbertheoryforb0000weil), [Springer-Verlag](https://en.wikipedia.org/wiki/Springer_Science+Business_Media "Springer Science+Business Media"), [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1007/978-1-4612-9957-8](https://doi.org/10.1007%2F978-1-4612-9957-8), [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-387-90381-1](https://en.wikipedia.org/wiki/Special:BookSources/978-0-387-90381-1 "Special:BookSources/978-0-387-90381-1"), [Zbl](https://en.wikipedia.org/wiki/Zbl_(identifier) "Zbl (identifier)") [0405.10001](https://zbmath.org/?format=complete&q=an:0405.10001)

[^10]: [Weil, André](https://en.wikipedia.org/wiki/Andr%C3%A9_Weil "André Weil") (2007) \[1984\], "§ III.VI", *Number theory: An approach through history; from Hammurapi to Legendre*, [Birkhäuser](https://en.wikipedia.org/wiki/Birkh%C3%A4user "Birkhäuser"), [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-8176-4565-6](https://en.wikipedia.org/wiki/Special:BookSources/978-0-8176-4565-6 "Special:BookSources/978-0-8176-4565-6"), [Zbl](https://en.wikipedia.org/wiki/Zbl_(identifier) "Zbl (identifier)") [1149.01013](https://zbmath.org/?format=complete&q=an:1149.01013)

[^11]: [Euler, Leonhard](https://en.wikipedia.org/wiki/Leonhard_Euler "Leonhard Euler") (1761), ["Theoremata circa residua ex divisione potestatum relicta"](http://math.dartmouth.edu/~euler/docs/originals/E262.pdf) (PDF), *Novi Commentarii Academiae Scientiarum Petropolitanae* (in Latin), **7**: 49–82
