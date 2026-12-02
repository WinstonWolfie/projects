---
title: MU puzzle
source: https://en.wikipedia.org/wiki/MU_puzzle
author:
  - "[[Wikipedia]]"
published: 2006-04-02
created: 2026-09-04
description:
tags:
  - clippings
---

The **MU puzzle** is a puzzle stated by [[Douglas Hofstadter]] and found in *[[Gödel, Escher, Bach]]* involving a simple formal system called "MIU". Hofstadter's motivation is to contrast reasoning within a formal system (i.e., deriving theorems) against reasoning about the formal system itself. MIU is an example of a [Post canonical system](https://en.wikipedia.org/wiki/Post_canonical_system "Post canonical system") and can be reformulated as a [string rewriting system](https://en.wikipedia.org/wiki/String_rewriting_system "String rewriting system").

## The puzzle

Suppose there are the symbols `M`, `I`, and `U` which can be combined to produce strings of symbols. The MU puzzle asks one to start with the "axiomatic" string `MI` and transform it into the string `MU` using in each step one of the following transformation rules:[^4] [^5]

<table><tbody><tr><td><b>Nr.</b></td><td colspan="3"><b>Formal rule</b> <sup><a href="#fn:1">1</a></sup></td><td><b>Informal explanation</b></td><td colspan="3"><b>Example</b></td></tr><tr><td>1.</td><td align="RIGHT"><i>x</i> <code>I</code></td><td>→</td><td><i>x</i> <code>IU</code></td><td>Add a <code>U</code> to the end of any string ending in <code>I</code></td><td align="RIGHT"><code>MI</code></td><td>to</td><td><code>MIU</code></td></tr><tr><td>2.</td><td align="RIGHT"><code>M</code> <i>x</i></td><td>→</td><td><code>M</code> <i>xx</i></td><td>Double the string after the <code>M</code></td><td align="RIGHT"><code>MIU</code></td><td>to</td><td><code>MIUIU</code></td></tr><tr><td>3.</td><td align="RIGHT"><i>x</i> <code>III</code> <i>y</i></td><td>→</td><td><i>x</i> <code>U</code> <i>y</i></td><td>Replace any <code>III</code> with a <code>U</code></td><td align="RIGHT"><code>MUIIIU</code></td><td>to</td><td><code>MUUU</code></td></tr><tr><td>4.</td><td align="RIGHT"><i>x</i> <code>UU</code> <i>y</i></td><td>→</td><td><i>xy</i></td><td>Remove any <code>UU</code></td><td align="RIGHT"><code>MUUU</code></td><td>to</td><td><code>MU</code></td></tr></tbody></table>

## Solution

The puzzle cannot be solved: it is impossible to change the string `MI` into `MU` by repeatedly applying the given rules. In other words, MU is not a theorem of the MIU formal system. To prove this, one must step "outside" the formal system itself.

