---
title: "Combination"
source: "https://en.wikipedia.org/wiki/Combination"
author:
  - "[[Wikipedia]]"
published: 2001-07-27
created: 2026-08-07
description:
tags:
  - "clippings"
---
{% raw %}

[[combination]] More formally, a *k*-combination of a set *S* is a subset of *k* distinct elements of *S*. So, two combinations are identical [if and only if](https://en.wikipedia.org/wiki/If_and_only_if "If and only if") each combination has the same members. (The arrangement of the members in each set does not matter.) [[combination]] This formula can be derived from the fact that each *k* -combination of a set *S* of *n* members has ${\displaystyle k!}$ permutations so ${\displaystyle P_{k}^{n}=C_{k}^{n}\times k!}$ or ${\displaystyle C_{k}^{n}=P_{k}^{n}/k!}$.[^1] The set of all *k* -combinations of a set *S* is often denoted by ${\displaystyle \textstyle {\binom {S}{k}}}$.

A combination is a selection of *n* things taken *k* at a time *without repetition*. To refer to combinations in which repetition is allowed, the terms *k* -combination with repetition, *k* - [multiset](https://en.wikipedia.org/wiki/Multiset "Multiset"),[^2] or *k* -selection,[^3] are often used.[^4] If, in the above example, it were possible to have two of any one kind of fruit there would be 3 more 2-selections: one with two apples, one with two oranges, and one with two pears.

Although the set of three fruits was small enough to write a complete list of combinations, this becomes impractical as the size of the set increases. For example, a [poker hand](https://en.wikipedia.org/wiki/Hand_(poker) "Hand (poker)") can be described as a 5-combination (*k* = 5) of cards from a 52 card deck (*n* = 52). The 5 cards of the hand are all distinct, and the order of cards in the hand does not matter. There are 2,598,960 such combinations, and the chance of drawing any one hand at random is 1 / 2,598,960.

## Number of k-combinations

![](https://upload.wikimedia.org/wikipedia/commons/thumb/6/65/Combinations_without_repetition%3B_5_choose_3.svg/250px-Combinations_without_repetition%3B_5_choose_3.svg.png)

3-element subsets of a 5-element set

The number of *k* -combinations from a given set *S* of *n* elements is often denoted in elementary combinatorics texts by ${\displaystyle C(n,k)}$, or by a variation such as ${\displaystyle C_{k}^{n}}$, ${\displaystyle {}_{n}C_{k}}$, ${\displaystyle {}^{n}C_{k}}$, ${\displaystyle C_{n,k}}$ or even ${\displaystyle C_{n}^{k}}$.[^5] The same number however occurs in many other mathematical contexts, where it is denoted by ${\displaystyle {\tbinom {n}{k}}}$ (often read as " *n* choose *k* "); notably it occurs as a coefficient in the [binomial formula](https://en.wikipedia.org/wiki/Binomial_formula "Binomial formula"), hence its name binomial coefficient. One can define ${\displaystyle {\tbinom {n}{k}}}$ for all [natural numbers](https://en.wikipedia.org/wiki/Natural_number "Natural number") *k* at once by the relation

$$
{\displaystyle (1+X)^{n}=\sum _{k\geq 0}{\binom {n}{k}}X^{k},}
$$

from which it is clear that

$$
{\displaystyle {\binom {n}{0}}={\binom {n}{n}}=1,}
$$

and further

$$
{\displaystyle {\binom {n}{k}}=0}
$$

for ${\displaystyle k>n}$.

To see that these coefficients count *k* -combinations from *S*, one can first consider a collection of *n* distinct variables *X* <sub><i>s</i></sub> labeled by the elements *s* of *S*, and expand the [product](https://en.wikipedia.org/wiki/Multiplication "Multiplication") over all elements of *S*:

$$
{\displaystyle \prod _{s\in S}(1+X_{s});}
$$

it has 2 <sup><i>n</i></sup> distinct terms corresponding to all the subsets of *S*, each subset giving the product of the corresponding variables *X* <sub><i>s</i></sub>. Now setting all of the *X* <sub><i>s</i></sub> equal to the unlabeled variable *X*, so that the product becomes (1 + *X*) <sup><i>n</i></sup>, the term for each *k* -combination from *S* becomes *X* <sup><i>k</i></sup>, so that the coefficient of that power in the result equals the number of such *k* -combinations.

Binomial coefficients can be computed explicitly in various ways. To get all of them for the expansions up to (1 + *X*) <sup><i>n</i></sup>, one can use (in addition to the basic cases already given) the recursion relation

$$
{\displaystyle {\binom {n}{k}}={\binom {n-1}{k-1}}+{\binom {n-1}{k}},}
$$

for 0 < *k* < *n*, which follows from (1 + *X*) <sup><i>n</i></sup> = (1 + *X*) <sup><i>n</i> − 1</sup> (1 + *X*); this leads to the construction of [Pascal's triangle](https://en.wikipedia.org/wiki/Pascal's_triangle "Pascal's triangle").

For determining an individual binomial coefficient, it is more practical to use the formula

$$
{\displaystyle {\binom {n}{k}}={\frac {n(n-1)(n-2)\cdots (n-k+1)}{k!}}.}
$$

The [numerator](https://en.wikipedia.org/wiki/Numerator "Numerator") gives the number of [*k* -permutations](https://en.wikipedia.org/wiki/Permutation#k-permutations_of_n "Permutation") of *n*, i.e., of sequences of *k* distinct elements of *S*, while the [denominator](https://en.wikipedia.org/wiki/Denominator "Denominator") gives the number of such *k* -permutations that give the same *k* -combination when the order is ignored.

When *k* exceeds *n* /2, the above formula contains factors common to the numerator and the denominator, and canceling them out gives the relation

$$
{\displaystyle {\binom {n}{k}}={\binom {n}{n-k}},}
$$

for 0 ≤ *k* ≤ *n*. This expresses a symmetry that is evident from the binomial formula, and can also be understood in terms of *k* -combinations by taking the [complement](https://en.wikipedia.org/wiki/Complement_(set_theory) "Complement (set theory)") of such a combination, which is an (*n* − *k*)-combination.

Finally there is a formula which exhibits this symmetry directly, and has the merit of being easy to remember:

$$
{\displaystyle {\binom {n}{k}}={\frac {n!}{k!(n-k)!}},}
$$

where *n*! denotes the [factorial](https://en.wikipedia.org/wiki/Factorial "Factorial") of *n*. It is obtained from the previous formula by multiplying denominator and numerator by (*n* − *k*)!, so it is certainly computationally less efficient than that formula.

The last formula can be understood directly, by considering the *n*! permutations of all the elements of *S*. Each such permutation gives a *k* -combination by selecting its first *k* elements. There are many duplicate selections: any combined permutation of the first *k* elements among each other, and of the final (*n* − *k*) elements among each other produces the same combination; this explains the division in the formula.

From the above formulas follow relations between adjacent numbers in Pascal's triangle in all three directions:

$$
{\displaystyle {\binom {n}{k}}={\begin{cases}\displaystyle {\binom {n}{k-1}}{\frac {n-k+1}{k}}&\quad {\text{if }}k>0\\\displaystyle {\binom {n-1}{k}}{\frac {n}{n-k}}&\quad {\text{if }}k<n\\\displaystyle {\binom {n-1}{k-1}}{\frac {n}{k}}&\quad {\text{if }}n,k>0\end{cases}}.}
$$

Together with the basic cases ${\displaystyle {\tbinom {n}{0}}=1={\tbinom {n}{n}}}$, these allow successive computation of respectively all numbers of combinations from the same set (a row in Pascal's triangle), of *k* -combinations of sets of growing sizes, and of combinations with a complement of fixed size *n* − *k*.

### Example of counting combinations

As a specific example, one can compute the number of five-card hands possible from a standard fifty-two card deck as:[^6]

$$
{\displaystyle {\binom {52}{5}}={\frac {52\times 51\times 50\times 49\times 48}{5\times 4\times 3\times 2\times 1}}={\frac {311{,}875{,}200}{120}}=2{,}598{,}960.}
$$

Alternatively, one may use the formula in terms of factorials and cancel the factors in the numerator against parts of the factors in the denominator, after which only multiplication of the remaining factors is required:

$$
{\displaystyle {\begin{alignedat}{2}{\binom {52}{5}}&={\frac {52!}{5!47!}}\\[5pt]&={\frac {52\times 51\times 50\times 49\times 48\times {\cancel {47!}}}{5\times 4\times 3\times 2\times {\cancel {1}}\times {\cancel {47!}}}}\\[5pt]&={\frac {52\times 51\times 50\times 49\times 48}{5\times 4\times 3\times 2}}\\[5pt]&={\frac {(26\times {\cancel {2}})\times (17\times {\cancel {3}})\times (10\times {\cancel {5}})\times 49\times (12\times {\cancel {4}})}{{\cancel {5}}\times {\cancel {4}}\times {\cancel {3}}\times {\cancel {2}}}}\\[5pt]&={26\times 17\times 10\times 49\times 12}\\[5pt]&=2{,}598{,}960.\end{alignedat}}}
$$

Another alternative computation, equivalent to the first, is based on writing

$$
{\displaystyle {\binom {n}{k}}={\frac {(n-0)}{1}}\times {\frac {(n-1)}{2}}\times {\frac {(n-2)}{3}}\times \cdots \times {\frac {(n-(k-1))}{k}},}
$$

which gives

$$
{\displaystyle {\binom {52}{5}}={\frac {52}{1}}\times {\frac {51}{2}}\times {\frac {50}{3}}\times {\frac {49}{4}}\times {\frac {48}{5}}=2{,}598{,}960.}
$$

When evaluated in the following order, 52 ÷ 1 × 51 ÷ 2 × 50 ÷ 3 × 49 ÷ 4 × 48 ÷ 5, this can be computed using only [integer](https://en.wikipedia.org/wiki/Integer "Integer") arithmetic. The reason is that when each division occurs, the intermediate result that is produced is itself a binomial coefficient, so no remainders ever occur.

Using the symmetric formula in terms of factorials without performing simplifications gives a rather extensive calculation:

$$
{\displaystyle {\begin{aligned}{\binom {52}{5}}&={\frac {n!}{k!(n-k)!}}={\frac {52!}{5!(52-5)!}}={\frac {52!}{5!47!}}\\[6pt]&={\tfrac {80,658,175,170,943,878,571,660,636,856,403,766,975,289,505,440,883,277,824,000,000,000,000}{120\times 258,623,241,511,168,180,642,964,355,153,611,979,969,197,632,389,120,000,000,000}}\\[6pt]&=2{,}598{,}960.\end{aligned}}}
$$

### Enumerating k-combinations

One can [enumerate](https://en.wikipedia.org/wiki/Enumeration "Enumeration") all *k* -combinations of a given set *S* of *n* elements in some fixed order, which establishes a [bijection](https://en.wikipedia.org/wiki/Bijection "Bijection") from an interval of ${\displaystyle {\tbinom {n}{k}}}$ integers with the set of those *k* -combinations. Assuming *S* is itself ordered, for instance *S* = { 1, 2,..., *n* }, there are two natural possibilities for ordering its *k* -combinations: by comparing their smallest elements first (as in the illustrations above) or by comparing their largest elements first. The latter option has the advantage that adding a new largest element to *S* will not change the initial part of the enumeration, but just add the new *k* -combinations of the larger set after the previous ones. Repeating this process, the enumeration can be extended indefinitely with *k* -combinations of ever larger sets. If moreover the intervals of the integers are taken to start at 0, then the *k* -combination at a given place *i* in the enumeration can be computed easily from *i*, and the bijection so obtained is known as the [combinatorial number system](https://en.wikipedia.org/wiki/Combinatorial_number_system "Combinatorial number system"). It is also known as "rank"/"ranking" and "unranking" in [computational mathematics](https://en.wikipedia.org/wiki/Computational_mathematics "Computational mathematics").[^7] [^8]

There are many ways to enumerate *k* combinations. One way is to track *k* index numbers of the elements selected, starting with {0.. *k* −1} (zero-based) or {1.. *k* } (one-based) as the first allowed *k* -combination. Then, repeatedly move to the next allowed *k* -combination by incrementing the smallest index number for which this would not create two equal index numbers, at the same time resetting all smaller index numbers to their initial values.

## Number of combinations with repetition

A *k* - **combination with repetitions**, or *k* - **multicombination**, or **[multisubset](https://en.wikipedia.org/wiki/Multiset "Multiset")** of size *k* from a set *S* of size *n* is given by a set of *k* not necessarily distinct elements of *S*, where order is not taken into account: two sequences define the same multiset if one can be obtained from the other by permuting the terms. In other words, it is a sample of *k* elements from a set of *n* elements allowing for duplicates (i.e., with replacement) but disregarding different orderings (e.g. {2,1,2} = {1,2,2}). Associate an index to each element of *S* and think of the elements of *S* as *types* of objects, then we can let ${\displaystyle x_{i}}$ denote the number of elements of type *i* in a multisubset. The number of multisubsets of size *k* is then the number of nonnegative integer (so allowing zero) solutions of the [Diophantine equation](https://en.wikipedia.org/wiki/Diophantine_equation "Diophantine equation"):[^9]

$$
{\displaystyle x_{1}+x_{2}+\ldots +x_{n}=k.}
$$

If *S* has *n* elements, the number of such *k* -multisubsets is denoted by

$$
{\displaystyle \left(\!\!{\binom {n}{k}}\!\!\right),}
$$

a notation that is analogous to the [binomial coefficient](https://en.wikipedia.org/wiki/Binomial_coefficient "Binomial coefficient") which counts *k* -subsets. This expression, *n* multichoose *k*,[^10] can also be given in terms of binomial coefficients:

$$
{\displaystyle \left(\!\!{\binom {n}{k}}\!\!\right)={\binom {n+k-1}{k}}.}
$$

This relationship can be easily proved using a representation known as [stars and bars](https://en.wikipedia.org/wiki/Stars_and_bars_(combinatorics) "Stars and bars (combinatorics)").[^11]

Proof

A solution of the above Diophantine equation can be represented by ${\displaystyle x_{1}}$ *stars*, a separator (a *bar*), then ${\displaystyle x_{2}}$ more stars, another separator, and so on. The total number of stars in this representation is *k* and the number of bars is *n* - 1 (since a separation into n parts needs n-1 separators). Thus, a string of *k* + *n* - 1 (or *n* + *k* - 1) symbols (stars and bars) corresponds to a solution if there are *k* stars in the string. Any solution can be represented by choosing *k* out of *k* + *n* − 1 positions to place stars and filling the remaining positions with bars. For example, the solution ${\displaystyle x_{1}=3,x_{2}=2,x_{3}=0,x_{4}=5}$ of the equation ${\displaystyle x_{1}+x_{2}+x_{3}+x_{4}=10}$ (*n* = 4 and *k* = 10) can be represented by [^12]

$$
{\displaystyle \bigstar \bigstar \bigstar |\bigstar \bigstar ||\bigstar \bigstar \bigstar \bigstar \bigstar .}
$$

The number of such strings is the number of ways to place 10 stars in 13 positions, ${\textstyle {\binom {13}{10}}={\binom {13}{3}}=286,}$ which is the number of 10-multisubsets of a set with 4 elements.

![](https://upload.wikimedia.org/wikipedia/commons/thumb/6/62/Combinations_with_repetition%3B_5_multichoose_3.svg/500px-Combinations_with_repetition%3B_5_multichoose_3.svg.png)

Bijection between 3-subsets of a 7-set (left) and 3-multisets with elements from a 5-set (right). This illustrates that {\\textstyle {\\binom {7}{3}}=\\left(\\!\\!{\\binom {5}{3}}\\!\\!\\right)}.

As with binomial coefficients, there are several relationships between these multichoose expressions. For example, for ${\displaystyle n\geq 1,k\geq 0}$,

$$
{\displaystyle \left(\!\!{\binom {n}{k}}\!\!\right)=\left(\!\!{\binom {k+1}{n-1}}\!\!\right).}
$$

 This identity follows from interchanging the stars and bars in the above representation.[^13]

### Example of counting multisubsets

For example, if you have four types of donuts (*n* = 4) on a menu to choose from and you want three donuts (*k* = 3), the number of ways to choose the donuts with repetition can be calculated as

$$
{\displaystyle \left(\!\!{\binom {4}{3}}\!\!\right)={\binom {4+3-1}{3}}={\binom {6}{3}}={\frac {6\times 5\times 4}{3\times 2\times 1}}=20.}
$$

This result can be verified by listing all the 3-multisubsets of the set *S* = {1,2,3,4}. This is displayed in the following table.[^14] The second column lists the donuts you actually chose, the third column shows the nonnegative integer solutions ${\displaystyle [x_{1},x_{2},x_{3},x_{4}]}$ of the equation ${\displaystyle x_{1}+x_{2}+x_{3}+x_{4}=3}$ and the last column gives the stars and bars representation of the solutions.[^15]

| No. | 3-multiset | Eq. solution | Stars and bars |
| --- | --- | --- | --- |
| 1 | {1,1,1} | \[3,0,0,0\] | ${\displaystyle \bigstar \bigstar \bigstar \|\|\|}$ |
| 2 | {1,1,2} | \[2,1,0,0\] | ${\displaystyle \bigstar \bigstar \|\bigstar \|\|}$ |
| 3 | {1,1,3} | \[2,0,1,0\] | ${\displaystyle \bigstar \bigstar \|\|\bigstar \|}$ |
| 4 | {1,1,4} | \[2,0,0,1\] | ${\displaystyle \bigstar \bigstar \|\|\|\bigstar }$ |
| 5 | {1,2,2} | \[1,2,0,0\] | ${\displaystyle \bigstar \|\bigstar \bigstar \|\|}$ |
| 6 | {1,2,3} | \[1,1,1,0\] | ${\displaystyle \bigstar \|\bigstar \|\bigstar \|}$ |
| 7 | {1,2,4} | \[1,1,0,1\] | ${\displaystyle \bigstar \|\bigstar \|\|\bigstar }$ |
| 8 | {1,3,3} | \[1,0,2,0\] | ${\displaystyle \bigstar \|\|\bigstar \bigstar \|}$ |
| 9 | {1,3,4} | \[1,0,1,1\] | ${\displaystyle \bigstar \|\|\bigstar \|\bigstar }$ |
| 10 | {1,4,4} | \[1,0,0,2\] | ${\displaystyle \bigstar \|\|\|\bigstar \bigstar }$ |
| 11 | {2,2,2} | \[0,3,0,0\] | ${\displaystyle \|\bigstar \bigstar \bigstar \|\|}$ |
| 12 | {2,2,3} | \[0,2,1,0\] | ${\displaystyle \|\bigstar \bigstar \|\bigstar \|}$ |
| 13 | {2,2,4} | \[0,2,0,1\] | ${\displaystyle \|\bigstar \bigstar \|\|\bigstar }$ |
| 14 | {2,3,3} | \[0,1,2,0\] | ${\displaystyle \|\bigstar \|\bigstar \bigstar \|}$ |
| 15 | {2,3,4} | \[0,1,1,1\] | ${\displaystyle \|\bigstar \|\bigstar \|\bigstar }$ |
| 16 | {2,4,4} | \[0,1,0,2\] | ${\displaystyle \|\bigstar \|\|\bigstar \bigstar }$ |
| 17 | {3,3,3} | \[0,0,3,0\] | ${\displaystyle \|\|\bigstar \bigstar \bigstar \|}$ |
| 18 | {3,3,4} | \[0,0,2,1\] | ${\displaystyle \|\|\bigstar \bigstar \|\bigstar }$ |
| 19 | {3,4,4} | \[0,0,1,2\] | ${\displaystyle \|\|\bigstar \|\bigstar \bigstar }$ |
| 20 | {4,4,4} | \[0,0,0,3\] | ${\displaystyle \|\|\|\bigstar \bigstar \bigstar }$ |

## Number of k-combinations for all k

The number of *k* -combinations for all *k* is the number of subsets of a set of *n* elements. There are several ways to see that this number is 2 <sup><i>n</i></sup>. In terms of combinations, ${\textstyle \sum _{0\leq {k}\leq {n}}{\binom {n}{k}}=2^{n}}$, which is the sum of the *n* th row (counting from 0) of the [binomial coefficients](https://en.wikipedia.org/wiki/Binomial_coefficient#Sum_of_coefficients_row "Binomial coefficient") in [Pascal's triangle](https://en.wikipedia.org/wiki/Pascal's_triangle "Pascal's triangle"). These combinations (subsets) are enumerated by the 1 digits of the set of [base 2](https://en.wikipedia.org/wiki/Base_2 "Base 2") numbers counting from 0 to 2 <sup><i>n</i></sup> − 1, where each digit position is an item from the set of *n*.

Given 3 cards numbered 1 to 3, there are 8 distinct combinations ([subsets](https://en.wikipedia.org/wiki/Subsets "Subsets")), including the [empty set](https://en.wikipedia.org/wiki/Empty_set "Empty set"):

$$
{\displaystyle |\{\{\};\{1\};\{2\};\{1,2\};\{3\};\{1,3\};\{2,3\};\{1,2,3\}\}|=2^{3}=8}
$$

Representing these subsets (in the same order) as base 2 numerals:

- 0 – 000
- 1 – 001
- 2 – 010
- 3 – 011
- 4 – 100
- 5 – 101
- 6 – 110
- 7 – 111

## Probability: sampling a random combination

There are various [algorithms](https://en.wikipedia.org/wiki/Algorithms "Algorithms") to pick out a random combination from a given set or list. [Rejection sampling](https://en.wikipedia.org/wiki/Rejection_sampling "Rejection sampling") is extremely slow for large sample sizes. One way to select a *k* -combination efficiently from a population of size *n* is to iterate across each element of the population, and at each step pick that element with a dynamically changing probability of ${\textstyle {\frac {k-\#{\text{samples chosen}}}{n-\#{\text{samples visited}}}}}$ (see [Reservoir sampling](https://en.wikipedia.org/wiki/Reservoir_sampling "Reservoir sampling")). Another is to pick a random non-negative integer less than ${\displaystyle \textstyle {\binom {n}{k}}}$ and convert it into a combination using the [combinatorial number system](https://en.wikipedia.org/wiki/Combinatorial_number_system "Combinatorial number system").

## Number of ways to put objects into bins

A combination can also be thought of as a selection of *two* sets of items: those that go into the chosen bin and those that go into the unchosen bin. This can be generalized to any number of bins with the constraint that every item must go to exactly one bin. The number of ways to put objects into bins is given by the [multinomial coefficient](https://en.wikipedia.org/wiki/Multinomial_theorem#Ways_to_put_objects_into_bins "Multinomial theorem")

$$
{\displaystyle {\binom {n}{k_{1},k_{2},\ldots ,k_{m}}}={\frac {n!}{k_{1}!\,k_{2}!\cdots k_{m}!}},}
$$

where *n* is the number of items, *m* is the number of bins, and ${\displaystyle k_{i}}$ is the number of items that go into bin *i*.

One way to see why this equation holds is to first number the objects arbitrarily from *1* to *n* and put the objects with numbers ${\displaystyle 1,2,\ldots ,k_{1}}$ into the first bin in order, the objects with numbers ${\displaystyle k_{1}+1,k_{1}+2,\ldots ,k_{1}+k_{2}}$ into the second bin in order, and so on. There are ${\displaystyle n!}$ distinct numberings, but many of them are equivalent, because only the set of items in a bin matters, not their order in it. Every combined permutation of each bins' contents produces an equivalent way of putting items into bins. As a result, every [equivalence class](https://en.wikipedia.org/wiki/Equivalence_class "Equivalence class") consists of ${\displaystyle k_{1}!\,k_{2}!\cdots k_{m}!}$ distinct numberings, and the number of equivalence classes is ${\displaystyle \textstyle {\frac {n!}{k_{1}!\,k_{2}!\cdots k_{m}!}}}$.

The binomial coefficient is the special case where *k* items go into the chosen bin and the remaining ${\displaystyle n-k}$ items go into the unchosen bin:

$$
{\displaystyle {\binom {n}{k}}={\binom {n}{k,n-k}}={\frac {n!}{k!(n-k)!}}.}
$$

[^1]: Reichl, Linda E. (2016). "2.2. Counting Microscopic States". *A Modern Course in Statistical Physics*. WILEY-VCH. p. 30. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-3-527-69048-0](https://en.wikipedia.org/wiki/Special:BookSources/978-3-527-69048-0 "Special:BookSources/978-3-527-69048-0").

[^2]: [Mazur 2010](#CITEREFMazur2010), p. 10

[^3]: [Ryser 1963](#CITEREFRyser1963), p. 7 also referred to as an *unordered selection*.

[^4]: When the term *combination* is used to refer to either situation (as in ([Brualdi 2010](#CITEREFBrualdi2010))) care must be taken to clarify whether sets or multisets are being discussed.

[^5]: [Uspensky 1937](#CITEREFUspensky1937), p. 18

[^6]: [Mazur 2010](#CITEREFMazur2010), p. 21

[^7]: Lucia Moura. ["Generating Elementary Combinatorial Objects"](http://www.site.uottawa.ca/~lucia/courses/5165-09/GenCombObj.pdf) (PDF). *Site.uottawa.ca*. [Archived](https://ghostarchive.org/archive/20221009/http://www.site.uottawa.ca/~lucia/courses/5165-09/GenCombObj.pdf) (PDF) from the original on 9 October 2022. Retrieved 10 April 2017.

[^8]: ["Subsets - Combinatorics"](https://doc.sagemath.org/html/en/reference/combinat/sage/combinat/subset.html). *Sagemath.org*. Retrieved 10 April 2017.

[^9]: [Brualdi 2010](#CITEREFBrualdi2010), p. 52

[^10]: [Benjamin & Quinn 2003](#CITEREFBenjaminQuinn2003), p. 70

[^11]: In the article [Stars and bars (combinatorics)](https://en.wikipedia.org/wiki/Stars_and_bars_(combinatorics) "Stars and bars (combinatorics)") the roles of n and k are reversed.

[^12]: [Benjamin & Quinn 2003](#CITEREFBenjaminQuinn2003), pp. 71 –72

[^13]: [Benjamin & Quinn 2003](#CITEREFBenjaminQuinn2003), p. 72 (identity 145)

[^14]: [Benjamin & Quinn 2003](#CITEREFBenjaminQuinn2003), p. 71

[^15]: [Mazur 2010](#CITEREFMazur2010), p. 10 where the stars and bars are written as binary numbers, with stars = 0 and bars = 1.
{% endraw %}
