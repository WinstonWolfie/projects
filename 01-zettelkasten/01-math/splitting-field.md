---
date: 2026-12-10
---
A splitting field of a polynomial in a field $K$ is the smallest [[field-extension]] of $K$ over which the polynomial decomposes into linear factors (ie, splits).

Simply put, we can use it to find the smallest field that contain roots of a polynomial. For example, the splitting field of $x^2-2$ is $\mathbb Q (\sqrt 2).$ Key points are:

*   $x^2-2$ does not have roots in $\mathbb Q$
*   in $\mathbb R,$ its roots are $\sqrt 2$ and $-\sqrt 2$
*   the smallest field that contains $\sqrt 2$ and $-\sqrt 2$ is $\mathbb Q (\sqrt 2).$ See [[why-smallest-field-containing-sqrt2-is-q-sqrt2]].

This is splitting field's first purpose.

## Example

Let $\omega=e^{2\pi i/n}$ be a [primitive $n$th root of unity](root-of-unity.md#primitive-nth-roots-of-unity). Then its powers $1,\omega,\omega^2,\dots,\omega^{n-1}$ are exactly all the $n$th roots of unity. The polynomial $x^n-1$ has roots exactly the $n$th roots of unity. $\mathbb Q (\omega)$ is the smallest field over $\mathbb Q$ in which $x^n-1$ splits.
