---
OEIS: https://oeis.org/A000108
---

1, 1, 2, 5, 14, 42, 132, 429, 1430, 4862, 16796, 58786, 208012, 742900, 2674440, 9694845, 35357670, 129644790, 477638700, 1767263190, 6564120420, 24466267020, 91482563640, 343059613650, 1289904147324, 4861946401452, 18367353072152, 69533550916004, 263747951750360, 1002242216651368, 3814986502092304

Important concept in [[combinatorics]]; can be expressed with [[central binomial coefficient]]s:

$$
C_n = \frac{1}{n+1}{2n\choose n} = \frac{(2n)!}{(n+1)!\,n!} \qquad\text{for }n\ge 0.
$$

Shifts one place left when [[convolution|convolved]] with itself:

$$
1 \cdot 2 + 1^2 + 2 \cdot 1 = 5, 1 \cdot 5 + 1 \cdot 2 + 2 \cdot 1 + 5 \cdot 1 = 14, 1 \cdot 14 + 1 \cdot 5 + 2^2 + 5 \cdot 1 + 14 \cdot 1 = 42,
$$

etc.

![[noncrossing-partition-c5.webp|233]]

Figure: The $C_5$ = 42 noncrossing partitions of a 5-element set (below, the other 10 of the 52 partitions).
