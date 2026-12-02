The [Wikipedia page](https://en.wikipedia.org/wiki/Birthday_problem) does a pretty good job at explaining this.

For 23 people, the probability that they have different birthdays are given by

$$
P(A')={\frac {365}{365}}\times {\frac {364}{365}}\times {\frac {363}{365}}\times {\frac {362}{365}}\times \cdots \times {\frac {343}{365}}
$$

which is about 0.492703, so the probability that any two of them having same birthdays is about 1 − 0.492703 = 0.507297 (50.7297%).

For 70 people, the probability of same birthdays is about 99.9%.

A good approximation is:

$$
p(n)\approx 1-e^{-{\frac {n^{2}}{730}}}
$$

where 730 is double the number of days, $n$ is the number of people.

Common formula:

$$
{\begin{aligned}p(n,d)&\approx 1-e^{-{\frac {n(n-1)}{2d}}}\\[6pt]&\approx 1-e^{-{\frac {n^{2}}{2d}}}.\end{aligned}}
$$

Note that $e^{-0.7} \approx 0.496585,$ thus when $\frac{n^2}{2d} > 0.7,$ it's likely that $p(n, d) > 0.5.$
