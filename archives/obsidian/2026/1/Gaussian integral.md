The [[Gauss]]ian [[integration|integral]] is about how the area under the [[normal distribution]] curve is the square root of [[pi]]:

$$
\int_{-\infty}^\infty e^{-x^2}\,dx = \sqrt{\pi}.
$$

A simple proof would start with its square:

$$
\left(\int_{-\infty}^{\infty} e^{-x^2}\,dx\right)^2 = \int_{-\infty}^{\infty} e^{-x^2}\,dx \int_{-\infty}^{\infty} e^{-y^2}\,dy = \int_{-\infty}^{\infty}  \int_{-\infty}^{\infty} e^{-\left(x^2+y^2\right)}\, dx\,dy.
$$

Consider the function $e^{-\left(x^2 + y^2\right)} = e^{-r^{2}}$ on the plane $\mathbb{R}^2:$

$$
\begin{align}
  \iint_{\mathbb R^2} e^{-\left(x^2 + y^2\right)}dx\,dy
  &= \int_0^\infty 2\pi r \cdot e^{-r^2}\,dr \\[6pt]
  &= \pi \int_0^\infty 2r \cdot e^{-r^2}\,dr,
\end{align}
$$

note that $(-e^{-r^2})'=2re^{-r^2},$ so the integral becomes

$$
\pi \left[-e^{-\infty^2}-(-e^{-0^2}) \right]=\pi.
$$

![[Gaussian integral proof.png]]

See 3B1B's video: https://www.youtube.com/watch?v=cy8r7WSuT1I
