---
title: Finite integral domain
source: https://math.stackexchange.com/questions/1556415/finite-integral-domain
author:
  - "[[Peter Liu]]"
  - "[[c252]]"
published: 2015-12-02
created: 2026-10-02
description: Q&A for professional and enthusiast programmers
tags:
  - clippings
---

I encountered a problem:

> Every finite integral domain is isomorphic to $\mathbb{ Z }_{p}.$

I know that finite integral domain is isomorphic to a field, but I have no idea on how to construct a homomorphism to $\mathbb{Z}_{p}$ (or maybe it is wrong, but I haven come up with a counterexample).

---

Thanks to @shery and @lhf, the conterexamples come from their comments.

A finite integral domain which actually is a (finite) field will have the order of the form ${p}^{n},$ where $p$ is a prime. Then when $n > 1,$ it is not isomorphic to $\mathbb{Z}_{p^{n}}$ since $\mathbb{Z}_{p^{n}}$ is not a field.

---

The smallest counter example would be the integral domain

$$
R = \left\{
\begin{pmatrix}1 & 0\\ 0 & 1\end{pmatrix},
\begin{pmatrix}0 & 1\\ 1 & 1\end{pmatrix},
\begin{pmatrix}1 & 1\\ 1 & 0\end{pmatrix},
\begin{pmatrix}0 & 0\\ 0 & 0\end{pmatrix}
\right\}
$$

 under matrix multiplication and addition.
