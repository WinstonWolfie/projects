A magma is a set $M$ equipped with a [[closure|closed]] [[binary operation]] $\cdot.$ Formally:

${\displaystyle \forall a,b\colon a,b\in M\implies a\cdot b\in M.}$

For example, the set of [[natural number]]s with addition is a magma.

Magmas need not be [[commutativity|commutative]]; [[associativity|associative]] magmas are [[semigroup]]s.

## Morphism of magmas

A [morphism](https://en.wikipedia.org/wiki/Morphism "Morphism") of magmas is a function $f: M \to N$ that maps a magma $(M, \cdot)$ to a magma $(N, *)$ and preserves the binary operation:

$f(x \cdot y) = f(x) * f(y).$

For example, with $M$ equal to the [positive real numbers](https://en.wikipedia.org/wiki/Positive_real_numbers "Positive real numbers") and $\cdot$ as the [geometric mean](https://en.wikipedia.org/wiki/Geometric_mean "Geometric mean"), $N$ equal to the real number line, and $*$ as the [arithmetic mean](https://en.wikipedia.org/wiki/Arithmetic_mean "Arithmetic mean"), a [logarithm](https://en.wikipedia.org/wiki/Logarithm "Logarithm") $f$ is a morphism of the magma $(M, \cdot)$ to $(N, *).$

proof: ${\displaystyle \log {\sqrt {xy}}\ =\ {\frac {\log x+\log y}{2}}.}$

Note that these commutative magmas are not associative; nor do they have an [[identity element]].
