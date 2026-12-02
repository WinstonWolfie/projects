---
title: "Bernoulli trial"
source: "https://en.wikipedia.org/wiki/Bernoulli_trial"
author:
  - "[[Wikipedia]]"
published: 2002-10-12
created: 2026-08-06
description:
tags:
  - "clippings"
---

![](https://upload.wikimedia.org/wikipedia/commons/thumb/1/1a/Bernoulli_trial_progression.svg/500px-Bernoulli_trial_progression.svg.png)

Graphs of probability P of not observing independent events each of probability p after n Bernoulli trials vs np for various. Three examples are shown: Blue curve: Throwing a 6-sided die 6 times gives a 33.5% chance that 6 (or any other given number) never turns up; it can be observed that as increases, the probability of a 1/ -chance event never appearing after tries rapidly converges to 1/e. Grey curve: To get 50-50 chance of throwing a Yahtzee (5 cubic dice all showing the same number) requires 0.69 × 1296 ~ 898 throws. Green curve: Drawing a card from a deck of playing cards without jokers 100 (1.92 52) times with replacement gives 85.7% chance of drawing the ace of spades at least once.

[[Bernoulli trial]] It is named after [Jacob Bernoulli](https://en.wikipedia.org/wiki/Jacob_Bernoulli "Jacob Bernoulli"), a 17th-century Swiss mathematician, who analyzed them in his **[Ars Conjectandi](https://en.wikipedia.org/wiki/Ars_Conjectandi "Ars Conjectandi")** (1713).[^1]

The mathematical formalization and advanced formulation of the Bernoulli trial is known as the [Bernoulli process](https://en.wikipedia.org/wiki/Bernoulli_process "Bernoulli process").

Since a Bernoulli trial has only two possible outcomes, it can be framed as a "yes or no" question. For example:

- Is the top card of a shuffled deck an ace?
- Was the newborn child a girl? (See [human sex ratio](https://en.wikipedia.org/wiki/Human_sex_ratio "Human sex ratio").)

Success and failure are in this context labels for the two outcomes, and should not be construed literally or as value judgments. More generally, given any [probability space](https://en.wikipedia.org/wiki/Probability_space "Probability space"), for any [event](https://en.wikipedia.org/wiki/Event_(probability_theory) "Event (probability theory)") (set of outcomes), one can define a Bernoulli trial according to whether the event occurred or not (event or [complementary event](https://en.wikipedia.org/wiki/Complementary_event "Complementary event")). Examples of Bernoulli trials include:

- [Flipping a coin](https://en.wikipedia.org/wiki/Flipping_a_coin "Flipping a coin"). In this context, obverse ("heads") conventionally denotes success and reverse ("tails") denotes failure. A [fair coin](https://en.wikipedia.org/wiki/Fair_coin "Fair coin") has the probability of success 0.5 by definition. In this case, there are exactly two possible outcomes.
- Rolling a die, where a six is "success" and everything else a "failure". In this case, there are six possible outcomes, and the event is a six; the complementary event "not a six" corresponds to the other five possible outcomes.
- In conducting a political [opinion poll](https://en.wikipedia.org/wiki/Opinion_poll "Opinion poll"), choosing a voter at random to ascertain whether that voter will vote "yes" in an upcoming referendum.

## Preliminary

Suppose there exists an experiment consisting of independently repeated trials, each of which has only two possible outcomes; called experimental Bernoulli trials. The collection of ${\displaystyle n}$ experimental realizations of success (1) and failure (0) will be defined by a Bernoulli random variable: ${\displaystyle bX_{r}|==>{x:bX_{r}==f(bX_{r}=x)::[x=1,x=0;;(p,p-1)]}}$

| ${\displaystyle p=total_{1}/n}$

Let ${\displaystyle p}$ be the probability of success in a Bernoulli trial, and ${\displaystyle q}$ be the probability of failure. Then the probability of success and the probability of failure sum to one, since these are complementary events: "success" and "failure" are [mutually exclusive](https://en.wikipedia.org/wiki/Mutually_exclusive "Mutually exclusive") and [exhaustive](https://en.wikipedia.org/wiki/Collectively_exhaustive_events "Collectively exhaustive events"). Thus, one has the following relations:

${\displaystyle p=1-q,\quad \quad q=1-p,\quad \quad p+q=1.}$

Alternatively, these can be stated in terms of [odds](https://en.wikipedia.org/wiki/Odds_(statistics) "Odds (statistics)"): given probability *${\displaystyle p}$* of success and *${\displaystyle q}$* of failure, the *odds for* are ${\displaystyle p:q}$ and the *odds against* are ${\displaystyle q:p.}$ These can also be expressed as numbers, by dividing, yielding the odds for, ${\displaystyle o_{f}}$, and the odds against, ${\displaystyle o_{a}}$:

${\displaystyle {\begin{aligned}o_{f}&=p/q=p/(1-p)=(1-q)/q\\o_{a}&=q/p=(1-p)/p=q/(1-q).\end{aligned}}}$

These are [multiplicative inverses](https://en.wikipedia.org/wiki/Multiplicative_inverse "Multiplicative inverse"), so they multiply to 1, with the following relations:

${\displaystyle o_{f}=1/o_{a},\quad o_{a}=1/o_{f},\quad o_{f}\cdot o_{a}=1.}$

In the case that a Bernoulli trial is representing an event from finitely many [equally likely outcomes](https://en.wikipedia.org/wiki/Equally_likely_outcomes "Equally likely outcomes"), where *${\displaystyle S}$* of the outcomes are success and *${\displaystyle F}$* of the outcomes are failure, the odds for are ${\displaystyle S:F}$ and the odds against are ${\displaystyle F:S.}$ This yields the following formulas for probability and odds:

${\displaystyle {\begin{aligned}p&=S/(S+F)\\q&=F/(S+F)\\o_{f}&=S/F\\o_{a}&=F/S.\end{aligned}}}$

Here the odds are computed by dividing the number of outcomes, not the probabilities, but the proportion is the same, since these ratios only differ by multiplying both terms by the same constant factor.

[Random variables](https://en.wikipedia.org/wiki/Random_variable "Random variable") describing Bernoulli trials are often encoded using the convention that 1 = "success", 0 = "failure".

Closely related to a Bernoulli trial is a binomial experiment, which consists of a fixed number ${\displaystyle n}$ of [statistically independent](https://en.wikipedia.org/wiki/Statistically_independent "Statistically independent") Bernoulli trials, each with a probability of success ${\displaystyle p}$, and counts the number of successes. A random variable corresponding to a binomial experiment is denoted by ${\displaystyle B(n,p)}$, and is said to have a *[binomial distribution](https://en.wikipedia.org/wiki/Binomial_distribution "Binomial distribution")*. The probability of exactly ${\displaystyle k}$ successes in the experiment ${\displaystyle B(n,p)}$ is given by:

${\displaystyle P(k)={n \choose k}p^{k}q^{n-k}}$

where ${\displaystyle {n \choose k}}$ is a [binomial coefficient](https://en.wikipedia.org/wiki/Binomial_coefficient "Binomial coefficient").

Bernoulli trials may also lead to [negative binomial distributions](https://en.wikipedia.org/wiki/Negative_binomial_distribution "Negative binomial distribution") (which count the number of successes in a series of repeated Bernoulli trials until a specified number of failures are seen), as well as various other distributions.

When multiple Bernoulli trials are performed, each with its own probability of success, these are sometimes referred to as [Poisson trials](https://en.wikipedia.org/wiki/Poisson_trial "Poisson trial").[^2]

## Examples

### Tossing coins

![](https://upload.wikimedia.org/wikipedia/commons/thumb/7/7f/Three_fair_coin_flips_tree_diagram.svg/250px-Three_fair_coin_flips_tree_diagram.svg.png)

Three fair coin flips tree diagram

Consider the simple experiment where a fair coin is tossed four times. Find the probability that exactly two of the tosses result in heads.

#### Solution

![](https://upload.wikimedia.org/wikipedia/commons/thumb/b/ba/Coin_flip_outcomes.png/250px-Coin_flip_outcomes.png)

A representation of the possible outcomes of flipping a fair coin four times in terms of the number of heads. As can be seen, the probability of getting exactly two heads in four flips is 6/16 = 3/8, which matches the calculations.

For this experiment, let a heads be defined as a *success* and a tails as a *failure.* Because the coin is assumed to be fair, the probability of success is ${\displaystyle p={\tfrac {1}{2}}}$. Thus, the probability of failure, ${\displaystyle q}$, is given by

${\displaystyle q=1-p=1-{\tfrac {1}{2}}={\tfrac {1}{2}}}$.

Using the equation above, the probability of exactly two tosses out of four total tosses resulting in a heads is given by:

${\displaystyle {\begin{aligned}P(2)&={4 \choose 2}p^{2}q^{4-2}\\&=6\times \left({\tfrac {1}{2}}\right)^{2}\times \left({\tfrac {1}{2}}\right)^{2}\\&={\dfrac {3}{8}}.\end{aligned}}}$

### Rolling dice

What is probability that when three independent fair six-sided dice are rolled, exactly two yield sixes?

#### Solution

![](https://upload.wikimedia.org/wikipedia/commons/thumb/0/0b/Binomial_trial_dice.svg/langegl-250px-Binomial_trial_dice.svg.png)

Probabilities of rolling k sixes from n independent fair dice, with crossed out dice denoting non-six rolls – 2 sixes out of 3 dice is circled

On one die, the probability of rolling a six, ${\displaystyle p={\tfrac {1}{6}}}$. Thus, the probability of not rolling a six, ${\displaystyle q=1-p={\tfrac {5}{6}}}$.

As above, the probability of exactly two sixes out of three,

${\displaystyle {\begin{aligned}P(2)&={3 \choose 2}p^{2}q^{3-2}\\&=3\times \left({\tfrac {1}{6}}\right)^{2}\times \left({\tfrac {5}{6}}\right)^{1}\\&={\dfrac {5}{72}}\approx 0.069.\end{aligned}}}$

[^1]: James Victor Uspensky: *Introduction to Mathematical Probability*, McGraw-Hill, New York 1937, page 45

[^2]: [Rajeev Motwani](https://en.wikipedia.org/wiki/Rajeev_Motwani "Rajeev Motwani") and P. Raghavan. Randomized Algorithms. Cambridge University Press, New York (NY), 1995, p.67-68
