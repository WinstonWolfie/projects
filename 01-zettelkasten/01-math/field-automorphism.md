---
date: 2026-12-05
---
parents:
*   [[field]]
*   [[automorphism]]

Simply put, a field automorphism is a bijective map $\sigma$ that preserves addition and multiplication:

$$
\sigma(x+y)=\sigma(x)+\sigma(y),\qquad
\sigma(xy)=\sigma(x)\sigma(y).
$$

So it's a *symmetry* of the field: it rearranges its elements without breaking its operations.

## Example

Define $\sigma(a+b\sqrt 2)=a-b\sqrt 2.$ It can be proved that $\sigma$ preserves addition and multiplication by letting $x=a+b\sqrt2$ and $y=c+d\sqrt2.$ Automorphisms of $\mathbb Q (\sqrt 2)$ that fix $\mathbb Q$ are:

1.  the identity map $\mathrm {id}(a+b\sqrt 2)=a+b\sqrt 2$
2.  $\sigma.$

Fixing $\mathbb Q$ means the rational part $a$ would not change in $\sigma:$

$\sigma(q)=q \qquad \text{for all } q\in\mathbb Q$

since $q=a+0\sqrt 2.$

To summarise, automorphisms of $\mathbb Q (\sqrt 2)$ that fix $\mathbb Q$ are the symmetries of [[field-extension]] $\mathbb Q (\sqrt 2)/\mathbb Q.$ They are denoted as:

$$
\operatorname{Aut}\big(\mathbb Q(\sqrt2)/\mathbb Q\big)
=
\operatorname{Gal}\big(\mathbb Q(\sqrt2)/\mathbb Q\big)
=
\{\mathrm{id},\sigma\}
$$

which is called the [[galois-group]] of $\mathbb Q (\sqrt 2)/\mathbb Q.$
