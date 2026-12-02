A subring of a [[ring]] $(R, +, \ast, 0, 1)$ is a subset $S$ of $R$ that preserves the structure of the ring, i.e. a ring $(S, +, \ast, 0, 1)$ with $S \subseteq R.$ Equivalently, it is both a [[subgroup]] of $(R, +, 0)$ and a [submonoid](https://en.wikipedia.org/wiki/Submonoid "Submonoid") of $(R, \ast, 1).$

Equivalently, S is a subring [if and only if](https://en.wikipedia.org/wiki/If_and_only_if "If and only if") it contains the multiplicative identity of R, and is [[closure|closed]] under multiplication and subtraction.

Also see [[substructure]].

## Examples

- The [ring of integers](https://en.wikipedia.org/wiki/Ring_of_integers "Ring of integers") ${\displaystyle \mathbb {Z} }$ is a subring of both the [[field]] of [[real number]]s and the [polynomial ring](https://en.wikipedia.org/wiki/Polynomial_ring "Polynomial ring") ${\displaystyle \mathbb {Z} [X]}.$
- ${\displaystyle \mathbb {Z} }$ and its quotients ${\displaystyle \mathbb {Z} /n\mathbb {Z} }$ have no subrings (with multiplicative identity) other than the full ring.
	- Because it must contains 1, so if it's not the full ring it wouldn't be closed.

> [!PDF|] [[Abstract Algebra - Applications to Galois Theory, Algebraic Geometry, Representation Theory and Cryptography.pdf#page=23&selection=5,0,337,1|Abstract Algebra - Applications to Galois Theory, Algebraic Geometry, Representation Theory and Cryptography, p.23]]
> > **Example 1.4.4.** Show that the set of real numbers of the form
> >
> > $$
> > S = \{u + v\sqrt{2} : u, v \in \mathbb{Q}\}
> > $$
> >
> > is a subring of $\mathbb{R}.$
> >
> > Here, $1 + \sqrt{2} \in S;$ therefore, $S$ is nonempty. Suppose $a = u_1 + v_1\sqrt{2}$ and $b = u_2 + v_2\sqrt{2}$ are two elements of $S.$ Then
> >
> > $$
> > a + b = (u_1 + v_1\sqrt{2}) + (u_2 + v_2\sqrt{2}) = u_1 + u_2 + (v_1 + v_2)\sqrt{2} \in S
> > $$
> > $$
> > a - b = (u_1 + v_1\sqrt{2}) - (u_2 + v_2\sqrt{2}) = u_1 - u_2 + (v_1 - v_2)\sqrt{2} \in S
> > $$
> > $$
> > a \cdot b = (u_1 + v_1\sqrt{2})(u_2 + v_2\sqrt{2}) = (u_1u_2 + 2v_1v_2) + (u_1v_2 + v_1u_2)\sqrt{2} \in S.
> > $$
> >
> > Therefore, $S$ is a subring.
> >
> > In fact, $S$ is a field because $\frac{1}{u + v\sqrt{2}} = \frac{u}{u^2 - 2v^2} - \frac{v\sqrt{2}}{u^2 - v^2}$ if $(u, v) \ne (0, 0).$
>
>
