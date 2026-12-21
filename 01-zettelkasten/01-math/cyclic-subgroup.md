---
date: 2026-12-09
src:
    -   https://en.wikipedia.org/wiki/Cyclic_group
    -   https://math.libretexts.org/Bookshelves/Abstract_and_Geometric_Algebra/Abstract_Algebra%3A_Theory_and_Applications_(Judson)/04%3A_Cyclic_Groups/4.01%3A_Cyclic_Subgroups
status: almost finished
---
parents:
    *   [[cyclic-group]]
    *   [[subgroup]]

For any element $g$ in any group $G,$ one can form the subgroup that consists of all its integer powers: $\langle g \rangle = \{ g^k \mid k \in {\mathbb Z} \},$ called the cyclic subgroup [[generator|generated]] by $g.$

## Theorem

$\langle g \rangle = \{ g^k \mid k \in {\mathbb Z} \}$ is a subgroup of $G.$

### Proof

*   identity: $g^0=e \in \langle g \rangle$
*   closure: $g^ma^n=g^{m+n} \in \langle g \rangle$
*   inverse: $g^n \in \langle g \rangle \implies g^{-n} \in \langle g \rangle$

### Corollary

$\langle g \rangle$ is the smallest subgroup of $G$ that contains $g.$

**Proof.** Any subgroup $H$ of $G$ containing $g$ must contain all powers of $g$ by closure, hence $H$ contains $\langle g \rangle.$
