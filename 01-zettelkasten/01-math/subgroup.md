---
date: 2026-12-07
src:
    -   https://math.libretexts.org/Bookshelves/Abstract_and_Geometric_Algebra/Abstract_Algebra%3A_Theory_and_Applications_(Judson)/03%3A_Groups/3.09%3A_Subgroups
    -   https://en.wikipedia.org/wiki/Subgroup
---
parent: [[group]]

$(H, \ast)$ is a subgroup of $(G, \ast)$ iff:

*   $H$ is a [[subset]] of $G$
*   $(H, \ast)$ is a group

equivalently, $H$ is:

*   nonempty
*   closed under products and inverses
    *   equivalently: for every $a$ and $b$ in $H,$ $ab^{-1}$ is also in $H$

$H=\{e\}$ is the trivial subgroup.

If $H$ is a [[proper-subset]], it's a proper subgroup.

## Proposition

A subset $H$ of $G$ is a subgroup iff:

1.  the identity $e$ of $G$ is in $H$
    *   goal: $e_H=e$ ($e$ is the identity of $G$)
        *   proof:
            *   $e_H e_H = e_H$
            *   $ee_H = e_H e = e_H$ by definition $e_H \in G$
            *   $ee_H = e_H e_H$
            *   $e = e_H$ by right hand cancellation[^1]
2.  if $h_1, h_2 \in H,$ then $h_1h_2 \in H$
    *   proof: by definition $H$ is a group
3.  if $h \in H,$ then $h^{-1} \in H$
    *   proof:
        *   $\exists h' \in H$ such that $hh'=h'h=e$ since $H$ is a group
        *   $h' \in G$ by definition $H \subseteq G$
        *   $h'=h^{-1}$ by uniqueness of inverses (see [[group]])

[^1]: Left/right hand cancellation works in groups because every element has an inverse. See: [[mul-cancel-proof-lean]].
