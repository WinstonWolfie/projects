> [!PDF|] [[Abstract Algebra - Applications to Galois Theory, Algebraic Geometry, Representation Theory and Cryptography.pdf#page=22&selection=6,0,201,11|Abstract Algebra - Applications to Galois Theory, Algebraic Geometry, Representation Theory and Cryptography, p.22]]
> > *Proof*. Let $K$ be a finite [[integral domain]]. We must show that $K$ is a [[field]]. It is clearly sufficient to show that each nonzero element of $K$ is a [[unit]]. Let
> >
> > $$\{0, 1, r_1, \ldots, r_n\}$$
> >
> > be the elements of $K.$ Let $r_i$ be a fixed nonzero element and multiply each element of $K$ by $r_i$ on the left. Now
> >
> > $$\text{if } r_i r_j = r_i r_k, \text{ then } r_i(r_j - r_k) = 0.$$
> >
> > Since $r_i \neq 0,$ it follows that $r_j - r_k = 0$ or $r_j = r_k.$ Therefore, all the products $r_i r_j$ are distinct. Hence,
> >
> > $$R = \{0, 1, r_1, \ldots, r_n\} = r_iR = \{0, r_i, r_i r_1, \ldots, r_i r_n\}. \tag{1}$$
> >
> > Therefore, the identity element 1 must be in the right-hand list; that is, there is an $r_j$ such that $r_i r_j = 1.$ Therefore, $r_i$ has a multiplicative inverse and is, hence, a unit. Therefore, $K$ is a field.
>
>

$R = r_iR$ in $\ref{eq:1}$ because: 1) $R$ is [[closure|closed]] so $r_i r_j$ must also be in $R;$ 2) if all products $r_i r_j$ are in $R$ but also distinct, they must be all elements of $R.$ See [[Pigeonhole principle]].

An elementary example is [[integers modulo p]].

Note that a ring has to be closed, so a finite ring almost always takes the form of $\mathbb Z/n\mathbb Z,$ ie, [[modular arithmetic|mod]] something. See [[Clippings/Order of finite integral domain]] which discussed that a finite integral domain will have the order of the form $p^n,$ where $p$ is a prime (to be proved; still yet to understand). Compare [[finite field of order 4]], which is an integral domain, but having a non-prime order.
