## Basic properties

The congruence relation satisfies all the conditions of an [equivalence relation](https://en.wikipedia.org/wiki/Equivalence_relation "Equivalence relation"):

- Reflexivity: $a \equiv a \pmod{m}.$
- Symmetry: $a \equiv b \pmod{m}$ if and only if $b \equiv a \pmod{m}.$
- Transitivity: If $a \equiv b \pmod{m}$ and $b \equiv c \pmod{m},$ then $a \equiv c \pmod{m}.$

If $a_1 \equiv b_1 \pmod{m}$ and $a_2 \equiv b_2 \pmod{m},$ or if $a \equiv b \pmod{m},$ then:

- $a + k \equiv b + k \pmod{m}$ for any integer $k$ (compatibility with translation)
- $ka \equiv kb \pmod{m}$ for any integer $k$ (compatibility with scaling)
- $ka \equiv kb \pmod{km}$ for any integer $k$
- $a_1 + a_2 \equiv b_1 + b_2 \pmod{m}$ (compatibility with addition)
- $a_1 - a_2 \equiv b_1 - b_2 \pmod{m}$ (compatibility with subtraction)
- $a_1 a_2 \equiv b_1 b_2 \pmod{m}$ (compatibility with multiplication)
- $a^k \equiv b^k \pmod{m}$ for any non-negative integer $k$ (compatibility with exponentiation)
- $p(a) \equiv p(b) \pmod{m},$ for any [polynomial](https://en.wikipedia.org/wiki/Polynomial "Polynomial") $p(x)$ with integer coefficients (compatibility with polynomial evaluation)

If $a \equiv b \pmod{m},$ then it is generally false that $k^a \equiv k^b \pmod{m}.$ However, the following is true:

- If $c \equiv d \pmod{\varphi(m)},$ where $\varphi$ is [Euler's totient function](https://en.wikipedia.org/wiki/Euler's_totient_function "Euler's totient function"), then $a^c \equiv a^d \pmod{m}$—provided that $a$ is [coprime](https://en.wikipedia.org/wiki/Coprime "Coprime") with $m.$

If $a \equiv b \pmod{mn},$ then $a \equiv b \pmod{m}$ and $a \equiv b \pmod{n}.$

For cancellation of common terms, we have the following rules:

- If $a + k \equiv b + k \pmod{m},$ where $k$ is any integer, then $a \equiv b \pmod{m}.$
- If $ka \equiv kb \pmod{m}$ and $k$ is coprime with $m,$ then $a \equiv b \pmod{m}.$
- If $ka \equiv kb \pmod{km}$ and $k \ne 0,$ then $a \equiv b \pmod{m}.$

The last rule can be used to move modular arithmetic into division. If $b$ divides $a,$ then $(a/b) \bmod m = (a \bmod bm)/b.$

The [modular multiplicative inverse](https://en.wikipedia.org/wiki/Modular_multiplicative_inverse "Modular multiplicative inverse") is defined by the following rules:

- Existence: There exists an integer denoted $a^{-1}$ such that $a a^{-1} \equiv 1 \pmod{m}$ if and only if $a$ is coprime with $m.$ This integer $a^{-1}$ is called a *modular multiplicative inverse* of $a$ modulo $m.$
- If $a \equiv b \pmod{m}$ and $a^{-1}$ exists, then $a^{-1} \equiv b^{-1} \pmod{m}$ (compatibility with multiplicative inverse, and, if $a=b,$ uniqueness modulo $m).$
- If $ax \equiv b \pmod{m}$ and $a$ is coprime to $m,$ then the solution to this linear congruence is given by $x \equiv a^{-1} b \pmod{m}.$

The multiplicative inverse $x \equiv a^{-1} \pmod{m}$ may be efficiently computed by solving [[Bézout's identity|Bézout's equation]] $a x + m y = 1$ for $x, y,$ by using the [Extended Euclidean algorithm](https://en.wikipedia.org/wiki/Modular_multiplicative_inverse#Extended_Euclidean_algorithm "Modular multiplicative inverse").

In particular, if $p$ is a prime number, then $a$ is coprime with $p$ for every $a$ such that $0 < a < p;$ thus a multiplicative inverse exists for all $a$ that is not congruent to zero modulo $p.$
