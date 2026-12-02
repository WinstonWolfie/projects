The **order** of a [finite group](https://en.wikipedia.org/wiki/Finite_group "Finite group") is the number of its elements. If a [[group]] is not finite, one says that its order is *infinite*.

If the group operation is denoted as a [multiplication](https://en.wikipedia.org/wiki/Multiplicative_group "Multiplicative group"), the order of an element $a$ of a group, is thus the smallest [[positive integer]] $m$ such that $a^m = e,$ where $e$ denotes the [[identity element]] of the group, and $a^m$ denotes the product of $m$ copies of $a.$ If no such $m$ exists, the order of $a$ is infinite.

## Example

The [[symmetric group]] $\mathrm{S}_3$ has the following [multiplication table](https://en.wikipedia.org/wiki/Cayley_table "Cayley table").

| • | $e$ | $s$ | $t$ | $u$ | $v$ | $w$ |
| --- | --- | --- | --- | --- | --- | --- |
| $e$ | $e$ | $s$ | $t$ | $u$ | $v$ | $w$ |
| $s$ | $s$ | $e$ | $v$ | $w$ | $t$ | $u$ |
| $t$ | $t$ | $u$ | $e$ | $s$ | $w$ | $v$ |
| $u$ | $u$ | $t$ | $w$ | $v$ | $e$ | $s$ |
| $v$ | $v$ | $w$ | $s$ | $e$ | $u$ | $t$ |
| $w$ | $w$ | $v$ | $u$ | $t$ | $s$ | $e$ |

This group has six elements, so $\operatorname{ord}(S_3) = 6.$ By definition, the order of the identity, $e,$ is one, since $e^1 = e.$ Each of $s,$ $t,$ and $w$ squares to $e,$ so these group elements have order two: $|s| = |t| = |w| = 2.$ Finally, $u$ and $v$ have order $3,$ since $u^3 = vu = e,$ and $v^3 = uv = e.$
