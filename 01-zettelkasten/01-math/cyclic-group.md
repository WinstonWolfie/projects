---
date: 2026-12-09
src:
    -   https://en.wikipedia.org/wiki/Cyclic_group
    -   https://math.libretexts.org/Bookshelves/Abstract_and_Geometric_Algebra/Abstract_Algebra%3A_Theory_and_Applications_(Judson)/04%3A_Cyclic_Groups/4.01%3A_Cyclic_Subgroups
---
parent: [[group]]  
child: [[cyclic-subgroup]]

A cyclic group is a group [[generator|generated]] by a single element $G= \langle g \rangle.$ It's equal to one of its [[cyclic-subgroup|cyclic subgroups]].

## Example

![[6th-roots-of-unity.webp]]

Figure: 6th [[root-of-unity|roots of unity]] form a cyclic group under multiplication. Note that $z$ is a generator but $z^2$ is not.

## Theorem

Every cyclic group is abelian.

### Proof

Let $G=\langle a\rangle.$ For any $a^r,a^s\in G,$

$$
a^r a^s=a^{r+s}=a^{s+r}=a^s a^r
$$

hence $G$ is abelian.
