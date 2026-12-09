---
date: 2026-12-09
---
$e^{i\theta} = \cos\theta + i\sin\theta$

## Proof with [[Taylor series]]

$$
\begin{aligned}
e^x &= 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \frac{x^4}{4!} + \dots \\
e^{i\theta} &= 1 + i\theta - \frac{\theta^2}{2!} - \frac{\theta^3}{3!}i + \frac{\theta^4}{4!} + \frac{\theta^5}{5!}i - \frac{\theta^6}{6!} \dots \\
&= \left(1 - \frac{\theta^2}{2!} + \frac{\theta^4}{4!} - \frac{\theta^6}{6!} + \dots\right) + i\left(\theta - \frac{\theta^3}{3!} + \frac{\theta^5}{5!} + \dots\right) \\
&= \cos\theta + i\sin\theta
\end{aligned}
$$
