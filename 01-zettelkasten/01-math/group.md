---
date: 2026-12-05
src:
    -   https://math.libretexts.org/Bookshelves/Abstract_and_Geometric_Algebra/Abstract_Algebra%3A_Theory_and_Applications_(Judson)/03%3A_Groups/3.08%3A_Definitions_and_Examples
    -   https://en.wikipedia.org/wiki/Group_(mathematics)
---
Group axioms:

1.  associativity
2.  identity element
    *   consequences:
        *   the identity element is unique
        *   every group is nonempty (at least has one element)
        *   trivial group: singleton ${e}$ (cf. [[zero-ring]])
3.  inverse element
    *   consequence: for each $a,$ $a^{-1}$ is unique
        *   hypothesis: $a$ has both $b$ and $c$ as inverses
        *   goal: $b=c$
        *   proof:
            *   $b=b \cdot e$
            *   $b=b \cdot (a \cdot c)$ since $a$ and $c$ are inverses of each other
            *   $b=(b \cdot a) \cdot c$ by associativity
            *   $b=e \cdot c$ since $b$ is an inverse of $a$
            *   $b=c$

Examples:

*   [$\mathbb{Z}_n$](zn.md) with addition
*   symmetries of a triangle
*   [[symmetries-equilateral-triangle]]
*   symmetries of a rectangle
*   [$\mathbb{Z}_5$](z5.md)
*   [$U(n)$](u8.md)

Non-examples:

*   $\mathbb{Z}_6$ with multiplication (2 has no multiplicative inverse)
