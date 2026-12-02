---
title: "Binomial coefficient"
source: "https://en.wikipedia.org/wiki/Binomial_coefficient"
author:
  - "[[Wikipedia]]"
published: 2001-11-24
created: 2026-10-02
description:
tags:
  - "clippings"
---
{% raw %}

![The first five rows of Pascal's triangle, arranged in a triangular formation. Values: (1, (1, 1), (1, 2, 1), (1, 3, 3, 1), (1, 4, 6, 4, 1), (1, 5, 10, 10, 5, 1))](https://thumb.wikimedia.org/wikipedia/commons/thumb/f/f6/Pascal%27s_triangle_5.svg/250px-Pascal%27s_triangle_5.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

[[binomial coefficient]], in which each entry is the sum of the two immediately above.

![](https://thumb.wikimedia.org/wikipedia/commons/thumb/4/47/Binomial_theorem_visualisation.svg/330px-Binomial_theorem_visualisation.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Visualisation of binomial expansion up to the 4th power

In [mathematics](https://en.wikipedia.org/wiki/Mathematics "Mathematics"), the **binomial coefficients** are the positive [integers](https://en.wikipedia.org/wiki/Integer "Integer") that occur as [coefficients](https://en.wikipedia.org/wiki/Coefficient "Coefficient") in the [binomial theorem](https://en.wikipedia.org/wiki/Binomial_theorem "Binomial theorem"). Commonly, a binomial coefficient is indexed by a pair of integers *n* ≥ *k* ≥ 0 and is written ${\displaystyle {\tbinom {n}{k}}}$ or ⁠ ${\displaystyle C(n,k)}$ ⁠. It is the coefficient of the *x* <sup><i>k</i></sup> term in the [polynomial expansion](https://en.wikipedia.org/wiki/Polynomial_expansion "Polynomial expansion") of the [binomial](https://en.wikipedia.org/wiki/Binomial_(polynomial) "Binomial (polynomial)") [power](https://en.wikipedia.org/wiki/Exponentiation "Exponentiation") (1 + *x*) <sup><i>n</i></sup>; this coefficient can be computed by the multiplicative formula

$$
{\displaystyle {\binom {n}{k}}={\frac {n\times (n-1)\times \cdots \times (n-k+1)}{k\times (k-1)\times \cdots \times 1}},}
$$

which using [factorial](https://en.wikipedia.org/wiki/Factorial "Factorial") notation can be compactly expressed as

$$
{\displaystyle {\binom {n}{k}}={\frac {n!}{k!(n-k)!}}.}
$$

For example, the fourth power of 1 + *x* is

$$
{\displaystyle {\begin{aligned}(1+x)^{4}&={\tbinom {4}{0}}x^{0}+{\tbinom {4}{1}}x^{1}+{\tbinom {4}{2}}x^{2}+{\tbinom {4}{3}}x^{3}+{\tbinom {4}{4}}x^{4}\\&=1+4x+6x^{2}+4x^{3}+x^{4},\end{aligned}}}
$$

 and the binomial coefficient ${\displaystyle {\tbinom {4}{2}}={\tfrac {4\times 3}{2\times 1}}={\tfrac {4!}{2!2!}}=6}$ is the coefficient of the *x* <sup>2</sup> term.

Arranging the numbers ${\displaystyle {\tbinom {n}{0}},{\tbinom {n}{1}},\ldots ,{\tbinom {n}{n}}}$ in successive rows for *n* = 0, 1, 2,... gives a [triangular array](https://en.wikipedia.org/wiki/Triangular_array "Triangular array") called [Pascal's triangle](https://en.wikipedia.org/wiki/Pascal's_triangle "Pascal's triangle"), satisfying the [recurrence relation](https://en.wikipedia.org/wiki/Recurrence_relation "Recurrence relation")

$$
{\displaystyle {\binom {n}{k}}={\binom {n-1}{k-1}}+{\binom {n-1}{k}}.}
$$

The binomial coefficients occur in many areas of mathematics, and especially in [combinatorics](https://en.wikipedia.org/wiki/Combinatorics "Combinatorics"). In combinatorics the symbol ${\displaystyle {\tbinom {n}{k}}}$ is usually read as "n choose k" because there are ${\displaystyle {\tbinom {n}{k}}}$ ways to choose an (unordered) subset of k elements from a fixed set of n elements. For example, there are ${\displaystyle {\tbinom {4}{2}}=6}$ ways to choose 2 elements from {1, 2, 3, 4}, namely {1, 2}, {1, 3}, {1, 4}, {2, 3}, {2, 4} and {3, 4}.

The binomial coefficients can be extended to accept more general families of inputs. When n is a nonnegative integer and k is an integer such that *k* < 0 or *k* > *n*, it is common to define ⁠ ${\displaystyle {\tbinom {n}{k}}=0}$ ⁠. If k is a nonnegative integer and z is any [complex number](https://en.wikipedia.org/wiki/Complex_number "Complex number"), the first multiplicative formula above can be used to define ⁠ ${\displaystyle {\tbinom {z}{k}}}$ ⁠. Many of the properties of binomial coefficients continue to hold in these more general contexts.

## History and notation

[Andreas von Ettingshausen](https://en.wikipedia.org/wiki/Andreas_von_Ettingshausen "Andreas von Ettingshausen") introduced the notation ${\displaystyle {\tbinom {n}{k}}}$ in 1826,[^1] although the numbers were known centuries earlier (see [Pascal's triangle](https://en.wikipedia.org/wiki/Pascal's_triangle "Pascal's triangle")). Around 1150, the Indian mathematician [Bhaskaracharya](https://en.wikipedia.org/wiki/Bhaskaracharya "Bhaskaracharya") gave an exposition of binomial coefficients in his book *[Līlāvatī](https://en.wikipedia.org/wiki/L%C4%ABl%C4%81vat%C4%AB "Līlāvatī")*.[^2]

Alternative notations include *C* (*n*, *k*), <sub><i>n</i></sub> *C* <sub><i>k</i></sub>, <sup><i>n</i></sup> *C* <sub><i>k</i></sub>, *C* <sup><i>k</i></sup>

<sub><i>n</i></sub>,[^3] *C* <sup><i>n</i></sup>

<sub><i>k</i></sub>, and *C* <sub><i>n</i>,<i>k</i></sub>, in all of which the C stands for *[combinations](https://en.wikipedia.org/wiki/Combination "Combination")* or *choices*; the C notation means the number of ways to choose k out of n objects. Many calculators use variants of the C notation because they can represent it on a single-line display. In this form the binomial coefficients are easily compared to the numbers of [k-permutations of n](https://en.wikipedia.org/wiki/Permutation#k-permutations_of_n "Permutation"), written as *P* (*n*, *k*), etc.

## Definition and interpretations

<table><tbody><tr><th><p>k</p><p>n</p></th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>⋯</th></tr><tr><th>0</th><td>1</td><td>0</td><td>0</td><td>0</td><td>0</td><td>⋯</td></tr><tr><th>1</th><td>1</td><td>1</td><td>0</td><td>0</td><td>0</td><td>⋯</td></tr><tr><th>2</th><td>1</td><td>2</td><td>1</td><td>0</td><td>0</td><td>⋯</td></tr><tr><th>3</th><td>1</td><td>3</td><td>3</td><td>1</td><td>0</td><td>⋯</td></tr><tr><th>4</th><td>1</td><td>4</td><td>6</td><td>4</td><td>1</td><td>⋯</td></tr><tr><th>⋮</th><td>⋮</td><td>⋮</td><td>⋮</td><td>⋮</td><td>⋮</td><td>⋱</td></tr><tr><td colspan="7">The first few binomial coefficients<br>on a left-aligned Pascal's triangle</td></tr></tbody></table>

For [natural numbers](https://en.wikipedia.org/wiki/Natural_number "Natural number") (taken to include 0) n and k, the binomial coefficient ${\displaystyle {\tbinom {n}{k}}}$ can be defined as the [coefficient](https://en.wikipedia.org/wiki/Coefficient "Coefficient") of the [monomial](https://en.wikipedia.org/wiki/Monomial "Monomial") *X* <sup><i>k</i></sup> in the expansion of (1 + *X*) <sup><i>n</i></sup>. The same coefficient also occurs (if *k* ≤ *n*) in the [binomial formula](https://en.wikipedia.org/wiki/Binomial_formula "Binomial formula")

| ${\displaystyle (x+y)^{n}=\sum _{k=0}^{n}{\binom {n}{k}}x^{k}y^{n-k}}$ |  | [∗](#math_∗) |
| --- | --- | --- |

(valid for any elements x, y of a [commutative ring](https://en.wikipedia.org/wiki/Commutative_ring "Commutative ring")), which explains the name "binomial coefficient".

Another occurrence of this number is in combinatorics, where it gives the number of ways, disregarding order, that k objects can be chosen from among n objects; more formally, the number of k-element subsets (or k- [combinations](https://en.wikipedia.org/wiki/Combination "Combination")) of an n-element set. This number can be seen as equal to that of the first definition, independently of any of the formulas below to compute it: if in each of the n factors of the power (1 + *X*) <sup><i>n</i></sup> one temporarily labels the term X with an index i (running from 1 to n), then each subset of k indices gives after expansion a contribution *X* <sup><i>k</i></sup>, and the coefficient of that monomial in the result will be the number of such subsets. This shows in particular that ${\displaystyle {\tbinom {n}{k}}}$ is a natural number for any natural numbers n and k. There are many other combinatorial interpretations of binomial coefficients (counting problems for which the answer is given by a binomial coefficient expression), for instance the number of words formed of n [bits](https://en.wikipedia.org/wiki/Bit "Bit") (digits 0 or 1) whose sum is k is given by ⁠ ${\displaystyle {\tbinom {n}{k}}}$ ⁠, while the number of ways to write ${\displaystyle k=a_{1}+a_{2}+\cdots +a_{n}}$ where every *a* <sub><i>i</i></sub> is a nonnegative integer is given by ⁠ ${\displaystyle {\tbinom {n+k-1}{n-1}}}$ ⁠. Most of these interpretations can be shown to be equivalent to counting k-combinations.

## Computing the value of binomial coefficients

Several methods exist to compute the value of ${\displaystyle {\tbinom {n}{k}}}$ without actually expanding a binomial power or counting k-combinations.

### Recursive formula

One method uses the [recursive](https://en.wikipedia.org/wiki/Recursion "Recursion"), purely additive formula

$$
{\displaystyle {\binom {n}{k}}={\binom {n-1}{k-1}}+{\binom {n-1}{k}}}
$$

 for all integers ${\displaystyle n,k}$ such that ⁠ ${\displaystyle 1\leq k<n}$ ⁠, with boundary values

$$
{\displaystyle {\binom {n}{0}}={\binom {n}{n}}=1}
$$

 for all integers *n* ≥ 0.

The formula follows from considering the set {1, 2, 3,..., *n* } and counting separately (a) the k-element groupings that include a particular set element, say "i", in every group (since "i" is already chosen to fill one spot in every group, we need only choose *k* − 1 from the remaining *n* − 1) and (b) all the k-groupings that don't include "i"; this enumerates all the possible k-combinations of n elements. It also follows from tracing the contributions to *X* <sup><i>k</i></sup> in (1 + *X*) <sup><i>n</i> −1</sup> (1 + *X*). As there is zero *X* <sup><i>n</i> +1</sup> or *X* <sup>−1</sup> in (1 + *X*) <sup><i>n</i></sup>, one might extend the definition beyond the above boundaries to include ${\displaystyle {\tbinom {n}{k}}=0}$ when either *k* > *n* or *k* < 0. This recursive formula then allows the construction of [Pascal's triangle](https://en.wikipedia.org/wiki/Pascal's_triangle "Pascal's triangle"), surrounded by white spaces where the zeros, or the trivial coefficients, would be.

### Multiplicative formula

A more efficient method to compute individual binomial coefficients is given by the formula

$$
{\displaystyle {\binom {n}{k}}={\frac {n^{\underline {k}}}{k!}}={\frac {n(n-1)(n-2)\cdots (n-(k-1))}{k(k-1)(k-2)\cdots 1}}=\prod _{i=1}^{k}{\frac {n+1-i}{i}},}
$$

 where the numerator of the first fraction, ⁠ ${\displaystyle n^{\underline {k}}}$ ⁠, is a [falling factorial](https://en.wikipedia.org/wiki/Falling_factorial "Falling factorial"). This formula is easiest to understand for the combinatorial interpretation of binomial coefficients. The numerator gives the number of ways to select a sequence of k distinct objects, retaining the order of selection, from a set of n objects. The denominator counts the number of distinct sequences that define the same k-combination when order is disregarded. This formula can also be stated in a recursive form. Using the "C" notation from above, ⁠ ${\displaystyle C_{n,k}=C_{n,k-1}\cdot (n-k+1)/k}$ ⁠, where ⁠ ${\displaystyle C_{n,0}=1}$ ⁠. It is readily derived by evaluating ${\displaystyle C_{n,k}/C_{n,k-1}}$ and can intuitively be understood as starting at the leftmost coefficient of the ⁠ ${\displaystyle n}$ ⁠-th row of [Pascal's triangle](https://en.wikipedia.org/wiki/Pascal's_triangle "Pascal's triangle"), whose value is always ⁠ ${\displaystyle 1}$ ⁠, and recursively computing the next coefficient to its right until the ⁠ ${\displaystyle k}$ ⁠-th one is reached.

Due to the symmetry of the [binomial coefficients](https://en.wikipedia.org/wiki/Pascal's_triangle "Pascal's triangle") with regard to k and *n* − *k*, calculation of the above product, as well as the recursive relation, may be optimised by setting its upper limit to the smaller of k and *n* − *k*.

### Factorial formula

Finally, there is the compact form, often used in proofs and derivations, which makes repeated use of the familiar [factorial](https://en.wikipedia.org/wiki/Factorial "Factorial") function:

$$
{\displaystyle {\binom {n}{k}}={\frac {n!}{k!\,(n-k)!}}\quad {\text{for }}\ 0\leq k\leq n,}
$$

 where *n*! denotes the factorial of n. This formula follows from the multiplicative formula above by multiplying numerator and denominator by (*n* − *k*)!; as a consequence it involves many factors common to numerator and denominator. It is less practical for explicit computation (in the case that k is small and n is large) unless common factors are first cancelled (in particular since factorial values grow very rapidly). The formula does exhibit a symmetry that is less evident from the multiplicative formula (though it is from the definitions)

| ${\displaystyle {\binom {n}{k}}={\binom {n}{n-k}}\quad {\text{for }}\ 0\leq k\leq n,}$ |  | [1](#math_1) |
| --- | --- | --- |

which leads to a more efficient multiplicative computational routine. Using the [falling factorial notation](https://en.wikipedia.org/wiki/Pochhammer_symbol "Pochhammer symbol"),

$$
{\displaystyle {\binom {n}{k}}={\begin{cases}n^{\underline {k}}/k!&{\text{if }}\ k\leq {\frac {n}{2}}\\n^{\underline {n-k}}/(n-k)!&{\text{if }}\ k>{\frac {n}{2}}\end{cases}}.}
$$

### Generalization and connection to the binomial series

The multiplicative formula allows the definition of binomial coefficients to be extended [^4] by replacing n by an arbitrary number α (negative, real, complex) or even an element of any [commutative ring](https://en.wikipedia.org/wiki/Commutative_ring "Commutative ring") in which all positive integers are invertible:

$$
{\displaystyle {\binom {\alpha }{k}}={\frac {\alpha ^{\underline {k}}}{k!}}={\frac {\alpha (\alpha -1)(\alpha -2)\cdots (\alpha -k+1)}{k(k-1)(k-2)\cdots 1}}\quad {\text{for }}k\in \mathbb {N} {\text{ and arbitrary }}\alpha .}
$$

With this definition one has a generalization of the binomial formula (with one of the variables set to 1), which justifies still calling the ${\displaystyle {\tbinom {\alpha }{k}}}$ binomial coefficients:

| ${\displaystyle (1+X)^{\alpha }=\sum _{k=0}^{\infty }{\binom {\alpha }{k}}X^{k}.}$ |  | [2](#math_2) |
| --- | --- | --- |

This formula is valid for all complex numbers α and X with | *X* | < 1. It can also be interpreted as an identity of [formal power series](https://en.wikipedia.org/wiki/Formal_power_series "Formal power series") in X, where it actually can serve as definition of arbitrary powers of [power series](https://en.wikipedia.org/wiki/Power_series "Power series") with constant coefficient equal to 1; the point is that with this definition all identities hold that one expects for [exponentiation](https://en.wikipedia.org/wiki/Exponentiation "Exponentiation"), notably

$$
{\displaystyle (1+X)^{\alpha }(1+X)^{\beta }=(1+X)^{\alpha +\beta }\quad {\text{and}}\quad ((1+X)^{\alpha })^{\beta }=(1+X)^{\alpha \beta }.}
$$

If α is a nonnegative integer n, then all terms with *k* > *n* are zero,[^5] and the infinite series becomes a finite sum, thereby recovering the binomial formula. However, for other values of α, including negative integers and rational numbers, the series is really infinite.

## Pascal's triangle

![](https://en.wikipedia.org/wiki/File:Pascal's_triangle_-_1000th_row.png)

1000th row of Pascal's triangle, arranged vertically, with grey-scale representations of decimal digits of the coefficients, right-aligned. The left boundary of the image corresponds roughly to the graph of the logarithm of the binomial coefficients, and illustrates that they form a log-concave sequence.

[Pascal's rule](https://en.wikipedia.org/wiki/Pascal's_rule "Pascal's rule") is the important [recurrence relation](https://en.wikipedia.org/wiki/Recurrence_relation "Recurrence relation")

| ${\displaystyle {\binom {n}{k}}+{\binom {n}{k+1}}={\binom {n+1}{k+1}},}$ |  | [3](#math_3) |
| --- | --- | --- |

which can be used to prove by [mathematical induction](https://en.wikipedia.org/wiki/Mathematical_induction "Mathematical induction") that ${\displaystyle {\tbinom {n}{k}}}$ is a natural number for all integer *n* ≥ 0 and all integer k, a fact that is not immediately obvious from [formula (1)](#Definition_and_interpretations). To the left and right of Pascal's triangle, the entries (shown as blanks) are all zero.

Pascal's rule also gives rise to [Pascal's triangle](https://en.wikipedia.org/wiki/Pascal's_triangle "Pascal's triangle"):

| 0: |  |  |  |  |  |  |  |  | 1 |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1: |  |  |  |  |  |  |  | 1 |  | 1 |  |  |  |  |  |  |  |
| 2: |  |  |  |  |  |  | 1 |  | 2 |  | 1 |  |  |  |  |  |  |
| 3: |  |  |  |  |  | 1 |  | 3 |  | 3 |  | 1 |  |  |  |  |  |
| 4: |  |  |  |  | 1 |  | 4 |  | 6 |  | 4 |  | 1 |  |  |  |  |
| 5: |  |  |  | 1 |  | 5 |  | 10 |  | 10 |  | 5 |  | 1 |  |  |  |
| 6: |  |  | 1 |  | 6 |  | 15 |  | 20 |  | 15 |  | 6 |  | 1 |  |  |
| 7: |  | 1 |  | 7 |  | 21 |  | 35 |  | 35 |  | 21 |  | 7 |  | 1 |  |
| 8: | 1 |  | 8 |  | 28 |  | 56 |  | 70 |  | 56 |  | 28 |  | 8 |  | 1 |

Row number n contains the numbers ${\displaystyle {\tbinom {n}{k}}}$ for *k* = 0,..., *n*. It is constructed by first placing 1s in the outermost positions, and then filling each inner position with the sum of the two numbers directly above. This method allows the quick calculation of binomial coefficients without the need for fractions or multiplications. For instance, by looking at row number 5 of the triangle, one can quickly read off that

$$
{\displaystyle (x+y)^{5}={\underline {1}}x^{5}+{\underline {5}}x^{4}y+{\underline {10}}x^{3}y^{2}+{\underline {10}}x^{2}y^{3}+{\underline {5}}xy^{4}+{\underline {1}}y^{5}.}
$$

## Combinatorics and statistics

Binomial coefficients are of importance in [combinatorics](https://en.wikipedia.org/wiki/Combinatorics "Combinatorics") because they provide ready formulas for certain frequent counting problems:

- There are ${\displaystyle {\tbinom {n}{k}}}$ ways to choose k elements from a set of n elements. See [Combination](https://en.wikipedia.org/wiki/Combination "Combination").
- There are ${\displaystyle {\tbinom {n+k-1}{k}}}$ ways to choose k elements from a set of n elements if repetitions are allowed. See [Multiset](https://en.wikipedia.org/wiki/Multiset "Multiset").
- There are ${\displaystyle {\tbinom {n+k}{k}}}$ [strings](https://en.wikipedia.org/wiki/String_(computer_science) "String (computer science)") containing k ones and n zeros.
- There are ${\displaystyle {\tbinom {n+1}{k}}}$ strings consisting of k ones and n zeros such that no two ones are adjacent.[^6]
- The [Catalan numbers](https://en.wikipedia.org/wiki/Catalan_number "Catalan number") are ⁠ ${\displaystyle {\tfrac {1}{n+1}}{\tbinom {2n}{n}}}$ ⁠.
- The [binomial distribution](https://en.wikipedia.org/wiki/Binomial_distribution "Binomial distribution") in [statistics](https://en.wikipedia.org/wiki/Statistics "Statistics") is ⁠ ${\displaystyle {\tbinom {n}{k}}p^{k}(1-p)^{n-k}}$ ⁠.

## Binomial coefficients as polynomials

For any nonnegative integer k, the expression ${\textstyle {\binom {t}{k}}}$ can be written as a polynomial with denominator *k*!:

$$
{\displaystyle {\binom {t}{k}}={\frac {t^{\underline {k}}}{k!}}={\frac {t(t-1)(t-2)\cdots (t-k+1)}{k(k-1)(k-2)\cdots 2\cdot 1}};}
$$

 this presents a [polynomial](https://en.wikipedia.org/wiki/Polynomial "Polynomial") in t with [rational](https://en.wikipedia.org/wiki/Rational_number "Rational number") coefficients.

As such, it can be evaluated at any real or complex number t to define binomial coefficients with such first arguments. These "generalized binomial coefficients" appear in [Newton's generalized binomial theorem](https://en.wikipedia.org/wiki/Binomial_theorem#Newton's_generalized_binomial_theorem "Binomial theorem").

For each k, the polynomial ${\displaystyle {\tbinom {t}{k}}}$ can be characterized as the unique degree k polynomial *p* (*t*) satisfying *p* (0) = *p* (1) = ⋯ = *p* (*k* − 1) = 0 and *p* (*k*) = 1.

Its coefficients are expressible in terms of [Stirling numbers of the first kind](https://en.wikipedia.org/wiki/Stirling_numbers_of_the_first_kind "Stirling numbers of the first kind"):

$$
{\displaystyle {\binom {t}{k}}=\sum _{i=0}^{k}s(k,i){\frac {t^{i}}{k!}}.}
$$

 The [derivative](https://en.wikipedia.org/wiki/Derivative "Derivative") of ${\displaystyle {\tbinom {t}{k}}}$ can be calculated by [logarithmic differentiation](https://en.wikipedia.org/wiki/Logarithmic_differentiation "Logarithmic differentiation"):

$$
{\displaystyle {\frac {\mathrm {d} }{\mathrm {d} t}}{\binom {t}{k}}={\binom {t}{k}}\sum _{i=0}^{k-1}{\frac {1}{t-i}}.}
$$

 This can cause a problem when evaluated at integers from ${\displaystyle 0}$ to ⁠ ${\displaystyle t-1}$ ⁠, but using identities below we can compute the derivative as:

$$
{\displaystyle {\frac {\mathrm {d} }{\mathrm {d} t}}{\binom {t}{k}}=\sum _{i=0}^{k-1}{\frac {(-1)^{k-i-1}}{k-i}}{\binom {t}{i}}.}
$$

### Binomial coefficients as a basis for the space of polynomials

Over any [field](https://en.wikipedia.org/wiki/Field_(mathematics) "Field (mathematics)") of [characteristic 0](https://en.wikipedia.org/wiki/Characteristic_(algebra) "Characteristic (algebra)") (that is, any field that contains the [rational numbers](https://en.wikipedia.org/wiki/Rational_number "Rational number")), each polynomial *p* (*t*) of degree at most d is uniquely expressible as a [linear combination](https://en.wikipedia.org/wiki/Linear_combination "Linear combination") ${\textstyle \sum _{k=0}^{d}a_{k}{\binom {t}{k}}}$ of binomial coefficients, because the binomial coefficients consist of one polynomial of each degree. The coefficient *a* <sub><i>k</i></sub> is the [k-th difference](https://en.wikipedia.org/wiki/Finite_difference "Finite difference") of the sequence *p* (0), *p* (1),..., *p* (*k*). Explicitly,[^7]

| ${\displaystyle a_{k}=\sum _{i=0}^{k}(-1)^{k-i}{\binom {k}{i}}p(i).}$ |  | [4](#math_4) |
| --- | --- | --- |

### Integer-valued polynomials

Each polynomial ${\displaystyle {\tbinom {t}{k}}}$ is [integer-valued](https://en.wikipedia.org/wiki/Integer-valued_polynomial "Integer-valued polynomial"): it has an integer value at all integer inputs ⁠ ${\displaystyle t}$ ⁠. (One way to prove this is by induction on k using [Pascal's identity](https://en.wikipedia.org/wiki/Pascal's_identity "Pascal's identity").) Therefore, any integer linear combination of binomial coefficient polynomials is integer-valued too. Conversely, (**[4](#math_4)**) shows that any integer-valued polynomial is an integer linear combination of these binomial coefficient polynomials. More generally, for any [subring](https://en.wikipedia.org/wiki/Subring "Subring") R of a characteristic 0 field K, a polynomial in *K* \[*t*\] takes values in R at all integers [if and only if](https://en.wikipedia.org/wiki/If_and_only_if "If and only if") it is an R-linear combination of binomial coefficient polynomials.

### Example

The integer-valued polynomial 3 *t* (3 *t* + 1) / 2 can be rewritten as

$$
{\displaystyle 9{\binom {t}{2}}+6{\binom {t}{1}}+0{\binom {t}{0}}.}
$$

## Identities involving binomial coefficients

The factorial formula facilitates relating nearby binomial coefficients. For instance, if k is a positive integer and n is arbitrary, then

| ${\displaystyle {\binom {n}{k}}={\frac {n}{k}}{\binom {n-1}{k-1}}}$ |  | [5](#math_5) |
| --- | --- | --- |

and, with a little more work,

$$
{\displaystyle {\binom {n-1}{k}}-{\binom {n-1}{k-1}}={\frac {n-2k}{n}}{\binom {n}{k}}.}
$$

We can also get

$$
{\displaystyle {\binom {n-1}{k}}={\frac {n-k}{n}}{\binom {n}{k}}.}
$$

Moreover, the following may be useful:

$$
{\displaystyle {\binom {n}{k}}{\binom {k}{j}}={\binom {n}{j}}{\binom {n-j}{k-j}}={\binom {n}{k-j}}{\binom {n-k+j}{j}}.}
$$

For constant n, we have the following recurrence:

$$
{\displaystyle {\binom {n}{k}}={\frac {n-k+1}{k}}{\binom {n}{k-1}}.}
$$

To sum up, we have

$$
{\displaystyle {\binom {n}{k}}={\binom {n}{n-k}}={\frac {n-k+1}{k}}{\binom {n}{k-1}}={\frac {n}{n-k}}{\binom {n-1}{k}}}
$$

$$
{\displaystyle ={\frac {n}{k}}{\binom {n-1}{k-1}}={\frac {n}{n-2k}}{\Bigg (}{\binom {n-1}{k}}-{\binom {n-1}{k-1}}{\Bigg )}={\binom {n-1}{k}}+{\binom {n-1}{k-1}}.}
$$

### Sums of the binomial coefficients

The formula

| ${\displaystyle \sum _{k=0}^{n}{\binom {n}{k}}=2^{n}}$ |  | [∗∗](#math_∗∗) |
| --- | --- | --- |

says that the elements in the n-th row of Pascal's triangle always add up to 2 raised to the n-th power. This is obtained from the binomial theorem (**[∗](#math_∗)**) by setting *x* = 1 and *y* = 1. The formula also has a natural combinatorial interpretation: the left side sums the number of subsets of {1,..., *n* } of sizes *k* = 0, 1,..., *n*, giving the total number of subsets. (That is, the left side counts the [power set](https://en.wikipedia.org/wiki/Power_set "Power set") of {1,..., *n* }.) However, these subsets can also be generated by successively choosing or excluding each element 1,..., *n*; the n independent binary choices (bit-strings) allow a total of ${\displaystyle 2^{n}}$ choices. The left and right sides are two ways to count the same collection of subsets, so they are equal.

The formulas

| ${\displaystyle \sum _{k=0}^{n}k{\binom {n}{k}}=n2^{n-1}}$ |  | [6](#math_6) |
| --- | --- | --- |

and

$$
{\displaystyle \sum _{k=0}^{n}k^{2}{\binom {n}{k}}=(n+n^{2})2^{n-2}}
$$

 follow from the binomial theorem after [differentiating](https://en.wikipedia.org/wiki/Derivative "Derivative") with respect to x (twice for the latter) and then substituting *x* = *y* = 1.

The [Chu–Vandermonde identity](https://en.wikipedia.org/wiki/Chu%E2%80%93Vandermonde_identity "Chu–Vandermonde identity"), which holds for any complex values m and n and any non-negative integer k, is

| ${\displaystyle \sum _{j=0}^{k}{\binom {m}{j}}{\binom {n-m}{k-j}}={\binom {n}{k}}}$ |  | [7](#math_7) |
| --- | --- | --- |

and can be found by examination of the coefficient of ${\displaystyle x^{k}}$ in the expansion of (1 + *x*) <sup><i>m</i></sup> (1 + *x*) <sup><i>n</i> − <i>m</i></sup> = (1 + *x*) <sup><i>n</i></sup> using equation (**[2](#math_2)**). When *m* = 1, equation (**[7](#math_7)**) reduces to equation (**[3](#math_3)**). In the special case *n* = 2 *m*, *k* = *m*, using (**[1](#math_1)**), the expansion (**[7](#math_7)**) becomes (as seen in Pascal's triangle at right)

 ${\displaystyle {\begin{array}{c}1\\1\qquad 1\\1\qquad 2\qquad 1\\{\color {blue}1\qquad 3\qquad 3\qquad 1}\\1\qquad 4\qquad 6\qquad 4\qquad 1\\1\qquad 5\qquad 10\qquad 10\qquad 5\qquad 1\\1\qquad 6\qquad 15\qquad {\color {red}20}\qquad 15\qquad 6\qquad 1\\1\qquad 7\qquad 21\qquad 35\qquad 35\qquad 21\qquad 7\qquad 1\end{array}}}$

Pascal's triangle, rows 0 through 7. Equation **[8](#math_8)** for *m* = 3 is illustrated in rows 3 and 6 as ⁠ ${\displaystyle 1^{2}+3^{2}+3^{2}+1^{2}=20}$ ⁠.

| ${\displaystyle \sum _{j=0}^{m}{\binom {m}{j}}^{2}={\binom {2m}{m}},}$ |  | [8](#math_8) |
| --- | --- | --- |

where the term on the right side is a [central binomial coefficient](https://en.wikipedia.org/wiki/Central_binomial_coefficient "Central binomial coefficient").

Another form of the Chu–Vandermonde identity, which applies for any integers j, k, and n satisfying 0 ≤ *j* ≤ *k* ≤ *n*, is

| ${\displaystyle \sum _{m=0}^{n}{\binom {m}{j}}{\binom {n-m}{k-j}}={\binom {n+1}{k+1}}.}$ |  | [9](#math_9) |
| --- | --- | --- |

The proof is similar, but uses the binomial series expansion (**[2](#math_2)**) with negative integer exponents. When *j* = *k*, equation (**[9](#math_9)**) gives the [hockey-stick identity](https://en.wikipedia.org/wiki/Hockey-stick_identity "Hockey-stick identity")

$$
{\displaystyle \sum _{m=k}^{n}{\binom {m}{k}}={\binom {n+1}{k+1}}}
$$

 and its relative

$$
{\displaystyle \sum _{r=0}^{m}{\binom {n+r}{r}}={\binom {n+m+1}{m}}.}
$$

Let *F* (*n*) denote the n-th [Fibonacci number](https://en.wikipedia.org/wiki/Fibonacci_number "Fibonacci number"). Then

$$
{\displaystyle \sum _{k=0}^{\lfloor n/2\rfloor }{\binom {n-k}{k}}=F(n+1).}
$$

 This can be proved by [induction](https://en.wikipedia.org/wiki/Mathematical_induction "Mathematical induction") using (**[3](#math_3)**) or by [Zeckendorf's representation](https://en.wikipedia.org/wiki/Zeckendorf's_theorem "Zeckendorf's theorem"). A combinatorial proof is given below.

#### Multisections of sums

For integers s and t such that ⁠ ${\displaystyle 0\leq t<s}$ ⁠, [series multisection](https://en.wikipedia.org/wiki/Series_multisection "Series multisection") gives the following identity for the sum of binomial coefficients:

$$
{\displaystyle {\binom {n}{t}}+{\binom {n}{t+s}}+{\binom {n}{t+2s}}+\ldots ={\frac {1}{s}}\sum _{j=0}^{s-1}\left(2\cos {\frac {\pi j}{s}}\right)^{n}\cos {\frac {\pi (n-2t)j}{s}}.}
$$

For small s, these series have particularly nice forms; for example,[^8]

$$
{\displaystyle {\binom {n}{0}}+{\binom {n}{3}}+{\binom {n}{6}}+\cdots ={\frac {1}{3}}\left(2^{n}+2\cos {\frac {n\pi }{3}}\right)}
$$

$$
{\displaystyle {\binom {n}{1}}+{\binom {n}{4}}+{\binom {n}{7}}+\cdots ={\frac {1}{3}}\left(2^{n}+2\cos {\frac {(n-2)\pi }{3}}\right)}
$$

$$
{\displaystyle {\binom {n}{2}}+{\binom {n}{5}}+{\binom {n}{8}}+\cdots ={\frac {1}{3}}\left(2^{n}+2\cos {\frac {(n-4)\pi }{3}}\right)}
$$

$$
{\displaystyle {\binom {n}{0}}+{\binom {n}{4}}+{\binom {n}{8}}+\cdots ={\frac {1}{2}}\left(2^{n-1}+2^{\frac {n}{2}}\cos {\frac {n\pi }{4}}\right)}
$$

$$
{\displaystyle {\binom {n}{1}}+{\binom {n}{5}}+{\binom {n}{9}}+\cdots ={\frac {1}{2}}\left(2^{n-1}+2^{\frac {n}{2}}\sin {\frac {n\pi }{4}}\right)}
$$

$$
{\displaystyle {\binom {n}{2}}+{\binom {n}{6}}+{\binom {n}{10}}+\cdots ={\frac {1}{2}}\left(2^{n-1}-2^{\frac {n}{2}}\cos {\frac {n\pi }{4}}\right)}
$$

$$
{\displaystyle {\binom {n}{3}}+{\binom {n}{7}}+{\binom {n}{11}}+\cdots ={\frac {1}{2}}\left(2^{n-1}-2^{\frac {n}{2}}\sin {\frac {n\pi }{4}}\right)}
$$

#### Partial sums

Although there is no [closed formula](https://en.wikipedia.org/wiki/Closed_formula "Closed formula") for [partial sums](https://en.wikipedia.org/wiki/Partial_sum "Partial sum")

$$
{\displaystyle \sum _{j=0}^{k}{\binom {n}{j}}}
$$

 of binomial coefficients,[^9] one can again use (**[3](#math_3)**) and induction to show that for *k* = 0,..., *n* − 1,

$$
{\displaystyle \sum _{j=0}^{k}(-1)^{j}{\binom {n}{j}}=(-1)^{k}{\binom {n-1}{k}},}
$$

 with special case [^10]

$$
{\displaystyle \sum _{j=0}^{n}(-1)^{j}{\binom {n}{j}}=0}
$$

 for *n* > 0. This latter result is also a special case of the result from the theory of [finite differences](https://en.wikipedia.org/wiki/Finite_differences "Finite differences") that for any polynomial *P* (*x*) of degree less than n,[^11]

$$
{\displaystyle \sum _{j=0}^{n}(-1)^{j}{\binom {n}{j}}P(j)=0.}
$$

 Differentiating (**[2](#math_2)**) k times and setting *x* = −1 yields this for ⁠ ${\displaystyle P(x)=x(x-1)\cdots (x-k+1)}$ ⁠, when 0 ≤ *k* < *n*, and the general case follows by taking linear combinations of these.

When *P* (*x*) is of degree less than or equal to n,

| ${\displaystyle \sum _{j=0}^{n}(-1)^{j}{\binom {n}{j}}P(n-j)=n!a_{n}}$ |  | [10](#math_10) |
| --- | --- | --- |

where ${\displaystyle a_{n}}$ is the coefficient of degree n in *P* (*x*).

More generally for (**[10](#math_10)**),

$$
{\displaystyle \sum _{j=0}^{n}(-1)^{j}{\binom {n}{j}}P(m+(n-j)d)=d^{n}n!a_{n}}
$$

 where m and d are complex numbers. This follows immediately applying (**[10](#math_10)**) to the polynomial ⁠ ${\displaystyle Q(x):=P(m+dx)}$ ⁠ instead of ⁠ ${\displaystyle P(x)}$ ⁠, and observing that ⁠ ${\displaystyle Q(x)}$ ⁠ still has degree less than or equal to n, and that its coefficient of degree n is *d <sup>n</sup> a <sub>n</sub>*.

The [series](https://en.wikipedia.org/wiki/Series_(mathematics) "Series (mathematics)") ${\textstyle {\frac {k-1}{k}}\sum _{j=0}^{\infty }{\frac {1}{\binom {j+x}{k}}}={\frac {1}{\binom {x-1}{k-1}}}}$ is convergent for *k* ≥ 2. This formula is used in the analysis of the [German tank problem](https://en.wikipedia.org/wiki/German_tank_problem "German tank problem"). It follows from ${\textstyle {\frac {k-1}{k}}\sum _{j=0}^{M}{\frac {1}{\binom {j+x}{k}}}={\frac {1}{\binom {x-1}{k-1}}}-{\frac {1}{\binom {M+x}{k-1}}}}$ which is proved by [induction](https://en.wikipedia.org/wiki/Mathematical_induction "Mathematical induction") on M.

### Identities with combinatorial proofs

Many identities involving binomial coefficients can be proved by [combinatorial means](https://en.wikipedia.org/wiki/Combinatorial_proof "Combinatorial proof"). For example, for nonnegative integers ⁠ ${\displaystyle {n}\geq {q}}$ ⁠, the identity

$$
{\displaystyle \sum _{k=q}^{n}{\binom {n}{k}}{\binom {k}{q}}=2^{n-q}{\binom {n}{q}}}
$$

 (which reduces to (**[6](#math_6)**) when *q* = 1) can be given a [double counting proof](https://en.wikipedia.org/wiki/Double_counting_(proof_technique) "Double counting (proof technique)"), as follows. The left side counts the number of ways of selecting a subset of \[*n*\] = {1, 2,..., *n* } with at least q elements, and marking q elements among those selected. The right side counts the same thing, because there are ${\displaystyle {\tbinom {n}{q}}}$ ways of choosing a set of q elements to mark, and ${\displaystyle 2^{n-q}}$ to choose which of the remaining elements of \[*n*\] also belong to the subset.

In Pascal's identity

$$
{\displaystyle {\binom {n}{k}}={\binom {n-1}{k-1}}+{\binom {n-1}{k}},}
$$

 both sides count the number of k-element subsets of \[*n*\]: the two terms on the right side group them into those that contain element n and those that do not.

The identity (**[8](#math_8)**) also has a combinatorial proof. The identity reads

$$
{\displaystyle \sum _{k=0}^{n}{\binom {n}{k}}^{2}={\binom {2n}{n}}.}
$$

Suppose you have ${\displaystyle 2n}$ empty squares arranged in a row and you want to mark (select) n of them. There are ${\displaystyle {\tbinom {2n}{n}}}$ ways to do this. On the other hand, you may select your n squares by selecting k squares from among the first n and ${\displaystyle n-k}$ squares from the remaining n squares; any k from 0 to n will work. This gives

$$
{\displaystyle \sum _{k=0}^{n}{\binom {n}{k}}{\binom {n}{n-k}}={\binom {2n}{n}}.}
$$

 Now apply (**[1](#math_1)**) to get the result.

If one denotes by *F* (*i*) the sequence of [Fibonacci numbers](https://en.wikipedia.org/wiki/Fibonacci_number "Fibonacci number"), indexed so that *F* (0) = *F* (1) = 1, then the identity

$$
{\displaystyle \sum _{k=0}^{\left\lfloor n/2\right\rfloor }{\binom {n-k}{k}}=F(n)}
$$

 has the following combinatorial proof.[^12] One may show by [induction](https://en.wikipedia.org/wiki/Mathematical_induction "Mathematical induction") that *F* (*n*) counts the number of ways that a *n* × 1 strip of squares may be covered by 2 × 1 and 1 × 1 tiles. On the other hand, if such a tiling uses exactly k of the 2 × 1 tiles, then it uses *n* − 2 *k* of the 1 × 1 tiles, and so uses *n* − *k* tiles total. There are ${\displaystyle {\tbinom {n-k}{k}}}$ ways to order these tiles, and so summing this coefficient over all possible values of k gives the identity.

#### Sum of coefficients row

The number of k- [combinations](https://en.wikipedia.org/wiki/Combination#Number_of_k-combinations_for_all_k "Combination") for all k, ⁠ ${\displaystyle \sum _{0\leq {k}\leq {n}}{\binom {n}{k}}=2^{n}}$ ⁠, is the sum of the n-th row (counting from 0) of the binomial coefficients. These combinations are enumerated by the 1 digits of the set of [base 2](https://en.wikipedia.org/wiki/Base_2 "Base 2") numbers counting from 0 to ⁠ ${\displaystyle 2^{n}-1}$ ⁠, where each digit position is an item from the set of n.

### Dixon's identity

[Dixon's identity](https://en.wikipedia.org/wiki/Dixon's_identity "Dixon's identity") is

$$
{\displaystyle \sum _{k=-a}^{a}(-1)^{k}{\binom {2a}{k+a}}^{3}={\frac {(3a)!}{(a!)^{3}}}}
$$

 or, more generally,

$$
{\displaystyle \sum _{k=-a}^{a}(-1)^{k}{\binom {a+b}{a+k}}{\binom {b+c}{b+k}}{\binom {c+a}{c+k}}={\frac {(a+b+c)!}{a!\,b!\,c!}}\,,}
$$

 where a, b, and c are non-negative integers.

### Continuous identities

Certain trigonometric integrals have values expressible in terms of binomial coefficients: For any ⁠ ${\displaystyle m,n\in \mathbb {N} }$ ⁠,

$$
{\displaystyle \int _{-\pi }^{\pi }\cos((2m-n)x)\cos ^{n}(x)\ dx={\frac {\pi }{2^{n-1}}}{\binom {n}{m}}}
$$

$$
{\displaystyle \int _{-\pi }^{\pi }\sin((2m-n)x)\sin ^{n}(x)\ dx={\begin{cases}(-1)^{m+(n+1)/2}{\frac {\pi }{2^{n-1}}}{\binom {n}{m}},&n{\text{ odd}}\\0,&{\text{otherwise}}\end{cases}}}
$$

$$
{\displaystyle \int _{-\pi }^{\pi }\cos((2m-n)x)\sin ^{n}(x)\ dx={\begin{cases}(-1)^{m+(n/2)}{\frac {\pi }{2^{n-1}}}{\binom {n}{m}},&n{\text{ even}}\\0,&{\text{otherwise}}\end{cases}}}
$$

These can be proved by using [Euler's formula](https://en.wikipedia.org/wiki/Euler's_formula "Euler's formula") to convert [trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions "Trigonometric functions") to complex exponentials, expanding using the binomial theorem, and integrating term by term.

### Congruences

If n is prime, then

$$
{\displaystyle {\binom {n-1}{k}}\equiv (-1)^{k}\mod n}
$$

 for every k with ⁠ ${\displaystyle 0\leq k\leq n-1}$ ⁠. More generally, this remains true if n is any number and k is such that all the numbers between 1 and k are coprime to n.

Indeed, we have

$$
{\displaystyle {\binom {n-1}{k}}={(n-1)(n-2)\cdots (n-k) \over 1\cdot 2\cdots k}=\prod _{i=1}^{k}{n-i \over i}\equiv \prod _{i=1}^{k}{-i \over i}=(-1)^{k}\mod n.}
$$

## Generating functions

These generating functions of x and/or y can be interpreted as actual functions defined by [absolutely converging series](https://en.wikipedia.org/wiki/Absolute_convergence "Absolute convergence") when x and/or y are close enough to zero, but are not necessarily absolutely convergent series for arbitrary values of x and/or y.

### Ordinary generating functions

For a fixed n, not necessarily an integer, the [ordinary generating function](https://en.wikipedia.org/wiki/Ordinary_generating_function "Ordinary generating function") of the sequence ${\displaystyle {\tbinom {n}{0}},{\tbinom {n}{1}},{\tbinom {n}{2}},\ldots }$ is

$$
{\displaystyle \sum _{k=0}^{\infty }{\binom {n}{k}}x^{k}=(1+x)^{n}.}
$$

For a fixed non-negative integer k, the ordinary generating function of the sequence ⁠ ${\displaystyle {\tbinom {0}{k}},{\tbinom {1}{k}},{\tbinom {2}{k}},\ldots }$ ⁠, is

$$
{\displaystyle \sum _{n=0}^{\infty }{\binom {n}{k}}y^{n}={\frac {y^{k}}{(1-y)^{k+1}}}.}
$$

The [bivariate generating function](https://en.wikipedia.org/wiki/Bivariate_generating_function "Bivariate generating function") of the binomial coefficients is

$$
{\displaystyle \sum _{n=0}^{\infty }\sum _{k=0}^{n}{\binom {n}{k}}x^{k}y^{n}={\frac {1}{1-y-xy}}.}
$$

A symmetric bivariate generating function of the binomial coefficients is

$$
{\displaystyle \sum _{n=0}^{\infty }\sum _{k=0}^{\infty }{\binom {n+k}{k}}x^{k}y^{n}={\frac {1}{1-x-y}}.}
$$

 which is the same as the previous generating function after the substitution ⁠ ${\displaystyle x\to xy}$ ⁠.

### Exponential generating function

A symmetric [exponential bivariate generating function](https://en.wikipedia.org/wiki/Exponential_generating_function "Exponential generating function") of the binomial coefficients is:

$$
{\displaystyle \sum _{n=0}^{\infty }\sum _{k=0}^{\infty }{\binom {n+k}{k}}{\frac {x^{k}y^{n}}{(n+k)!}}=e^{x+y}.}
$$

## Divisibility properties

In 1852, [Kummer](https://en.wikipedia.org/wiki/Ernst_Kummer "Ernst Kummer") proved that if m and n are nonnegative integers and p is a [prime number](https://en.wikipedia.org/wiki/Prime_number "Prime number"), then the largest power of p dividing ${\displaystyle {\tbinom {m+n}{m}}}$ equals *p* <sup><i>c</i></sup>, where c is the number of carries when m and n are added in base p. Equivalently, the exponent of a prime p in ${\displaystyle {\tbinom {n}{k}}}$ equals the number of nonnegative integers j such that the [fractional part](https://en.wikipedia.org/wiki/Fractional_part "Fractional part") of *k* / *p* <sup><i>j</i></sup> is greater than the fractional part of *n* / *p* <sup><i>j</i></sup>. (For example, ${\displaystyle {\tbinom {n}{k}}}$ is not divisible by p if every digit in the base-p representation of k is less than or equal to the corresponding digit in the base-p representation of n.) It can be deduced from this that ${\displaystyle {\tbinom {n}{k}}}$ is divisible by *n* / [gcd](https://en.wikipedia.org/wiki/Greatest_common_divisor "Greatest common divisor") (*n*,*k*). In particular therefore it follows that p divides ${\displaystyle {\tbinom {p^{r}}{s}}}$ for all positive integers r and s such that *s* < *p* <sup><i>r</i></sup>. However this is not true of higher powers of p: for example 9 does not divide ⁠ ${\displaystyle {\tbinom {9}{6}}}$ ⁠.

Any integer divides [almost all](https://en.wikipedia.org/wiki/Almost_all "Almost all") binomial coefficients.[^13] More precisely, fix an integer d and let *f* (*N*) denote the number of binomial coefficients ${\displaystyle {\tbinom {n}{k}}}$ with ${\displaystyle n<N}$ such that d divides ⁠ ${\displaystyle {\tbinom {n}{k}}}$ ⁠. Then

$$
{\displaystyle \lim _{N\to \infty }{\frac {f(N)}{N(N+1)/2}}=1.}
$$

 Since the number of binomial coefficients ${\displaystyle {\tbinom {n}{k}}}$ with *n* < *N* is *N* (*N* + 1) / 2, this implies that the density of binomial coefficients divisible by d goes to 1.

Binomial coefficients have divisibility properties related to least common multiples of consecutive integers. For example:[^14]

$$
{\displaystyle {\binom {n+k}{k}}}
$$

 divides ⁠ ${\displaystyle {\frac {\operatorname {lcm} (n,n+1,\ldots ,n+k)}{n}}}$ ⁠.

$$
{\displaystyle {\binom {n+k}{k}}}
$$

 is a multiple of ⁠ ${\displaystyle {\frac {\operatorname {lcm} (n,n+1,\ldots ,n+k)}{n\cdot \operatorname {lcm} ({\binom {k}{0}},{\binom {k}{1}},\ldots ,{\binom {k}{k}})}}}$ ⁠.

Another fact: An integer *n* ≥ 2 is prime if and only if all the intermediate binomial coefficients

$$
{\displaystyle {\binom {n}{1}},{\binom {n}{2}},\ldots ,{\binom {n}{n-1}}}
$$

 are divisible by n.

Proof: When p is prime, p divides

$$
{\displaystyle {\binom {p}{k}}={\frac {p\cdot (p-1)\cdots (p-k+1)}{k\cdot (k-1)\cdots 1}}}
$$

 for all 0 < *k* < *p* because ${\displaystyle {\tbinom {p}{k}}}$ is a natural number and p divides the numerator but not the denominator. When n is composite, let p be the smallest prime factor of n and let *k* = *n* / *p*. Then 0 < *p* < *n* and

$$
{\displaystyle {\binom {n}{p}}={\frac {n(n-1)(n-2)\cdots (n-p+1)}{p!}}={\frac {k(n-1)(n-2)\cdots (n-p+1)}{(p-1)!}}\not \equiv 0{\pmod {n}}}
$$

 otherwise the numerator *k* (*n* − 1)(*n* − 2)⋯(*n* − *p* + 1) has to be divisible by *n* = *k* × *p*, this can only be the case when (*n* − 1)(*n* − 2)⋯(*n* − *p* + 1) is divisible by p. But n is divisible by p, so p does not divide *n* − 1, *n* − 2,..., *n* − *p* + 1 and because p is prime, we know that p does not divide (*n* − 1)(*n* − 2)⋯(*n* − *p* + 1) and so the numerator cannot be divisible by n.

## Bounds and asymptotic formulas

The following bounds for ${\displaystyle {\tbinom {n}{k}}}$ hold for all values of n and k such that 1 ≤ *k* ≤ *n*:

$$
{\displaystyle {\frac {n^{k}}{k^{k}}}\leq {\binom {n}{k}}\leq {\frac {n^{k}}{k!}}<\left({\frac {n\cdot e}{k}}\right)^{k}.}
$$

 The first inequality follows from the fact that

$$
{\displaystyle {\binom {n}{k}}={\frac {n}{k}}\cdot {\frac {n-1}{k-1}}\cdots {\frac {n-(k-1)}{1}}}
$$

 and each of these ${\displaystyle k}$ terms in this product is ⁠ ${\displaystyle \geq {\frac {n}{k}}}$ ⁠. A similar argument can be made to show the second inequality. The final strict inequality is equivalent to ⁠ ${\displaystyle e^{k}>k^{k}/k!}$ ⁠, that is clear since the RHS is a term of the exponential series ⁠ ${\displaystyle e^{k}=\sum _{j=0}^{\infty }k^{j}/j!}$ ⁠.

From the divisibility properties we can infer that

$$
{\displaystyle {\frac {\operatorname {lcm} (n-k,\ldots ,n)}{(n-k)\cdot \operatorname {lcm} \left({\binom {k}{0}},\ldots ,{\binom {k}{k}}\right)}}\leq {\binom {n}{k}}\leq {\frac {\operatorname {lcm} (n-k,\ldots ,n)}{n-k}},}
$$

 where both equalities can be achieved.[^14]

The following bounds are useful in information theory:[^15]<sup><span title="Page / location: 353">: 353</span> </sup>

$$
{\displaystyle {\frac {1}{n+1}}2^{nH(k/n)}\leq {\binom {n}{k}}\leq 2^{nH(k/n)}}
$$

 where ${\displaystyle H(p)=-p\log _{2}(p)-(1-p)\log _{2}(1-p)}$ is the [binary entropy function](https://en.wikipedia.org/wiki/Binary_entropy_function "Binary entropy function"). It can be further tightened to

$$
{\displaystyle {\sqrt {\frac {n}{8k(n-k)}}}2^{nH(k/n)}\leq {\binom {n}{k}}\leq {\sqrt {\frac {n}{2\pi k(n-k)}}}2^{nH(k/n)}}
$$

 for all ⁠ ${\displaystyle 1\leq k\leq n-1}$ ⁠.[^16]<sup><span title="Page / location: 309">: 309</span></sup>

### Both n and k large

[Stirling's approximation](https://en.wikipedia.org/wiki/Stirling's_approximation "Stirling's approximation") yields the following approximation, valid when ${\displaystyle n-k,k}$ both tend to infinity:

$$
{\displaystyle {\binom {n}{k}}\sim {\sqrt {n \over 2\pi k(n-k)}}\cdot {n^{n} \over k^{k}(n-k)^{n-k}}}
$$

 Because the inequality forms of Stirling's formula also bound the factorials, slight variants on the above asymptotic approximation give exact bounds. In particular, when ${\displaystyle n}$ is sufficiently large, one has

$$
{\displaystyle {\binom {2n}{n}}\sim {\frac {2^{2n}}{\sqrt {n\pi }}}}
$$

 and ⁠ ${\displaystyle {\sqrt {n}}{\binom {2n}{n}}\geq 2^{2n-1}}$ ⁠. More generally, for *m* ≥ 2 and *n* ≥ 1 (again, by applying Stirling's formula to the factorials in the binomial coefficient),

$$
{\displaystyle {\sqrt {n}}{\binom {mn}{n}}\geq {\frac {m^{m(n-1)+1}}{(m-1)^{(m-1)(n-1)}}}.}
$$

If n is large and k is linear in n, various precise asymptotic estimates exist for the binomial coefficient ⁠ ${\displaystyle {\binom {n}{k}}}$ ⁠. For example, if ${\displaystyle |n/2-k|=o(n^{2/3})}$ then

$$
{\displaystyle {\binom {n}{k}}\sim {\binom {n}{\frac {n}{2}}}e^{-d^{2}/(2n)}\sim {\frac {2^{n}}{\sqrt {{\frac {1}{2}}n\pi }}}e^{-d^{2}/(2n)}}
$$

 where *d* = *n* − 2 *k*.[^17]

### n much larger than k

If n is large and k is *o* (*n*) (that is, if *k* / *n* → 0), then

$$
{\displaystyle {\binom {n}{k}}\sim \left({\frac {ne}{k}}\right)^{k}\cdot (2\pi k)^{-1/2}\cdot \exp \left(-{\frac {k^{2}}{2n}}(1+o(1))\right)}
$$

 where again o is the [little o notation](https://en.wikipedia.org/wiki/Little_o_notation "Little o notation").[^18]

### Sums of binomial coefficients

A simple upper bound for the sum of binomial coefficients can be obtained using a rough estimate for the multiplicative formula for ${\displaystyle {\binom {m}{i}}}$ and then the [binomial theorem](https://en.wikipedia.org/wiki/Binomial_theorem "Binomial theorem"):

$$
{\displaystyle \sum _{i=0}^{k}{\binom {n}{i}}\leq \sum _{i=0}^{k}n^{i}\leq \sum _{i=0}^{k}{\binom {k}{i}}\,n^{i}\cdot 1^{k-i}=(n+1)^{k}.}
$$

 More precise bounds are given by

$$
{\displaystyle {\frac {1}{\sqrt {8n\varepsilon (1-\varepsilon )}}}\cdot 2^{H(\varepsilon )\cdot n}\leq \sum _{i=0}^{k}{\binom {n}{i}}\leq 2^{H(\varepsilon )\cdot n},}
$$

 valid for all integers ${\displaystyle n>k\geq 1}$ with ⁠ ${\displaystyle \varepsilon \doteq k/n\leq 1/2}$ ⁠.[^19]

### Generalized binomial coefficients

The [infinite product formula for the gamma function](https://en.wikipedia.org/wiki/Gamma_function#Euler's_definition_as_an_infinite_product "Gamma function") also gives an expression for binomial coefficients

$$
{\displaystyle (-1)^{k}{\binom {z}{k}}={\binom {-z+k-1}{k}}={\frac {1}{\Gamma (-z)}}{\frac {1}{(k+1)^{z+1}}}\prod _{j=k+1}{\frac {\left(1+{\frac {1}{j}}\right)^{-z-1}}{1-{\frac {z+1}{j}}}}}
$$

 which yields the asymptotic formulas

$$
{\displaystyle {\binom {z}{k}}\approx {\frac {(-1)^{k}}{\Gamma (-z)k^{z+1}}}\qquad {\text{and}}\qquad {\binom {z+k}{k}}={\frac {k^{z}}{\Gamma (z+1)}}\left(1+{\frac {z(z+1)}{2k}}+{\mathcal {O}}\left(k^{-2}\right)\right)}
$$

 as ⁠ ${\displaystyle k\to \infty }$ ⁠.

This asymptotic behaviour is contained in the approximation

$$
{\displaystyle {\binom {z+k}{k}}\approx {\frac {e^{z(H_{k}-\gamma )}}{\Gamma (z+1)}}}
$$

 as well. (Here ${\displaystyle H_{k}}$ is the k-th [harmonic number](https://en.wikipedia.org/wiki/Harmonic_number "Harmonic number") and ${\displaystyle \gamma }$ is the [Euler–Mascheroni constant](https://en.wikipedia.org/wiki/Euler%E2%80%93Mascheroni_constant "Euler–Mascheroni constant").)

Further, the asymptotic formula

$$
{\displaystyle {\frac {\binom {z+k}{j}}{\binom {k}{j}}}\to \left(1-{\frac {j}{k}}\right)^{-z}\quad {\text{and}}\quad {\frac {\binom {j}{j-k}}{\binom {j-z}{j-k}}}\to \left({\frac {j}{k}}\right)^{z}}
$$

 hold true, whenever ${\displaystyle k\to \infty }$ and ${\displaystyle j/k\to x}$ for some complex number ⁠ ${\displaystyle x}$ ⁠.

## Generalizations

### Generalization to multinomials

Binomial coefficients can be generalized to **multinomial coefficients** defined to be the number:

$$
{\displaystyle {\binom {n}{k_{1},k_{2},\ldots ,k_{r}}}={\frac {n!}{k_{1}!k_{2}!\cdots k_{r}!}}}
$$

 where

$$
{\displaystyle \sum _{i=1}^{r}k_{i}=n.}
$$

While the binomial coefficients represent the coefficients of (*x* + *y*) <sup><i>n</i></sup>, the multinomial coefficients represent the coefficients of the polynomial

$$
{\displaystyle (x_{1}+x_{2}+\cdots +x_{r})^{n}.}
$$

 The case *r* = 2 gives binomial coefficients:

$$
{\displaystyle {\binom {n}{k_{1},k_{2}}}={\binom {n}{k_{1},n-k_{1}}}={\binom {n}{k_{1}}}={\binom {n}{k_{2}}}.}
$$

The combinatorial interpretation of multinomial coefficients is distribution of n distinguishable elements over r (distinguishable) containers, each containing exactly *k <sub>i</sub>* elements, where i is the index of the container.

Multinomial coefficients have many properties similar to those of binomial coefficients, for example the recurrence relation:

$$
{\displaystyle {\binom {n}{k_{1},k_{2},\ldots ,k_{r}}}={\binom {n-1}{k_{1}-1,k_{2},\ldots ,k_{r}}}+{\binom {n-1}{k_{1},k_{2}-1,\ldots ,k_{r}}}+\ldots +{\binom {n-1}{k_{1},k_{2},\ldots ,k_{r}-1}}}
$$

 and symmetry:

$$
{\displaystyle {\binom {n}{k_{1},k_{2},\ldots ,k_{r}}}={\binom {n}{k_{\sigma _{1}},k_{\sigma _{2}},\ldots ,k_{\sigma _{r}}}}}
$$

 where ${\displaystyle (\sigma _{i})}$ is a [permutation](https://en.wikipedia.org/wiki/Permutation "Permutation") of (1, 2,..., *r*).

### Taylor series

Using [Stirling numbers of the first kind](https://en.wikipedia.org/wiki/Stirling_numbers_of_the_first_kind "Stirling numbers of the first kind") the [series expansion](https://en.wikipedia.org/wiki/Taylor_series "Taylor series") around any arbitrarily chosen point ${\displaystyle z_{0}}$ is

$$
{\displaystyle {\begin{aligned}{\binom {z}{k}}={\frac {1}{k!}}\sum _{i=0}^{k}z^{i}s_{k,i}&=\sum _{i=0}^{k}(z-z_{0})^{i}\sum _{j=i}^{k}{\binom {z_{0}}{j-i}}{\frac {s_{k+i-j,i}}{(k+i-j)!}}\\&=\sum _{i=0}^{k}(z-z_{0})^{i}\sum _{j=i}^{k}z_{0}^{j-i}{\binom {j}{i}}{\frac {s_{k,j}}{k!}}.\end{aligned}}}
$$

### Binomial coefficient with n = 1/2

The definition of the binomial coefficients can be extended to the case where ${\displaystyle n}$ is real and ${\displaystyle k}$ is integer.

In particular, the following identity holds for any non-negative integer ⁠ ${\displaystyle k}$ ⁠:

$$
{\displaystyle {\binom {1/2}{k}}={\binom {2k}{k}}{\frac {(-1)^{k+1}}{2^{2k}(2k-1)}}.}
$$

This shows up when expanding ${\displaystyle {\sqrt {1+x}}}$ into a power series using the Newton binomial series:

$$
{\displaystyle {\sqrt {1+x}}=\sum _{k\geq 0}{\binom {1/2}{k}}x^{k}.}
$$

### Products of binomial coefficients

One can express the product of two binomial coefficients as a linear combination of binomial coefficients:

$$
{\displaystyle {\binom {z}{m}}{\binom {z}{n}}=\sum _{k=0}^{\min(m,n)}{\binom {m+n-k}{k,m-k,n-k}}{\binom {z}{m+n-k}},}
$$

where the connection coefficients are [multinomial coefficients](https://en.wikipedia.org/wiki/Multinomial_theorem "Multinomial theorem"). In terms of labelled combinatorial objects, the connection coefficients represent the number of ways to assign *m* + *n* − *k* labels to a pair of labelled combinatorial objects—of weight m and n respectively—that have had their first k labels identified, or glued together to get a new labelled combinatorial object of weight *m* + *n* − *k*. (That is, to separate the labels into three portions to apply to the glued part, the unglued part of the first object, and the unglued part of the second object.) In this regard, binomial coefficients are to exponential generating series what [falling factorials](https://en.wikipedia.org/wiki/Falling_factorial "Falling factorial") are to ordinary generating series.

The product of all binomial coefficients in the n-th row of the Pascal triangle is given by the formula:

$$
{\displaystyle \prod _{k=0}^{n}{\binom {n}{k}}=\prod _{k=1}^{n}k^{2k-n-1}.}
$$

### Partial fraction decomposition

The [partial fraction decomposition](https://en.wikipedia.org/wiki/Partial_fraction_decomposition "Partial fraction decomposition") of the reciprocal is given by

$$
{\displaystyle {\frac {1}{\binom {z}{n}}}=\sum _{i=0}^{n-1}(-1)^{n-1-i}{\binom {n}{i}}{\frac {n-i}{z-i}},\qquad {\frac {1}{\binom {z+n}{n}}}=\sum _{i=1}^{n}(-1)^{i-1}{\binom {n}{i}}{\frac {i}{z+i}}.}
$$

### Newton's binomial series

Newton's binomial series, named after [Sir Isaac Newton](https://en.wikipedia.org/wiki/Sir_Isaac_Newton "Sir Isaac Newton"), is a generalization of the binomial theorem to infinite series:

$$
{\displaystyle (1+z)^{\alpha }=\sum _{n=0}^{\infty }{\binom {\alpha }{n}}z^{n}=1+{\binom {\alpha }{1}}z+{\binom {\alpha }{2}}z^{2}+\cdots .}
$$

The identity can be obtained by showing that both sides satisfy the [differential equation](https://en.wikipedia.org/wiki/Differential_equation "Differential equation") (1 + *z*) *f'* (*z*) = *α* *f* (*z*).

The [radius of convergence](https://en.wikipedia.org/wiki/Radius_of_convergence "Radius of convergence") of this series is 1. An alternative expression is

$$
{\displaystyle {\frac {1}{(1-z)^{\alpha +1}}}=\sum _{n=0}^{\infty }{\binom {n+\alpha }{n}}z^{n}}
$$

 where the identity

$$
{\displaystyle {\binom {n}{k}}=(-1)^{k}{\binom {k-n-1}{k}}}
$$

 is applied.

### Multiset (rising) binomial coefficient

Binomial coefficients count subsets of prescribed size from a given set. A related combinatorial problem is to count [multisets](https://en.wikipedia.org/wiki/Multiset "Multiset") of prescribed size with elements drawn from a given set, that is, to count the number of ways to select a certain number of elements from a given set with the possibility of selecting the same element repeatedly. The resulting numbers are called *[multiset coefficients](https://en.wikipedia.org/wiki/Multiset#Counting_multisets "Multiset")*;[^20] the number of ways to "multichoose" (i.e., choose with replacement) k items from an n element set is denoted ⁠ ${\displaystyle \left(\!\!{\binom {n}{k}}\!\!\right)}$ ⁠.

To avoid ambiguity and confusion with n's main denotation in this article,

let *f* = *n* = *r* + (*k* − 1) and *r* = *f* − (*k* − 1).

Multiset coefficients may be expressed in terms of binomial coefficients by the rule

$$
{\displaystyle {\binom {f}{k}}=\left(\!\!{\binom {r}{k}}\!\!\right)={\binom {r+k-1}{k}}.}
$$

 One possible alternative characterization of this identity is as follows: We may define the [falling factorial](https://en.wikipedia.org/wiki/Falling_factorial "Falling factorial") as

$$
{\displaystyle (f)_{k}=f^{\underline {k}}=(f-k+1)\cdots (f-3)\cdot (f-2)\cdot (f-1)\cdot f,}
$$

 and the corresponding rising factorial as

$$
{\displaystyle r^{(k)}=\,r^{\overline {k}}=\,r\cdot (r+1)\cdot (r+2)\cdot (r+3)\cdots (r+k-1);}
$$

 so, for example,

$$
{\displaystyle 17\cdot 18\cdot 19\cdot 20\cdot 21=(21)_{5}=21^{\underline {5}}=17^{\overline {5}}=17^{(5)}.}
$$

 Then the binomial coefficients may be written as

$$
{\displaystyle {\binom {f}{k}}={\frac {(f)_{k}}{k!}}={\frac {(f-k+1)\cdots (f-2)\cdot (f-1)\cdot f}{1\cdot 2\cdot 3\cdot 4\cdot 5\cdots k}},}
$$

 while the corresponding multiset coefficient is defined by replacing the falling with the rising factorial:

$$
{\displaystyle \left(\!\!{\binom {r}{k}}\!\!\right)={\frac {r^{(k)}}{k!}}={\frac {r\cdot (r+1)\cdot (r+2)\cdots (r+k-1)}{1\cdot 2\cdot 3\cdot 4\cdot 5\cdots k}}.}
$$

#### Generalization to negative integers n

![](https://thumb.wikimedia.org/wikipedia/commons/thumb/c/c7/Pascal_triangle_extended.svg/330px-Pascal_triangle_extended.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Binomial coefficients C ( n, k ) extended for negative and fractional, illustrated with a simple binomial. It can be observed that Pascal's triangle is rotated and alternate terms are negated. The case = − 1 gives Grandi's series.

For any n,

$$
{\displaystyle {\begin{aligned}{\binom {-n}{k}}&={\frac {-n\cdot -(n+1)\dots -(n+k-2)\cdot -(n+k-1)}{k!}}\\&=(-1)^{k}\;{\frac {n\cdot (n+1)\cdot (n+2)\cdots (n+k-1)}{k!}}\\&=(-1)^{k}{\binom {n+k-1}{k}}\\&=(-1)^{k}\left(\!\!{\binom {n}{k}}\!\!\right)\;.\end{aligned}}}
$$

 In particular, binomial coefficients evaluated at negative integers n are given by signed multiset coefficients. In the special case ⁠ ${\displaystyle n=-1}$ ⁠, this reduces to ⁠ ${\displaystyle (-1)^{k}={\binom {-1}{k}}=\left(\!\!{\binom {-k}{k}}\!\!\right)}$ ⁠.

For example, if *n* = −4 and *k* = 7, then *r* = 4 and *f* = 10:

$$
{\displaystyle {\begin{aligned}{\binom {-4}{7}}&={\frac {-10\cdot -9\cdot -8\cdot -7\cdot -6\cdot -5\cdot -4}{1\cdot 2\cdot 3\cdot 4\cdot 5\cdot 6\cdot 7}}\\&=(-1)^{7}\;{\frac {4\cdot 5\cdot 6\cdot 7\cdot 8\cdot 9\cdot 10}{1\cdot 2\cdot 3\cdot 4\cdot 5\cdot 6\cdot 7}}\\&=\left(\!\!{\binom {-7}{7}}\!\!\right)\left(\!\!{\binom {4}{7}}\!\!\right)={\binom {-1}{7}}{\binom {10}{7}}.\end{aligned}}}
$$

### Two real or complex valued arguments

The binomial coefficient is generalized to two real or complex valued arguments using the [gamma function](https://en.wikipedia.org/wiki/Gamma_function "Gamma function") or [beta function](https://en.wikipedia.org/wiki/Beta_function "Beta function") via

$$
{\displaystyle {\binom {x}{y}}={\frac {\Gamma (x+1)}{\Gamma (y+1)\Gamma (x-y+1)}}={\frac {1}{(x+1)\mathrm {B} (y+1,x-y+1)}}.}
$$

 This definition inherits these following additional properties from ⁠ ${\displaystyle \Gamma }$ ⁠:

$$
{\displaystyle {\binom {x}{y}}={\frac {\sin(y\pi )}{\sin(x\pi )}}{\binom {-y-1}{-x-1}}={\frac {\sin((x-y)\pi )}{\sin(x\pi )}}{\binom {y-x-1}{y}};}
$$

 moreover,

$$
{\displaystyle {\binom {x}{y}}\cdot {\binom {y}{x}}={\frac {\sin((x-y)\pi )}{(x-y)\pi }}.}
$$

The resulting function has been little-studied, apparently first being graphed in ([Fowler 1996](#CITEREFFowler1996)). Notably, many binomial identities fail: ${\textstyle {\binom {n}{m}}={\binom {n}{n-m}}}$ but ${\textstyle {\binom {-n}{m}}\neq {\binom {-n}{-n-m}}}$ for n positive (so ${\displaystyle -n}$ negative). The behavior is quite complex, and markedly different in various octants (that is, with respect to the x and y axes and the line ⁠ ${\displaystyle y=x}$ ⁠), with the behavior for negative x having singularities at negative integer values and a checkerboard of positive and negative regions:

- in the octant ${\displaystyle 0\leq y\leq x}$ it is a smoothly interpolated form of the usual binomial, with a ridge ("Pascal's ridge").
- in the octant ${\displaystyle 0\leq x\leq y}$ and in the quadrant ${\displaystyle x\geq 0,y\leq 0}$ the function is close to zero.
- in the quadrant ${\displaystyle x\leq 0,y\geq 0}$ the function is alternatingly very large positive and negative on the parallelograms with vertices
	$$
	{\displaystyle (-n,m+1),(-n,m),(-n-1,m-1),(-n-1,m)}
	$$
- in the octant ${\displaystyle 0>x>y}$ the behavior is again alternatingly very large positive and negative, but on a square grid.
- in the octant ${\displaystyle -1>y>x+1}$ it is close to zero, except for near the singularities.

### Generalization to q-series

The binomial coefficient has a [q-analog](https://en.wikipedia.org/wiki/Q-analog "Q-analog") generalization known as the [Gaussian binomial coefficient](https://en.wikipedia.org/wiki/Gaussian_binomial_coefficient "Gaussian binomial coefficient"). These coefficients are polynomials in an [indeterminate](https://en.wikipedia.org/wiki/Indeterminate_(variable) "Indeterminate (variable)") (traditionally denoted q) and have applications to many enumerative problems in combinatorics, such as counting the number of [linear subspaces](https://en.wikipedia.org/wiki/Linear_subspace "Linear subspace") of a [vector space](https://en.wikipedia.org/wiki/Vector_space "Vector space") over a [finite field](https://en.wikipedia.org/wiki/Finite_field "Finite field") and counting the number of subsets of {1, 2,..., *n* } with certain symmetries (an instance of the [cyclic sieving phenomenon](https://en.wikipedia.org/wiki/Cyclic_sieving "Cyclic sieving")).

### Generalization to infinite cardinals

The definition of the binomial coefficient can be generalized to [infinite cardinals](https://en.wikipedia.org/wiki/Cardinal_Number "Cardinal Number") by defining:

$$
{\displaystyle {\binom {\alpha }{\beta }}=\left|\left\{B\subseteq A:\left|B\right|=\beta \right\}\right|}
$$

 where A is some set with [cardinality](https://en.wikipedia.org/wiki/Cardinality "Cardinality") ⁠ ${\displaystyle \alpha }$ ⁠. One can show that the generalized binomial coefficient is well-defined, in the sense that no matter what set we choose to represent the [cardinal number](https://en.wikipedia.org/wiki/Cardinal_number "Cardinal number") ⁠ ${\displaystyle \alpha }$ ⁠, ${\textstyle {\alpha  \choose \beta }}$ will remain the same. For finite cardinals, this definition coincides with the standard definition of the binomial coefficient.

Assuming the [Axiom of Choice](https://en.wikipedia.org/wiki/Axiom_of_Choice "Axiom of Choice"), one can show that ${\textstyle {\binom {\alpha }{\alpha }}=2^{\alpha }}$ for any infinite cardinal ⁠ ${\displaystyle \alpha }$ ⁠.

[^1]: [Higham (1998)](#CITEREFHigham1998)

[^2]: [Lilavati](https://en.wikipedia.org/wiki/Lilavati "Lilavati") Section 6, Chapter 4 (see [Knuth (1997)](#CITEREFKnuth1997)).

[^3]: [Uspensky 1937](#CITEREFUspensky1937), p. 18

[^4]: See ([Graham, Knuth & Patashnik 1994](#CITEREFGrahamKnuthPatashnik1994)), which also defines ${\displaystyle {\tbinom {n}{k}}=0}$ for ⁠ ${\displaystyle k<0}$ ⁠. Alternative generalizations, such as to [two real or complex valued arguments](#Two_real_or_complex_valued_arguments) using the [Gamma function](https://en.wikipedia.org/wiki/Gamma_function "Gamma function") assign nonzero values to ${\displaystyle {\tbinom {n}{k}}}$ for ⁠ ${\displaystyle k<0}$ ⁠, but this causes most binomial coefficient identities to fail, and thus is not widely used by the majority of definitions. One such choice of nonzero values leads to the aesthetically pleasing "Pascal windmill" in Hilton, Holton and Pedersen, *Mathematical reflections: in a room with many mirrors*, Springer, 1997, but causes even [Pascal's identity](https://en.wikipedia.org/wiki/Pascal's_identity "Pascal's identity") to fail (at the origin).

[^5]: When ${\displaystyle \alpha =n}$ is a nonnegative integer, ${\displaystyle \textstyle {\binom {n}{k}}=0}$ for ${\displaystyle k>n}$ because the ⁠ ${\displaystyle (k=n+1)}$ ⁠-th factor of the numerator is ⁠ ${\displaystyle n-(n+1)+1=0}$ ⁠. Thus, the ⁠ ${\displaystyle k}$ ⁠-th term is a [zero product](https://en.wikipedia.org/wiki/Zero-product_property "Zero-product property") for all ⁠ ${\displaystyle k\geq n+1}$ ⁠.

[^6]: Muir, Thomas (1902). ["Note on Selected Combinations"](https://books.google.com/books?id=EN8vAAAAIAAJ&pg=GBS.PA102). *Proceedings of the Royal Society of Edinburgh*.

[^7]: This can be seen as a discrete analog of [Taylor's theorem](https://en.wikipedia.org/wiki/Taylor's_theorem "Taylor's theorem"). It is closely related to [Newton's polynomial](https://en.wikipedia.org/wiki/Newton's_polynomial "Newton's polynomial"). Alternating sums of this form may be expressed as the [Nörlund–Rice integral](https://en.wikipedia.org/wiki/N%C3%B6rlund%E2%80%93Rice_integral "Nörlund–Rice integral").

[^8]: [Gradshteyn & Ryzhik (2014](#CITEREFGradshteynRyzhik2014), pp. 3–4).

[^9]: Boardman, Michael (2004), "The Egg-Drop Numbers", *[Mathematics Magazine](https://en.wikipedia.org/wiki/Mathematics_Magazine "Mathematics Magazine")*, **77** (5): 368–372, [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.2307/3219201](https://doi.org/10.2307%2F3219201), [JSTOR](https://en.wikipedia.org/wiki/JSTOR_(identifier) "JSTOR (identifier)") [3219201](https://www.jstor.org/stable/3219201), [MR](https://en.wikipedia.org/wiki/MR_(identifier) "MR (identifier)") [1573776](https://mathscinet.ams.org/mathscinet-getitem?mr=1573776), it is well known that there is no closed form (that is, direct formula) for the partial sum of binomial coefficients.

[^10]: see induction developed in eq (7) p. 1389 in Aupetit, Michael (2009), "Nearly homogeneous multi-partitioning with a deterministic generator", *[Neurocomputing](https://en.wikipedia.org/wiki/Neurocomputing_(journal) "Neurocomputing (journal)")*, **72** (7–9): 1379–1389, [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1016/j.neucom.2008.12.024](https://doi.org/10.1016%2Fj.neucom.2008.12.024), [ISSN](https://en.wikipedia.org/wiki/ISSN_(identifier) "ISSN (identifier)") [0925-2312](https://search.worldcat.org/issn/0925-2312).

[^11]: Ruiz, Sebastian (1996). "An Algebraic Identity Leading to Wilson's Theorem". *The Mathematical Gazette*. **80** (489): 579–582. [arXiv](https://en.wikipedia.org/wiki/ArXiv_(identifier) "ArXiv (identifier)"):[math/0406086](https://arxiv.org/abs/math/0406086). [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.2307/3618534](https://doi.org/10.2307%2F3618534). [JSTOR](https://en.wikipedia.org/wiki/JSTOR_(identifier) "JSTOR (identifier)") [3618534](https://www.jstor.org/stable/3618534). [S2CID](https://en.wikipedia.org/wiki/S2CID_(identifier) "S2CID (identifier)") [125556648](https://api.semanticscholar.org/CorpusID:125556648).

[^12]: [Benjamin & Quinn 2003](#CITEREFBenjaminQuinn2003), pp. 4−5

[^13]: [David Singmaster](https://en.wikipedia.org/wiki/David_Singmaster "David Singmaster") (1974)

[^14]: Farhi, Bakir (2007). "Nontrivial lower bounds for the least common multiple of some finite sequence of integers". *Journal of Number Theory*. **125** (2): 393–411. [arXiv](https://en.wikipedia.org/wiki/ArXiv_(identifier) "ArXiv (identifier)"):[0803.0290](https://arxiv.org/abs/0803.0290). [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1016/j.jnt.2006.10.017](https://doi.org/10.1016%2Fj.jnt.2006.10.017). [S2CID](https://en.wikipedia.org/wiki/S2CID_(identifier) "S2CID (identifier)") [115167580](https://api.semanticscholar.org/CorpusID:115167580).

[^15]: Thomas M. Cover; Joy A. Thomas (18 July 2006). *Elements of Information Theory*. Hoboken, New Jersey: Wiley. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [0-471-24195-4](https://en.wikipedia.org/wiki/Special:BookSources/0-471-24195-4 "Special:BookSources/0-471-24195-4").

[^16]: F. J. MacWilliams; N. J. A. Sloane (1981). *The Theory of Error-Correcting Codes*. Vol. 16 (3rd ed.). North-Holland. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [0-444-85009-0](https://en.wikipedia.org/wiki/Special:BookSources/0-444-85009-0 "Special:BookSources/0-444-85009-0").

[^17]: [Spencer, Joel](https://en.wikipedia.org/wiki/Joel_Spencer "Joel Spencer"); Florescu, Laura (2014). *Asymptopia*. Student mathematical library. Vol. 71. [AMS](https://en.wikipedia.org/wiki/American_Mathematical_Society "American Mathematical Society"). p. 66. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-1-4704-0904-3](https://en.wikipedia.org/wiki/Special:BookSources/978-1-4704-0904-3 "Special:BookSources/978-1-4704-0904-3"). [OCLC](https://en.wikipedia.org/wiki/OCLC_(identifier) "OCLC (identifier)") [865574788](https://search.worldcat.org/oclc/865574788).

[^18]: [Spencer, Joel](https://en.wikipedia.org/wiki/Joel_Spencer "Joel Spencer"); Florescu, Laura (2014). *Asymptopia*. Student mathematical library. Vol. 71. [AMS](https://en.wikipedia.org/wiki/American_Mathematical_Society "American Mathematical Society"). p. 59. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-1-4704-0904-3](https://en.wikipedia.org/wiki/Special:BookSources/978-1-4704-0904-3 "Special:BookSources/978-1-4704-0904-3"). [OCLC](https://en.wikipedia.org/wiki/OCLC_(identifier) "OCLC (identifier)") [865574788](https://search.worldcat.org/oclc/865574788).

[^19]: see e.g. [Ash (1990](#CITEREFAsh1990), p. 121) or [Flum & Grohe (2006](#CITEREFFlumGrohe2006), p. 427).

[^20]: Munarini, Emanuele (2011), ["Riordan matrices and sums of harmonic numbers"](http://www.doiserbia.nb.rs/img/doi/1452-8630/2011/1452-86301100014M.pdf) (PDF), *Applicable Analysis and Discrete Mathematics*, **5** (2): 176–200, [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.2298/AADM110609014M](https://doi.org/10.2298%2FAADM110609014M), [MR](https://en.wikipedia.org/wiki/MR_(identifier) "MR (identifier)") [2867317](https://mathscinet.ams.org/mathscinet-getitem?mr=2867317).
{% endraw %}
