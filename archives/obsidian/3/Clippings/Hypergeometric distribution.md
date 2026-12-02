---
title: "Hypergeometric distribution"
source: "https://en.wikipedia.org/wiki/Hypergeometric_distribution"
author:
  - "[[Wikipedia]]"
published: 2003-02-09
created: 2026-08-06
description:
tags:
  - "clippings"
---
{% raw %}

[[hypergeometric distribution]]

## Definitions

### Probability mass function

The following conditions characterize the hypergeometric distribution:

- The result of each draw (the elements of the population being sampled) can be classified into one of [two mutually exclusive categories](https://en.wikipedia.org/wiki/Binary_variable "Binary variable") (e.g. Pass/Fail or Employed/Unemployed).
- The probability of a success changes on each draw, as each draw decreases the population (*[sampling without replacement](https://en.wikipedia.org/wiki/Sampling_without_replacement "Sampling without replacement")* from a finite population).

[[hypergeometric distribution]]

The pmf is positive when ${\displaystyle \max(0,n+K-N)\leq k\leq \min(K,n)}$.

A random variable distributed hypergeometrically with parameters ${\displaystyle N}$, ${\displaystyle K}$ and ${\displaystyle n}$ is written ${\textstyle X\sim \operatorname {Hypergeometric} (N,K,n)}$ and has [probability mass function](https://en.wikipedia.org/wiki/Probability_mass_function "Probability mass function") ${\textstyle p_{X}(k)}$ above.

### Combinatorial identities

As required, we have

$$
{\displaystyle \sum _{0\leq k\leq {\textrm {min}}(n,K)}{{K \choose k}{N-K \choose n-k} \over {N \choose n}}=1,}
$$

which essentially follows from [Vandermonde's identity](https://en.wikipedia.org/wiki/Vandermonde's_identity "Vandermonde's identity") from [combinatorics](https://en.wikipedia.org/wiki/Combinatorics "Combinatorics").

Also note that

${\displaystyle {{K \choose k}{N-K \choose n-k} \over {N \choose n}}={{{n \choose k}{{N-n} \choose {K-k}}} \over {N \choose K}};}$

This identity can be shown by expressing the binomial coefficients in terms of factorials and rearranging the latter. Additionally, it follows from the symmetry of the problem, described in two different but interchangeable ways.

For example, consider two rounds of drawing without replacement. In the first round, ${\displaystyle K}$ out of ${\displaystyle N}$ neutral marbles are drawn from an urn without replacement and coloured green. Then the colored marbles are put back. In the second round, ${\displaystyle n}$ marbles are drawn without replacement and colored red. Then, the number of marbles with both colors on them (that is, the number of marbles that have been drawn twice) has the hypergeometric distribution. The symmetry in ${\displaystyle K}$ and ${\displaystyle n}$ stems from the fact that the two rounds are independent, and one could have started by drawing ${\displaystyle n}$ balls and colouring them red first.

*Note that we are interested in the probability of ${\displaystyle k}$ successes in ${\displaystyle n}$ draws **without replacement**, since the probability of success on each trial is not the same, as the size of the remaining population changes as we remove each marble. Keep in mind not to confuse with the [binomial distribution](https://en.wikipedia.org/wiki/Binomial_distribution "Binomial distribution"), which describes the probability of ${\displaystyle k}$ successes in ${\displaystyle n}$ draws **with replacement.***

## Properties

[[hypergeometric distribution]]

### Symmetries

Swapping the roles of green and red marbles:

${\displaystyle f(k;N,K,n)=f(n-k;N,N-K,n)}$

Swapping the roles of drawn and not drawn marbles:

${\displaystyle f(k;N,K,n)=f(K-k;N,K,N-n)}$

Swapping the roles of green and drawn marbles:

${\displaystyle f(k;N,K,n)=f(k;N,n,K)}$

These symmetries generate the [dihedral group](https://en.wikipedia.org/wiki/Dihedral_group "Dihedral group") ${\displaystyle D_{4}}$.

### Order of draws

The probability of drawing any set of green and red marbles (the hypergeometric distribution) depends only on the numbers of green and red marbles, not on the order in which they appear; i.e., it is an [exchangeable](https://en.wikipedia.org/wiki/Exchangeable_random_variables "Exchangeable random variables") distribution. As a result, the probability of drawing a green marble in the ${\displaystyle i^{\text{th}}}$ draw is [^3]

${\displaystyle P(G_{i})={\frac {K}{N}}.}$

This is an *ex ante* probability—that is, it is based on not knowing the results of the previous draws.

### Tail bounds

Let ${\displaystyle X\sim \operatorname {Hypergeometric} (N,K,n)}$ and ${\displaystyle p=K/N}$. Then for ${\displaystyle 0<t<K/N}$ we can derive the following bounds:[^4]

${\displaystyle {\begin{aligned}\Pr[X\leq (p-t)n]&\leq e^{-n{\text{D}}(p-t\parallel p)}\leq e^{-2t^{2}n}\\\Pr[X\geq (p+t)n]&\leq e^{-n{\text{D}}(p+t\parallel p)}\leq e^{-2t^{2}n}\\\end{aligned}}\!}$

where

${\displaystyle D(a\parallel b)=a\log {\frac {a}{b}}+(1-a)\log {\frac {1-a}{1-b}}}$

is the [Kullback–Leibler divergence](https://en.wikipedia.org/wiki/Kullback%E2%80%93Leibler_divergence "Kullback–Leibler divergence") and it is used that ${\displaystyle D(a\parallel b)\geq 2(a-b)^{2}}$.[^5]

**Note**: In order to derive the previous bounds, one has to start by observing that ${\displaystyle X={\frac {\sum _{i=1}^{n}Y_{i}}{n}}}$ where ${\displaystyle Y_{i}}$ are *dependent* random variables with a specific distribution ${\displaystyle D}$. Because most of the theorems about bounds in sum of random variables are concerned with *independent* sequences of them, one has to first create a sequence ${\displaystyle Z_{i}}$ of *independent* random variables with the same distribution ${\displaystyle D}$ and apply the theorems on ${\displaystyle X'={\frac {\sum _{i=1}^{n}Z_{i}}{n}}}$. Then, it is proved from Hoeffding [^4] that the results and bounds obtained via this process hold for ${\displaystyle X}$ as well.

If *n* is larger than *N* /2, it can be useful to apply symmetry to "invert" the bounds, which give you the following: [^5] [^6]

${\displaystyle {\begin{aligned}\Pr[X\leq (p-t)n]&\leq e^{-(N-n){\text{D}}(p+{\tfrac {tn}{N-n}}||p)}\leq e^{-2t^{2}n{\tfrac {n}{N-n}}}\\\\\Pr[X\geq (p+t)n]&\leq e^{-(N-n){\text{D}}(p-{\tfrac {tn}{N-n}}||p)}\leq e^{-2t^{2}n{\tfrac {n}{N-n}}}\\\end{aligned}}\!}$

## Statistical Inference

### Hypergeometric test

The **hypergeometric test** uses the hypergeometric distribution to measure the statistical significance of having drawn a sample consisting of a specific number of ${\displaystyle k}$ successes (out of ${\displaystyle n}$ total draws) from a population of size ${\displaystyle N}$ containing ${\displaystyle K}$ successes. In a test for over-representation of successes in the sample, the hypergeometric p-value is calculated as the probability of randomly drawing ${\displaystyle k}$ or more successes from the population in ${\displaystyle n}$ total draws. In a test for under-representation, the p-value is the probability of randomly drawing ${\displaystyle k}$ or fewer successes.

![](https://upload.wikimedia.org/wikipedia/commons/thumb/a/aa/Youngronaldfisher2.JPG/250px-Youngronaldfisher2.JPG)

Biologist and statistician Ronald Fisher

The test based on the hypergeometric distribution (hypergeometric test) is identical to the corresponding one-tailed version of [Fisher's exact test](https://en.wikipedia.org/wiki/Fisher's_exact_test "Fisher's exact test").[^7] Reciprocally, the p-value of a two-sided Fisher's exact test can be calculated as the sum of two appropriate hypergeometric tests (for more information see [^8]).

The test is often used to identify which sub-populations are over- or under-represented in a sample. This test has a wide range of applications. For example, a marketing group could use the test to understand their customer base by testing a set of known customers for over-representation of various demographic subgroups (e.g., women, people under 30).

## Related distributions

Let ${\displaystyle X\sim \operatorname {Hypergeometric} (N,K,n)}$ and ${\displaystyle p=K/N}$.

- If ${\displaystyle n=1}$ then ${\displaystyle X}$ has a [Bernoulli distribution](https://en.wikipedia.org/wiki/Bernoulli_distribution "Bernoulli distribution") with parameter ${\displaystyle p}$.
- Let ${\displaystyle Y}$ have a [binomial distribution](https://en.wikipedia.org/wiki/Binomial_distribution "Binomial distribution") with parameters ${\displaystyle n}$ and ${\displaystyle p}$; this models the number of successes in the analogous sampling problem *with* replacement. If ${\displaystyle N}$ and ${\displaystyle K}$ are large compared to ${\displaystyle n}$, and ${\displaystyle p}$ is not close to 0 or 1, then ${\displaystyle X}$ and ${\displaystyle Y}$ have similar distributions, i.e., ${\displaystyle P(X\leq k)\approx P(Y\leq k)}$.
- If ${\displaystyle n}$ is large, ${\displaystyle N}$ and ${\displaystyle K}$ are large compared to ${\displaystyle n}$, and ${\displaystyle p}$ is not close to 0 or 1, then

${\displaystyle P(X\leq k)\approx \Phi \left({\frac {k-np}{\sqrt {np(1-p)}}}\right)}$

where ${\displaystyle \Phi }$ is the [standard normal distribution function](https://en.wikipedia.org/wiki/Standard_normal_distribution#Cumulative_distribution_function "Standard normal distribution")

- If the probabilities of drawing a green or red marble are not equal (e.g. because green marbles are bigger/easier to grasp than red marbles) then ${\displaystyle X}$ has a [noncentral hypergeometric distribution](https://en.wikipedia.org/wiki/Noncentral_hypergeometric_distribution "Noncentral hypergeometric distribution")
- The [beta-binomial distribution](https://en.wikipedia.org/wiki/Beta-binomial_distribution "Beta-binomial distribution") is a [conjugate prior](https://en.wikipedia.org/wiki/Conjugate_prior "Conjugate prior") for the hypergeometric distribution.

The following table describes four distributions related to the number of successes in a sequence of draws:

|                          | With replacements                                                                                                               | No replacements                                                                                                                                   |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Given number of draws    | [binomial distribution](https://en.wikipedia.org/wiki/Binomial_distribution "Binomial distribution")                            | hypergeometric distribution                                                                                                                       |
| Given number of failures | [negative binomial distribution](https://en.wikipedia.org/wiki/Negative_binomial_distribution "Negative binomial distribution") | [negative hypergeometric distribution](https://en.wikipedia.org/wiki/Negative_hypergeometric_distribution "Negative hypergeometric distribution") |

[[hypergeometric distribution]]

## Occurrence and applications

### Application to auditing elections

![](https://upload.wikimedia.org/wikipedia/commons/thumb/9/95/Election_Samples.png/250px-Election_Samples.png)

Samples used for election audits and resulting chance of missing a problem

[Election audits](https://en.wikipedia.org/wiki/Election_audits "Election audits") typically test a sample of machine-counted precincts to see if recounts by hand or machine match the original counts. Mismatches result in either a report or a larger recount. The sampling rates are usually defined by law, not statistical design, so for a legally defined sample size n, what is the probability of missing a problem which is present in K precincts, such as a hack or bug? This is the probability that *k* = 0. Bugs are often obscure, and a hacker can minimize detection by affecting only a few precincts, which will still affect close elections, so a plausible scenario is for K to be on the order of 5% of N. Audits typically cover 1% to 10% of precincts (often 3%),[^10] [^11] [^12] so they have a high chance of missing a problem. For example, if a problem is present in 5 of 100 precincts, a 3% sample has 86% probability that *k* = 0 so the problem would not be noticed, and only 14% probability of the problem appearing in the sample (positive k ):

${\displaystyle {\begin{aligned}\operatorname {\boldsymbol {\mathcal {P}}} \{\ X=0\ \}&={\frac {\ \left[\ {\binom {\text{Hack}}{0}}{\binom {N\ -\ {\text{Hack}}}{n\ -\ 0}}\ \right]\ }{\left[\ {\binom {N}{n}}\ \right]}}={\frac {\ \left[\ {\binom {N\ -\ {\text{Hack}}}{n}}\ \right]}{\ \left[\ {\binom {N}{n}}\ \right]\ }}={\frac {\ \left[\ {\frac {\ (N\ -\ {\text{Hack}})!\ }{n!(N\ -\ {\text{Hack}}-n)!}}\ \right]\ }{\left[\ {\frac {N!}{n!(N\ -\ n)!}}\ \right]}}={\frac {\ \left[\ {\frac {(N-{\text{Hack}})!}{(N\ -\ {\text{Hack}}\ -\ n)!}}\ \right]\ }{\left[\ {\frac {N!}{(N\ -\ n)!}}\ \right]}}\\[8pt]&={\frac {\ \left[\ {\binom {100-5}{3}}\ \right]\ }{\ \left[\ {\binom {100}{3}}\ \right]\ }}={\frac {\ \left[\ {\frac {(100-5)!}{(100-5-3)!}}\ \right]\ }{\left[\ {\frac {100!}{(100-3)!}}\ \right]}}={\frac {\ \left[\ {\frac {95!}{92!}}\ \right]\ }{\ \left[\ {\frac {100!}{97!}}\ \right]\ }}={\frac {\ 95\times 94\times 93\ }{100\times 99\times 98}}=86\%\end{aligned}}}$

The sample would need 45 precincts in order to have probability under 5% that *k* = 0 in the sample, and thus have probability over 95% of finding the problem:

${\displaystyle \operatorname {\boldsymbol {\mathcal {P}}} \{\ X=0\ \}={\frac {\ \left[\ {\binom {100-5}{45}}\ \right]\ }{\left[\ {\binom {100}{45}}\ \right]}}={\frac {\ \left[\ {\frac {95!}{50!}}\ \right]\ }{\left[\ {\frac {100!}{55!}}\ \right]}}={\frac {\ 95\times 94\times \cdots \times 51\ }{\ 100\times 99\times \cdots \times 56\ }}={\frac {\ 55\times 54\times 53\times 52\times 51\ }{\ 100\times 99\times 98\times 97\times 96\ }}=4.6\%~.}$

[[hypergeometric distribution]]

### Application to Keno

The hypergeometric distribution is indispensable for calculating [Keno](https://en.wikipedia.org/wiki/Keno "Keno") odds. In Keno, 20 balls are randomly drawn from a collection of 80 numbered balls in a container, rather like [American Bingo](https://en.wikipedia.org/wiki/Bingo_(American_version) "Bingo (American version)"). Prior to each draw, a player selects a certain number of *spots* by marking a paper form supplied for this purpose. For example, a player might *play a 6-spot* by marking 6 numbers, each from a range of 1 through 80 inclusive. Then (after all players have taken their forms to a cashier and been given a duplicate of their marked form, and paid their wager) 20 balls are drawn. Some of the balls drawn may match some or all of the balls selected by the player. Generally speaking, the more *hits* (balls drawn that match player numbers selected) the greater the payoff.

For example, if a customer bets ("plays") $1 for a 6-spot (not an uncommon example) and hits 4 out of the 6, the casino would pay out $4. Payouts can vary from one casino to the next, but $4 is a typical value here. The probability of this event is:

${\displaystyle P(X=4)=f(4;80,6,20)={{{6 \choose 4}{{80-6} \choose {20-4}}} \over {80 \choose 20}}\approx 0.02853791}$

Similarly, the chance for hitting 5 spots out of 6 selected is ${\displaystyle {{{6 \choose 5}{{74} \choose {15}}} \over {80 \choose 20}}\approx 0.003095639}$ while a typical payout might be $88. The payout for hitting all 6 would be around $1500 (probability ≈ 0.000128985 or 7752-to-1). The only other nonzero payout might be $1 for hitting 3 numbers (i.e., you get your bet back), which has a probability near 0.129819548.

Taking the sum of products of payouts times corresponding probabilities we get an expected return of 0.70986492 or roughly 71% for a 6-spot, for a house advantage of 29%. Other spots-played have a similar expected return. This very poor return (for the player) is usually explained by the large overhead (floor space, equipment, personnel) required for the game.

[^1]: Cooper, Joshua N; Ellis, Robert B (2009). "Linearly bounded liars, adaptive covering codes, and deterministic random walks". [arXiv](https://en.wikipedia.org/wiki/ArXiv_(identifier) "ArXiv (identifier)"):[0909.0029](https://arxiv.org/abs/0909.0029) \[[math.CO](https://arxiv.org/archive/math.CO)\]., p.15.

[^2]: Rice, John A. (2007). *Mathematical Statistics and Data Analysis* (Third ed.). Duxbury Press. p. 42.

[^3]: Pollard, David (Spring 2010). ["Symmetry"](http://www.stat.yale.edu/~pollard/Courses/600.spring2010/Handouts/Symmetry%5BPolyaUrn%5D.pdf) (PDF). *Stat 330/600 course handouts*. Yale University. Retrieved 2025-01-19.

[^4]: Hoeffding, Wassily (1963). ["Probability inequalities for sums of bounded random variables"](http://repository.lib.ncsu.edu/bitstream/1840.4/2170/1/ISMS_1962_326.pdf) (PDF). *[Journal of the American Statistical Association](https://en.wikipedia.org/wiki/Journal_of_the_American_Statistical_Association "Journal of the American Statistical Association")*. **58** (301): 13–30. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.2307/2282952](https://doi.org/10.2307%2F2282952). [JSTOR](https://en.wikipedia.org/wiki/JSTOR_(identifier) "JSTOR (identifier)") [2282952](https://www.jstor.org/stable/2282952)..

[^5]: ["Another Tail of the Hypergeometric Distribution"](https://ahlenotes.wordpress.com/2015/12/08/hypergeometric_tail/). *wordpress.com*. 8 December 2015. Retrieved 19 March 2018.

[^6]: Serfling, Robert (1974). "Probability inequalities for the sum in sampling without replacement". *[The Annals of Statistics](https://en.wikipedia.org/wiki/The_Annals_of_Statistics "The Annals of Statistics")*. **2** (1): 39–48. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1214/aos/1176342611](https://doi.org/10.1214%2Faos%2F1176342611)..

[^7]: Rivals, I.; Personnaz, L.; Taing, L.; Potier, M.-C (2007). ["Enrichment or depletion of a GO category within a class of genes: which test?"](https://hal-espci.archives-ouvertes.fr/hal-00801557/document). *Bioinformatics*. **23** (4): 401–407. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1093/bioinformatics/btl633](https://doi.org/10.1093%2Fbioinformatics%2Fbtl633). [PMID](https://en.wikipedia.org/wiki/PMID_(identifier) "PMID (identifier)") [17182697](https://pubmed.ncbi.nlm.nih.gov/17182697).

[^8]: K. Preacher and N. Briggs. ["Calculation for Fisher's Exact Test: An interactive calculation tool for Fisher's exact probability test for 2 x 2 tables (interactive page)"](http://quantpsy.org/fisher/fisher.htm).

[^9]: Duan, X. G. (2021). "Better understanding of the multivariate hypergeometric distribution with implications in design-based survey sampling". [arXiv](https://en.wikipedia.org/wiki/ArXiv_(identifier) "ArXiv (identifier)"):[2101.00548](https://arxiv.org/abs/2101.00548) \[[math.ST](https://arxiv.org/archive/math.ST)\].

[^10]: Glazer, Amanda; Spertus, Jacob (10 February 2020). "Start spreading the news: New York's post-election audit has major flaws". *SSRN*. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.2139/ssrn.3536011](https://doi.org/10.2139%2Fssrn.3536011). [SSRN](https://en.wikipedia.org/wiki/SSRN_(identifier) "SSRN (identifier)") [3536011](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3536011).

[^11]: ["State audit laws"](https://web.archive.org/web/20200104201852/https://www.verifiedvoting.org/state-audit-laws/). *Verified Voting*. 10 February 2017. Archived from [the original](https://www.verifiedvoting.org/state-audit-laws/) on 4 January 2020. Retrieved 2 April 2018.

[^12]: ["Post-election audits"](http://www.ncsl.org/research/elections-and-campaigns/post-election-audits635926066.aspx#state). *ncsl.org*. National Conference of State Legislatures. Retrieved 2 April 2018.
{% endraw %}
