---
title:
source: https://math.stackexchange.com/questions/3646677/is-complex-mathbbc-a-galois-extension-of-rationals-mathbbq
author:
  - "[[Qiaochu Yuan]]"
published: 2020-04-27
created: 2026-08-31
description: Q&A for professional and enthusiast programmers
tags:
  - clippings
---

I would like to ask the following:

> Is $\mathbb{C}$ the Galois extension of $\mathbb{Q}?$

I considered the Galois extension in a finite field, thus I am stuck here.

I think $\mathbb{C}$ is not the finite extension of $\mathbb{Q},$ because it is not an algebraic extension. ($\pi$ is not algebraic over $\mathbb{Q},$ and we have the proposition "finite extension is algebraic extension").

Please help me.

---

I think the current answer to this question is quite wrong. Every source I'm aware of defines a Galois extension to be algebraic, and Galois theory does not work without this assumption. [[Galois extension]] If there are sources that don't use this assumption then I think they're just wrong.

In some places you might see the notation $\text{Gal}(L/K)$ used to refer to the automorphism group of $L$ over $K$ even if $L$ is not Galois. In my opinion this notation is also wrong. It should be $\text{Aut}(L/K)$ in the general case and $\text{Gal}$ should be reserved for Galois extensions.