In order to prove assertions like this, it is often beneficial to look for an [invariant](https://en.wikipedia.org/wiki/Invariant_(mathematics) "Invariant (mathematics)"); that is, some quantity or property that doesn't change while applying the rules.

In this case, one can look at the total number of `I` in a string. Only the second and third rules change this number. In particular, rule two will double it while rule three will reduce it by 3. Now, the *invariant property* is that, in any string produced when starting with `MI`, the number of `I` is not [divisible](https://en.wikipedia.org/wiki/Divisible "Divisible") by 3:

- In the beginning, the number of `I` s is 1 which is not divisible by 3.
- Doubling a number that is not divisible by 3 does not make it divisible by 3.
- Subtracting 3 from a number that is not divisible by 3 does not make it divisible by 3 either.

Thus, the goal of `MU` with zero `I` cannot be achieved because 0 *is* divisible by 3.

In the language of [modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic "Modular arithmetic"), the number *n* of `I` obeys the congruence

${\displaystyle n\equiv 2^{a}\not \equiv 0{\pmod {3}}.\,}$

where *a* counts how often the second rule is applied.

### A decidable criterion for derivability

More generally, an arbitrarily given string *x* can be derived from `MI` by the [above](#The_puzzle) four rules [if, and only if](https://en.wikipedia.org/wiki/If,_and_only_if "If, and only if"), *x* respects the three following properties:

1. *x* is only composed with one `M` and any number of `I` and `U`,
2. *x* begins with `M`, and
3. the number of `I` in *x* is not divisible by 3.

#### Proof

**Only if:** No rule moves the `M`, changes the number of `M`, or introduces any character out of `M`, `I`, `U`. Therefore, every *x* derived from `MI` respects properties 1 and 2. As shown [before](#The_solution), it also respects property 3.

**If:** If *x* respects properties 1 to 3, let ${\displaystyle N_{I}}$ and ${\displaystyle N_{U}}$ be the number of `I` and `U` in *x*, respectively, and let ${\displaystyle N=N_{I}+3N_{U}}.$ By property 3, the number ${\displaystyle N_{I}}$ cannot be divisible by 3, hence, ${\displaystyle N}$ cannot be, either. That is, ${\displaystyle N\equiv 1{\text{ or }}N\equiv 2{\pmod {3}}}.$ Let ${\displaystyle n\in \mathbb {N} }$ such that ${\displaystyle 2^{n}>N}$ and ${\displaystyle 2^{n}\equiv N{\pmod {3}}}.$[^2] Beginning from the axiom `MI`, applying the second rule ${\displaystyle n}$ times obtains `MIII`...`I` with ${\displaystyle 2^{n}}$ `I`. Since ${\displaystyle 2^{n}-N}$ is divisible by 3, by construction of ${\displaystyle n},$ applying the third rule ${\displaystyle {\frac {2^{n}-N}{3}}}$ times will obtain `MIII`...`IU`...`U`, with exactly ${\displaystyle N}$ `I`, followed by some number of `U`. The `U` count can always be made even, by applying the first rule once, if necessary. Applying the fourth rule sufficiently often, all `U` can then be deleted, thus obtaining `MIII`...`I` with ${\displaystyle N_{I}+3N_{U}}$ `I`. Applying the third rule to reduce triplets of `I` into a `U` in the right spots will obtain *x*. Altogether, *x* has been derived from `MI`.

#### Example

To illustrate the construction in the *If* part of the proof, the string `MIIUII`, which respects properties 1 to 3, leads to ${\displaystyle N_{I}=4},$ ${\displaystyle N_{U}=1},$ ${\displaystyle N=7},$ ${\displaystyle n=4};$ it can be hence derived as follows:

`MI`

2

→

`MII`

2

→

`MIIII`

2

→

`MIIIIIIII`

2

→

`MIIIIIIIIIIIIIIII`

3

→

`MIIIIIIIUIIIIII`

3

→

`MIIIIIIIUUIII`

1

→

`MIIIIIIIUUIIIU`

3

→

`MIIIIIIIUUUU`

4

→

`MIIIIIIIUU`

4

→

`MIIIIIII`

3

→

`MIIUII`.

## Arithmetization

Chapter XIX of *[Gödel, Escher, Bach](https://en.wikipedia.org/wiki/G%C3%B6del,_Escher,_Bach "Gödel, Escher, Bach")* gives a mapping of the MIU system to arithmetic, as follows. First, every MIU-string can be translated to an integer by mapping the letters `M`, `I`, and `U` to the numbers 3, 1, and 0, respectively. (For example, the string `MIUIU` would be mapped to 31010.)

Second, the single axiom of the MIU system, namely the string `MI`, becomes the number 31.

Third, the four formal rules given above become the following:

<table><tbody><tr><td><b>Nr.</b></td><td colspan="3" align="CENTER"><b>Formal rule</b> <sup><a href="#fn:3">3</a></sup></td><td colspan="4" align="CENTER"><b>Example</b></td><td></td></tr><tr><td>1.</td><td align="RIGHT"><i>k</i> × 10 + 1</td><td>→</td><td>10 × (<i>k</i> × 10 + 1)</td><td align="RIGHT">31</td><td>→</td><td>310</td><td align="LEFT">(<i>k</i> = 3)</td></tr><tr><td>2.</td><td align="RIGHT">3 × 10 <sup><i>m</i></sup> + <i>n</i></td><td>→</td><td>10 <sup><i>m</i></sup> × (3 × 10 <sup><i>m</i></sup> + <i>n</i>) + <i>n</i></td><td align="RIGHT">310</td><td>→</td><td>31010</td><td align="LEFT">(<i>m</i> = 2, <i>n</i> = 10)</td></tr><tr><td>3.</td><td align="RIGHT"><i>k</i> × 10 <sup><i>m</i> +3</sup> + 111 × 10 <sup><i>m</i></sup> + <i>n</i></td><td>→</td><td><i>k</i> × 10 <sup><i>m</i> + 1</sup> + <i>n</i></td><td align="RIGHT">3111011</td><td>→</td><td>30011</td><td align="LEFT">(<i>k</i> = 3, <i>m</i> = 3, <i>n</i> = 11)</td></tr><tr><td>4.</td><td align="RIGHT"><i>k</i> × 10 <sup><i>m</i> +2</sup> + <i>n</i></td><td>→</td><td><i>k</i> × 10 <sup><i>m</i></sup> + <i>n</i></td><td align="RIGHT">30011</td><td>→</td><td>311</td><td align="LEFT">(<i>k</i> = 3, <i>m</i> = 2, <i>n</i> = 11)</td></tr></tbody></table>

(**NB:** The rendering of the first rule above differs superficially from that in the book, where it is written as "\[i\]f we have made 10 *m* + 1, then we can make 10 × (10 *m* + 1)". Here, however, the variable *m* was reserved for use in exponents of 10 only, and therefore it was replaced by *k* in the first rule. Also, in this rendering, the arrangement of factors in this rule was made consistent with that of the other three rules.)

## Relationship to logic

The MIU system illustrates several important concepts in logic by means of analogy.

It can be interpreted as an analogy for a [formal system](https://en.wikipedia.org/wiki/Formal_system "Formal system") — an encapsulation of mathematical and logical concepts using symbols. The MI string is akin to a single [axiom](https://en.wikipedia.org/wiki/Axiom "Axiom"), and the four transformation rules are akin to [rules of inference](https://en.wikipedia.org/wiki/Rules_of_inference "Rules of inference").

The MU string and the impossibility of its derivation is then analogous to a statement of mathematical logic which cannot be [proven](https://en.wikipedia.org/wiki/Mathematical_proof "Mathematical proof") or disproven by the formal system.

It also demonstrates the contrast between interpretation on the "syntactic" level of symbols and on the "semantic" level of meanings. On the syntactic level, there is no knowledge of the MU puzzle's insolubility. The system does not *refer* to anything: it is simply a game involving meaningless strings. Working within the system, an algorithm could successively generate every valid string of symbols in an attempt to generate MU, and though it would never succeed, it would search forever, never deducing that the quest was futile. For a human player, however, after a number of attempts, one soon begins to suspect that the puzzle may be impossible. One then "jumps out of the system" and starts to reason *about* the system, rather than working within it. Eventually, one realises that the system is in some way *about* divisibility by three. This is the "semantic" level of the system — a level of meaning that the system naturally attains. On this level, the MU puzzle can be seen to be impossible.

The inability of the MIU system to express or deduce facts about itself, such as the inability to derive MU, is a consequence of its simplicity. However, more complex formal systems, such as systems of mathematical logic, may possess this ability. This is the key idea behind [Gödel's Incompleteness Theorem](https://en.wikipedia.org/wiki/G%C3%B6del's_Incompleteness_Theorem "Gödel's Incompleteness Theorem").

## Pedagogical uses

In her textbook, *Discrete Mathematics with Applications*, [Susanna S. Epp](https://en.wikipedia.org/wiki/Susanna_S._Epp "Susanna S. Epp") uses the MU puzzle to introduce the concept of [recursive definitions](https://en.wikipedia.org/wiki/Recursive_definition "Recursive definition"), and begins the relevant chapter with a quote from *GEB*.[^6]

[^1]: Here, *x* and *y* are variables, standing for strings of symbols. A rule may be applied only to the whole string, not to an arbitrary substring.

[^2]: Such an ${\displaystyle n}$ always exists, since the powers of 2 alternatingly evaluate to 1 and 2, modulo 3.

[^3]: Here, *k* and *m* stand for arbitrary natural numbers, and *n* is any natural number smaller than 10 <sup><i>m</i></sup>. Each rule of the form " *x* → *y* " should be read as "if we have made *x* we can make *y*." As the Example column illustrates, a rule may be applied only to an entire MIU-number, not to an arbitrary part of its decimal representation.

[^4]: Justin Curry / Curran Kelleher (2007). [Gödel, Escher, Bach: A Mental Space Odyssey](https://www.youtube.com/watch?v=GSh0XY67CE4). [MIT OpenCourseWare](https://en.wikipedia.org/wiki/MIT_OpenCourseWare "MIT OpenCourseWare").

[^5]: Hofstadter, Douglas R. (1999) \[1979\], [*Gödel, Escher, Bach: An Eternal Golden Braid*](https://archive.org/details/gdelescherbachet00hofs), Basic Books, [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [0-465-02656-7](https://en.wikipedia.org/wiki/Special:BookSources/0-465-02656-7 "Special:BookSources/0-465-02656-7") Here: Chapter I.

[^6]: *Discrete Mathematics with Applications*, Third Edition, Brooks/Cole, 2004. Chapter 8.4, "General Recursive Definitions," p. 501.
