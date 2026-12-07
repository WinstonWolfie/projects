---
date: 2026-12-05
src:
  - https://math.libretexts.org/Bookshelves/Abstract_and_Geometric_Algebra/Abstract_Algebra%3A_Theory_and_Applications_(Judson)/03%3A_Groups/3.08%3A_Definitions_and_Examples
  - https://en.wikipedia.org/wiki/Group_(mathematics)
---
A group:

- is associative
- has an identity element
  - consequences:
    - the identity element is unique
    - every group is nonempty (at least has one element)
    - trivial group: singleton ${e}$ (cf. [[zero ring]])
- every element has an inverse
  - consequence: for each $a,$ $a^{-1}$ is unique
      - hypothesis: $a$ has both $b$ and $c$ as inverses
      - goal: $b=c$
      - proof:
        - $b=b \cdot e$
        - $b=b \cdot (a \cdot c)$ by $a$ and $c$ are inverses of each other
        - $b=(b \cdot a) \cdot c$ by associativity
        - $b=e \cdot c$ by $b$ is an inverse of $a$
        - $b=c$

Examples:

- [[integers mod n]] with addition
- symmetries of a triangle
  - [[symmetries of an equilateral triangle]]
- symmetries of a rectangle
- [[Z5]]
- [[U(8)]]

Non-examples:

- [[Z6]] with modular multiplication (2 has no multiplicative inverse)
