> [!PDF|] [[Abstract Algebra - Applications to Galois Theory, Algebraic Geometry, Representation Theory and Cryptography.pdf#page=20&selection=396,0,406,1|Abstract Algebra - Applications to Galois Theory, Algebraic Geometry, Representation Theory and Cryptography, p.20]]
> > *Proof*. Since a [[field]] $K$ is already a [[commutative ring]] with [[identity element|identity]], we must only show that there are no [[zero divisor]]s in $K.$
> >
> > Suppose that $ab = 0$ with $a \ne 0.$ Since $K$ is a field and $a$ is nonzero, it has an inverse $a^{-1}.$ Hence,
> >
> > $$
> > a^{-1}(ab) = a^{-1}0 = 0 \implies (a^{-1}a)b = 0 \implies b = 0.
> > $$
> >
> > Therefore, $K$ has no zero divisors and must be an integral domain.
>
>

My proof by contradiction:

$$
a \neq 0, \exists b \neq 0, \text{ s.t. } ab = 0, a, b \in K
$$

$$
a \cdot a^{-1} = 1
$$

(every nonzero element in a field has a [[multiplicative inverse]])

$$
a^{-1} \cdot (ab) = a^{-1} \cdot 0
$$

$$
(a^{-1} \cdot a)b = 0
$$

(by [[associativity]] and 0 is an [[absorbing element]] in a [[ring]])

$$
b = 0
$$

a contradiction, therefore there are no nonzero zero divisors in $K.$
