{% raw %}
The **hypergeometric distribution** is a [discrete probability distribution](https://en.wikipedia.org/wiki/Probability_distribution#Discrete_probability_distribution "Probability distribution") that describes the probability of ${\displaystyle k}$ successes in ${\displaystyle n}$ draws, *without* replacement, from a finite [population](https://en.wikipedia.org/wiki/Statistical_population "Statistical population") of size ${\displaystyle N}$ that contains exactly ${\displaystyle K}$ objects with that feature, where in each draw is either a success or a failure. In contrast, the [[binomial distribution]] describes the probability of ${\displaystyle k}$ successes in ${\displaystyle n}$ draws *with* replacement.

A [random variable](https://en.wikipedia.org/wiki/Random_variable "Random variable") ${\displaystyle X}$ follows the hypergeometric distribution if its [probability mass function](https://en.wikipedia.org/wiki/Probability_mass_function "Probability mass function") is given by

${\displaystyle p_{X}(k)=\Pr(X=k)={\frac {{\binom {K}{k}}{\binom {N-K}{n-k}}}{\binom {N}{n}}},}$

where

- ${\displaystyle N}$ is the population size,
- ${\displaystyle K}$ is the number of success states in the population,
- ${\displaystyle n}$ is the number of draws (i.e. quantity drawn in each trial),
- ${\displaystyle k}$ is the number of observed successes,
- ${\textstyle \textstyle {a \choose b}}$ is a [[binomial coefficient]].

### Example

The classical application of the hypergeometric distribution is **sampling without replacement**. Think of an [urn](https://en.wikipedia.org/wiki/Urn_problem "Urn problem") with two colors of [marbles](https://en.wikipedia.org/wiki/Marbles "Marbles"), red and green. Assume that there are **5** green and **45** red marbles in the urn. Standing next to the urn, you close your eyes and draw **10** marbles without replacement. What is the probability that exactly **4** of the **10** are green?

${\displaystyle P(X=4)=f(4;50,5,10)={{{5 \choose 4}{{45} \choose {6}}} \over {50 \choose 10}}={5\cdot 8145060 \over 10272278170}=0.003964583\dots .}$

### Multivariate hypergeometric distribution

Suppose there are 5 black, 10 white, and 15 red marbles in an urn. If six marbles are chosen without replacement, the probability that exactly two of each color are chosen is

${\displaystyle P(2{\text{ black}},2{\text{ white}},2{\text{ red}})={{{5 \choose 2}{10 \choose 2}{15 \choose 2}} \over {30 \choose 6}}=0.079575596816976}$

### Application to Texas hold'em poker

In [hold'em](https://en.wikipedia.org/wiki/Hold'em "Hold'em") poker players make the best hand they can combining the two cards in their hand with the 5 cards (community cards) eventually turned up on the table. The deck has 52 and there are 13 of each suit. For this example assume a player has 2 clubs in the hand and there are 3 cards showing on the table, 2 of which are also clubs. The player would like to know the probability of one of the next 2 cards to be shown being a club to complete the [flush](https://en.wikipedia.org/wiki/Flush_(poker) "Flush (poker)").

There are 4 clubs showing so there are 9 clubs still unseen. There are 5 cards showing (2 in the hand and 3 on the table) so there are ${\displaystyle 52-5=47}$ still unseen.

The probability that exactly one of the next two cards turned is a club can be calculated using hypergeometric with ${\displaystyle k=1,n=2,K=9}$ and ${\displaystyle N=47}$. (about 31.64%)

The probability that both of the next two cards turned are clubs can be calculated using hypergeometric with ${\displaystyle k=2,n=2,K=9}$ and ${\displaystyle N=47}$. (about 3.33%)

The probability that neither of the next two cards turned are clubs can be calculated using hypergeometric with ${\displaystyle k=0,n=2,K=9}$ and ${\displaystyle N=47}$. (about 65.03%)
{% endraw %}
