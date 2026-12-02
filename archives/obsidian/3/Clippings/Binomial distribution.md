---
title: "Binomial distribution"
source: "https://en.wikipedia.org/wiki/Binomial_distribution"
author:
  - "[[Wikipedia]]"
published: 2001-02-16
created: 2026-08-06
description:
tags:
  - "clippings"
---
{% raw %}

![](https://upload.wikimedia.org/wikipedia/commons/thumb/1/17/Pascal%27s_triangle%3B_binomial_distribution.svg/330px-Pascal%27s_triangle%3B_binomial_distribution.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Binomial distribution for p = 0.5 with n and k as in Pascal's triangle The probability that a ball in a Galton box with 8 layers ( = 8 ) ends up in the central bin ( = 4 ) is 70/256.

In [probability theory](https://en.wikipedia.org/wiki/Probability_theory "Probability theory") and [statistics](https://en.wikipedia.org/wiki/Statistics "Statistics"), the **binomial distribution** with parameters n and p is the [discrete probability distribution](https://en.wikipedia.org/wiki/Discrete_probability_distribution "Discrete probability distribution") of the number of successes in a sequence of n [independent](https://en.wikipedia.org/wiki/Statistical_independence "Statistical independence") [experiments](https://en.wikipedia.org/wiki/Experiment_(probability_theory) "Experiment (probability theory)"), each asking a [yes–no question](https://en.wikipedia.org/wiki/Yes%E2%80%93no_question "Yes–no question"), and each with its own [Boolean](https://en.wikipedia.org/wiki/Boolean-valued_function "Boolean-valued function") -valued [outcome](https://en.wikipedia.org/wiki/Outcome_(probability) "Outcome (probability)"): *success* (with probability p) or *failure* (with probability *q* = 1 − *p*). A single success/failure experiment is also called a [Bernoulli trial](https://en.wikipedia.org/wiki/Bernoulli_trial "Bernoulli trial") or Bernoulli experiment, and a sequence of outcomes is called a [Bernoulli process](https://en.wikipedia.org/wiki/Bernoulli_process "Bernoulli process"). For a single trial, that is, when *n* = 1, the binomial distribution is a [Bernoulli distribution](https://en.wikipedia.org/wiki/Bernoulli_distribution "Bernoulli distribution"). The binomial distribution is the basis for the [binomial test](https://en.wikipedia.org/wiki/Binomial_test "Binomial test") of [statistical significance](https://en.wikipedia.org/wiki/Statistical_significance "Statistical significance").[^1]

The binomial distribution is frequently used to model the number of successes in a sample of size n drawn [with replacement](https://en.wikipedia.org/wiki/With_replacement "With replacement") from a [population](https://en.wikipedia.org/wiki/Statistical_population "Statistical population") of size N. If the sampling is carried out without replacement, the draws are not independent and so the resulting distribution is a [hypergeometric distribution](https://en.wikipedia.org/wiki/Hypergeometric_distribution "Hypergeometric distribution"), not a binomial one. However, for N much larger than n, the binomial distribution remains a good approximation, and is widely used.

## Definitions

### Probability mass function

[[binomial distribution]] The formula can be understood as follows: *p* <sup><i>k</i></sup> *q* <sup><i>n</i> − <i>k</i></sup> is the probability of obtaining the sequence of n independent Bernoulli trials in which k trials are "successes" and the remaining *n* − *k* trials are "failures". Since the trials are independent with probabilities remaining constant between them, any sequence of n trials with k successes (and *n* − *k* failures) has the same probability of being achieved (regardless of positions of successes within the sequence). There are ${\textstyle {\binom {n}{k}}}$ such sequences, since the binomial coefficient ${\textstyle {\binom {n}{k}}}$ counts the number of ways to choose the positions of the k successes among the n trials. The binomial distribution is concerned with the probability of obtaining *any* of these sequences, meaning the probability of obtaining one of them (*p* <sup><i>k</i></sup> *q* <sup><i>n</i> − <i>k</i></sup>) must be added ${\textstyle {\binom {n}{k}}}$ times, hence ⁠ ${\displaystyle \textstyle \Pr(X=k)={\binom {n}{k}}p^{k}(1-p)^{n-k}}$ ⁠.

In creating reference tables for binomial distribution probability, usually, the table is filled in up to ⁠ ${\displaystyle \textstyle {\tfrac {n}{2}}}$ ⁠ values. This is because for ⁠ ${\displaystyle \textstyle k>{\tfrac {n}{2}}}$ ⁠, the probability can be calculated by its complement as

$$
{\displaystyle f(k,n,p)=f(n-k,n,1-p).}
$$

Looking at the expression *f* (*k*, *n*, *p*) as a function of k, there is a k value that maximizes it. This k value can be found by calculating

$$
{\displaystyle {\frac {f(k+1,n,p)}{f(k,n,p)}}={\frac {(n-k)p}{(k+1)(1-p)}}}
$$

 and comparing it to 1. There is always an integer M that satisfies [^2]

$$
{\displaystyle (n+1)p-1\leq M<(n+1)p.}
$$

*f* (*k*, *n*, *p*) is monotone increasing for *k* < *M* and monotone decreasing for *k* > *M*, with the exception of the case where (*n* + 1) *p* is an integer. In this case, there are two values for which f is maximal: (*n* + 1) *p* and (*n* + 1) *p* − 1. M is the *most probable* outcome (that is, the most likely, although this can still be unlikely overall) of the Bernoulli trials and is called the [mode](https://en.wikipedia.org/wiki/Mode_(statistics) "Mode (statistics)").

[[binomial distribution]]

### Cumulative distribution function

The [cumulative distribution function](https://en.wikipedia.org/wiki/Cumulative_distribution_function "Cumulative distribution function") can be expressed as:

$$
{\displaystyle F(k;n,p)=\Pr(X\leq k)=\sum _{i=0}^{\lfloor k\rfloor }{n \choose i}p^{i}(1-p)^{n-i},}
$$

 where ${\displaystyle \lfloor k\rfloor }$ is the "floor" under k; that is, the [greatest integer](https://en.wikipedia.org/wiki/Floor_and_ceiling_functions "Floor and ceiling functions") less than or equal to k.

It can also be represented in terms of the [regularized incomplete beta function](https://en.wikipedia.org/wiki/Regularized_incomplete_beta_function "Regularized incomplete beta function"), as follows:[^3]

$$
{\displaystyle {\begin{aligned}F(k;n,p)&=\Pr(X\leq k)\\&=I_{1-p}(n-k,k+1)\\&=(n-k){n \choose k}\int _{0}^{1-p}t^{n-k-1}(1-t)^{k}\,dt,\end{aligned}}}
$$

 which is equivalent to the [cumulative distribution functions](https://en.wikipedia.org/wiki/Cumulative_distribution_function "Cumulative distribution function") of the [beta distribution](https://en.wikipedia.org/wiki/Beta_distribution "Beta distribution") and of the [F-distribution](https://en.wikipedia.org/wiki/F-distribution "F-distribution"):[^4]

$$
{\displaystyle F(k;n,p)=F_{\text{beta-distribution}}\left(x=1-p;\alpha =n-k,\beta =k+1\right)}
$$

$$
{\displaystyle F(k;n,p)=F_{F{\text{-distribution}}}\left(x={\frac {1-p}{p}}{\frac {k+1}{n-k}};d_{1}=2(n-k),d_{2}=2(k+1)\right).}
$$

Some closed-form bounds for the cumulative distribution function are given [below](#Tail_bounds).

## Properties

### Expected value and variance

If *X* ~ B(*n*, *p*), that is, X is a binomially distributed random variable, n being the total number of experiments and p the probability of each experiment yielding a successful result, then the [expected value](https://en.wikipedia.org/wiki/Expected_value "Expected value") of X is:[^5]

$$
{\displaystyle \operatorname {E} [X]=np.}
$$

This follows from the linearity of the expected value along with the fact that X is the sum of n identical Bernoulli random variables, each with expected value p. In other words, if ${\displaystyle X_{1},\ldots ,X_{n}}$ are identical (and independent) Bernoulli random variables with parameter p, then *X* = *X* <sub>1</sub> +... + *X* <sub><i>n</i></sub> and

$$
{\displaystyle \operatorname {E} [X]=\operatorname {E} [X_{1}+\cdots +X_{n}]=\operatorname {E} [X_{1}]+\cdots +\operatorname {E} [X_{n}]=p+\cdots +p=np.}
$$

The [variance](https://en.wikipedia.org/wiki/Variance "Variance") is:

$$
{\displaystyle \operatorname {Var} (X)=npq=np(1-p).}
$$

This similarly follows from the fact that the variance of a sum of independent random variables is the sum of the variances.

### Higher moments

The first 6 [central moments](https://en.wikipedia.org/wiki/Central_moment "Central moment"), defined as ${\displaystyle \mu _{c}=\operatorname {E} \left[(X-\operatorname {E} [X])^{c}\right]}$, are given by

$$
{\displaystyle {\begin{aligned}\mu _{1}&=0,\\\mu _{2}&=np\left(1-p\right),\\\mu _{3}&=np\left(1-p\right)\left(1-2p\right),\\\mu _{4}&=np\left(1-p\right)\left[1+\left(3n-6\right)p\left(1-p\right)\right],\\\mu _{5}&=np\left(1-p\right)\left(1-2p\right)\left[1+\left(10n-12\right)p\left(1-p\right)\right],\\\mu _{6}&=np\left(1-p\right)\left[1-30p\left(1-p\right)\left[1-4p(1-p)\right]+5np\left(1-p\right)\left[5-26p\left(1-p\right)\right]+15n^{2}p^{2}\left(1-p\right)^{2}\right].\end{aligned}}}
$$

The non-central moments satisfy

$$
{\displaystyle {\begin{aligned}\operatorname {E} [X]&=np,\\\operatorname {E} [X^{2}]&=np(1-p)+n^{2}p^{2},\end{aligned}}}
$$

 and in general [^6] [^7]

$$
{\displaystyle \operatorname {E} [X^{c}]=\sum _{k=0}^{c}\left\{{c \atop k}\right\}n^{\underline {k}}p^{k},}
$$

 where ${\textstyle \left\{{c \atop k}\right\}}$ are the [Stirling numbers of the second kind](https://en.wikipedia.org/wiki/Stirling_numbers_of_the_second_kind "Stirling numbers of the second kind"), and ${\displaystyle n^{\underline {k}}=n(n-1)\cdots (n-k+1)}$ is the ${\displaystyle k}$ -th [falling power](https://en.wikipedia.org/wiki/Falling_and_rising_factorials "Falling and rising factorials") of ${\displaystyle n}$. A simple bound [^8] follows by bounding the Binomial moments via the [higher Poisson moments](https://en.wikipedia.org/wiki/Poisson_distribution#Higher_moments "Poisson distribution"):

$$
{\displaystyle \operatorname {E} [X^{c}]\leq \left[{\frac {c}{\ln \left(1+{\frac {c}{np}}\right)}}\right]^{c}\leq (np)^{c}\exp \left({\frac {c^{2}}{2np}}\right).}
$$

 This shows that if ${\displaystyle c=O({\sqrt {np}})}$, then ${\displaystyle \operatorname {E} [X^{c}]}$ is at most a constant factor away from ${\displaystyle \operatorname {E} [X]^{c}}$.

The [moment-generating function](https://en.wikipedia.org/wiki/Moment-generating_function "Moment-generating function") is ${\displaystyle M_{X}(t)=\mathbb {E} [e^{tX}]=(1-p+pe^{t})^{n}}$.

### Mode

Usually the [mode](https://en.wikipedia.org/wiki/Mode_(statistics) "Mode (statistics)") of a binomial B(*n*, *p*) distribution is equal to ${\displaystyle \lfloor (n+1)p\rfloor }$, where ${\displaystyle \lfloor \cdot \rfloor }$ is the [floor function](https://en.wikipedia.org/wiki/Floor_function "Floor function"). However, when (*n* + 1) *p* is an integer and p is neither 0 nor 1, then the distribution has two modes: (*n* + 1) *p* and (*n* + 1) *p* − 1. When p is equal to 0 or 1, the mode will be 0 and n correspondingly. These cases can be summarized as follows:

$$
{\displaystyle {\text{mode}}={\begin{cases}\lfloor (n+1)\,p\rfloor &{\text{if }}(n+1)p{\text{ is 0 or a noninteger}},\\(n+1)\,p\ {\text{ and }}\ (n+1)\,p-1&{\text{if }}(n+1)p\in \{1,\dots ,n\},\\n&{\text{if }}(n+1)p=n+1.\end{cases}}}
$$

**Proof:** Let

$$
{\displaystyle f(k)={\binom {n}{k}}p^{k}q^{n-k}.}
$$

For ${\displaystyle p=0}$ only ${\displaystyle f(0)}$ has a nonzero value with ${\displaystyle f(0)=1}$. For ${\displaystyle p=1}$ we find ${\displaystyle f(n)=1}$ and ${\displaystyle f(k)=0}$ for ${\displaystyle k\neq n}$. This proves that the mode is 0 for ${\displaystyle p=0}$ and ${\displaystyle n}$ for ${\displaystyle p=1}$.

Let ${\displaystyle 0<p<1}$. We find

$$
{\displaystyle {\frac {f(k+1)}{f(k)}}={\frac {(n-k)p}{(k+1)(1-p)}}.}
$$

From this follows

$$
{\displaystyle {\begin{aligned}k>(n+1)p-1\Rightarrow f(k+1)<f(k)\\k=(n+1)p-1\Rightarrow f(k+1)=f(k)\\k<(n+1)p-1\Rightarrow f(k+1)>f(k)\end{aligned}}}
$$

So when ${\displaystyle (n+1)p-1}$ is an integer, then ${\displaystyle (n+1)p-1}$ and ${\displaystyle (n+1)p}$ is a mode. In the case that ${\displaystyle (n+1)p-1\notin \mathbb {Z} }$, then only ${\displaystyle \lfloor (n+1)p-1\rfloor +1=\lfloor (n+1)p\rfloor }$ is a mode.[^9]

### Median

In general, there is no single formula to find the [median](https://en.wikipedia.org/wiki/Median "Median") for a binomial distribution, and it may even be non-unique. However, several special results have been established:

- If *np* is an integer, then the mean, median, and mode coincide and equal *np*.[^10] [^11]
- Any median m must lie within the interval ${\displaystyle \lfloor np\rfloor \leq m\leq \lceil np\rceil }$.[^12]
- A median m cannot lie too far away from the mean:${\displaystyle |m-np|\leq \min\{{\ln 2},\max\{p,1-p\}\}}$.[^13]
- The median is unique and equal to *m* = [round](https://en.wikipedia.org/wiki/Rounding "Rounding") (*np*) when | *m* − *np* | ≤ min{ *p*, 1 − *p* } (except for the case when *p* = 1/2 and n is odd).[^12]
- When p is a rational number (with the exception of *p* = 1/2 and n odd), the median is unique.[^14]
- When ${\textstyle p={\tfrac {1}{2}}}$ and n is odd, any number m in the interval ${\textstyle {\frac {1}{2}}\left(n-1\right)\leq m\leq {\frac {1}{2}}\left(n+1\right)}$ is a median of the binomial distribution. If ${\textstyle p={\tfrac {1}{2}}}$ and n is even, then ${\textstyle m={\tfrac {n}{2}}}$ is the unique median.

### Tail bounds

For *k* ≤ *np*, upper bounds can be derived for the lower tail of the cumulative distribution function ${\displaystyle F(k;n,p)=\Pr(X\leq k)}$, the probability that there are at most k successes. Since ${\displaystyle \Pr(X\geq k)=F(n-k;n,1-p)}$, these bounds can also be seen as bounds for the upper tail of the cumulative distribution function for *k* ≥ *np*.

[Hoeffding's inequality](https://en.wikipedia.org/wiki/Hoeffding's_inequality "Hoeffding's inequality") yields the simple bound

$$
{\displaystyle F(k;n,p)\leq \exp \left(-2n\left(p-{\frac {k}{n}}\right)^{2}\right),\!}
$$

 which is however not very tight. In particular, for *p* = 1, we have that *F* (*k*; *n*, *p*) = 0 (for fixed k, n with *k* < *n*), but Hoeffding's bound evaluates to a positive constant.

A sharper bound can be obtained from the [Chernoff bound](https://en.wikipedia.org/wiki/Chernoff_bound "Chernoff bound"):[^15]

$$
{\displaystyle F(k;n,p)\leq \exp \left(-nD{\left({\frac {k}{n}}\parallel p\right)}\right)}
$$

 where *D* (*a* ∥ *p*) is the [relative entropy (or Kullback-Leibler divergence)](https://en.wikipedia.org/wiki/Kullback%E2%80%93Leibler_divergence "Kullback–Leibler divergence") between an a-coin and a p-coin (that is, between the Bernoulli(*a*) and Bernoulli(*p*) distribution):

$$
{\displaystyle D(a\parallel p)=(a)\ln {\frac {a}{p}}+(1-a)\ln {\frac {1-a}{1-p}}.\!}
$$

Asymptotically, this bound is reasonably tight; see [^15] for details.

One can also obtain *lower* bounds on the tail *F* (*k*; *n*, *p*), known as anti-concentration bounds. By approximating the binomial coefficient with [Stirling's formula](https://en.wikipedia.org/wiki/Stirling's_approximation "Stirling's approximation") it can be shown that [^16]

$$
{\displaystyle F(k;n,p)\geq {\frac {1}{\sqrt {8n{\tfrac {k}{n}}(1-{\tfrac {k}{n}})}}}\exp \left(-nD{\left({\frac {k}{n}}\parallel p\right)}\right),}
$$

 which implies the simpler but looser bound

$$
{\displaystyle F(k;n,p)\geq {\frac {1}{\sqrt {2n}}}\exp \left(-nD\left({\frac {k}{n}}\parallel p\right)\right).}
$$

For *p* = 1/2 and *k* ≥ 3 *n* /8 for even n, it is possible to make the denominator constant:[^17]

$$
{\displaystyle F(k;n,{\tfrac {1}{2}})\geq {\frac {1}{15}}\exp \left(-16n\left({\frac {1}{2}}-{\frac {k}{n}}\right)^{2}\right).\!}
$$

## Statistical inference

### Estimation of parameters

When n is known, the parameter p can be estimated using the proportion of successes:

$$
{\displaystyle {\widehat {p}}={\frac {x}{n}}.}
$$

 This estimator is found using [maximum likelihood estimator](https://en.wikipedia.org/wiki/Maximum_likelihood_estimator "Maximum likelihood estimator") and also the [method of moments](https://en.wikipedia.org/wiki/Method_of_moments_(statistics) "Method of moments (statistics)"). This estimator is [unbiased](https://en.wikipedia.org/wiki/Bias_of_an_estimator "Bias of an estimator") and uniformly with [minimum variance](https://en.wikipedia.org/wiki/Minimum-variance_unbiased_estimator "Minimum-variance unbiased estimator"), proven using [Lehmann–Scheffé theorem](https://en.wikipedia.org/wiki/Lehmann%E2%80%93Scheff%C3%A9_theorem "Lehmann–Scheffé theorem"), since it is based on a [minimal sufficient](https://en.wikipedia.org/wiki/Minimal_sufficient "Minimal sufficient") and [complete](https://en.wikipedia.org/wiki/Completeness_(statistics) "Completeness (statistics)") statistic (that is, x). It is also [consistent](https://en.wikipedia.org/wiki/Consistent_estimator "Consistent estimator") both in probability and in [MSE](https://en.wikipedia.org/wiki/Mean_squared_error "Mean squared error"). This statistic is [asymptotically](https://en.wikipedia.org/wiki/Asymptotic_distribution "Asymptotic distribution") [normal](https://en.wikipedia.org/wiki/Normal_distribution "Normal distribution") thanks to the [central limit theorem](https://en.wikipedia.org/wiki/Central_limit_theorem "Central limit theorem"), because it is the same as taking the [mean](https://en.wikipedia.org/wiki/Arithmetic_mean "Arithmetic mean") over Bernoulli samples. It has a variance of ${\displaystyle \operatorname {Var} ({\hat {p}})={\frac {p(1-p)}{n}}}$, a property which is used in various ways, such as in [Wald's confidence intervals](https://en.wikipedia.org/wiki/Binomial_proportion_confidence_interval#Wald_interval "Binomial proportion confidence interval").

A closed form [Bayes estimator](https://en.wikipedia.org/wiki/Bayes_estimator "Bayes estimator") for p also exists when using the [Beta distribution](https://en.wikipedia.org/wiki/Beta_distribution "Beta distribution") as a [conjugate](https://en.wikipedia.org/wiki/Conjugate_prior "Conjugate prior") [prior distribution](https://en.wikipedia.org/wiki/Prior_distribution "Prior distribution"). When using a general ${\displaystyle \operatorname {Beta} (\alpha ,\beta )}$ as a prior, the [posterior mean](https://en.wikipedia.org/wiki/Bayes_estimator#Posterior_mean "Bayes estimator") estimator is:

$$
{\displaystyle {\widehat {p}}_{b}={\frac {x+\alpha }{n+\alpha +\beta }}.}
$$

 The Bayes estimator is [asymptotically efficient](https://en.wikipedia.org/wiki/Asymptotic_efficiency_(Bayes) "Asymptotic efficiency (Bayes)") and as the sample size approaches infinity (*n* → ∞), it approaches the [MLE](https://en.wikipedia.org/wiki/Maximum_likelihood_estimation "Maximum likelihood estimation") solution.[^18] The Bayes estimator is [biased](https://en.wikipedia.org/wiki/Bias_of_an_estimator "Bias of an estimator") (how much depends on the priors), [admissible](https://en.wikipedia.org/wiki/Bayes_estimator#Admissibility "Bayes estimator") and [consistent](https://en.wikipedia.org/wiki/Consistent_estimator "Consistent estimator") in probability. Using the Bayesian estimator with the Beta distribution can be used with [Thompson sampling](https://en.wikipedia.org/wiki/Thompson_sampling "Thompson sampling").

For the special case of using the [standard uniform distribution](https://en.wikipedia.org/wiki/Standard_uniform_distribution "Standard uniform distribution") as a [non-informative prior](https://en.wikipedia.org/wiki/Non-informative_prior "Non-informative prior"), ${\displaystyle \operatorname {Beta} (\alpha {=}1,\,\beta {=}1)=U(0,1)}$, the posterior mean estimator becomes:

$$
{\displaystyle {\widehat {p}}_{b}={\frac {x+1}{n+2}}.}
$$

 (A [posterior mode](https://en.wikipedia.org/wiki/Bayes_estimator#Posterior_mode "Bayes estimator") should just lead to the standard estimator.) This method is called the [rule of succession](https://en.wikipedia.org/wiki/Rule_of_succession "Rule of succession"), which was introduced in the 18th century by [Pierre-Simon Laplace](https://en.wikipedia.org/wiki/Pierre-Simon_Laplace "Pierre-Simon Laplace").

When relying on [Jeffreys prior](https://en.wikipedia.org/wiki/Jeffreys_prior "Jeffreys prior"), the prior is ${\textstyle \operatorname {Beta} (\alpha {=}{\tfrac {1}{2}},\,\beta {=}{\tfrac {1}{2}})}$,[^19] which leads to the estimator:

$$
{\displaystyle {\widehat {p}}_{\mathrm {Jeffreys} }={\frac {x+{\frac {1}{2}}}{n+1}}.}
$$

When estimating p with very rare events and a small n (for example, if *x* = 0), then using the standard estimator leads to ${\displaystyle {\widehat {p}}=0,}$ which sometimes is unrealistic and undesirable. In such cases there are various alternative estimators.[^20] One way is to use the Bayes estimator ${\displaystyle {\widehat {p}}_{b}}$, leading to:

$$
{\displaystyle {\widehat {p}}_{b}={\frac {1}{n+2}}.}
$$

 Another method is to use the upper bound of the [confidence interval](https://en.wikipedia.org/wiki/Confidence_interval "Confidence interval") obtained using the [rule of three](https://en.wikipedia.org/wiki/Rule_of_three_(statistics) "Rule of three (statistics)"):

$$
{\displaystyle {\widehat {p}}_{\text{rule of 3}}={\frac {3}{n}}.}
$$

### Confidence intervals for the parameter p

Even for quite large values of n, the actual distribution of the mean is significantly nonnormal.[^21] Because of this problem several methods to estimate confidence intervals have been proposed.

In the equations for confidence intervals below, the variables have the following meaning:

- *n* <sub>1</sub> is the number of successes out of n, the total number of trials
- ${\displaystyle {\widehat {p\,}}={\frac {n_{1}}{n}}}$ is the proportion of successes
- ${\displaystyle z}$ is the ${\displaystyle 1-{\tfrac {1}{2}}\alpha }$ [quantile](https://en.wikipedia.org/wiki/Quantile "Quantile") of a [standard normal distribution](https://en.wikipedia.org/wiki/Standard_normal_distribution "Standard normal distribution") (that is, [probit](https://en.wikipedia.org/wiki/Probit "Probit")) corresponding to the target error rate ${\displaystyle \alpha }$. For example, for a 95% [confidence level](https://en.wikipedia.org/wiki/Confidence_level "Confidence level") the error ${\displaystyle \alpha =0.05}$, so ${\displaystyle 1-{\tfrac {1}{2}}\alpha =0.975}$ and ${\displaystyle z=1.96}$.

#### Wald method

$$
{\displaystyle {\widehat {p\,}}\pm z{\sqrt {\frac {{\widehat {p\,}}(1-{\widehat {p\,}})}{n}}}.}
$$

A [continuity correction](https://en.wikipedia.org/wiki/Continuity_correction "Continuity correction") of 0.5 / *n* may be added.

#### Agresti–Coull method

[^22]

$$
{\displaystyle {\tilde {p}}\pm z{\sqrt {\frac {{\tilde {p}}(1-{\tilde {p}})}{n+z^{2}}}}}
$$

Here the estimate of p is modified to

$$
{\displaystyle {\tilde {p}}={\frac {n_{1}+{\frac {1}{2}}z^{2}}{n+z^{2}}}}
$$

This method works well for *n* > 10 and *n* <sub>1</sub> ≠ 0, *n*.[^23] See here for ${\displaystyle n\leq 10}$.[^24] For *n* <sub>1</sub> = 0, *n* use the Wilson (score) method below.

#### Arcsine method

[^25]

$$
{\displaystyle \sin ^{2}\left(\arcsin \left({\sqrt {\hat {p}}}\right)\pm {\frac {z}{2{\sqrt {n}}}}\right).}
$$

#### Wilson (score) method

The notation in the formula below differs from the previous formulas in two respects:[^26]

- Firstly, *z* <sub><i>x</i></sub> has a slightly different interpretation in the formula below: it has its ordinary meaning of 'the xth quantile of the standard normal distribution', rather than being a shorthand for 'the (1 − *x*)th quantile'.
- Secondly, this formula does not use a plus-minus to define the two bounds. Instead, one may use ${\displaystyle z=z_{\alpha /2}}$ to get the lower bound, or use ${\displaystyle z=z_{1-\alpha /2}}$ to get the upper bound. For example: for a 95% confidence level the error ${\displaystyle \alpha =0.05}$, so one gets the lower bound by using ${\displaystyle z=z_{\alpha /2}=z_{0.025}=-1.96}$, and one gets the upper bound by using ${\displaystyle z=z_{1-\alpha /2}=z_{0.975}=1.96}$.

$$
{\displaystyle {\frac {{\hat {p}}+{\frac {z^{2}}{2n}}+z{\sqrt {{\frac {{\hat {p}}\left(1-{\hat {p}}\right)}{n}}+{\frac {z^{2}}{4n^{2}}}}}}{1+{\frac {z^{2}}{n}}}}}
$$

 [^27]

#### Comparison

The so-called "exact" ([Clopper–Pearson](https://en.wikipedia.org/wiki/Binomial_proportion_confidence_interval#Clopper%E2%80%93Pearson_interval "Binomial proportion confidence interval")) method is the most conservative.[^21] (*Exact* does not mean perfectly accurate; rather, it indicates that the estimates will not be less conservative than the true value.)

The Wald method, although commonly recommended in textbooks, is the most biased.

## Related distributions

### Sums of binomials

If *X* ~ B(*n*, *p*) and *Y* ~ B(*m*, *p*) are independent binomial variables with the same probability p, then *X* + *Y* is again a binomial variable; its distribution is *Z* = *X* + *Y* ~ B(*n* + *m*, *p*):[^28]

$$
{\displaystyle {\begin{aligned}\operatorname {P} (Z=k)&=\sum _{i=0}^{k}\left[{\binom {n}{i}}p^{i}(1-p)^{n-i}\right]\left[{\binom {m}{k-i}}p^{k-i}(1-p)^{m-k+i}\right]\\&={\binom {n+m}{k}}p^{k}(1-p)^{n+m-k}\end{aligned}}}
$$

A Binomial distributed random variable *X* ~ B(*n*, *p*) can be considered as the sum of n Bernoulli distributed random variables. So the sum of two Binomial distributed random variables *X* ~ B(*n*, *p*) and *Y* ~ B(*m*, *p*) is equivalent to the sum of *n* + *m* Bernoulli distributed random variables, which means *Z* = *X* + *Y* ~ B(*n* + *m*, *p*). This can also be proven directly using the addition rule.

However, if X and Y do not have the same probability p, then the variance of the sum will be [smaller than the variance of a binomial variable](https://en.wikipedia.org/wiki/Binomial_sum_variance_inequality "Binomial sum variance inequality") distributed as B(*n* + *m*, *p*).

### Poisson binomial distribution

The binomial distribution is a special case of the [Poisson binomial distribution](https://en.wikipedia.org/wiki/Poisson_binomial_distribution "Poisson binomial distribution"), which is the distribution of a sum of n independent non-identical [Bernoulli trials](https://en.wikipedia.org/wiki/Bernoulli_trials "Bernoulli trials") B(*p* <sub><i>i</i></sub>).[^29]

### Ratio of two binomial distributions

This result was first derived by Katz and coauthors in 1978.[^30]

Let *X* ~ B(*n*, *p* <sub>1</sub>) and *Y* ~ B(*m*, *p* <sub>2</sub>) be independent. Let *T* = (*X* / *n*) / (*Y* / *m*).

Then log(*T*) is approximately normally distributed with mean log(*p* <sub>1</sub> / *p* <sub>2</sub>) and variance ((1/ *p* <sub>1</sub>) − 1)/ *n* + ((1/ *p* <sub>2</sub>) − 1)/ *m*.

### Conditional binomials

If *X* ~ B(*n*, *p*) and *Y* | *X* ~ B(*X*, *q*) (the conditional distribution of Y, given X), then Y is a simple binomial random variable with distribution *Y* ~ B(*n*, *pq*).

For example, imagine throwing n balls to a basket *U* <sub><i>X</i></sub> and taking the balls that hit and throwing them to another basket *U* <sub><i>Y</i></sub>. If p is the probability to hit *U* <sub><i>X</i></sub> then *X* ~ B(*n*, *p*) is the number of balls that hit *U* <sub><i>X</i></sub>. If q is the probability to hit *U* <sub><i>Y</i></sub> then the number of balls that hit *U* <sub><i>Y</i></sub> is *Y* ~ B(*X*, *q*) and therefore *Y* ~ B(*n*, *pq*).

\[Proof\]

Since ${\displaystyle X\sim \mathrm {B} (n,p)}$ and ${\displaystyle Y\sim \mathrm {B} (X,q)}$, by the [law of total probability](https://en.wikipedia.org/wiki/Law_of_total_probability "Law of total probability"),

$$
{\displaystyle {\begin{aligned}\Pr[Y=m]&=\sum _{k=m}^{n}\Pr[Y=m\mid X=k]\Pr[X=k]\\[2pt]&=\sum _{k=m}^{n}{\binom {n}{k}}{\binom {k}{m}}p^{k}q^{m}(1-p)^{n-k}(1-q)^{k-m}\end{aligned}}}
$$

 Since ${\displaystyle {\tbinom {n}{k}}{\tbinom {k}{m}}={\tbinom {n}{m}}{\tbinom {n-m}{k-m}},}$ the equation above can be expressed as

$$
{\displaystyle \Pr[Y=m]=\sum _{k=m}^{n}{\binom {n}{m}}{\binom {n-m}{k-m}}p^{k}q^{m}(1-p)^{n-k}(1-q)^{k-m}}
$$

 Factoring ${\displaystyle p^{k}=p^{m}p^{k-m}}$ and pulling all the terms that don't depend on ${\displaystyle k}$ out of the sum now yields

$$
{\displaystyle {\begin{aligned}\Pr[Y=m]&={\binom {n}{m}}p^{m}q^{m}\left(\sum _{k=m}^{n}{\binom {n-m}{k-m}}p^{k-m}(1-p)^{n-k}(1-q)^{k-m}\right)\\[2pt]&={\binom {n}{m}}(pq)^{m}\left(\sum _{k=m}^{n}{\binom {n-m}{k-m}}\left(p(1-q)\right)^{k-m}(1-p)^{n-k}\right)\end{aligned}}}
$$

 After substituting ${\displaystyle i=k-m}$ in the expression above, we get

$$
{\displaystyle \Pr[Y=m]={\binom {n}{m}}(pq)^{m}\left(\sum _{i=0}^{n-m}{\binom {n-m}{i}}(p-pq)^{i}(1-p)^{n-m-i}\right)}
$$

 Notice that the sum (in the parentheses) above equals ${\displaystyle (p-pq+1-p)^{n-m}}$ by the [binomial theorem](https://en.wikipedia.org/wiki/Binomial_theorem "Binomial theorem"). Substituting this in finally yields

$$
{\displaystyle {\begin{aligned}\Pr[Y=m]&={\binom {n}{m}}(pq)^{m}(p-pq+1-p)^{n-m}\\[4pt]&={\binom {n}{m}}(pq)^{m}(1-pq)^{n-m}\end{aligned}}}
$$

 and thus ${\displaystyle Y\sim \mathrm {B} (n,pq)}$ as desired.

### Bernoulli distribution

The [Bernoulli distribution](https://en.wikipedia.org/wiki/Bernoulli_distribution "Bernoulli distribution") is a special case of the binomial distribution, where *n* = 1. Symbolically, *X* ~ B(1, *p*) has the same meaning as *X* ~ Bernoulli(*p*). Conversely, any binomial distribution, B(*n*, *p*), is the distribution of the sum of n independent [Bernoulli trials](https://en.wikipedia.org/wiki/Bernoulli_trials "Bernoulli trials"), Bernoulli(*p*), each with the same probability p.[^31]

### Normal approximation

![](https://upload.wikimedia.org/wikipedia/commons/thumb/b/b7/Binomial_Distribution.svg/250px-Binomial_Distribution.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail)

Binomial probability mass function and normal probability density function approximation for n = 6 and p = 0.5

If n is large enough, then the skew of the distribution is not too great. In this case a reasonable approximation to B(*n*, *p*) is given by the [normal distribution](https://en.wikipedia.org/wiki/Normal_distribution "Normal distribution")

$$
{\displaystyle {\mathcal {N}}(np,\,np(1-p)),}
$$

 and this basic approximation can be improved in a simple way by using a suitable [continuity correction](https://en.wikipedia.org/wiki/Continuity_correction "Continuity correction"). The basic approximation generally improves as n increases (at least 20) and is better when p is not near to 0 or 1.[^32] Various [rules of thumb](https://en.wikipedia.org/wiki/Rule_of_thumb "Rule of thumb") may be used to decide whether n is large enough, and p is far enough from the extremes of zero or one:

- One rule [^32] is that for *n* > 5 the normal approximation is adequate if the absolute value of the skewness is strictly less than 0.3; that is, if
	$$
	{\displaystyle {\frac {|1-2p|}{\sqrt {np(1-p)}}}={\frac {1}{\sqrt {n}}}\left|{\sqrt {\frac {1-p}{p}}}-{\sqrt {\frac {p}{1-p}}}\,\right|<0.3.}
	$$

This can be made precise using the [Berry–Esseen theorem](https://en.wikipedia.org/wiki/Berry%E2%80%93Esseen_theorem "Berry–Esseen theorem").

- A stronger rule states that the normal approximation is appropriate only if everything within 3 standard deviations of its mean is within the range of possible values; that is, only if
	$$
	{\displaystyle \mu \pm 3\sigma =np\pm 3{\sqrt {np(1-p)}}\in (0,n).}
	$$

This 3-standard-deviation rule is equivalent to the following conditions, which also imply the first rule above.

$$
{\displaystyle n>9\left({\frac {1-p}{p}}\right)\quad {\text{and}}\quad n>9\left({\frac {p}{1-p}}\right).}
$$

\[Proof\]

The rule ${\displaystyle np\pm 3{\sqrt {np(1-p)}}\in (0,n)}$ is totally equivalent to request that

$$
{\displaystyle np-3{\sqrt {np(1-p)}}>0\quad {\text{and}}\quad np+3{\sqrt {np(1-p)}}<n.}
$$

 Moving terms around yields:

$$
{\displaystyle np>3{\sqrt {np(1-p)}}\quad {\text{and}}\quad n(1-p)>3{\sqrt {np(1-p)}}.}
$$

 Since ${\displaystyle 0<p<1}$, we can apply the square power and divide by the respective factors ${\displaystyle np^{2}}$ and ${\displaystyle n(1-p)^{2}}$, to obtain the desired conditions:

$$
{\displaystyle n>9\left({\frac {1-p}{p}}\right)\quad {\text{and}}\quad n>9\left({\frac {p}{1-p}}\right).}
$$

 Notice that these conditions automatically imply that ${\displaystyle n>9}$. On the other hand, apply again the square root and divide by 3,

$$
{\displaystyle {\frac {\sqrt {n}}{3}}>{\sqrt {\frac {1-p}{p}}}>0\quad {\text{and}}\quad {\frac {\sqrt {n}}{3}}>{\sqrt {\frac {p}{1-p}}}>0.}
$$

 Subtracting the second set of inequalities from the first one yields:

$$
{\displaystyle {\frac {\sqrt {n}}{3}}>{\sqrt {\frac {1-p}{p}}}-{\sqrt {\frac {p}{1-p}}}>-{\frac {\sqrt {n}}{3}};}
$$

 and so, the desired first rule is satisfied,

$$
{\displaystyle \left|{\sqrt {\frac {1-p}{p}}}-{\sqrt {\frac {p}{1-p}}}\,\right|<{\frac {\sqrt {n}}{3}}.}
$$

- Another commonly used rule is that both values *np* and *n* (1 − *p*) must be greater than [^33] [^34] or equal to 5. However, the specific number varies from source to source, and depends on how good an approximation one wants. In particular, if one uses 9 instead of 5, the rule implies the results stated in the previous paragraphs.

\[Proof\]

Assume that both values ${\displaystyle np}$ and ${\displaystyle n(1-p)}$ are greater than 9. Since ${\displaystyle 0<p<1}$, we easily have that

$$
{\displaystyle np\geq 9>9(1-p)\quad {\text{and}}\quad n(1-p)\geq 9>9p.}
$$

 We only have to divide now by the respective factors ${\displaystyle p}$ and ${\displaystyle 1-p}$, to deduce the alternative form of the 3-standard-deviation rule:

$$
{\displaystyle n>9\left({\frac {1-p}{p}}\right)\quad {\text{and}}\quad n>9\left({\frac {p}{1-p}}\right).}
$$

The following is an example of applying a [continuity correction](https://en.wikipedia.org/wiki/Continuity_correction "Continuity correction"). Suppose one wishes to calculate Pr(*X* ≤ 8) for a binomial random variable X. If Y has a distribution given by the normal approximation, then Pr(*X* ≤ 8) is approximated by Pr(*Y* ≤ 8.5). The addition of 0.5 is the continuity correction; the uncorrected normal approximation gives considerably less accurate results.

This approximation, known as [de Moivre–Laplace theorem](https://en.wikipedia.org/wiki/De_Moivre%E2%80%93Laplace_theorem "De Moivre–Laplace theorem"), is a huge time-saver when undertaking calculations by hand (exact calculations with large n are very onerous); historically, it was the first use of the normal distribution, introduced in [Abraham de Moivre](https://en.wikipedia.org/wiki/Abraham_de_Moivre "Abraham de Moivre") 's book *[The Doctrine of Chances](https://en.wikipedia.org/wiki/The_Doctrine_of_Chances "The Doctrine of Chances")* in 1738. Nowadays, it can be seen as a consequence of the [central limit theorem](https://en.wikipedia.org/wiki/Central_limit_theorem "Central limit theorem") since B(*n*, *p*) is a sum of n independent, identically distributed [Bernoulli variables](https://en.wikipedia.org/wiki/Bernoulli_distribution "Bernoulli distribution") with parameter p. This fact is the basis of a [hypothesis test](https://en.wikipedia.org/wiki/Hypothesis_test "Hypothesis test"), a "proportion z-test", for the value of p using *x* / *n*, the sample proportion and estimator of p, in a [common test statistic](https://en.wikipedia.org/wiki/Common_test_statistics "Common test statistics").[^35]

For example, suppose one randomly samples n people out of a large population and ask them whether they agree with a certain statement. The proportion of people who agree will of course depend on the sample. If groups of n people were sampled repeatedly and truly randomly, the proportions would follow an approximate normal distribution with mean equal to the true proportion p of agreement in the population and with standard deviation

$$
{\displaystyle \sigma ={\sqrt {\frac {p(1-p)}{n}}}}
$$

### Poisson approximation

The binomial distribution converges towards the [Poisson distribution](https://en.wikipedia.org/wiki/Poisson_distribution "Poisson distribution") as the number of trials goes to infinity while the product *np* converges to a finite limit. Therefore, the Poisson distribution with parameter *λ* = *np* can be used as an approximation to B(*n*, *p*) of the binomial distribution if n is sufficiently large and p is sufficiently small. According to rules of thumb, this approximation is good if *n* ≥ 20 and *p* ≤ 0.05 [^36] such that *np* ≤ 1, or if *n* > 50 and *p* < 0.1 such that *np* < 5,[^37] or if *n* ≥ 100 and *np* ≤ 10.[^38] [^39]

Concerning the accuracy of Poisson approximation, see Novak,[^40] ch. 4, and references therein.

### Limiting distributions

- *[Poisson limit theorem](https://en.wikipedia.org/wiki/Poisson_limit_theorem "Poisson limit theorem")*: As n approaches ∞ and p approaches 0 with the product *np* held fixed, the Binomial(*n*, *p*) distribution approaches the [Poisson distribution](https://en.wikipedia.org/wiki/Poisson_distribution "Poisson distribution") with [expected value](https://en.wikipedia.org/wiki/Expected_value "Expected value") *λ* = *np*.[^38]
- *[de Moivre–Laplace theorem](https://en.wikipedia.org/wiki/De_Moivre%E2%80%93Laplace_theorem "De Moivre–Laplace theorem")*: As n approaches ∞ while p remains fixed, the distribution of
	$$
	{\displaystyle {\frac {X-np}{\sqrt {np(1-p)}}}}
	$$

	 approaches the [normal distribution](https://en.wikipedia.org/wiki/Normal_distribution "Normal distribution") with expected value 0 and [variance](https://en.wikipedia.org/wiki/Variance "Variance") 1. This result is sometimes loosely stated by saying that the distribution of X is [asymptotically normal](https://en.wikipedia.org/wiki/Asymptotic_normality "Asymptotic normality") with expected value 0 and [variance](https://en.wikipedia.org/wiki/Variance "Variance") 1. This result is a specific case of the [central limit theorem](https://en.wikipedia.org/wiki/Central_limit_theorem "Central limit theorem").

### Beta distribution

The binomial distribution and beta distribution are different views of the same model of repeated Bernoulli trials. The binomial distribution is the [PMF](https://en.wikipedia.org/wiki/Probability_mass_function "Probability mass function") of k successes given n independent events each with a probability p of success. Mathematically, when *α* = *k* + 1 and *β* = *n* − *k* + 1, the beta distribution and the binomial distribution are related by a factor of *n* + 1:

$$
{\displaystyle \operatorname {Beta} (p;\alpha
$$

[Beta distributions](https://en.wikipedia.org/wiki/Beta_distribution "Beta distribution") also provide a family of [prior probability distributions](https://en.wikipedia.org/wiki/Prior_distribution "Prior distribution") for binomial distributions in [Bayesian inference](https://en.wikipedia.org/wiki/Bayesian_inference "Bayesian inference"):[^41]

$$
{\displaystyle P(p;\alpha ,\beta )={\frac {p^{\alpha -1}(1-p)^{\beta -1}}{\operatorname {Beta} (\alpha ,\beta )}}.}
$$

 Given a uniform prior, the posterior distribution for the probability of success p given n independent events with k observed successes is a beta distribution.[^42]

## Computational methods

### Random number generation

Methods for [random number generation](https://en.wikipedia.org/wiki/Random_number_generation "Random number generation") where the [marginal distribution](https://en.wikipedia.org/wiki/Marginal_distribution "Marginal distribution") is a binomial distribution are well-established.[^43] [^44] One way to generate [random variates](https://en.wikipedia.org/wiki/Random_variate "Random variate") samples from a binomial distribution is to use an inversion algorithm. To do so, one must calculate the probability that Pr(*X* = *k*) for all values k from 0 through n. (These probabilities should sum to a value close to one, in order to encompass the entire sample space.) Then by using a [pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator "Pseudorandom number generator") to generate samples uniformly between 0 and 1, one can transform the calculated samples into discrete numbers by using the probabilities calculated in the first step.

## History

This distribution was derived by [Jacob Bernoulli](https://en.wikipedia.org/wiki/Jacob_Bernoulli "Jacob Bernoulli"). He considered the case where *p* = *r* /(*r* + *s*) where p is the probability of success and r and s are positive integers. [Blaise Pascal](https://en.wikipedia.org/wiki/Blaise_Pascal "Blaise Pascal") had earlier considered the case where *p* = 1/2, tabulating the corresponding binomial coefficients in what is now recognized as [Pascal's triangle](https://en.wikipedia.org/wiki/Pascal's_triangle "Pascal's triangle").[^45]

[^1]: Westland, J. Christopher (2020). *Audit Analytics: Data Science for the Accounting Profession*. Chicago: [Springer Publishing](https://en.wikipedia.org/wiki/Springer_Publishing "Springer Publishing"). p. 53. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-3-030-49091-1](https://en.wikipedia.org/wiki/Special:BookSources/978-3-030-49091-1 "Special:BookSources/978-3-030-49091-1").

[^2]: [Feller, William](https://en.wikipedia.org/wiki/William_Feller "William Feller") (1968). [*An Introduction to Probability Theory and Its Applications*](https://archive.org/details/introductiontopr01wfel) (Third ed.). New York: Wiley. p. [151](https://archive.org/details/introductiontopr01wfel/page/n167) (theorem in section VI.3).

[^3]: Wadsworth, G. P. (1960). [*Introduction to Probability and Random Variables*](https://archive.org/details/introductiontopr0000wads). New York: McGraw-Hill. p. [52](https://archive.org/details/introductiontopr0000wads/page/52).

[^4]: Jowett, G. H. (1963). "The Relationship Between the Binomial and F Distributions". *Journal of the Royal Statistical Society, Series D*. **13** (1): 55–57. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.2307/2986663](https://doi.org/10.2307%2F2986663). [JSTOR](https://en.wikipedia.org/wiki/JSTOR_(identifier) "JSTOR (identifier)") [2986663](https://www.jstor.org/stable/2986663).

[^5]: See [Proof Wiki](https://proofwiki.org/wiki/Expectation_of_Binomial_Distribution)

[^6]: Knoblauch, Andreas (2008), "Closed-Form Expressions for the Moments of the Binomial Probability Distribution", *SIAM Journal on Applied Mathematics*, **69** (1): 197–204, [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1137/070700024](https://doi.org/10.1137%2F070700024), [JSTOR](https://en.wikipedia.org/wiki/JSTOR_(identifier) "JSTOR (identifier)") [40233780](https://www.jstor.org/stable/40233780)

[^7]: Nguyen, Duy (2021), ["A probabilistic approach to the moments of binomial random variables and application"](https://www.tandfonline.com/doi/abs/10.1080/00031305.2019.1679257?journalCode=utas20), *The American Statistician*, **75** (1): 101–103, [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1080/00031305.2019.1679257](https://doi.org/10.1080%2F00031305.2019.1679257), [S2CID](https://en.wikipedia.org/wiki/S2CID_(identifier) "S2CID (identifier)") [209923008](https://api.semanticscholar.org/CorpusID:209923008)

[^8]: D. Ahle, Thomas (2022), "Sharp and Simple Bounds for the raw Moments of the Binomial and Poisson Distributions", *Statistics & Probability Letters*, **182** 109306, [arXiv](https://en.wikipedia.org/wiki/ArXiv_(identifier) "ArXiv (identifier)"):[2103.17027](https://arxiv.org/abs/2103.17027), [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1016/j.spl.2021.109306](https://doi.org/10.1016%2Fj.spl.2021.109306)

[^9]: See also Nicolas, André (January 7, 2019). ["Finding mode in Binomial distribution"](https://math.stackexchange.com/q/117940). *[Stack Exchange](https://en.wikipedia.org/wiki/Stack_Exchange "Stack Exchange")*.

[^10]: Neumann, P. (1966). "Über den Median der Binomial- and Poissonverteilung". *Wissenschaftliche Zeitschrift der Technischen Universität Dresden* (in German). **19**: 29–33.

[^11]: Lord, Nick. (July 2010). "Binomial averages when the mean is an integer", [The Mathematical Gazette](https://en.wikipedia.org/wiki/The_Mathematical_Gazette "The Mathematical Gazette") 94, 331-332.

[^12]: Kaas, R.; Buhrman, J.M. (1980). "Mean, Median and Mode in Binomial Distributions". *Statistica Neerlandica*. **34** (1): 13–18. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1111/j.1467-9574.1980.tb00681.x](https://doi.org/10.1111%2Fj.1467-9574.1980.tb00681.x).

[^13]: Hamza, K. (1995). "The smallest uniform upper bound on the distance between the mean and the median of the binomial and Poisson distributions". *Statistics & Probability Letters*. **23**: 21–25. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1016/0167-7152(94)00090-U](https://doi.org/10.1016%2F0167-7152%2894%2900090-U).

[^14]: Nowakowski, Sz. (2021). "Uniqueness of a Median of a Binomial Distribution with Rational Probability". *Advances in Mathematics: Scientific Journal*. **10** (4): 1951–1958. [arXiv](https://en.wikipedia.org/wiki/ArXiv_(identifier) "ArXiv (identifier)"):[2004.03280](https://arxiv.org/abs/2004.03280). [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.37418/amsj.10.4.9](https://doi.org/10.37418%2Famsj.10.4.9). [ISSN](https://en.wikipedia.org/wiki/ISSN_(identifier) "ISSN (identifier)") [1857-8365](https://search.worldcat.org/issn/1857-8365). [S2CID](https://en.wikipedia.org/wiki/S2CID_(identifier) "S2CID (identifier)") [215238991](https://api.semanticscholar.org/CorpusID:215238991).

[^15]: Arratia, R.; Gordon, L. (1989). "Tutorial on large deviations for the binomial distribution". *Bulletin of Mathematical Biology*. **51** (1): 125–131. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1007/BF02458840](https://doi.org/10.1007%2FBF02458840). [PMID](https://en.wikipedia.org/wiki/PMID_(identifier) "PMID (identifier)") [2706397](https://pubmed.ncbi.nlm.nih.gov/2706397). [S2CID](https://en.wikipedia.org/wiki/S2CID_(identifier) "S2CID (identifier)") [189884382](https://api.semanticscholar.org/CorpusID:189884382).

[^16]: Ash, Robert B. (1990). *Information Theory*. Dover Publications. p. 115. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-486-66521-4](https://en.wikipedia.org/wiki/Special:BookSources/978-0-486-66521-4 "Special:BookSources/978-0-486-66521-4").

[^17]: Matoušek, J.; Vondrak, J. ["The Probabilistic Method"](https://www.cs.cmu.edu/afs/cs.cmu.edu/academic/class/15859-f09/www/handouts/matousek-vondrak-prob-ln.pdf) (PDF). *lecture notes*. [Archived](https://ghostarchive.org/archive/20221009/https://www.cs.cmu.edu/afs/cs.cmu.edu/academic/class/15859-f09/www/handouts/matousek-vondrak-prob-ln.pdf) (PDF) from the original on 2022-10-09.

[^18]: Wilcox, Rand R. (1979). ["Estimating the Parameters of the Beta-Binomial Distribution"](http://journals.sagepub.com/doi/10.1177/001316447903900302). *Educational and Psychological Measurement*. **39** (3): 527–535. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1177/001316447903900302](https://doi.org/10.1177%2F001316447903900302). [ISSN](https://en.wikipedia.org/wiki/ISSN_(identifier) "ISSN (identifier)") [0013-1644](https://search.worldcat.org/issn/0013-1644). [S2CID](https://en.wikipedia.org/wiki/S2CID_(identifier) "S2CID (identifier)") [121331083](https://api.semanticscholar.org/CorpusID:121331083).

[^19]: Marko Lalovic ([https://stats.stackexchange.com/users/105848/marko-lalovic](https://stats.stackexchange.com/users/105848/marko-lalovic)), Jeffreys prior for binomial likelihood, URL (version: 2019-03-04): [https://stats.stackexchange.com/q/275608](https://stats.stackexchange.com/q/275608)

[^20]: Razzaghi, Mehdi (2002). ["On the estimation of binomial success probability with zero occurrence in sample"](https://doi.org/10.22237%2Fjmasm%2F1036110000). *Journal of Modern Applied Statistical Methods*. **1** (2) jmasm.eP1673: 326–332. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.22237/jmasm/1036110000](https://doi.org/10.22237%2Fjmasm%2F1036110000).

[^21]: Brown, Lawrence D.; Cai, T. Tony; DasGupta, Anirban (2001), ["Interval Estimation for a Binomial Proportion"](http://www-stat.wharton.upenn.edu/~tcai/paper/html/Binomial-StatSci.html), *Statistical Science*, **16** (2): 101–133, [CiteSeerX](https://en.wikipedia.org/wiki/CiteSeerX_(identifier) "CiteSeerX (identifier)") [10.1.1.323.7752](https://citeseerx.ist.psu.edu/viewdoc/summary?doi=10.1.1.323.7752), [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1214/ss/1009213286](https://doi.org/10.1214%2Fss%2F1009213286), retrieved 2015-01-05

[^22]: Agresti, Alan; Coull, Brent A. (May 1998), ["Approximate is better than 'exact' for interval estimation of binomial proportions"](http://www.stat.ufl.edu/~aa/articles/agresti_coull_1998.pdf) (PDF), *The American Statistician*, **52** (2): 119–126, [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.2307/2685469](https://doi.org/10.2307%2F2685469), [JSTOR](https://en.wikipedia.org/wiki/JSTOR_(identifier) "JSTOR (identifier)") [2685469](https://www.jstor.org/stable/2685469), retrieved 2015-01-05

[^23]: Gulotta, Joseph. ["Agresti-Coull Interval Method"](https://pellucid.atlassian.net/wiki/spaces/PEL/pages/25722894/Agresti-Coull+Interval+Method#:~:text=The%20Agresti%2DCoull%20Interval%20Method,%2C%20or%20per%20100%2C000%2C%20etc). *pellucid.atlassian.net*. Retrieved 18 May 2021.

[^24]: ["Confidence intervals"](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm). *itl.nist.gov*. Retrieved 18 May 2021.

[^25]: Pires, M. A. (2002). ["Confidence intervals for a binomial proportion: comparison of methods and software evaluation"](https://www.math.tecnico.ulisboa.pt/~apires/PDFs/AP_COMPSTAT02.pdf) (PDF). In Klinke, S.; Ahrend, P.; Richter, L. (eds.). *Proceedings of the Conference CompStat 2002*. Short Communications and Posters. [Archived](https://ghostarchive.org/archive/20221009/https://www.math.tecnico.ulisboa.pt/~apires/PDFs/AP_COMPSTAT02.pdf) (PDF) from the original on 2022-10-09.

[^26]: Wilson, Edwin B. (June 1927), ["Probable inference, the law of succession, and statistical inference"](https://web.archive.org/web/20150113082307/http://psych.stanford.edu/~jlm/pdfs/Wison27SingleProportion.pdf) (PDF), *Journal of the American Statistical Association*, **22** (158): 209–212, [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.2307/2276774](https://doi.org/10.2307%2F2276774), [JSTOR](https://en.wikipedia.org/wiki/JSTOR_(identifier) "JSTOR (identifier)") [2276774](https://www.jstor.org/stable/2276774), archived from [the original](http://psych.stanford.edu/~jlm/pdfs/Wison27SingleProportion.pdf) (PDF) on 2015-01-13, retrieved 2015-01-05

[^27]: ["Confidence intervals"](http://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm). *Engineering Statistics Handbook*. NIST/Sematech. 2012. Retrieved 2017-07-23.

[^28]: Dekking, F.M.; Kraaikamp, C.; Lopohaa, H.P.; Meester, L.E. (2005). [*A Modern Introduction of Probability and Statistics*](https://www.springer.com/gp/book/9781852338961) (1 ed.). Springer-Verlag London. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-1-84628-168-6](https://en.wikipedia.org/wiki/Special:BookSources/978-1-84628-168-6 "Special:BookSources/978-1-84628-168-6").

[^29]: Wang, Y. H. (1993). ["On the number of successes in independent trials"](https://web.archive.org/web/20160303182353/http://www3.stat.sinica.edu.tw/statistica/oldpdf/A3n23.pdf) (PDF). *Statistica Sinica*. **3** (2): 295–312. Archived from [the original](http://www3.stat.sinica.edu.tw/statistica/oldpdf/A3n23.pdf) (PDF) on 2016-03-03.

[^30]: Katz, D.; et al. (1978). "Obtaining confidence intervals for the risk ratio in cohort studies". *Biometrics*. **34** (3): 469–474. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.2307/2530610](https://doi.org/10.2307%2F2530610). [JSTOR](https://en.wikipedia.org/wiki/JSTOR_(identifier) "JSTOR (identifier)") [2530610](https://www.jstor.org/stable/2530610).

[^31]: Taboga, Marco. ["Lectures on Probability Theory and Mathematical Statistics"](https://www.statlect.com/probability-distributions/binomial-distribution#hid3). *statlect.com*. Retrieved 18 December 2017.

[^32]: [Box, George E.P.](https://en.wikipedia.org/wiki/George_E._P._Box "George E. P. Box"); [Hunter, William Gordon](https://en.wikipedia.org/wiki/William_Hunter_(statistician) "William Hunter (statistician)"); Hunter, J. Stuart (1978). [*Statistics for Experimenters: Design, Innovation, and Discovery*](https://archive.org/details/statisticsforexp00geor). Wiley. p. [130](https://archive.org/details/statisticsforexp00geor/page/130). [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-471-09315-2](https://en.wikipedia.org/wiki/Special:BookSources/978-0-471-09315-2 "Special:BookSources/978-0-471-09315-2").

[^33]: Chen, Zac (2011). *H2 Mathematics Handbook* (1 ed.). Singapore: Educational Publishing House. p. 350. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-981-4288-48-4](https://en.wikipedia.org/wiki/Special:BookSources/978-981-4288-48-4 "Special:BookSources/978-981-4288-48-4").

[^34]: ["6.4: Normal Approximation to the Binomial Distribution - Statistics LibreTexts"](https://web.archive.org/web/20230529211919/https://stats.libretexts.org/Courses/Las_Positas_College/Math_40:_Statistics_and_Probability/06:_Continuous_Random_Variables_and_the_Normal_Distribution/6.04:_Normal_Approximation_to_the_Binomial_Distribution). 2023-05-29. Archived from the original on 2023-05-29. Retrieved 2023-10-07.

[^35]: [NIST](https://en.wikipedia.org/wiki/NIST "NIST") / [SEMATECH](https://en.wikipedia.org/wiki/SEMATECH "SEMATECH"), ["7.2.4. Does the proportion of defectives meet requirements?"](http://www.itl.nist.gov/div898/handbook/prc/section2/prc24.htm) *e-Handbook of Statistical Methods.*

[^36]: ["12.4 – Approximating the Binomial Distribution | STAT 414"](https://web.archive.org/web/20230328081322/https://online.stat.psu.edu/stat414/lesson/12/12.4). *Pennstate: Statistics Online Courses*. 2023-03-28. Archived from the original on 2023-03-28. Retrieved 2023-10-08.

[^37]: Chen, Zac (2011). *H2 mathematics handbook* (1 ed.). Singapore: Educational publishing house. p. 348. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-981-4288-48-4](https://en.wikipedia.org/wiki/Special:BookSources/978-981-4288-48-4 "Special:BookSources/978-981-4288-48-4").

[^38]: [NIST](https://en.wikipedia.org/wiki/NIST "NIST") / [SEMATECH](https://en.wikipedia.org/wiki/SEMATECH "SEMATECH"), ["6.3.3.1. Counts Control Charts"](http://www.itl.nist.gov/div898/handbook/pmc/section3/pmc331.htm), *e-Handbook of Statistical Methods.*

[^39]: ["The Connection Between the Poisson and Binomial Distributions"](https://web.archive.org/web/20230313085931/https://mathcenter.oxford.emory.edu/site/math117/connectingPoissonAndBinomial/). 2023-03-13. Archived from the original on 2023-03-13. Retrieved 2023-10-08.

[^40]: Novak S.Y. (2011) Extreme value methods with applications to finance. London: CRC/ Chapman & Hall/Taylor & Francis. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [9781-43983-5746](https://en.wikipedia.org/wiki/Special:BookSources/9781-43983-5746 "Special:BookSources/9781-43983-5746").

[^41]: [MacKay, David J. C.](https://en.wikipedia.org/wiki/David_J._C._MacKay "David J. C. MacKay") (2003). *Information Theory, Inference and Learning Algorithms* (1st ed.). [Cambridge University Press](https://en.wikipedia.org/wiki/Cambridge_University_Press "Cambridge University Press"). [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-521-64298-9](https://en.wikipedia.org/wiki/Special:BookSources/978-0-521-64298-9 "Special:BookSources/978-0-521-64298-9").

[^42]: ["Beta distribution"](https://www.statlect.com/probability-distributions/beta-distribution).

[^43]: [Devroye, Luc](https://en.wikipedia.org/wiki/Luc_Devroye "Luc Devroye") (1986) *Non-Uniform Random Variate Generation*, New York: Springer-Verlag. (See especially [Chapter X, Discrete Univariate Distributions](http://luc.devroye.org/chapter_ten.pdf))

[^44]: Kachitvichyanukul, V.; Schmeiser, B. W. (1988). "Binomial random variate generation". *Communications of the ACM*. **31** (2): 216–222. [doi](https://en.wikipedia.org/wiki/Doi_(identifier) "Doi (identifier)"):[10.1145/42372.42381](https://doi.org/10.1145%2F42372.42381). [S2CID](https://en.wikipedia.org/wiki/S2CID_(identifier) "S2CID (identifier)") [18698828](https://api.semanticscholar.org/CorpusID:18698828).

[^45]: [Katz, Victor](https://en.wikipedia.org/wiki/Victor_J._Katz "Victor J. Katz") (2009). "14.3: Elementary Probability". *A History of Mathematics: An Introduction*. Addison-Wesley. p. 491. [ISBN](https://en.wikipedia.org/wiki/ISBN_(identifier) "ISBN (identifier)") [978-0-321-38700-4](https://en.wikipedia.org/wiki/Special:BookSources/978-0-321-38700-4 "Special:BookSources/978-0-321-38700-4").

[^46]: [Mandelbrot, B. B.](https://en.wikipedia.org/wiki/Benoit_Mandelbrot "Benoit Mandelbrot"), Fisher, A. J., & Calvet, L. E. (1997). A multifractal model of asset returns. *3.2 The Binomial Measure is the Simplest Example of a Multifractal*
{% endraw %}
